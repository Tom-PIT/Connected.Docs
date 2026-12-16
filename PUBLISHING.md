# Publishing the Documentation Website

This repository contains the source documentation for the **Tom PIT Connected** documentation website.

## One-time setup

The MkDocs site uses Windows directory junctions so that the `docs` folder points directly to the source language folders without duplicating files.

From the repository root, create the junctions:

```cmd
mklink /J docs\en en
mklink /J docs\sl sl
mklink /J docs\hr hr
```

After this setup, changes made in `en/`, `sl/` or `hr/` are immediately visible to MkDocs through `docs/en`, `docs/sl` and `docs/hr`.

> **Note**
>
> **These commands are a one-time setup per clone, not something you repeat for each change.** Junctions are local filesystem links and Git does not store them. Run them again only when:
>
> * the repository is cloned onto another machine, or
> * one of the `docs\en`, `docs\sl` or `docs\hr` junctions is missing (check with `dir docs`; each one should show as `<JUNCTION>`).
>
> Deleting a junction with `rmdir docs\en` is safe. A recursive delete that goes through it, such as `rm -r docs\en`, deletes the real files in `en\`. Do not use it.

Install the Python packages the build needs, once per machine:

```cmd
python -m pip install mkdocs-material mkdocs-git-revision-date-localized-plugin
```

The build shows each page's "Last update" date from git, so it needs `git` on the PATH and a full clone (not a shallow one). Without the plugin, the build fails.

## Publishing workflow

1. Update the documentation on the **`docs/drafts`** branch.

2. Merge **`docs/drafts`** into **`main`**.

3. Merge **`main`** into **`docs-mkdocs`**.

4. Test the website locally:

```cmd
python -m mkdocs serve
```

Open:

```text
http://127.0.0.1:8000/
```

5. Build the website. Always use `--strict`: it turns warnings into errors, including the translation check described in [Translation table](#translation-table).

```cmd
python -m mkdocs build --strict
```

The build must finish with no errors and no warnings.

6. Commit and push any website-specific changes on the **`docs-mkdocs`** branch. The website configuration lives only on this branch: `mkdocs.yml`, `hooks/`, `overrides/` and `docs/stylesheets/`. Do not merge these files back into `main`.

7. Publish the website:

```cmd
python -m mkdocs gh-deploy
```

This command builds the site and publishes it to the `gh-pages` branch used by GitHub Pages.

## Navigation

The navigation lives in `nav/en.yml`, `nav/sl.yml` and `nav/hr.yml`, one file per language. `hooks/lang_switch.py` loads them at build time, so `mkdocs.yml` has no `nav` block. Together they list every page in each language: English, Slovenian and Croatian. A page that is missing from the `nav` is still built, but it does not appear in the sidebar, so readers can only reach it through search or a direct link.

When you add a new page:

1. Add it to the nav file of its language (`nav/en.yml`, `nav/sl.yml` or `nav/hr.yml`), in the same domain or section as its siblings.
2. Add a link to it on the corresponding landing page (the domain `README.md`, the Common landing page, or the Management index `ManagementIndex.md` / `KazaloUpravljanja.md` / `IndeksUpravljanja.md`).
3. Add it to the [translation table](#translation-table).

## Translation table

The language switch in the header links each page to the same page in the other languages. The links come from `hooks/i18n-map.yml`, which lists each English page with its Slovenian and Croatian pages:

```yaml
en/Domains/Production/Management/Outputs.md:
  sl: sl/Domene/Proizvodnja/Upravljanje/Izhodi.md
  hr: hr/Domene/Proizvodnja/Upravljanje/Izlazi.md
```

When a page has no translation, write `null` for that language. The switch then links to that language's home page.

```yaml
en/Domains/System/Settings/ProductionOrderConfiguration.md:
  sl: sl/Domene/Sistem/Nastavitve/KonfiguracijaProizvodnihNalogov.md
  hr: null
```

Every page must have an entry. `mkdocs build --strict` fails with an `i18n check` warning for:

* an English page with no entry, or a Slovenian or Croatian page that is not linked to an English page;
* an entry with a missing `sl:` or `hr:` line;
* an entry that points to a page that does not exist.

## Troubleshooting

If the build lists only `index.md` and reports that the `nav` pages are not found, the `docs\en`, `docs\sl` or `docs\hr` junctions are missing. Recreate them as described in [One-time setup](#one-time-setup).

## Branches

| Branch        | Purpose                                                       |
| ------------- | ------------------------------------------------------------- |
| `main`        | Stable source of truth for the documentation                  |
| `docs/drafts` | Daily documentation work                                      |
| `docs-mkdocs` | MkDocs website source, including the website configuration (`mkdocs.yml`, `hooks/`, `overrides/`, `docs/stylesheets/`) |
| `gh-pages`    | Generated website managed automatically by `mkdocs gh-deploy` |

## GitHub Pages

The website is published from:

* **Branch:** `gh-pages`
* **Folder:** `/ (root)`

Website URL:

```text
https://tom-pit.github.io/Connected.Docs/
```

> **Note**
>
> The generated `site/` folder is a build artifact and should not be committed to the repository.
