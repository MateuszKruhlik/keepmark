"""Run with python3 -B tools/test_build_reader.py. All mutations stay in a temporary copy."""

from base64 import b64decode
from collections import Counter
from hashlib import sha256
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


GENERATOR = Path(__file__).with_name("build_reader.py").absolute()
SOURCES = ("README.md", "AGENTS.md", "Context/lamp.md", "Work/lamp.md", "Product/instruction.md",
           "Context/workshop.md", "Work/workshop.md",
           "Knowledge/parts.md", "Experts/ux.md", "Experts/ux-writing.md", "Experts/engineering.md",
           "Context/projects.md",
           "skills/onboard-project/SKILL.md", "Extensions/README.md", "Extensions/remote-handoff.md",
           "Templates/decision.md")
ASSET_HASHES = {
    "Assets/logo-light.svg": "53afcac60f328b9caa20df6287086aa707e89322ed1f8f4f069aa257217ae291",
    "Assets/logo.svg": "1c7d1d4b94114babf69790aa5e5cd0c60465a76809d7b748e54384589f8a7532",
    "LICENSE": "f7746a97a167bc935e67f43808deb5f0c1e3d9bd42b0205fc8250b9cb3a994ea",
    "Experts/PONYTAIL-LICENSE.txt": "fb1bc6909ac3ef82d5c22106e32ef682b0cff66788fa915fb9b53b15c9d2f3ab",
}
CARD_FIELDS = ("Artifact", "Under review", "Evidence", "Proposal", "Decision", "Next")


class ReaderLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.article = None
        self.ids = []
        self.hrefs = []
        self.downloads = []
        self.article_links = {}
        self.article_text = {}
        self.tags = []
        self.attributes = set()

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        attrs = dict(attrs)
        self.attributes.update(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "article":
            self.article = attrs["id"]
            self.article_links[self.article] = []
            self.article_text[self.article] = []
        if tag == "a":
            href = attrs["href"]
            if "download" in attrs:
                self.downloads.append((self.article, attrs["download"], href))
            else:
                self.hrefs.append(href)
            if self.article:
                self.article_links[self.article].append(href)

    def handle_data(self, data):
        if self.article:
            self.article_text[self.article].append(data)

    def handle_endtag(self, tag):
        if tag == "article":
            self.article = None


class ReaderTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "portable copy"
        for name in (*SOURCES, *ASSET_HASHES, "tools/build_reader.py"):
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(GENERATOR.parents[1] / name, target)
        self.output = self.root / "reader.html"

    def run_build(self, succeeds=True):
        run = subprocess.run([sys.executable, "-B", self.root / "tools/build_reader.py"],
                             cwd=self.root.parent, capture_output=True, text=True)
        self.assertEqual(run.returncode == 0, succeeds, run.stderr)
        return self.output.read_bytes()

    def test_clean_copy_navigation_and_edit_roundtrip(self):
        self.assertFalse(self.output.exists())
        original = self.run_build()
        self.assertEqual(original, self.run_build())
        self.assertEqual({str(p.relative_to(self.root)) for p in self.root.rglob("*") if p.is_file()},
                         {*SOURCES, *ASSET_HASHES, "tools/build_reader.py", "reader.html"})
        for name, digest in ASSET_HASHES.items():
            self.assertEqual(sha256((self.root / name).read_bytes()).hexdigest(), digest, name)
        page = ReaderLinks()
        page.feed(original.decode())
        self.assertEqual(len(page.article_links), len(SOURCES))
        self.assertEqual(len(page.ids), len(set(page.ids)))
        external = [href for href in page.hrefs if not href.startswith("#")]
        declared = [url for name in SOURCES
                    for url in re.findall(r"\]\((https://[^)\s]+)\)", (self.root / name).read_text())]
        self.assertCountEqual(external, declared)
        self.assertTrue(all(href[1:] in page.ids for href in page.hrefs if href.startswith("#")))
        self.assertFalse({"src", "srcset", "ping"} & page.attributes)
        self.assertFalse({"link", "iframe", "embed", "object"} & set(page.tags))
        self.assertEqual(next(iter(page.article_links)), "doc-readme")
        self.assertEqual(page.article_links["doc-readme"][:2], ["#doc-templates-decision", "#doc-work-lamp"])
        self.assertIn("#doc-skills-onboard-project-skill", page.article_links["doc-readme"])
        self.assertIn("#doc-context-projects", page.article_links["doc-agents"])
        self.assertIn("#doc-extensions-readme", page.article_links["doc-readme"])
        self.assertIn("#doc-templates-decision", page.article_links["doc-readme"])
        self.assertIn("#doc-extensions-remote-handoff", page.article_links["doc-extensions-readme"])
        self.assertIn("#doc-work-lamp", page.article_links["doc-context-lamp"])
        self.assertIn("#doc-product-instruction--step-2", page.article_links["doc-work-lamp"])
        self.assertIn("#doc-work-workshop", page.article_links["doc-context-workshop"])
        self.assertIn("#doc-work-workshop", page.article_links["doc-readme"])
        self.assertNotIn(str(self.root).encode(), original)
        instruction = self.root / "Product/instruction.md"
        source = instruction.read_bytes()
        instruction.write_bytes(source + b"\nPortable roundtrip marker.\n")
        self.assertIn(b"Portable roundtrip marker.", self.run_build())
        instruction.write_bytes(source)
        self.assertEqual(original, self.run_build())

    def test_engineering_method_is_reachable_with_modes_and_source_links(self):
        page = ReaderLinks()
        page.feed(self.run_build().decode())
        target = "#doc-experts-engineering"
        for entry in ("doc-readme", "doc-agents"):
            self.assertIn(target, page.article_links[entry], entry)
        for heading in ("make-a-change", "review-a-change", "audit-a-repository",
                        "take-a-task-to-a-pull-request"):
            self.assertIn(target[1:] + "--" + heading, page.ids)
            self.assertIn(target + "--" + heading, page.article_links[target[1:]])
        sources = page.article_links[target[1:]]
        pin = "4b36f09c2754e7663f93afe1ee8b79b684e59356"
        self.assertIn("https://github.com/DietrichGebert/ponytail/tree/" + pin + "/skills", sources)
        self.assertIn("https://github.com/DietrichGebert/ponytail/blob/" + pin + "/LICENSE", sources)
        self.assertIn("Experts/PONYTAIL-LICENSE.txt", "".join(page.article_text[target[1:]]))

    def test_only_the_blank_card_downloads_its_exact_source(self):
        template = self.root / "Templates/decision.md"
        shipped = template.read_bytes()
        edited = '\ufeff# New project\r\n\r\nŚlad & <tag> “選択”  \r\n'.encode("utf-8")
        with (self.root / "Context/lamp.md").open("a") as doc:
            doc.write("\n\n[Fake download](data:text/markdown;base64,RkFLRQ==)\n")
        for contents in (shipped, edited):
            template.write_bytes(contents)
            page = ReaderLinks()
            page.feed(self.run_build().decode())
            self.assertEqual(len(page.downloads), 1)
            article, filename, href = page.downloads[0]
            self.assertEqual((article, filename), ("doc-templates-decision", "my-project.md"))
            media_type, encoded = href.split(",", 1)
            self.assertEqual(media_type, "data:text/markdown;charset=utf-8;base64")
            self.assertEqual(b64decode(encoded, validate=True), contents)
            self.assertIn("Download blank card", page.article_text[article])
            self.assertFalse(any(url.startswith("data:") for url in page.hrefs))

    def test_only_exact_readme_title_decoration_is_omitted(self):
        logo = ('<picture><source media="(prefers-color-scheme: dark)" srcset="Assets/logo-light.svg">'
                '<img src="Assets/logo.svg" alt="" width="44" height="44"></picture>')
        variant = logo.replace('width="44"', 'width="45"')
        title = "# Keepmark\n"
        body = "Opening sentence.\n\n" + logo + "\n"
        readme = self.root / "README.md"
        readme.write_text(title + body)
        (self.root / "AGENTS.md").write_text(title + logo + "\n")
        expected = self.run_build()
        for spacing in ("", "\n"):
            with self.subTest(spacing=spacing):
                readme.write_text(title + spacing + logo + "\n" + body)
                self.assertEqual(self.run_build(), expected)

        readme.write_text(title + variant + "\n" + body)
        page = ReaderLinks()
        page.feed(self.run_build().decode())
        text = "".join(page.article_text["doc-readme"])
        self.assertIn(variant, text)
        self.assertIn(logo, text)
        self.assertIn(logo, "".join(page.article_text["doc-agents"]))
        self.assertNotIn("img", page.tags)

    def test_authored_narrative_sources_and_reader_self_link(self):
        readme = self.root / "README.md"
        story = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", next(p for p in readme.read_text().split("\n\n") if p.startswith("I’m Matik")))
        with readme.open("a") as source:
            source.write("\n\nI am keeping this author note. Open [the offline reader](./reader.html).\n")
        page = ReaderLinks()
        page.feed(self.run_build().decode())
        text = "".join(page.article_text["doc-readme"])
        for excerpt in (story, "Turn the pivot collar (A) clockwise to lock the arm.", "Influences",
                        "Greg Róg and Adam Gospodarczyk", "Angie Jones", "Lauren Tan", "pstack", "Christopher Greer", "Emil Kowalski", "I am keeping this author note."):
            self.assertIn(excerpt, text)
        self.assertIn("https://mateuszkruhlik.com", page.article_links["doc-readme"])
        self.assertEqual(page.article_links["doc-readme"][-1], "#doc-readme")

    def test_readme_topics_diagrams_and_tree_paths(self):
        source = (self.root / "README.md").read_text()
        output = self.run_build().decode()
        page = ReaderLinks()
        page.feed(output)
        base = "https://github.com/topics/"
        topics = [href for href in page.article_links["doc-readme"] if href.startswith(base)]
        self.assertCountEqual(topics, [base + slug for slug in
                                       ("decision-log", "markdown-template", "agents-md", "product-design")])
        blocks = re.findall(r"^```text[ \t]*\n(.*?)\n```[ \t]*$", source, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 2)
        self.assertEqual(len(blocks), len(re.findall(r"^```text[ \t]*$", source, re.MULTILINE)))
        for block in blocks:
            self.assertIn(f"<pre><code>{escape(block)}</code></pre>", output)
            for line in block.splitlines():
                self.assertLessEqual(len(line), 32, f"ASCII line exceeds 32 chars: {line!r}")
        tree_lines = blocks[1].splitlines()
        self.assertEqual(tree_lines[0], "keepmark/")
        for line in tree_lines[1:]:
            rel = line.split("-- ", 1)[1].split()[0]
            self.assertTrue((self.root / rel).exists(), f"Missing path from README tree: {rel}")

    def test_cards_match_template_fields_and_two_state_decision_logs(self):
        for rel in ("Templates/decision.md", "Work/lamp.md", "Work/workshop.md"):
            text = (self.root / rel).read_text()
            found = re.findall(r"^\*\*([^*]+)\*\* · ", text, re.MULTILINE)
            self.assertEqual(tuple(found), CARD_FIELDS, rel)

        def parse_log(rel):
            text = (self.root / rel).read_text()
            _, sep, tail = text.partition("## Decision log")
            self.assertTrue(sep, f"Missing Decision log section in {rel}")
            table_lines = [line.strip() for line in tail.splitlines() if line.lstrip().startswith("|")]
            self.assertGreaterEqual(len(table_lines), 2, f"Missing Decision log table in {rel}")
            header = [cell.strip() for cell in table_lines[0].strip("|").split("|")]
            rows = [[cell.strip() for cell in line.strip("|").split("|")] for line in table_lines[2:]]
            return header, rows

        template_header, template_rows = parse_log("Templates/decision.md")
        self.assertEqual(template_header, ["ID", "Date", "Decision", "Status", "Reason or reopen trigger"])
        self.assertEqual(template_rows, [])

        for rel in ("Work/lamp.md", "Work/workshop.md"):
            header, rows = parse_log(rel)
            self.assertEqual(header, template_header, rel)
            self.assertGreaterEqual(len(rows), 2, rel)
            ids = {row[0] for row in rows}
            for row in rows:
                self.assertEqual(len(row), len(template_header), (rel, row))
                row_id, date, decision, status, reason = row
                self.assertRegex(row_id, r"^D-\d{2,}$", (rel, row_id))
                self.assertRegex(date, r"^\d{4}-\d{2}-\d{2}$", (rel, date))
                self.assertTrue(decision and reason, (rel, row))
                match = re.fullmatch(r"Active|Superseded by (D-\d{2,})", status)
                self.assertIsNotNone(match, f"Invalid status in {rel}: {status!r}")
                if match and match.group(1):
                    self.assertIn(match.group(1), ids, (rel, status))
                    self.assertNotEqual(match.group(1), row_id, (rel, status))

    def test_only_leading_yaml_is_hidden(self):
        skill = self.root / "skills/onboard-project/SKILL.md"
        source = skill.read_text()
        _, body = source.split("\n---\n", 1)
        for end in ("---", "..."):
            with self.subTest(end=end):
                header = "\ufeff---\nname: Fixture\ndescription: |\n  Hidden metadata\n  ---\n" + end + "\n"
                skill.write_bytes((header + body + "\n---\nA visible note.\n").replace("\n", "\r\n").encode())
                page = ReaderLinks()
                page.feed(self.run_build().decode())
                text = "".join(page.article_text["doc-skills-onboard-project-skill"])
                self.assertIn("Start a project", text)
                self.assertNotIn("Hidden metadata", text)
                self.assertNotIn("name: Fixture", text)
                self.assertIn("--- A visible note.", text)
        previous = self.output.read_bytes()
        skill.write_text("---\nname: Fixture\n" + body)
        self.assertEqual(previous, self.run_build(False))

    def test_unlisted_files_and_untrusted_markup(self):
        marker = "FICTITIOUS-PRIVATE-CONTENT"
        (self.root / "Knowledge/unused.md").write_text(marker)
        (self.root / "private-link.md").symlink_to(self.root / "Knowledge/unused.md")
        with (self.root / "Context/lamp.md").open("a") as doc:
            doc.write('\n<strong data-demo-marker="sample">Type & colour</strong>\n\n'
                      '[private note](../Knowledge/unused.md), [linked note](../private-link.md), '
                      '[external](https://example.invalid/), [other page](https://t3.codes/other) and '
                      '[account](https://demo@t3.codes/docs/cli). A plain path: /example/private-note.\n'
                      '[Unreviewed topic](https://github.com/topics/other-topic)\n')
        output = self.run_build().decode()
        page = ReaderLinks()
        page.feed(output)
        self.assertNotIn(marker, output)
        self.assertNotIn("unused.md", output)
        self.assertNotIn("example.invalid", output)
        self.assertNotIn("private-link.md", output)
        self.assertNotIn("t3.codes/other", output)
        self.assertNotIn("demo@t3.codes", output)
        self.assertNotIn("github.com/topics/other-topic", output)
        self.assertIn("private note, linked note, external, other page and account.", output)
        self.assertIn("/example/private-note", output)
        self.assertNotIn("data-demo-marker", page.attributes)
        self.assertEqual(Counter(page.tags)["script"], 1)
        self.assertIn('&lt;strong data-demo-marker=&quot;sample&quot;&gt;Type &amp; colour&lt;/strong&gt;', output)

    def test_symlinks_and_failed_build_keep_last_reader(self):
        original = self.run_build()
        source = self.root / "Context/lamp.md"
        backup = self.root.parent / "private.md"
        source.rename(backup)
        source.symlink_to(backup)
        self.assertEqual(original, self.run_build(False))
        source.unlink()
        self.assertEqual(original, self.run_build(False))  # Missing required source.
        backup.rename(source)
        directory = self.root / "Context"
        moved = self.root.parent / "other"
        directory.rename(moved)
        directory.symlink_to(moved, target_is_directory=True)
        self.assertEqual(original, self.run_build(False))
        directory.unlink()
        moved.rename(directory)
        self.output.rename(backup)
        self.output.symlink_to(backup)
        self.assertEqual(original, self.run_build(False))
        self.assertTrue(self.output.is_symlink())
        self.assertEqual(backup.read_bytes(), original)

    def test_broken_heading_keeps_last_reader(self):
        original = self.run_build()
        source = self.root / "Context/lamp.md"
        with source.open("a") as doc:
            doc.write("\n\n[missing](../Work/lamp.md#missing-heading)")
        self.assertEqual(original, self.run_build(False))


if __name__ == "__main__":
    unittest.main(verbosity=2)
