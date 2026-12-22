"""Check this repository's Lean sources before a Palomar preflight.

The compiler and the pinned Palomar workflow remain authoritative. In particular,
seeing a header does not imply that a Lean script runs in module mode.
"""

import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER = re.compile(r"/-|-/")


def starts_module(source):
    """Skip Lean's leading whitespace, line comments and nested ordinary comments."""
    i = 0
    while True:
        if source.startswith((" ", "\r", "\n"), i):
            i += 1
        elif source.startswith("--", i):
            i = source.find("\n", i)
            if i < 0:
                return False
        elif source.startswith("/-", i) and not source.startswith(("/--", "/-!"), i):
            # The first body character disambiguates the outer comment opener.
            level = 1
            for token in MARKER.finditer(source, i + 3):
                level += 1 if token[0] == "/-" else -1
                if level == 0:
                    i = token.end()
                    break
            else:
                return False
        else:
            # A command, attribute or comment may directly follow the keyword.
            return re.match(r"module(?=\Z|[ \r\n#@]|--|/-)", source[i:]) is not None


def source_errors(path, data):
    """Check raw bytes so a BOM or an unterminated last line stays visible."""
    lines = data.count(b"\n") + int(bool(data) and not data.endswith(b"\n"))
    challenge = path.as_posix() == "lean/Challenge.lean"
    limit = 1_000 if challenge else 10_000
    if lines > limit:
        yield f"{lines} lines exceed the {limit}-line limit"
    if challenge and len(data) > 100 * 1024:
        yield "Challenge exceeds 100 KiB"
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        yield "invalid UTF-8"
        return
    if path.name != "lakefile.lean" and not starts_module(text):
        yield "missing initial module header"


def sources(root):
    """Use Git's index, including symlink modes on Windows, or a source archive."""
    if (root / ".git").exists():
        raw = subprocess.check_output(
            ["git", "ls-files", "--stage", "-z", "--", "*.lean"], cwd=root
        )
        for entry in raw.split(b"\0"):
            if entry:
                info, name = entry.split(b"\t", 1)
                yield Path(os.fsdecode(name)), info.startswith(b"120000 ")
    else:
        for folder, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if d not in (".git", ".lake")]
            for name in files:
                if name.endswith(".lean"):
                    yield (Path(folder) / name).relative_to(root), False


def confirm_headers(root, paths, lean):
    """Check headers with the pinned compiler, including unused drivers."""
    # Keep the command line short enough for Windows checkouts.
    for offset in range(0, len(paths), 32):
        batch = paths[offset : offset + 32]
        cmd = [*lean, "--deps-json", *(root / path for path in batch)]
        rows = json.loads(subprocess.check_output(cmd, cwd=root / "lean"))["imports"]
        if len(rows) != len(batch):
            raise ValueError("Incomplete Lean header report")
        for path, row in zip(batch, rows):
            if row["errors"] or not row["result"]["isModule"]:
                detail = "; ".join(row["errors"]) or "missing module header"
                raise ValueError(f"{path.as_posix()}: {detail}")
    print(f"Lean confirmed {len(paths)} module headers.")


def run(root=ROOT, inventory=(), *, lean=None):
    entries = dict(sources(root))
    # Include a new release script even when it has not been staged yet.
    for path in inventory:
        if path.suffix == ".lean":
            entries.setdefault(path.relative_to(root), False)
    failures = []
    checked = []
    for path, link in sorted(entries.items()):
        if set(path.parts) & {".git", ".lake"}:
            continue
        current = root / path
        if link or current.is_symlink():
            failures.append(f"{path.as_posix()}: Lean source symlink")
            continue
        if not current.is_file():
            failures.append(f"{path.as_posix()}: missing regular source")
            continue
        checked.append(path)
        for message in source_errors(path, current.read_bytes()):
            failures.append(f"{path.as_posix()}: {message}")
    if failures:
        raise ValueError("\n".join(failures))
    print(f"Checked module headers and source limits for {len(checked)} Lean files.")
    if lean is not None:
        modules = [path for path in checked if path.name != "lakefile.lean"]
        confirm_headers(root, modules, lean)
    return len(checked)


if __name__ == "__main__":
    run()
