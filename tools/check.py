#!/usr/bin/env python3
"""Check local foundation consistency; no network, model or hosted-state claims."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

from publication import source_findings


IGNORED = {".git", "__pycache__", ".venv", "node_modules", "artifacts"}
REPOSITORY = "CodeOOf/engineering-framework"
SEMVER = re.compile(
    r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)"
    r"(?:-(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)"
    r"(?:\.(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*))*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
)


def prose(source: str) -> str:
    """Remove fenced code/comments while preserving Markdown line boundaries."""
    lines, marker, width = [], "", 0
    for line in source.splitlines():
        fence = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            if fence and fence[1][0] == marker and len(fence[1]) >= width and not fence[2].strip():
                marker = ""
            lines.append("")
        elif fence and (fence[1][0] != "`" or "`" not in fence[2]):
            marker, width = fence[1][0], len(fence[1])
            lines.append("")
        else:
            lines.append(line)
    return re.sub(r"<!--[\s\S]*?-->", "", "\n".join(lines))


def anchors(source: str) -> set[str]:
    result, counts = set(), {}
    source = prose(source)
    for match in re.finditer(r"<(?:a|span)\b[^>]*\b(?:id|name)=[\"']([^\"']+)[\"']", source, re.I):
        result.add(html.unescape(match[1]))
    lines = source.splitlines()
    for index, line in enumerate(lines):
        heading = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        text = heading[1] if heading else None
        if text is None and index + 1 < len(lines) and line.strip():
            if re.fullmatch(r" {0,3}(?:=+|-+)\s*", lines[index + 1]):
                text = line.strip()
        if text is None:
            continue
        text = re.sub(r"!?\[([^\]]+)\]\([^)]*\)", r"\1", text)
        text = html.unescape(re.sub(r"<[^>]+>", "", text)).lower()
        text = "".join(c for c in text if c in "-_" or c.isspace() or unicodedata.category(c)[0] in "LNM")
        base = re.sub(r"\s", "-", text.strip())
        suffix = counts.get(base, 0)
        counts[base] = suffix + 1
        result.add(base if suffix == 0 else f"{base}-{suffix}")
    return result


def destinations(source: str):
    """Read inline and reference destinations, with balanced/escaped parentheses."""
    source = prose(source)
    source = re.sub(r"(`+)(?!`)([\s\S]*?)(?<!`)\1(?!`)", "", source)
    for match in re.finditer(r"^ {0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)", source, re.M):
        yield match[1].strip("<>")
    for match in re.finditer(r"(?<!!)\]\(|!\[[^\]]*\]\(", source):
        start, depth, escaped, angle = match.end(), 1, False, False
        end = start
        while end < len(source):
            char = source[end]
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == "<" and end == start:
                angle = True
            elif char == ">" and angle:
                angle = False
            elif char == "(" and not angle:
                depth += 1
            elif char == ")" and not angle:
                depth -= 1
                if depth == 0:
                    break
            end += 1
        if depth:
            continue
        value = source[start:end].strip()
        if value.startswith("<"):
            close = value.find(">")
            if close >= 0:
                yield value[1:close]
        elif value:
            yield re.split(r"\s+[\"']", value, maxsplit=1)[0].strip()


def unique_json(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError(f"duplicate JSON key {key!r}")
        value[key] = item
    return value


def foundation_files(root):
    for directory, subdirectories, names in os.walk(root):
        subdirectories[:] = [name for name in subdirectories if name not in IGNORED]
        yield from (Path(directory) / name for name in names if name not in IGNORED)


def check_documents(root, files, fail):
    docs = {p.resolve(): p.read_text(encoding="utf-8-sig") for p in files if p.suffix.lower() == ".md"}
    entry = root / "README.md"
    if entry not in docs:
        fail("README.md: missing documentation entry point")

    known_anchors = {p: anchors(content) for p, content in docs.items()}
    graph, link_count = {p: set() for p in docs}, 0
    for path, content in docs.items():
        relative = path.relative_to(root).as_posix()
        for value in destinations(content):
            value = re.sub(r"\\([()<>])", r"\1", html.unescape(value))
            try:
                target = urlsplit(value)
            except ValueError:
                fail(f"{relative}: malformed link {value!r}")
                continue
            if target.scheme or target.netloc:
                continue
            link_count += 1
            target_path = unquote(target.path)
            destination = (root / target_path.lstrip("/") if target_path.startswith("/")
                           else path.parent / target_path).resolve() if target_path else path
            if not destination.is_relative_to(root):
                fail(f"{relative}: link escapes repository: {value}")
                continue
            if not destination.exists():
                fail(f"{relative}: missing link target: {value}")
                continue
            if destination.is_dir():
                destination = destination / "README.md"
            if destination in docs:
                graph[path].add(destination)
                fragment = unquote(target.fragment)
                if fragment and fragment not in known_anchors[destination]:
                    fail(f"{relative}: missing anchor: {value}")
    reached, pending = set(), [entry]
    while pending:
        path = pending.pop()
        if path not in reached:
            reached.add(path)
            pending.extend(graph.get(path, set()) - reached)
    for path in docs:
        if path not in reached:
            fail(f"{path.relative_to(root).as_posix()}: document is unreachable from README.md")
    return len(docs), link_count


def report_errors(errors):
    for message in errors:
        print(f"ERROR: {message}", file=sys.stderr)
    print(f"Foundation check failed: {len(errors)} problem(s).", file=sys.stderr)
    return 1


def check(root: Path, tag: str | None = None, *, docs_only: bool = False) -> int:
    errors = []
    fail = errors.append
    errors.extend(source_findings(root))
    if errors:
        return report_errors(errors)
    files = sorted(p for p in foundation_files(root) if p.is_file())
    doc_count, link_count = check_documents(root, files, fail)
    if docs_only:
        if errors:
            return report_errors(errors)
        print(f"Documentation checks passed: {doc_count} Markdown files, {link_count} local links.")
        return 0

    json_files = {}
    for path in files:
        if path.suffix.lower() == ".json":
            relative = path.relative_to(root).as_posix()
            try:
                json_files[relative] = json.loads(
                    path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_json,
                    parse_constant=lambda value: (_ for _ in ()).throw(ValueError(f"invalid number {value}")))
            except (ValueError, UnicodeError) as error:
                fail(f"{relative}: {error}")
    try:
        version = (root / "VERSION").read_text(encoding="utf-8").strip()
        if not SEMVER.fullmatch(version):
            fail("VERSION: expected a semantic version without a v prefix")
        else:
            changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
            if not re.search(rf"^## {re.escape(version)}[ \t]*$", prose(changelog), re.M):
                fail(f"CHANGELOG.md: expected a '## {version}' entry for VERSION")
            if tag is not None and tag != f"v{version}":
                fail(f"Release tag {tag!r} does not match VERSION (expected v{version})")
    except OSError:
        fail("VERSION/CHANGELOG.md: version metadata file is missing")

    plan = json_files.get("roadmap/plan.json")
    work_count = 0
    if not isinstance(plan, dict) or plan.get("schema") != 1 or plan.get("repository") != REPOSITORY:
        fail("roadmap/plan.json: expected schema 1 and intended repository")
    else:
        if plan.get("bootstrapOnly") is not True:
            fail("roadmap/plan.json: bootstrapOnly must be true; hosted backlog is authoritative")
        indexes = {}
        for group, required in [("capabilities", ("name", "label")),
                                ("milestones", ("title", "goal", "exitCriteria")),
                                ("work", ("title", "capability", "milestone", "dependsOn", "acceptance"))]:
            rows, index = plan.get(group), {}
            if not isinstance(rows, list) or not rows:
                fail(f"roadmap/plan.json: {group} must be a nonempty array")
                rows = []
            for row in rows:
                if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"]:
                    fail(f"roadmap/plan.json: invalid {group} record")
                    continue
                key = row["id"]
                if key in index:
                    fail(f"roadmap/plan.json: duplicate {group} ID {key}")
                index[key] = row
                for field in required:
                    if field not in row or not isinstance(row[field], list if field in {"exitCriteria", "dependsOn", "acceptance"} else str):
                        fail(f"roadmap/plan.json: {key} has invalid {field}")
                    elif field != "dependsOn" and not row[field]:
                        fail(f"roadmap/plan.json: {key} has empty {field}")
                for field in {"exitCriteria", "dependsOn", "acceptance"} & row.keys():
                    if isinstance(row[field], list) and any(not isinstance(x, str) or not x.strip() for x in row[field]):
                        fail(f"roadmap/plan.json: {key} has invalid {field} entries")
            indexes[group] = index
        labels = [row.get("label") for row in indexes["capabilities"].values()]
        if any(not isinstance(x, str) or not x.startswith("capability:") for x in labels) or len(set(x for x in labels if isinstance(x, str))) != len(labels):
            fail("roadmap/plan.json: capability labels must be unique capability: labels")
        work, dependencies = indexes["work"], {}
        work_count = len(work)
        for key, row in work.items():
            for field, group in [("capability", "capabilities"), ("milestone", "milestones")]:
                if not isinstance(row.get(field), str) or row[field] not in indexes[group]:
                    fail(f"roadmap/plan.json: {key} references unknown {field} {row.get(field)!r}")
            deps = row.get("dependsOn", [])
            deps = deps if isinstance(deps, list) else []
            dependencies[key] = [dep for dep in deps if isinstance(dep, str)]
            if len(set(dependencies[key])) != len(dependencies[key]):
                fail(f"roadmap/plan.json: {key} has duplicate dependencies")
            for dep in dependencies[key]:
                if dep not in work:
                    fail(f"roadmap/plan.json: {key} references unknown dependency {dep}")
            issue = row.get("issueUrl")
            if "issueUrl" not in row or (issue is not None and (not isinstance(issue, str) or not re.fullmatch(r"https://github\.com/CodeOOf/engineering-framework/issues/[1-9]\d*", issue))):
                fail(f"roadmap/plan.json: {key} has invalid issueUrl")
        visited, active = set(), set()

        def visit(key):
            if key in active:
                fail(f"roadmap/plan.json: dependency cycle includes {key}")
                return
            if key in visited:
                return
            active.add(key)
            for dep in dependencies.get(key, []):
                visit(dep)
            active.remove(key)
            visited.add(key)

        for key in work:
            visit(key)

    allowlist = json_files.get("distribution/files.json")
    managed_count = 0
    if not isinstance(allowlist, dict) or allowlist.get("schema") != 1 or not isinstance(allowlist.get("files"), list) or not allowlist["files"]:
        fail("distribution/files.json: expected schema 1 and nonempty files array")
    else:
        seen = set()
        for value in allowlist["files"]:
            if not isinstance(value, str) or not value:
                fail("distribution/files.json: file paths must be nonempty strings")
                continue
            parts = PurePosixPath(value).parts
            if "\\" in value or PurePosixPath(value).is_absolute() or ":" in value or any(p in {".", ".."} for p in value.split("/")):
                fail(f"distribution/files.json: unsafe relative path {value!r}")
                continue
            lowered = value.lower()
            forbidden = {".env", "credentials", "secrets", "id_rsa", "id_ed25519"}
            if lowered.startswith(("docs/research/", "qualification/", "artifacts/")) or lowered == "docs/establishment.md" or any(p.lower() in forbidden for p in parts) or lowered.endswith((".pem", ".key", ".pfx", ".p12")):
                fail(f"distribution/files.json: restricted export path {value}")
            if lowered in seen:
                fail(f"distribution/files.json: duplicate path {value}")
            seen.add(lowered)
            path = root.joinpath(*parts)
            if not path.resolve().is_relative_to(root) or any(root.joinpath(*parts[:i]).is_symlink() for i in range(1, len(parts) + 1)):
                fail(f"distribution/files.json: symlink or escaping path {value}")
            elif not path.is_file():
                fail(f"distribution/files.json: missing file {value}")
        managed_count = len(seen)

    if not errors:
        try:
            generated = subprocess.run(
                [sys.executable, str(root / "tools/roadmap.py"), "--check"],
                cwd=root, capture_output=True, text=True, check=False,
            )
            if generated.returncode:
                fail("roadmap/README.md: generated table is stale or could not be checked; "
                     "run python3 tools/roadmap.py")
        except OSError as error:
            fail(f"roadmap/README.md: could not check generated table: {error}")

    if errors:
        return report_errors(errors)
    print(f"Foundation checks passed: {doc_count} Markdown files, {link_count} local links, "
          f"{len(json_files)} JSON files, {work_count} work items, {managed_count} export files.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="foundation root (defaults to this script's repository)")
    parser.add_argument("--docs-only", action="store_true",
                        help="check the Markdown entry point, links and reachability only")
    github_ref = os.environ.get("GITHUB_REF", "")
    parser.add_argument("--tag", default=github_ref.removeprefix("refs/tags/")
                        if github_ref.startswith("refs/tags/") else None,
                        help="release tag to compare with VERSION; defaults to a GitHub tag ref")
    arguments = parser.parse_args()
    sys.exit(check(arguments.root.resolve(), arguments.tag, docs_only=arguments.docs_only))
