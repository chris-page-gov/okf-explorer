"""Check reading budgets, historical routes and archive integrity for tracking pages."""

from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from build_site import ROOT, ReadingPageLinks, heading_slug, published_markdown_renderer

# SHA-256 of the original Markdown at 95118b0b, before moving any entries.
HISTORY = {
    Path("CHANGELOG.md"): ("changelog", "6c0cd045d54fed56c7397d6f35a55dd335bfce9d9cae9c082cc0fe59145b9a3f"),
    Path("docs/feature-status.md"): ("features", "9cb214e3457c256b77655dc1e6f8cfee0c28a33114683f994b23839c660f40b4"),
}
# Original bytes of the workstream records at ec16a57b. Each archive lives
# under its owner's history directory, including the service and experiment.
RESUME_HISTORY = {
    Path("docs/architecture-and-implementation-plan.md"): (
        "architecture", "eb581818b6e0350be7f227166d80dc34ce1fc8be74f84a8a5f24d2cfcd5425ef"),
    Path("docs/okf-estate-standardisation-tracker.md"): (
        "estate-adoption", "4e1370d6cdbc56713edc08edf2cd26ddcfec4b03f91281d80c553630cac0c800"),
    Path("docs/dependency-maintenance.md"): (
        "dependency-maintenance", "1804deebb7d6217a7867c2620c9390809ef15afaa0af4bd8ccc568b098379a22"),
    Path("docs/semantic-roadmap-review-2026-11-18.md"): (
        "semantic-roadmap", "9ef01d3e3a35e5b73f103c114d713e4a65be1c89cc83b85bd207310c34d73211"),
    Path("docs/okf-0.3-migration.md"): (
        "core-migration", "26a27d00271529b12d3b6ee9054150fb6a764da2c7241a5cf9d4c82288aed956"),
    Path("services/ask-okf-mcp/CHANGELOG.md"): (
        "service-releases", "54ff941218cc0598734a1afd129e283fbf3694e270b88c7356ea4c3a9c82b065"),
    Path("docs/yaml-ld-default-semantic-layer-implementation-plan.md"): (
        "semantic-rollout", "58f002d10b85e0abb21e6ec6b34ca8a8fd084898164a3145cb0438e3dd55428e"),
    Path("experiments/sharepoint-copilot/EXPERIMENT_PLAN.md"): (
        "family-discovery", "150474a9dbb493c75958c66469b3f2c7eb1c94b610f6c8755420971c79ffc224"),
}
RESUME = Path("docs/resume-work.md")
FROZEN_HANDOVERS = {
    Path("experiments/controlled-language/CODEX_HANDOVER_ASD_STE100_OKF.md"):
        "53c92e3b7ccdc153e7ed1f07c735d9690e603947b7ef0586efd1de8ab8cb24d4",
    Path("research/bep-research-2026-09-19/00_START_HERE.md"):
        "2219d1328269fdac911e624d47080248cdd7243582020a9e31ebcf1eef301e8c",
}
PART_BODY = "\n\n---\n\n"
BOOKMARK = re.compile(r'<a name="([\w-]+)"></a>')
LINK = re.compile(r'(\]\()([^\s)]+)(\))')
INDEX_WORDS, ROUTE_WORDS = 600, 1500
INDEX_BYTES, ROUTE_BYTES = 24 * 1024, 48 * 1024


def archive_body(path: Path) -> str:
    """Return the source excerpt between the archive navigation wrappers."""
    _, marker, body = path.read_bytes().decode("utf-8").partition(PART_BODY)
    if not marker:
        raise ValueError(f"{path} lacks its archive body")
    body, footer, _ = body.rpartition("\n---\n\n")
    if not footer:
        raise ValueError(f"{path} lacks its archive footer")
    return body


def original_part(path: Path, index: Path) -> str:
    """Restore source-relative links and remove only the added bookmarks."""
    body = archive_body(path)
    body = re.sub(r'<a name="release-v[\d-]+"></a>\n\n', '', body)
    body = re.sub(r'<a name="rem-(\d+)"></a>(?=REM-\1:)', '', body)
    body = re.sub(r'(?m)^<a name="entry-\d+"></a>\n\n(?=#{1,6} )', '', body)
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


def check_resume_history(root: Path, index: Path, group: str, digest: str, renderer) -> list[str]:
    """Bind each original heading to its archive section at the old URL."""
    errors = []
    source = (root / index).read_text()
    headings = set(re.findall(r"^#{1,6} (.+)$", source, re.M))
    directory = root / index.parent / "history" / group / "2026"
    parts = sorted(directory.glob("part-*.md"))
    original = hashlib.sha256()
    section = 0

    def destinations(markdown: str, document: Path) -> list[str]:
        links = ReadingPageLinks()
        links.feed(renderer.render(markdown))
        return [urljoin(document.as_posix(), href) for href in links.hrefs]

    for part in parts:
        body = original_part(part, root / index)
        original.update(body.encode())
        relative = part.relative_to(root / index.parent).as_posix()
        part_text = part.read_text()
        if destinations(archive_body(part), part.relative_to(root)) != destinations(body, index):
            errors.append(f"{part}: an archived link resolves to a different destination")
        if not re.search(r"\]\(" + re.escape(relative) + r"(?:#entry-\d+)?\)", source):
            errors.append(f"{index}: missing archive part {relative}")
        for heading in re.finditer(r"^(#{1,6}) (.+)$", body, re.M):
            section += 1
            bookmark = f"entry-{section:02}"
            title = heading[2]
            github_id = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            destination = f"]({relative}#{bookmark})"
            links = [line for line in source.splitlines() if destination in line]
            if not links or (title not in headings and
                             not any(f'<a name="{github_id}"></a>' in line for line in links)):
                errors.append(f"{index}#{github_id}: missing original route to {relative}#{bookmark}")
            if f'<a name="{bookmark}"></a>\n\n{heading[0]}\n' not in part_text:
                errors.append(f"{part.name}#{bookmark}: misplaced historical heading {title}")
    if original.hexdigest() != digest:
        errors.append(f"{index}: archived content differs from the original at ec16a57b")
    return errors


def frozen_section(source: str, fragment: str, renderer) -> str:
    """Measure the cited section, including its subsections, in an immutable handover."""
    tokens = renderer.parse(source)
    headings = [(int(token.tag[1:]), token.map[0], tokens[i + 1].content)
                for i, token in enumerate(tokens) if token.type == "heading_open"]
    lines = source.splitlines(keepends=True)
    for i, (level, start, title) in enumerate(headings):
        if heading_slug(title) == fragment:
            end = next((line for depth, line, _ in headings[i + 1:] if depth <= level), len(lines))
            return "".join(lines[start:end])
    raise ValueError(f"Unknown handover section #{fragment}")


def check(root: Path = ROOT) -> list[str]:
    errors = []
    indexes = [*HISTORY, Path("docs/walkthrough-register.md"), *RESUME_HISTORY, RESUME]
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

    for index, (group, digest) in RESUME_HISTORY.items():
        errors.extend(check_resume_history(root, index, group, digest, renderer))
    for handover, digest in FROZEN_HANDOVERS.items():
        if hashlib.sha256((root / handover).read_bytes()).hexdigest() != digest:
            errors.append(f"{handover}: evidence-pinned handover has changed")

    feature = root / "docs/feature-status.md"
    issue_links = re.findall(r"\[(REM-\d+)\b[^\]]*\]\([^)]*#(rem-\d+)\)", feature.read_text())
    ids = [item for item, anchor in issue_links if item.lower() == anchor]
    expected_ids = set(re.findall(r"^\| REM-(\d+):", "".join(
        original_part(p, feature) for p in sorted((root / "docs/history/features/2026").glob("part-*.md"))
    ), re.M))
    if len(ids) != len(set(ids)) or not {"REM-" + n for n in expected_ids} <= set(ids) or len(ids) != len(issue_links):
        errors.append("Feature index must retain each migrated REM identifier once with its matching destination")

    hub_size, hub = page(RESUME)
    hub_targets = {Path(os.path.normpath(RESUME.parent / url.path)) for href in hub.hrefs
                   if (url := urlsplit(href)).path and not url.scheme and not url.netloc}
    for missing in (set(RESUME_HISTORY) | set(FROZEN_HANDOVERS)) - hub_targets:
        errors.append(f"{RESUME}: no handover route to {missing}")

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
            relative = target.relative_to(root)
            (detail_words, detail_size), detail = page(relative)
            if url.fragment and unquote(url.fragment) not in detail.identifiers:
                errors.append(f"{index}: broken bookmark {href}")
            elif relative in FROZEN_HANDOVERS and url.fragment:
                excerpt = frozen_section(target.read_text(), unquote(url.fragment), renderer)
                detail_words, detail_size = page_size(excerpt)
            start_words, start_size = hub_size if index in hub_targets else (0, 0)
            route_words = start_words + words + detail_words
            route_size = start_size + size + detail_size
            if route_words > ROUTE_WORDS or route_size > ROUTE_BYTES:
                errors.append(f"{index} -> {relative}: {route_words} words / {route_size} bytes")
    return errors


if __name__ == "__main__":
    failures = check()
    if failures:
        raise SystemExit("\n".join(failures))
    print("Tracking history, bookmarks and reading budgets passed")
