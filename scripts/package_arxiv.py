"""Build a one-file TeX source ZIP for arXiv and Hexagon. No network access."""

import argparse
import re
import sys
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import ARCHIVE, PAPER, read, require

INPUT = re.compile(r"(?m)^\\input\{([a-zA-Z0-9_./-]+\.tex)\}[ \t]*$")


def expand(root=PAPER):
    """Only expand the project's explicit, whole-line TeX inputs."""
    used = set()

    def visit(name):
        file = (root / name).resolve(strict=True)
        require(
            file.is_relative_to(root) and file.is_file(), f"Out-of-tree input: {name}"
        )
        require(file not in used, f"Repeated or circular input: {name}")
        used.add(file)
        return INPUT.sub(lambda match: visit(match[1]).rstrip(), read(file))

    text = visit("main.tex").rstrip() + "\n"
    require(
        used == {p.resolve() for p in root.rglob("*.tex")}, "Unreferenced TeX sources"
    )
    require(text.isascii(), "This project's TeX source is intended to be ASCII")
    require(
        text.count(r"\documentclass") == 1 and text.count(r"\end{document}") == 1,
        "Unexpected number of top-level files",
    )
    require(
        not re.search(
            r"\\(?:input|include|includegraphics|bibliography|write18|openin)\b", text
        ),
        "Check for an unresolved file dependency or shell command",
    )
    require(
        r"\begin{thebibliography}" in text and r"\begin{picture}" in text,
        "The source needs the references and the vector diagram",
    )
    return text


def make_zip(source):
    stream = BytesIO()
    item = ZipInfo("main.tex", date_time=(1980, 1, 1, 0, 0, 0))
    item.create_system = 3
    item.external_attr = 0o100644 << 16
    item.compress_type = ZIP_DEFLATED
    with ZipFile(stream, "w") as archive:
        archive.writestr(item, source, compresslevel=9)
    return stream.getvalue()


def run(check=False, target=ARCHIVE):
    source = expand().encode("utf-8")
    if not check:
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_bytes(make_zip(source))
    with ZipFile(target) as archive:
        require(
            archive.namelist() == ["main.tex"] and archive.testzip() is None,
            "Bad source ZIP",
        )
        require(
            archive.read("main.tex") == source, "Source ZIP differs from the manuscript"
        )
    print(f"{target.name} contains one standalone main.tex ({len(source)} bytes)")
    print(f"Expanded TeX SHA-256 {sha256(source).hexdigest()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Read and compare the existing ZIP."
    )
    parser.add_argument("--output", type=Path, default=ARCHIVE)
    opts = parser.parse_args()
    run(opts.check, opts.output)
