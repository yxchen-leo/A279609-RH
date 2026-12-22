"""Bind fixed Lean data to the printed positions and optional archived OEIS files."""

import argparse
import csv
import re
import sys
from hashlib import sha256
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import LEAN, ROOT, digest, read, require

HERE = ROOT / "computations"
B_SHA256 = "54d402fa9d632b7d03544a74259719e5495ea05dd1d96858a0d37788e5924541"
SEQ_SHA256 = "0a5f76c4f4602b5900b4e0a6312eec3f540bdcdaea2aaa4eec987ec7d6fc5958"


def literals(name):
    source = read(LEAN / "HistoricalRows.lean")
    m = re.search(r"(?m)^def " + name + r" : List ℤ :=\s*\[([0-9,\s-]+)\]", source)
    require(m, f"Missing list {name}")
    return list(map(int, m[1].split(",")))


def rows_and_data():
    with (HERE / "data/positions.csv").open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    require([int(r["CA_rank"]) for r in rows] == list(range(1, 23)), "Unexpected ranks")
    differences = [int(r["exact_minus_table"]) for r in rows]
    shown = [int(row["F_exact"]) - d for row, d in zip(rows, differences)]
    require(
        differences == literals("differences") and shown == literals("observed"),
        "Lean data differ from the table reconstructed from the CSV",
    )
    require(
        differences[:13] == [0] * 13 and min(differences[13:]) > 0, "Mismatch range"
    )
    paper = read(ROOT / "paper/sections/08-formalization.tex")
    section = paper.split(r"\block{The dated table}", 1)[1]
    body = section.split(r"\midrule", 1)[1].split(r"\bottomrule", 1)[0]
    pairs = re.findall(r"(\d+)\s*&\s*(-?\d+)", body)
    require(
        sorted((int(j), int(v)) for j, v in pairs)
        == list(enumerate(differences[13:], 14)),
        "The nine printed differences do not match the dataset",
    )
    text = "# A279609 (b-file synthesized from sequence entry)\n" + "".join(
        f"{label} {value}\n" for label, value in enumerate(shown, 2)
    )
    data = text.encode("ascii")
    require(
        len(data) == 288 and sha256(data).hexdigest() == B_SHA256,
        "The reconstructed b-file differs from the dated digest",
    )
    require(
        f'HISTORICAL_SHA256 = "{B_SHA256}"' in read(HERE / "oeis.py"),
        "The two b-file digest records disagree",
    )
    return rows, shown, differences, data


def run(b_files=(), seq=None):
    _, shown, differences, data = rows_and_data()
    print(
        "Verified all 22 fixed integers and all 22 signed differences against the CSV and the printed differences."
    )
    print("Positions 14 through 22, formula minus data", differences[13:])
    print(
        f"Reconstructed {len(data)} bytes with labels 2 through 23. SHA-256 {B_SHA256}"
    )
    for path in b_files:
        require(
            path.read_bytes() == data, f"Different historical b-file at {path.name}"
        )
        print(f"Verified archived b-file byte for byte ({path.name}).")
    if seq is not None:
        require(
            digest(seq) == SEQ_SHA256, "Expected the original .seq bytes at 5d3c6f68"
        )
        source = read(seq)
        entries = re.findall(r"(?m)^%[STU] A279609 (.*)$", source)
        require(
            len(entries) == 3
            and list(map(int, "".join(entries).split(","))) == shown
            and re.search(r"(?m)^%O A279609 2,", source),
            "OEIS entry or offset mismatch",
        )
        print(
            f"Verified the .seq file, data and offset at 5d3c6f68. SHA-256 {SEQ_SHA256}"
        )
    if not b_files and seq is None:
        print("Offline comparison only. No claim about a later website revision.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--b-file",
        type=Path,
        action="append",
        default=[],
        help="An original dated b-file. May be repeated.",
    )
    parser.add_argument(
        "--seq", type=Path, help="A279609.seq from oeisdata at 5d3c6f68."
    )
    opts = parser.parse_args()
    run(opts.b_file, opts.seq)
