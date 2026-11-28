"""Check the size, routes, bookmarks and original bytes of the tracking pilot."""

from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

from build_site import ROOT, ReadingPageLinks, heading_slug, published_markdown_renderer

# SHA-256 of the original Markdown at 95118b0b, before moving any entries.
HISTORY = {
    Path("CHANGELOG.md"): ("changelog", "6c0cd045d54fed56c7397d6f35a55dd335bfce9d9cae9c082cc0fe59145b9a3f"),
    Path("docs/feature-status.md"): ("features", "9cb214e3457c256b77655dc1e6f8cfee0c28a33114683f994b23839c660f40b4"),
}
PART_BODY = "\n\n---\n\n"
BOOKMARK = re.compile(r'<a name="([\w-]+)"></a>')
LINK = re.compile(r'(\]\()([^\s)]+)(\))')
INDEX_WORDS, ROUTE_WORDS = 600, 1500
INDEX_BYTES, ROUTE_BYTES = 24 * 1024, 48 * 1024


def original_part(path: Path, index: Path) -> str:
    """Undo only the navigation wrapper, relative link rebasing and added bookmarks."""
    _, marker, body = path.read_text().partition(PART_BODY)
    if not marker:
        raise ValueError(f"{path} lacks its archive body")
    body, footer, _ = body.rpartition("\n---\n\n")
    if not footer:
        raise ValueError(f"{path} lacks its archive footer")
    body = re.sub(r'<a name="release-v[\d-]+"></a>\n\n', '', body)
    body = re.sub(r'<a name="rem-(\d+)"></a>(?=REM-\1:)', '', body)
    prefix = os.path.relpath(index.parent, path.parent) + "/"

    def restore_link(match: re.Match) -> str:
        url = match[2]
        if url.startswith(prefix):
            url = url.removeprefix(prefix)
            if url.startswith(index.name + "#"):
                url = url[len(index.name):]
        return match[1] + url + match[3]

    return LINK.sub(restore_link, body)


def page_size(text: str) -> tuple[int, int]:
    # Link labels count as reading. The byte limit also counts destinations and aliases.
    prose = LINK.sub("]()", BOOKMARK.sub("", text))
    return len(prose.split()), len(text.encode())


def check(root: Path = ROOT) -> list[str]:
    errors = []
    indexes = [*HISTORY, Path("docs/walkthrough-register.md")]
    renderer = published_markdown_renderer()
    parsed = {}

    def page(relative: Path):
        if relative not in parsed:
            source = (root / relative).read_text()
            links = ReadingPageLinks()
            links.feed(renderer.render(source))
            parsed[relative] = page_size(source), links
            if links.duplicate_identifiers:
                errors.append(f"{relative}: duplicate bookmarks {sorted(links.duplicate_identifiers)}")
        return parsed[relative]

    for index, (group, digest) in HISTORY.items():
        directory = root / "docs/history" / group / "2026"
        parts = sorted(directory.glob("part-*.md"))
        original = "".join(original_part(part, root / index) for part in parts)
        if hashlib.sha256(original.encode()).hexdigest() != digest:
            errors.append(f"{index}: archived content differs from the original at 95118b0b")
        # Every published GitHub and Pages fragment must still land at the archive
        # link for the part containing its heading, including numbered duplicates.
        counts = ({}, {})
        index_text = (root / index).read_text()

        for part in parts:
            target = os.path.relpath(part, (root / index).parent)
            lines = [line for line in index_text.splitlines() if f"]({target})" in line]
            aliases = {name for line in lines for name in BOOKMARK.findall(line)}
            aliases.update(heading_slug(name) for name in list(aliases))
            for title in re.findall(r"^#{1,6} (.+)$", original_part(part, root / index), re.M):
                github = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
                for seen, base in zip(counts, (github, heading_slug(title)), strict=True):
                    count = seen.get(base, 0)
                    seen[base] = count + 1
                    label = f"{base}-{count}" if count else base
                    if label not in aliases and f"# {title}\n" not in index_text:
                        errors.append(f"{index}#{label}: missing bookmark for {target}")

    feature = root / "docs/feature-status.md"
    issue_links = re.findall(r"\[(REM-\d+)\b[^\]]*\]\([^)]*#(rem-\d+)\)", feature.read_text())
    ids = [item for item, anchor in issue_links if item.lower() == anchor]
    expected_ids = set(re.findall(r"^\| REM-(\d+):", "".join(
        original_part(p, feature) for p in sorted((root / "docs/history/features/2026").glob("part-*.md"))
    ), re.M))
    if len(ids) != len(set(ids)) or not {"REM-" + n for n in expected_ids} <= set(ids) or len(ids) != len(issue_links):
        errors.append("Feature index must retain each migrated REM identifier once with its matching destination")

    for index in indexes:
        (words, size), document = page(index)
        if words > INDEX_WORDS or size > INDEX_BYTES:
            errors.append(f"{index}: index has {words} words / {size} bytes")
        for kind, href in document.references:
            url = urlsplit(href)
            if kind != "a[href]" or url.scheme or url.netloc:
                continue
            target = (root / index.parent / unquote(url.path)).resolve() if url.path else root / index
            if not target.is_relative_to(root) or not target.is_file():
                errors.append(f"{index}: missing local target {href}")
                continue
            if target.suffix != ".md":
                continue
            (detail_words, detail_size), detail = page(target.relative_to(root))
            if url.fragment and unquote(url.fragment) not in detail.identifiers:
                errors.append(f"{index}: broken bookmark {href}")
            if words + detail_words > ROUTE_WORDS or size + detail_size > ROUTE_BYTES:
                errors.append(f"{index} -> {target.name}: {words + detail_words} words / {size + detail_size} bytes")
    return errors


if __name__ == "__main__":
    failures = check()
    if failures:
        raise SystemExit("\n".join(failures))
    print("Tracking history, bookmarks and reading budgets passed")
