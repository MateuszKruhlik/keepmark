"""Build reader.html beside the example from the files listed below. Python 3.9+, POSIX."""

from base64 import b64encode
from contextlib import ExitStack
from html import escape
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import stat
import tempfile
import unicodedata
from urllib.parse import unquote


CARD_TEMPLATE = "Templates/decision.md"

# This is the entire input manifest. Add one reviewed, relative Markdown path
# to a group to include it. Order controls the library and the opening page.
LIBRARY = {
    "Start here": ("README.md", CARD_TEMPLATE),
    "Lamp project": ("Context/lamp.md", "Work/lamp.md", "Product/instruction.md"),
    "Workshop project": ("Context/workshop.md", "Work/workshop.md"),
    "Reference & methods": ("Knowledge/parts.md", "Experts/ux-writing.md", "Experts/ux.md",
                            "Experts/engineering.md"),
    "Workspace": ("Context/projects.md", "AGENTS.md", "skills/onboard-project/SKILL.md"),
    "Extensions": ("Extensions/README.md", "Extensions/remote-handoff.md"),
}
# Reviewed click destinations. Adding a source file does not authorize a new external URL.
PUBLIC_URLS = {
    "https://github.com/topics/product-design",
    "https://github.com/topics/decision-log",
    "https://github.com/topics/markdown-template",
    "https://github.com/topics/agents-md",
    "https://mateuszkruhlik.com",
    "https://github.com/MateuszKruhlik/omni-brain/commit/e55c6cbb587af8416ac1e31c1bd7186cbf57f724",
    "https://github.com/MateuszKruhlik/omni-brain/blob/e55c6cbb587af8416ac1e31c1bd7186cbf57f724/docs/projects/example_project/decisions.md",
    "https://github.com/MEGA-DOT-DEV/examples/blob/3f25bd5a0d0d8b4b08145ed5a9534683d08aeb82/examples/inbox-filing/README.md#L29-L32",
    "https://github.com/MateuszKruhlik/omni-brain/tree/0774ca762df4ed77a5f4055cb0fd22e7970a80da/docs/projects/example_category/example_project",
    "https://www.gov.uk/service-manual/design/writing-for-user-interfaces",
    "https://design-system.service.gov.uk/components/error-message/",
    "https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing",
    "https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html",
    "https://github.com/content-designer/ux-writing-skill/blob/98cacde4ba2dd10ed28df43a8d53eef1e321c539/SKILL.md",
    "https://github.com/content-designer/ux-writing-skill/blob/98cacde4ba2dd10ed28df43a8d53eef1e321c539/LICENSE",
    "https://github.com/califa/skills/blob/80fc8d5ff60d4eaf5c8525548f6aa1d44c38f45a/skills/ux-research/SKILL.md",
    "https://github.com/califa/skills/blob/80fc8d5ff60d4eaf5c8525548f6aa1d44c38f45a/LICENSE",
    "https://github.com/kosta4a/tactile-design/blob/30495a2db7cb59a72bacea106118ffeab7af00d9/skills/tactile-design/SKILL.md",
    "https://github.com/kosta4a/tactile-design/blob/30495a2db7cb59a72bacea106118ffeab7af00d9/LICENSE",
    "https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/review-animations/SKILL.md",
    "https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/LICENSE",
    "https://www.youtube.com/watch?v=3pSATWHe2W4&t=1258s",
    "https://www.youtube.com/watch?v=cV4UX7yTIDg&t=758s",
    "https://github.com/cursor/plugins/tree/c742dd61706fbacc1b95f1a20b7b988cf096ce6c/pstack",
    "https://www.youtube.com/watch?v=O_zcc6Xl12g",
    "https://github.com/DietrichGebert/ponytail/tree/4b36f09c2754e7663f93afe1ee8b79b684e59356/skills",
    "https://github.com/DietrichGebert/ponytail/blob/4b36f09c2754e7663f93afe1ee8b79b684e59356/LICENSE",
    "https://t3.codes/docs/cli",
    "https://docs.grok.com/grok-bot/security",
}
HEADING = re.compile(r"^(#{1,6})\s+(.+)$")
INLINE = re.compile(r"`([^`\n]+)`|\*\*(.+?)\*\*|\[([^\]\n]+)\]\(([^()\s]+)\)")
LIST_ITEM = re.compile(r"^([-*]|\d+\.)\s+(.+)$")
TABLE_RULE = re.compile(r"\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
README_LOGO = ('<picture><source media="(prefers-color-scheme: dark)" srcset="Assets/logo-light.svg">'
               '<img src="Assets/logo.svg" alt="" width="44" height="44"></picture>')


def read_source(root_fd, name):
    parts = PurePosixPath(name).parts
    if not parts or name.startswith("/") or ".." in parts or not name.endswith(".md"):
        raise ValueError(f"Invalid manifest entry: {name}")
    with ExitStack() as stack:
        parent = root_fd
        for directory in parts[:-1]:
            parent = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
            stack.callback(os.close, parent)
        fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        with os.fdopen(fd, "rb") as source:
            if not stat.S_ISREG(os.fstat(fd).st_mode):
                raise ValueError(f"Expected a regular file: {name}")
            return source.read().decode("utf-8")


def markdown_lines(source):
    """Skip a delimited YAML header without interpreting its contents."""
    lines = source.removeprefix("\ufeff").splitlines()
    if lines and lines[0].rstrip() == "---":
        for index in range(1, len(lines)):
            if lines[index].rstrip() in ("---", "..."):
                return lines[index + 1:]
        raise ValueError("Unclosed YAML frontmatter")
    return lines


def slug(value):
    value = unicodedata.normalize("NFKC", value).lower()
    return re.sub(r"\s+", "-", re.sub(r"[^\w\s-]", "", value).strip()) or "section"


def file_anchor(name):
    return "doc-" + slug(name[:-3].replace("/", "-"))


def blocks(path, source):
    """The example uses ATX headings, simple lists, pipe tables and paragraphs."""
    lines = markdown_lines(source)
    if path == "README.md" and lines[:1] == ["# Keepmark"]:
        # The standalone reader keeps the title and skips its decorative image.
        for index, line in enumerate(lines[1:], start=1):
            if line.strip():
                if line == README_LOGO:
                    del lines[index]
                break
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        i += 1
        if not line:
            continue
        heading = HEADING.fullmatch(line)
        item = LIST_ITEM.fullmatch(line)
        if heading:
            yield "heading", (len(heading[1]), heading[2].strip())
        elif line.startswith("```"):
            code = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            yield "code", "\n".join(code)
        elif "|" in line and i < len(lines) and TABLE_RULE.fullmatch(lines[i]):
            rows = [line]
            i += 1
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            yield "table", [[cell.strip() for cell in row.strip("|").split("|")] for row in rows]
        elif item:
            ordered = item[1].endswith(".")
            items = [item[2]]
            while i < len(lines):
                following = LIST_ITEM.fullmatch(lines[i].strip())
                if following and following[1].endswith(".") == ordered:
                    items.append(following[2])
                elif lines[i].startswith(" ") and lines[i].strip() and not following:
                    items[-1] += " " + lines[i].strip()
                else:
                    break
                i += 1
            yield "ol" if ordered else "ul", items
        else:
            paragraph = [line]
            while i < len(lines) and lines[i].strip():
                next_line = lines[i].strip()
                if HEADING.match(next_line) or LIST_ITEM.match(next_line) or next_line.startswith(("```", "|")):
                    break
                paragraph.append(next_line)
                i += 1
            yield "p", " ".join(paragraph)


class Document:
    def __init__(self, path, source):
        self.path = path
        self.source = source
        self.id = file_anchor(path)
        self.parts = []
        self.headings = {}
        levels = []
        for kind, value in blocks(path, source):
            if kind == "heading":
                depth, title = value
                base = slug(title)
                ident = base
                suffix = 1
                while ident in self.headings:
                    ident = f"{base}-{suffix}"
                    suffix += 1
                while levels and levels[-1] >= depth:
                    levels.pop()
                levels.append(depth)
                self.headings[ident] = f"{self.id}--{ident}"
                value = (len(levels), title, self.headings[ident])
            self.parts.append((kind, value))
        if not self.parts or self.parts[0][0] != "heading":
            raise ValueError(f"Missing document title: {path}")
        self.title = self.parts[0][1][1]


def destination(link, current, documents):
    if link in PUBLIC_URLS:
        return link
    path, _, fragment = unquote(link).partition("#")
    if path.startswith("/") or ":" in path or "\\" in path:
        return None
    target = posixpath.normpath(posixpath.join(posixpath.dirname(current.path), path)) if path else current.path
    if target == "reader.html" and not fragment:
        return "#" + documents["README.md"].id
    doc = documents.get(target)
    if doc is None:  # Outside the manifest. Never open it or emit its location.
        return None
    if fragment and fragment not in doc.headings:
        raise ValueError(f"Missing heading in {target}: {fragment}")
    return "#" + (doc.headings[fragment] if fragment else doc.id)


def render(doc, documents):
    def inline(value):
        output = []
        end = 0
        for token in INLINE.finditer(value):
            output.append(escape(value[end:token.start()]))
            code, bold, label, link = token.groups()
            if code is not None:
                output.append(f"<code>{escape(code)}</code>")
            elif bold is not None:
                output.append(f"<strong>{inline(bold)}</strong>")
            else:
                href = destination(link, doc, documents)
                text = escape(label)
                output.append(f'<a href="{escape(href)}">{text}</a>' if href else text)
            end = token.end()
        output.append(escape(value[end:]))
        return "".join(output)

    body = []
    for kind, value in doc.parts:
        if kind == "heading":
            depth, title, ident = value
            body.append(f'<h{depth} tabindex="-1" id="{ident}">{escape(title)}</h{depth}>')
            if len(body) == 1 and doc.path != "README.md" and len(doc.headings) > 1:
                links = [f'<a href="#{item[2]}">{escape(item[1])}</a>'
                         for kind, item in doc.parts[1:] if kind == "heading"]
                body.append('<nav class="onpage" aria-label="On this page">' + "".join(links) + '</nav>')
        elif kind == "table":
            header, *rows = value
            cells = "".join(f'<th scope="col">{inline(text)}</th>' for text in header)
            table_tag = '<table class="empty">' if not rows else "<table>"
            body.append(f"{table_tag}<thead><tr>{cells}</tr></thead><tbody>")
            for row in rows:
                if len(row) != len(header):
                    raise ValueError(f"Inconsistent table columns in {doc.path}")
                cells = "".join(f'<td data-label="{escape(label)}">{inline(text)}</td>' for label, text in zip(header, row))
                body.append(f"<tr>{cells}</tr>")
            body.append("</tbody></table>")
        elif kind in ("ol", "ul"):
            items = "".join(f"<li>{inline(text)}</li>" for text in value)
            body.append(f"<{kind}>{items}</{kind}>")
        elif kind == "code":
            body.append(f"<pre><code>{escape(value)}</code></pre>")
        else:
            body.append(f"<p>{inline(value)}</p>")
    if doc.path == CARD_TEMPLATE:
        payload = b64encode(doc.source.encode("utf-8")).decode("ascii")
        body.insert(1, '<p class="onpage"><a download="my-project.md" '
                    f'href="data:text/markdown;charset=utf-8;base64,{payload}">Download blank card</a></p>')
    return (f'<article id="{doc.id}" aria-labelledby="{doc.parts[0][1][2]}">\n'
            f'<div class="source">{escape(doc.path)}</div>\n' + "\n".join(body) + "\n</article>")


STYLE = """
:root {color-scheme:light; --ink:#192e2a; --muted:#52645f; --accent:#12654f;
  --line:#cbd6cf; --paper:#fdfcf8; --wash:#edf2ec; font:100%/1.5 system-ui,sans-serif}
* {box-sizing:border-box}
body {margin:0; color:var(--ink); background:var(--paper)}
[hidden] {display:none!important}
a {color:var(--accent); text-underline-offset:.18em; overflow-wrap:anywhere}
:focus-visible {outline:3px solid #aa5112; outline-offset:3px}
.skip {position:absolute; left:.6rem; top:-8rem; z-index:2; background:white; padding:.75rem}
.skip:focus {top:.6rem}
header {display:flex; flex-wrap:wrap; align-items:baseline; gap:.2rem 1rem; color:#f7f8ec; background:#193d35;
  padding:.85rem max(1.25rem,calc((100vw - 74rem)/2))}
.brand {font:bold 1.65rem Georgia,serif; color:inherit; text-decoration:none}
header span {font-size:.875rem; color:#d5e5d7}
.layout {display:grid; grid-template-columns:16.5rem minmax(0,1fr); max-width:76rem; margin:auto}
aside {padding:2rem 1.25rem; border-inline-end:1px solid var(--line); min-height:calc(100vh - 3.7rem)}
summary {cursor:pointer; font-weight:650; padding:.6rem .25rem; min-height:44px}
.search {margin:.75rem 0 1.5rem}
input {font:inherit; width:100%; min-height:44px; padding:.55rem .7rem; border:1px solid #8a9e93;
  border-radius:.4rem; background:#fff; color:var(--ink)}
.group {font-size:.82rem; letter-spacing:.03em; color:var(--muted); margin:1.3rem .6rem .3rem}
.navlink {display:block; padding:.65rem .7rem; min-height:44px; border-radius:.3rem;
  color:var(--ink); font-size:.94rem; text-decoration:none; line-height:1.4}
.navlink[aria-current="page"] {background:#dcebe1; color:#124d3b; font-weight:650;
  box-shadow:inset 3px 0 var(--accent)}
@media(hover:hover) and (pointer:fine) {.navlink:hover {background:var(--wash); text-decoration:underline}}
main {min-width:0; padding:clamp(2rem,4vw,4.2rem) clamp(1.25rem,5vw,5rem) 4rem}
article {max-width:64ch; margin:0 auto 4rem; font:1.125rem/1.7 Georgia,serif; overflow-wrap:anywhere}
.source {font:.8rem/1.5 ui-monospace,monospace; color:var(--muted)}
h1,h2,h3 {line-height:1.15; text-wrap:balance}
h1 {font-size:clamp(2.3rem,5vw,3.8rem); font-weight:500; letter-spacing:-.045em;
  margin:.45rem 0 1.5rem; border-bottom:1px solid var(--line); padding-bottom:1.25rem}
h2,h3 {font-weight:550; margin:1.9rem 0 .7rem; font-size:1.65rem}
p {margin:.9em 0}
li+li {margin-top:.55rem}
ul,ol {padding-inline-start:1.5em}
table {border-collapse:collapse; width:100%; margin:1.25rem 0; font: .94rem/1.55 system-ui,sans-serif}
th,td {padding:.75rem .65rem; border-bottom:1px solid var(--line); text-align:start; vertical-align:top}
th {background:var(--wash); font-weight:600}
th:first-child {min-width:6rem}
article :is(h1,h2,h3,h4,h5,h6):focus-visible {outline:0; border-inline-start:3px solid #aa5112; padding-inline-start:.5rem}
pre {overflow:auto}
code {font-size:.9em}
.snippet {display:block; color:var(--muted); font-size:.85rem; margin-top:.12rem}
#count {font-size:.875rem; color:var(--muted)}
.sr {position:absolute; width:1px; height:1px; padding:0; margin:-1px; overflow:hidden; clip-path:inset(50%); white-space:nowrap}
.onpage {font:.95rem/1.45 system-ui,sans-serif; display:flex; flex-wrap:wrap; gap:0 1rem;
  margin:-.8rem 0 1.25rem}
.onpage a {display:inline-flex; min-height:44px; align-items:center}
@media(max-width:48rem) {
  .layout {display:block} aside {min-height:0; padding:.4rem 1.25rem; border:none; border-bottom:1px solid var(--line)}
  main {padding:1.6rem 1.25rem 3rem} article {font-size:1.09rem}
}
@media(max-width:36rem) {
  table:not(.empty),table:not(.empty) tbody,table:not(.empty) tr,table:not(.empty) td {display:block}
  table:not(.empty) thead {position:absolute; clip-path:inset(50%); width:1px; height:1px; overflow:hidden}
  table:not(.empty) tr {padding:.55rem .8rem; border:1px solid var(--line); margin:.6rem 0; border-radius:.3rem}
  table:not(.empty) td {padding:.35rem 0; border:0}
  table:not(.empty) td::before {content:attr(data-label); display:block; font-size:.78rem;
    color:var(--muted); font-weight:650}
  table.empty {display:block; overflow-x:auto}
}
"""


SCRIPT = """
const articles = [...document.querySelectorAll('article')];
const library = document.querySelector('#library');
const directory = document.querySelector('#directory');
const search = document.querySelector('#query');
const results = document.querySelector('#results');
const count = document.querySelector('#count');
const mobile = matchMedia('(max-width:48rem)');
function sizeLibrary() { library.open = !mobile.matches; }
sizeLibrary();
mobile.addEventListener('change', sizeLibrary);

function route(focus) {
  let id = location.hash.slice(1);
  try { id = decodeURIComponent(id); } catch { /* Treat a malformed bookmark as unknown. */ }
  const target = document.getElementById(id);
  const article = target?.closest('article') || articles[0];
  const heading = target?.matches('h1,h2,h3,h4,h5,h6') ? target : article.querySelector('h1');
  for (const page of articles) page.hidden = page !== article;
  for (const link of directory.querySelectorAll('a')) {
    if (link.hash.slice(1) === article.id) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  }
  document.querySelector('.skip').setAttribute('href', '#' + heading.id);
  document.title = article.querySelector('h1').textContent + ' · Keepmark';
  if (!focus) return;
  if (mobile.matches) library.open = false;
  heading.focus({preventScroll:true});
  if (heading.tagName === 'H1') window.scrollTo(0, 0);
  else heading.scrollIntoView({block:'start'});
}

// Build the index only from the same visible edition as the reader.
const sections = [];
for (const article of articles) {
  let section;
  const title = article.querySelector('h1').textContent;
  for (const block of article.children) {
    if (/^H[1-6]$/.test(block.tagName)) {
      section = {id:block.id, title:block.textContent, documentTitle:title, lines:[]};
      if (block.tagName === 'H1') section.lines.push(article.querySelector('.source').textContent);
      sections.push(section);
    } else if (section && block.tagName !== 'NAV') {
      const chunks = block.matches('table,ul,ol') ? block.querySelectorAll('th,td,li') : [block];
      for (const chunk of chunks) section.lines.push(chunk.textContent);
    }
  }
}

function updateSearch() {
  const query = search.value.trim().toLowerCase();
  directory.hidden = Boolean(query);
  results.replaceChildren();
  count.textContent = '';
  if (!query) return;
  for (const section of sections) {
    const line = section.lines.find(value => value.toLowerCase().includes(query));
    if (!line && !section.title.toLowerCase().includes(query)) continue;
    const link = document.createElement('a');
    link.className = 'navlink';
    link.setAttribute('href', '#' + section.id);
    link.textContent = section.title === section.documentTitle
      ? section.title : section.documentTitle + ' · ' + section.title;
    if (line) {
      const at = line.toLowerCase().indexOf(query);
      const start = Math.max(0, at - 28);
      const end = Math.min(line.length, at + query.length + 52);
      const snippet = document.createElement('span');
      snippet.className = 'snippet';
      snippet.textContent = (start ? '…' : '') + line.slice(start,end) + (end < line.length ? '…' : '');
      link.append(snippet);
    }
    results.append(link);
  }
  const n = results.children.length;
  count.textContent = n ? n + (n === 1 ? ' result' : ' results') : 'No matches. Try a different phrase.';
}

document.querySelector('.search').hidden = false;
search.addEventListener('input', updateSearch);
search.addEventListener('keydown', event => {
  if (event.key === 'Enter' && results.firstElementChild) {
    event.preventDefault();
    results.firstElementChild.click();
  } else if (event.key === 'Escape') {
    event.preventDefault();
    search.value = '';
    updateSearch();
  }
});
document.addEventListener('click', event => {
  const link = event.target.closest('a[href^="#"]');
  if (!link || event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  if (results.contains(link)) {
    event.preventDefault();
    search.value = '';
    updateSearch();
    // Removing the result can cancel native navigation.
    if (location.hash !== link.hash) { location.hash = link.hash; return; }
  }
  if (link.hash === location.hash) { event.preventDefault(); route(true); }
});
window.addEventListener('hashchange', () => route(true));
route(Boolean(location.hash));
"""


def build(root):
    documents = {}
    root_fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for names in LIBRARY.values():
            for name in names:
                if name in documents:
                    raise ValueError(f"Duplicate manifest entry: {name}")
                documents[name] = Document(name, read_source(root_fd, name))
    finally:
        os.close(root_fd)
    ids = [ident for doc in documents.values() for ident in (doc.id, *doc.headings.values())]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate HTML anchor in the manifest")
    first = next(iter(documents.values()))
    groups = []
    for group, names in LIBRARY.items():
        links = [f'<a class="navlink" href="#{documents[name].id}">{escape(documents[name].title)}</a>' for name in names]
        groups.append(f'<p class="group">{escape(group)}</p>' + "\n".join(links))
    articles = "\n".join(render(doc, documents) for doc in documents.values())
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="x-dns-prefetch-control" content="off"><meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Keepmark · Offline reader</title><style>{STYLE}</style></head>
<body><a class="skip" href="#{first.id}">Skip to document</a>
<header><a class="brand" href="#{first.id}">Keepmark</a><span>Example snapshot</span></header>
<div class="layout"><aside><details id="library" open><summary>Document library</summary>
<div class="search" role="search" hidden><label class="sr" for="query">Search all documents</label>
<input id="query" type="search" placeholder="Search all documents" autocomplete="off" spellcheck="false">
<div id="count" role="status"></div><nav id="results" aria-label="Search results"></nav></div>
<nav id="directory" aria-label="Documents">{''.join(groups)}</nav></details></aside>
<main>{articles}</main></div><script>{SCRIPT}</script></body></html>
"""


def main():
    root = Path(__file__).absolute().parents[1]
    output = root / "reader.html"
    page = build(root)
    if output.is_symlink() or (output.exists() and not output.is_file()):
        raise ValueError("Expected a regular reader.html output")
    # Keep an existing reader intact when validation or writing fails.
    with tempfile.NamedTemporaryFile(dir=root, suffix=".tmp", delete=False) as tmp:
        pending = Path(tmp.name)
        try:
            tmp.write(page.encode("utf-8"))
            tmp.flush()
            os.chmod(pending, 0o644)
            os.replace(pending, output)
        finally:
            pending.unlink(missing_ok=True)
    print(f"Built reader.html from {sum(map(len, LIBRARY.values()))} documents.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, UnicodeError, ValueError) as error:
        raise SystemExit(f"Reader build failed: {error}")
