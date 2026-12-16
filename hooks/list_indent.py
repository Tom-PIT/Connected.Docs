"""Make list content render the same way under Python-Markdown (MkDocs) as on GitHub.

Python-Markdown differs from GitHub in three ways that break lists in these pages:
  1. A list cannot start directly after a paragraph line (no blank line before "- " or "1.").
     Such a list is shown as run-on text. Fix: insert a blank line before the list.
  2. Content nested under a list item needs 4 spaces. Files use 2-3 spaces.
     Fix: re-indent to 4 spaces: sub-list markers, images, and indented paragraphs that
     follow a blank line inside a list. Without this, the image or paragraph ends the
     list and the numbering restarts at 1.
  3. Plain text directly after a list item (no blank line) already renders correctly,
     so it is left alone.

Never changed: fenced code (including Mermaid) and fence lines, HTML comments, raw HTML
lines (starting with <), blockquotes and callouts (starting with >), table rows (|),
headings, and lines indented 0-1 that are not list markers.
"""
import re
import sys

FENCE = re.compile(r'^\s*(```|~~~)')
ORDERED = re.compile(r'^\d{1,9}[.)]\s')
BULLET = re.compile(r'^[-*+]\s')
COMMENT_START = re.compile(r'^\s*<!--')
SPECIAL = ('>', '|', '<', '#')


def is_marker(stripped):
    return bool(ORDERED.match(stripped) or BULLET.match(stripped))


def transform(text):
    """Return (new_text, reindented, inserted_blank_before).

    reindented: list of (lineno, old_line, new_line)
    inserted_blank_before: list of lineno (1-based, of the list line that got a blank before it)
    """
    nl = '\r\n' if '\r\n' in text else '\n'
    lines = text.split(nl)
    out = []
    reindented = []
    inserted = []
    in_fence = False
    in_comment = False
    in_list = False
    prev = 'blank'  # kind of the previous non-fence line: blank, item, para, other
    for i, line in enumerate(lines, start=1):
        stripped = line.lstrip(' ')
        indent = len(line) - len(stripped)

        if in_fence:
            out.append(line)
            if FENCE.match(line):
                in_fence = False
                prev = 'other'
            continue
        if FENCE.match(line):
            in_fence = True
            prev = 'other'
            out.append(line)
            continue
        if in_comment:
            out.append(line)
            if '-->' in line:
                in_comment = False
            continue
        if COMMENT_START.match(line):
            out.append(line)
            if '-->' not in line:
                in_comment = True
            prev = 'other'
            continue

        if stripped == '':
            out.append(line)
            prev = 'blank'
            continue

        if indent <= 1:
            if is_marker(stripped):
                if prev == 'para':
                    # A list cannot interrupt a paragraph in Python-Markdown.
                    out.append('')
                    inserted.append(i)
                in_list = True
                out.append(line)
                prev = 'item'
            elif stripped.startswith(SPECIAL):
                in_list = False
                out.append(line)
                prev = 'other'
            else:
                if prev == 'blank':
                    in_list = False
                out.append(line)
                prev = 'para'
            continue

        # Indented 2-3 spaces, inside a list: re-indent the content that belongs to an item.
        if indent in (2, 3) and in_list and not stripped.startswith(SPECIAL):
            if is_marker(stripped) or stripped.startswith('![') or prev == 'blank':
                new = ' ' * 4 + stripped
                reindented.append((i, line, new))
                out.append(new)
                prev = 'item' if is_marker(stripped) else 'para'
                continue
            # Plain text right after an item line: renders the same, leave it.
            out.append(line)
            prev = 'para'
            continue

        # Anything else (4+ spaces, or outside a list) is left as it is.
        out.append(line)
        if is_marker(stripped):
            prev = 'item'
        else:
            prev = 'para'

    return nl.join(out), reindented, inserted


def on_page_markdown(markdown, page=None, config=None, files=None, **kwargs):
    new, _, _ = transform(markdown)
    return new


def main():
    paths = [a for a in sys.argv[1:] if not a.startswith('--')]
    apply = '--apply' in sys.argv
    files_changed = 0
    total_re = 0
    total_ins = 0
    for path in paths:
        with open(path, encoding='utf-8', newline='') as f:
            text = f.read()
        new, re_list, ins = transform(text)
        if re_list or ins:
            files_changed += 1
            total_re += len(re_list)
            total_ins += len(ins)
            print(f'{path}: reindent={len(re_list)} blank_before_list={len(ins)}')
            for lineno, old, _ in re_list[:60]:
                print(f'   R{lineno}: {old[:90]!r}')
            for lineno in ins[:60]:
                print(f'   B{lineno}')
        if apply and (re_list or ins):
            with open(path, 'w', encoding='utf-8', newline='') as f:
                f.write(new)
    print(f'TOTAL files={files_changed} reindented={total_re} blank_inserts={total_ins}')


if __name__ == '__main__':
    main()
