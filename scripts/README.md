# Scripts

Tools for maintaining the documentation. They read the content; only the image script can delete files, and only when you ask it to.

## check_unused_images.py

Finds images in the documentation that no page uses, and references to images that don't exist.

### When to run it

- After removing or renaming pages, to see which screenshots they left behind.
- Before a clean-up, to review the list.
- Before a release, to make sure no page points to a missing image.

### How to run it

From the repository root:

```cmd
python scripts\check_unused_images.py
```

The default run only reports. Nothing is deleted.

Other options:

| Command | What it does |
|---|---|
| `python scripts\check_unused_images.py --csv unused.csv` | Also writes the unused images to a CSV file, with their sizes. |
| `python scripts\check_unused_images.py --delete` | Deletes every unused image in the report. |

### Reading the report

- **Images in the repo:** every image file under `en/`, `sl/` and `hr/`.
- **Images used by at least one page:** how many of those a Markdown page references.
- **Unused images:** the files no page references, with their size.
- **Broken references:** a page points to an image that doesn't exist. The script also says when the only difference is letter case, which works on Windows but breaks the published site on Linux.

The exit code is `1` when there are broken references, so the script can run in a check later.

### What the script counts

- Markdown image links (`![alt](path)`), links to image files, and `<img>` tags.
- Paths are resolved relative to the page, so two images with the same file name in different folders are treated as different images.
- Case matters: `Logo.png` and `logo.png` are different.
- Pages in `en/`, `sl/` and `hr/`, plus the top-level pages in `docs/`.

It does **not** count images that appear only in files outside those folders, such as in `overrides/` or `hooks/`. The site logo and favicon live in `docs/img/` on the `docs-mkdocs` branch, outside these folders, so the script doesn't list or check them.

### Deleting images safely

1. Run the report and save the list with `--csv`.
2. Read the list. If an image should stay, check the pages that were meant to use it: the image may be referenced in a way the script doesn't read.
3. Run `--delete`.
4. Check with `git status`. Only image files should show as deleted.
5. Commit on `docs/drafts`, then follow the usual flow: `main`, then `docs-mkdocs`.

Git keeps deleted files in history, so a deletion can be undone with `git checkout <commit> -- <path>`.
