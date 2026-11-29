# /// script
# requires-python = ">=3.12"
# dependencies = ["markdown-it-py==4.2.0"]
# ///
"""Check a producer's handover routes, immutable history and reading budgets."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import subprocess
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt


MANIFEST = "docs/tracking-context.json"
SCHEMA = "okf-producer-tracking.v1"
INDEX_LIMIT = (600, 24 * 1024)
ROUTE_LIMIT = (1500, 48 * 1024)
MARKDOWN = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
MARKER = re.compile(r'^<a name="([\w-]+)"></a>\r?\n\r?\n', re.M)


class Elements(HTMLParser):
    """Read rendered links, named anchors and text, ignoring literal Markdown examples."""

    def __init__(self, markup: str):
        super().__init__()
        self.events = []
        self.text = []
        self.feed(markup)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for identifier in dict.fromkeys((attrs.get("id"), attrs.get("name") if tag == "a" else None)):
            if identifier:
                self.events.append(("anchor", identifier))
        if tag == "a" and attrs.get("href") is not None:
            self.events.append(("href", attrs["href"]))
        if tag in {"img", "source", "audio", "video"} and attrs.get("src") is not None:
            self.events.append(("src", attrs["src"]))

    def handle_data(self, data):
        self.text.append(data)


def slug(title: str, style: str) -> str:
    if style == "github":
        return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
    label = "".join(c for c in html.unescape(title).casefold() if c.isalnum() or c in " -_")
    return re.sub("-+", "-", label.replace(" ", "-")).strip("-") or "section"


@dataclass
class Bookmark:
    label: str
    identifier: str
    line: int
    level: int
    forward: str | None = None


class Page:
    def __init__(self, source: str, style: str):
        self.source = source
        self.links = []
        self.measure = size(source)
        self.bookmarks = {}
        self.headings = []
        pending = []
        seen_headings = set()
        occurrences = {}
        tokens = MARKDOWN.parse(source)
        for i, token in enumerate(tokens):
            if token.type == "heading_open":
                pending.clear()
                inline = tokens[i + 1]
                title = inline.content
                if style == "github":
                    title = "".join(Elements(MARKDOWN.renderer.renderInline(inline.children, MARKDOWN.options, {})).text)
                base = slug(title, style)
                n = occurrences.get(base, 0)
                identifier = f"{base}-{n}" if n else base
                while style == "github" and identifier in seen_headings:
                    n += 1
                    identifier = f"{base}-{n}"
                occurrences[base] = n + 1
                seen_headings.add(identifier)
                mark = Bookmark(inline.content, identifier, token.map[0], int(token.tag[1:]))
                self.add_bookmark(mark)
                pending.append(mark)
                self.headings.append(mark)
            elif token.type in ("inline", "html_block"):
                markup = token.content if token.type == "html_block" else MARKDOWN.renderer.renderInline(
                    token.children, MARKDOWN.options, {}
                )
                for kind, value in Elements(markup).events:
                    if kind == "anchor":
                        mark = Bookmark(value, value, token.map[0], 0)
                        self.add_bookmark(mark)
                        pending.append(mark)
                        pages_id = slug(value, "pages")
                        if style == "pages" and pages_id != value:
                            alias = Bookmark(value, pages_id, mark.line, 0)
                            self.add_bookmark(alias)
                            pending.append(alias)
                    else:
                        self.links.append((kind, value))
                        if kind == "href":
                            for mark in pending:
                                mark.forward = value
                            pending.clear()

    def add_bookmark(self, mark: Bookmark):
        if mark.identifier in self.bookmarks:
            raise ValueError(f"duplicate bookmark #{mark.identifier}")
        self.bookmarks[mark.identifier] = mark

    def section(self, identifier: str) -> str:
        mark = self.bookmarks[identifier]
        if not mark.level:
            # Only a heading defines the end of a cited evidence section.
            raise ValueError(f"use a heading to bound the pinned section #{identifier}")
        end = next((h.line for h in self.headings if h.line > mark.line and h.level <= mark.level), None)
        return "".join(self.source.splitlines(keepends=True)[mark.line:end])


def size(source: str) -> tuple[int, int]:
    rendered = Elements(MARKDOWN.render(source))
    return len(" ".join(rendered.text).split()), len(source.encode())


def within(path: Path, root: Path) -> Path:
    path = path.resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"path leaves the producer repository: {path}")
    return path


def file_at(root: Path, name: str) -> Path:
    if not isinstance(name, str) or not name or Path(name).is_absolute():
        raise ValueError(f"expected a repository-relative file path, got {name!r}")
    path = within(root / name, root)
    if not path.is_file():
        raise ValueError(f"missing file: {name}")
    return path


def destination(root: Path, source: Path, href: str):
    url = urlsplit(href)
    if url.scheme or url.netloc:
        return href
    name = unquote(url.path)
    base = root / name.lstrip("/") if name.startswith("/") else source.parent / name
    target = within(base if name else source, root)
    if target.is_dir():
        target = file_at(root, str((target / "README.md").relative_to(root)))
    if not target.is_file():
        raise ValueError(f"{source.relative_to(root)}: missing target {href!r}")
    return target, url.query, unquote(url.fragment)


def exact_keys(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError(f"expected fields {', '.join(keys)}")


def items(value):
    if not isinstance(value, list):
        raise ValueError("expected a JSON list")
    return value


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate manifest field: {key}")
        result[key] = value
    return result


def restore_links(body: str, replacements: dict) -> str:
    """Undo only declared URL spelling changes before hashing original Markdown."""
    if not isinstance(replacements, dict):
        raise ValueError("rebased must map archived link destinations to their original spelling")
    if not replacements:
        return body
    for archived, original in replacements.items():
        if not archived or not isinstance(original, str) or not original:
            raise ValueError("rebased destinations must be non-empty strings")
    # Match whole destinations in inline links/images or reference definitions.
    # One pass avoids rewriting a restored spelling a second time.
    choices = "|".join(re.escape(url) for url in sorted(replacements, key=len, reverse=True))
    pattern = re.compile(r'(\]\(\s*|^ {0,3}\[[^\]\n]+\]:[ \t]*)(<?)(' + choices + r')(?=[>)\s]|$)', re.M)
    found = set()

    def restore(match):
        found.add(match[3])
        return match[1] + match[2] + replacements[match[3]]

    source = pattern.sub(restore, body)
    if found != set(replacements) or Elements(MARKDOWN.render(source)).text != Elements(MARKDOWN.render(body)).text:
        raise ValueError("a rebased link is absent or changes visible historical text")
    return source


class Check:
    def __init__(self, root: Path, manifest: dict, style: str):
        self.root = root
        self.style = style
        self.pages = {}
        self.html_anchors = {}
        self.hub = file_at(root, manifest["handover"])
        self.indexes = {file_at(root, name) for name in items(manifest["indexes"])}
        if not self.indexes or self.hub in self.indexes:
            raise ValueError("list the indexes separately from the handover")
        self.pins = set()
        for entry in items(manifest["pinned"]):
            exact_keys(entry, ("path", "sha256"))
            path = file_at(root, entry["path"])
            self.digest(path, path.read_bytes(), entry["sha256"])
            self.pins.add(path)
        self.history = items(manifest["history"])
        self.parts = set()

    def digest(self, path, data, expected):
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"{path.relative_to(self.root)}: SHA-256 differs from the recorded history")

    def page(self, path):
        try:
            if path not in self.pages:
                self.pages[path] = Page(path.read_bytes().decode("utf-8"), self.style)
            return self.pages[path]
        except ValueError as error:
            raise ValueError(f"{path.relative_to(self.root)}: {error}") from error

    def link(self, path, href):
        target = destination(self.root, path, href)
        if isinstance(target, tuple):
            file, _, fragment = target
            if fragment and file.suffix.lower() == ".md" and fragment not in self.page(file).bookmarks:
                raise ValueError(f"{path.relative_to(self.root)}: broken bookmark {href}")
            if fragment and file.suffix.lower() in {".html", ".htm"}:
                if file not in self.html_anchors:
                    elements = Elements(file.read_text(encoding="utf-8"))
                    self.html_anchors[file] = {value for kind, value in elements.events if kind == "anchor"}
                if fragment not in self.html_anchors[file]:
                    raise ValueError(f"{path.relative_to(self.root)}: broken HTML bookmark {href}")
        return target

    def check_history(self, record):
        exact_keys(record, ("index", "sha256", "parts"))
        index = file_at(self.root, record["index"])
        if index not in self.indexes and index != self.hub:
            raise ValueError(f"history belongs to an unregistered index: {index.name}")
        parts = []
        bodies = []
        archived = []
        for entry in items(record["parts"]):
            replacements = {}
            added = []
            if isinstance(entry, dict):
                if "path" not in entry or entry.keys() - {"path", "rebased", "markers"}:
                    raise ValueError("archive parts need a path and optional rebased links or markers")
                replacements = entry.get("rebased", {})
                added = items(entry.get("markers", []))
                if any(not isinstance(m, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", m) for m in added):
                    raise ValueError("use lowercase letters, digits and single hyphens for archive markers")
                entry = entry["path"]
            part = file_at(self.root, entry)
            page = self.page(part)
            body = page.source
            markers = {}
            for match in MARKER.finditer(body):
                if match[1] not in added:
                    continue
                line = body.count("\n", 0, match.start())
                heading = next((h for h in page.headings if h.line == line + 2), None)
                if not heading or match[1] not in page.bookmarks:
                    raise ValueError(f"{part.name}: a tracking marker must immediately precede its heading")
                markers[heading.identifier] = match[1]
            if set(added) != set(markers.values()):
                raise ValueError(f"{part.name}: missing a declared archive marker")
            parts.append(part)
            original_body = MARKER.sub(lambda m: "" if m[1] in added else m[0], body)
            bodies.append(restore_links(original_body, replacements))
            archived.extend((part, mark, markers.get(mark.identifier)) for mark in page.bookmarks.values()
                            if mark.identifier not in markers.values())
        if not parts or len(set(parts)) != len(parts) or (self.parts | self.indexes | {self.hub}).intersection(parts):
            raise ValueError(f"{index.name}: expected distinct archive parts")
        self.parts.update(parts)
        data = "".join(bodies).encode()
        self.digest(index, data, record["sha256"])
        original = Page(data.decode("utf-8"), self.style)
        index_page = self.page(index)
        direct = {target[0] for kind, href in index_page.links
                  if kind == "href" and isinstance(target := self.link(index, href), tuple)}
        if not set(parts) <= direct:
            raise ValueError(f"{index.name}: every archive part needs an index link")
        if [mark.label for _, mark, _ in archived] != [mark.label for mark in original.bookmarks.values()]:
            raise ValueError(f"{index.name}: splitting changed a historical heading or bookmark")
        equivalents = {}
        for old, (part, mark, marker) in zip(original.bookmarks.values(), archived, strict=True):
            alias = index_page.bookmarks.get(old.identifier)
            allowed = {(part, "", mark.identifier), (part, "", marker or mark.identifier)}
            if not alias or not alias.forward or self.link(index, alias.forward) not in allowed:
                raise ValueError(f"{index.name}#{old.identifier}: expected a link to {part.name}#{marker or mark.identifier}")
            equivalents[(part, mark.identifier)] = old.identifier
            if marker:
                equivalents[(part, marker)] = old.identifier
        before = [(kind, destination(self.root, index, href)) for kind, href in original.links]
        after = []
        for part in parts:
            for kind, href in self.page(part).links:
                target = self.link(part, href)
                if isinstance(target, tuple):
                    path, query, fragment = target
                    if path == part and not urlsplit(href).path and not fragment:
                        target = (index, query, "")
                    elif (path, fragment) in equivalents:
                        target = (index, query, equivalents[path, fragment])
                after.append((kind, target))
        if before != after:
            raise ValueError(f"{index.name}: splitting changed a historical link or image destination")

    def run(self):
        for record in self.history:
            self.check_history(record)
        indexes = self.indexes | {self.hub}
        targets = {}
        for path in indexes:
            if path.suffix.lower() != ".md":
                raise ValueError(f"expected a Markdown index: {path}")
            self.budget([path], "", INDEX_LIMIT)
            targets[path] = []
            for kind, href in self.page(path).links:
                target = self.link(path, href)
                if kind == "href" and isinstance(target, tuple):
                    targets[path].append(target)
        hub_links = {file for file, _, _ in targets[self.hub]}
        if self.indexes - hub_links:
            missing = sorted(p.relative_to(self.root).as_posix() for p in self.indexes - hub_links)
            raise ValueError(f"handover needs a direct link to each index: {', '.join(missing)}")
        cited = set()
        details = set()
        for route in [[self.hub], *([self.hub, index] for index in self.indexes)]:
            for file, _, fragment in targets[route[-1]]:
                if file in route or file.suffix.lower() != ".md":
                    continue
                self.budget([*route, file], fragment, ROUTE_LIMIT)
                cited.add(file)
                if file not in indexes:
                    details.add(file)
        for file in details:
            for _, href in self.page(file).links:
                self.link(file, href)
        if self.pins - cited:
            raise ValueError("each pinned handover needs a route from the handover or an index")

    def budget(self, paths, fragment, limits):
        measures = [self.page(path).measure for path in paths]
        if fragment and paths[-1] in self.pins:
            measures[-1] = size(self.page(paths[-1]).section(fragment))
        words, octets = map(sum, zip(*measures))
        if words > limits[0] or octets > limits[1]:
            route = " -> ".join(str(p.relative_to(self.root)) for p in paths)
            raise ValueError(f"{route}: {words} words / {octets} bytes exceed the reading budget")


def check_base(root: Path, base: str, current: dict):
    """Bind first migrations and previously accepted records to the actual PR base."""
    if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", base):
        raise ValueError("--base needs a full Git commit ID")

    def git(*args, required=True):
        result = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
        if required and result.returncode:
            raise ValueError(f"cannot read tracking baseline: {result.stderr.decode(errors='replace').strip()}")
        return result

    git("cat-file", "-e", base + "^{commit}")
    prefix = git("rev-parse", "--show-prefix").stdout.decode().rstrip("\n")

    def blob(path, required=True):
        # Manifest paths have already passed the repository boundary check.
        relative = file_at(root, path).relative_to(root).as_posix()
        result = git("show", f"{base}:{prefix}{relative}", required=required)
        return result.stdout if result.returncode == 0 else None

    previous = blob(MANIFEST, required=False)
    old = json.loads(previous, object_pairs_hook=unique_keys) if previous is not None else {}
    for key in ("history", "pinned"):
        for record in old.get(key, []):
            if record not in current[key]:
                raise ValueError(f"previously accepted {key} record removed or changed")
    for record in current["history"]:
        if record not in old.get("history", []):
            if hashlib.sha256(blob(record["index"])).hexdigest() != record["sha256"]:
                raise ValueError(f"{record['index']}: archive does not match the original at {base}")
    former = {old["handover"], *old["indexes"]} if old else set()
    starts = former | {current["handover"], *current["indexes"]}
    for name in starts:
        data = blob(name, required=name in former)
        if data is None or data == file_at(root, name).read_bytes():
            continue
        source = data.decode("utf-8")
        if any(v > cap for v, cap in zip(size(source), INDEX_LIMIT)):
            digest = hashlib.sha256(data).hexdigest()
            if not any(r["index"] == name and r["sha256"] == digest for r in current["history"]):
                raise ValueError(f"{name}: register the original oversized page in history before shortening it")
        current_text = file_at(root, name).read_bytes().decode("utf-8")
        for style in ("github", "pages"):
            lost = Page(source, style).bookmarks.keys() - Page(current_text, style).bookmarks.keys()
            if lost:
                raise ValueError(f"{name}: lost existing {style} bookmarks {sorted(lost)}")


def check(root: Path, base: str | None = None):
    root = root.resolve()
    manifest = json.loads(file_at(root, MANIFEST).read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    exact_keys(manifest, ("schema", "handover", "indexes", "history", "pinned"))
    if manifest["schema"] != SCHEMA:
        raise ValueError("unsupported tracking manifest schema")
    for style in ("github", "pages"):
        Check(root, manifest, style).run()
    if base:
        check_base(root, base, manifest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--base", help="also compare with the full pre-change Git commit")
    parser.add_argument("--inventory", metavar="PATH", help="show the original digest and heading IDs before migration")
    args = parser.parse_args()
    try:
        if args.inventory:
            data = file_at(args.repo.resolve(), args.inventory).read_bytes()
            print(json.dumps({"sha256": hashlib.sha256(data).hexdigest(), **{
                style: list(Page(data.decode("utf-8"), style).bookmarks) for style in ("github", "pages")
            }}, ensure_ascii=False, indent=2))
        else:
            check(args.repo, args.base)
            print("Producer tracking history, links and reading budgets passed.")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
