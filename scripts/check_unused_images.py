"""Find images in the docs that no page uses, and references to images that do not exist.

Read-only by default. Run from the repository root:

    python scripts/check_unused_images.py              # report only
    python scripts/check_unused_images.py --csv unused.csv
    python scripts/check_unused_images.py --delete     # deletes the unused images listed

Pages are every .md file under en/, sl/ and hr/, plus top-level .md files in docs/
(the built site's root pages). Images are every image file under the same folders.
A reference is matched by its resolved path, not by file name, and matching is
case-sensitive, because the published site is built on Linux.

Exit code: 0 when there are no broken references, 1 when there are.
"""
import argparse
import csv
import os
import re
import sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = ['en', 'sl', 'hr']
IMAGE_EXT = {'.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp'}

MD_IMAGE = re.compile(r'!\[[^\]]*\]\(\s*<?([^)\s>]+)')          # ![alt](path)
MD_LINK_IMAGE = re.compile(r'\]\(\s*<?([^)\s>]+\.(?:png|jpe?g|gif|svg|webp))', re.I)  # [x](file.png)
HTML_IMG = re.compile(r'<img[^>]+src=["\']([^"\']+)["\']', re.I)


def rel(path):
    return os.path.relpath(path, ROOT).replace('\\', '/')


def pages():
    found = []
    for folder in CONTENT:
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, folder)):
            dirnames[:] = [d for d in dirnames if not d.startswith('.')]
            found += [os.path.join(dirpath, f) for f in filenames if f.lower().endswith('.md')]
    docs = os.path.join(ROOT, 'docs')
    if os.path.isdir(docs):  # top level only: docs/en etc. are junctions to the folders above
        found += [os.path.join(docs, f) for f in os.listdir(docs) if f.lower().endswith('.md')]
    return sorted(found)


def images():
    found = {}
    for folder in CONTENT:
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, folder)):
            dirnames[:] = [d for d in dirnames if not d.startswith('.')]
            for f in filenames:
                if os.path.splitext(f)[1].lower() in IMAGE_EXT:
                    p = os.path.join(dirpath, f)
                    found[rel(p)] = os.path.getsize(p)
    return found


def references(md_path):
    text = open(md_path, encoding='utf-8', errors='replace').read()
    raw = MD_IMAGE.findall(text) + MD_LINK_IMAGE.findall(text) + HTML_IMG.findall(text)
    base = os.path.dirname(md_path)
    for r in raw:
        r = unquote(r.split('#')[0].split('?')[0])
        if not r or re.match(r'^[a-z]+:', r, re.I) or r.startswith('//'):
            continue  # external URL or data URI
        if r.startswith('/'):
            target = os.path.join(ROOT, r.lstrip('/'))
        else:
            target = os.path.join(base, r)
        target = os.path.normpath(target)
        if os.path.splitext(target)[1].lower() in IMAGE_EXT:
            yield rel(target), rel(md_path)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--csv', help='also write the unused images to this CSV file')
    ap.add_argument('--delete', action='store_true', help='delete the unused images (review the report first)')
    args = ap.parse_args()

    inventory = images()
    used = {}      # image path -> pages that use it
    broken = []    # (reference, page) where the image is not in the repo
    for md in pages():
        for target, page in references(md):
            if target in inventory:
                used.setdefault(target, set()).add(page)
            else:
                broken.append((target, page))
    unused = sorted(p for p in inventory if p not in used)

    print(f'Images in the repo: {len(inventory)}')
    print(f'Images used by at least one page: {len(used)}')
    print(f'Unused images: {len(unused)} ({sum(inventory[p] for p in unused) / 1048576:.1f} MB)')
    for p in unused:
        print(f'  {inventory[p] / 1024:8.0f} KB  {p}')
    if broken:
        print(f'\nBroken references (image not found, exact case): {len(broken)}')
        lower = {p.lower(): p for p in inventory}
        for target, page in sorted(set(broken)):
            hint = f'  (differs only in case from {lower[target.lower()]})' if target.lower() in lower else ''
            print(f'  {page}: {target}{hint}')

    if args.csv:
        with open(args.csv, 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f)
            w.writerow(['image', 'size_bytes'])
            for p in unused:
                w.writerow([p, inventory[p]])
        print(f'\nWrote {args.csv}')

    if args.delete:
        for p in unused:
            os.remove(os.path.join(ROOT, p))
        print(f'\nDeleted {len(unused)} unused images. Check with git status, then commit.')
    else:
        print('\nDry run: nothing was deleted. Run with --delete to remove the unused images.')

    return 1 if broken else 0


if __name__ == '__main__':
    sys.exit(main())
