"""Language switcher: adds links to the same page in the other languages.

Reads hooks/i18n-map.yml (English path -> Slovenian and Croatian paths).
Pages without an equivalent link to that language's home page.
"""
import logging
import os
import posixpath

import yaml
from mkdocs.structure.nav import Navigation

# Under the "mkdocs" logger, so that --strict treats these warnings as errors
log = logging.getLogger('mkdocs.hooks.lang_switch')

HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = {'en': 'English', 'sl': 'Slovenščina', 'hr': 'Hrvatski'}
HOME = {'en': 'en/README.md', 'sl': 'sl/README.md', 'hr': 'hr/README.md'}

_by_page = None  # any page path -> {lang: path} for its whole equivalence group
_sections = {}   # lang code -> top-level nav section of that language (from mkdocs.yml)


NAV_DIR = os.path.join(os.path.dirname(HERE), 'nav')  # nav/en.yml, nav/sl.yml, nav/hr.yml


def on_config(config, **kwargs):
    """Build the site nav from the per-language files in nav/ (mkdocs.yml has no nav block)."""
    nav = []
    for code in LANGS:
        with open(os.path.join(NAV_DIR, f'{code}.yml'), encoding='utf-8') as f:
            nav.append(yaml.safe_load(f))
    config['nav'] = nav
    return config


def on_page_markdown(markdown, page, config, files):
    """Give each page the site description in its own language (unless the page sets its own)."""
    parts = page.file.src_path.replace('\\', '/').split('/')
    lang = parts[0] if parts[0] in LANGS else None
    descriptions = (config.get('extra') or {}).get('descriptions') or {}
    if lang in descriptions and not page.meta.get('description'):
        page.meta['description'] = descriptions[lang]
    return markdown


def on_nav(nav, config, files):
    """Remember each language's top-level section; the sidebar shows only the current one."""
    _sections.clear()
    for code, title in LANGS.items():
        for item in nav.items:
            if getattr(item, 'title', None) == title:
                _sections[code] = item
    return nav


def _table():
    with open(os.path.join(HERE, 'i18n-map.yml'), encoding='utf-8') as f:
        return yaml.safe_load(f) or {}


def _load():
    global _by_page
    if _by_page is not None:
        return _by_page
    _by_page = {}
    for en, others in _table().items():
        # a null entry (for example "hr: null") means: no translation on purpose
        group = {'en': en, **{k: v for k, v in (others or {}).items() if v}}
        for path in group.values():
            _by_page[path] = group
    return _by_page


def on_files(files, config):
    """Build check: every page must be in i18n-map.yml, and every entry must point to a real page.

    Warnings fail the build under `mkdocs build --strict`.
    """
    srcs = {f.src_uri.replace(os.sep, '/') for f in files if f.src_uri.endswith('.md')}
    table = _table()
    problems = []

    for en in sorted(p for p in srcs if p.startswith('en/')):
        if en not in table:
            problems.append(f'{en}: not in hooks/i18n-map.yml (add an entry, or the switch links to the home page)')
            continue
        entry = table[en] or {}
        for code in ('sl', 'hr'):
            if code not in entry:
                problems.append(f'{en}: missing "{code}:" (add the {code} page, or "{code}: null" if there is none)')
            elif entry[code] and entry[code] not in srcs:
                problems.append(f'{en}: {code} page does not exist: {entry[code]}')

    for en in table:
        if en not in srcs:
            problems.append(f'hooks/i18n-map.yml: English page does not exist: {en}')

    linked = _load()
    for src in sorted(srcs):
        lang = src.split('/')[0]
        if lang in ('sl', 'hr') and src not in linked:
            problems.append(f'{src}: not linked to an English page in hooks/i18n-map.yml')

    for problem in problems:
        log.warning('i18n check: %s', problem)
    return files


def _url(src):
    """Site URL (directory style) for a docs-relative Markdown path."""
    path = posixpath.splitext(src)[0]
    folder, name = posixpath.split(path)
    if name == 'README':
        return folder + '/' if folder else ''
    return path + '/'


def _relative(target_url, page_url):
    base = page_url.rstrip('/') or '.'
    target = target_url.rstrip('/') or '.'
    rel = posixpath.relpath(target, start=base)
    return rel + '/' if target_url.endswith('/') and not rel.endswith('/') else rel


def on_page_context(context, page, config, nav):
    """Sets lang_options: one entry per language, for the header switch.

    Each entry is (code, label, href, fallback, current). The current language has no link.
    """
    src = page.file.src_uri.replace(os.sep, '/')
    lang = src.split('/')[0]
    if lang not in LANGS:
        # root page (index.md): link to each language's home page
        context['lang_options'] = [
            (code, LANGS[code], _relative(_url(HOME[code]), page.url), False, False) for code in LANGS
        ]
        return context

    group = _load().get(src, {})
    options = []
    for code in LANGS:
        if code == lang:
            options.append((code, LANGS[code], None, False, True))
            continue
        if group.get(code):
            target, fallback = group[code], False
        else:
            target, fallback = HOME[code], True
        options.append((code, LANGS[code], _relative(_url(target), page.url), fallback, False))
    context['lang_options'] = options

    # Sidebar: only this language's tree (the other two trees stay in mkdocs.yml)
    section = _sections.get(lang)
    if section is not None:
        scoped = Navigation(list(section.children), nav.pages)
        scoped.homepage = nav.homepage
        context['nav'] = scoped
    return context
