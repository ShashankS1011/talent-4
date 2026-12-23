"""Rebuild the directory and track tables in README.md from people/*.md.

The `directory` workflow runs this on every change to people/ and once a day, and opens a pull request
when the table changes. Maintainers can also run it by hand with the gh CLI signed in.
"""
from __future__ import annotations

import html
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from entry import parse, tracks  # noqa: E402
from hub import ORG, TRACKS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- directory:start -->", "<!-- directory:end -->"
TRACKS_START, TRACKS_END = "<!-- tracks:start -->", "<!-- tracks:end -->"
ATTEMPTS, BACKOFF = 3, 30  # the search API allows 30 requests a minute

LABEL = {"available-now": "**Available now**", "open-to-offers": "Open to offers", "not-looking": "Not looking"}
HEADER = ["| | Who | What they do | Availability | Areas | Merged PRs |", "|---|---|---|---|---|---|"]
EMPTY = "_No entries yet. Be the first: see [how to add yourself](JOINING.md)._"
TRACKS_HEADER = ["| Track | Open issues | People |", "|---|---|---|"]
NOBODY = "_nobody yet_"


class SearchError(RuntimeError):
    """The merged pull request count could not be fetched."""


def cell(s: str) -> str:
    """Page text made safe for a table cell: no raw HTML, no column breaks, one line."""
    return " ".join(html.escape(s, quote=False).replace("|", "\\|").split())


def merged_prs(login: str) -> str:
    """Merged pull requests in the org's public repositories, as a link to the search."""
    query = f"org:{ORG} is:public is:pr is:merged author:{login}"
    for attempt in range(1, ATTEMPTS + 1):
        try:
            out = subprocess.run(["gh", "api", "-X", "GET", "search/issues", "-f", f"q={query}",
                                  "--jq", ".total_count"],
                                 capture_output=True, text=True, check=True).stdout.strip()
        except OSError as exc:
            raise SearchError(f"the gh CLI is needed to count merged pull requests: {exc}") from None
        except subprocess.CalledProcessError as exc:
            if attempt == ATTEMPTS:
                raise SearchError(f"search for {login} failed: {exc.stderr.strip()}") from None
            time.sleep(BACKOFF * attempt)
            continue
        if not out.isdigit():
            raise SearchError(f"search for {login} returned {out!r}")
        break
    url = (f"https://github.com/search?q=org%3A{ORG}+is%3Apublic+is%3Apr+is%3Amerged+author%3A{login}"
           "&type=pullrequests")
    return f"[{out}]({url})"


def row(name: str, meta: dict[str, str]) -> str:
    login = meta["github"]
    avatar = f'<img src="https://github.com/{login}.png?size=96" width="40" height="40" alt="{login}">'
    who = f"[{cell(meta['name'])}](people/{name}) · [@{login}](https://github.com/{login})"
    place = ", ".join(cell(meta[k]) for k in ("location", "timezone") if meta.get(k))
    if place:
        who += f"<br>{place}"
    status = LABEL.get(meta.get("availability", "").lower(), "")
    terms = " · ".join(cell(meta[k]) for k in ("open_to", "work_mode") if meta.get(k))
    return (f"| {avatar} | {who} | {cell(meta['headline'])} | {status}<br>{terms} | "
            f"{cell(meta['areas'])} | {merged_prs(login)} |")


def track_issues(slug: str) -> str:
    """A link to the open issues labelled `track: <slug>` across the org."""
    url = (f"https://github.com/search?q=org%3A{ORG}+is%3Aissue+is%3Aopen+label%3A%22track%3A+{slug}%22"
           "&type=issues")
    return f"[`track: {slug}`]({url})"


def pages(root: Path) -> list[tuple[str, dict[str, str]]]:
    """(file name, front matter) for each page, available-now first, then by name."""
    found = []
    for path in sorted((root / "people").glob("*.md")):
        if path.name == "README.md":
            continue
        meta, _ = parse(path.read_text(encoding="utf-8"))
        found.append((meta.get("availability", "").lower() != "available-now", meta["name"].lower(),
                      path.name, meta))
    found.sort(key=lambda r: r[:3])
    return [(r[2], r[3]) for r in found]


def tracks_table(root: Path) -> str:
    """One row per track: its issues, and the people whose pages list it. Needs no network."""
    lines, everyone = list(TRACKS_HEADER), pages(root)
    for slug, title in TRACKS.items():
        people = [f"[{cell(meta['name'])}](people/{name})" for name, meta in everyone
                  if slug in tracks(meta)]
        lines.append(f"| {title} | {track_issues(slug)} | {', '.join(people) or NOBODY} |")
    return "\n".join(lines)


def replace_block(readme: str, start: str, end: str, body: str) -> str:
    """README with the text between the start and end markers replaced (unchanged if they're missing)."""
    if start not in readme or end not in readme:
        return readme
    head, rest = readme.split(start, 1)
    _, tail = rest.split(end, 1)
    return f"{head}{start}\n{body}\n{end}{tail}"


def table(root: Path) -> tuple[str, int]:
    rows = []
    for path in sorted((root / "people").glob("*.md")):
        if path.name == "README.md":
            continue
        meta, _ = parse(path.read_text(encoding="utf-8"))
        rows.append((meta.get("availability", "").lower() != "available-now", meta["name"].lower(),
                     row(path.name, meta)))
    if not rows:
        return EMPTY, 0
    rows.sort()
    return "\n".join([*HEADER, *(r[2] for r in rows)]), len(rows)


def main() -> int:
    try:
        body, count = table(ROOT)
    except SearchError as exc:
        print(f"error: {exc}; README.md was left unchanged", file=sys.stderr)
        return 1
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = replace_block(readme, START, END, body)
    readme = replace_block(readme, TRACKS_START, TRACKS_END, tracks_table(ROOT))
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"{count} entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
