"""Compile the pinned project, then replay the proof modules in Lean's kernel."""

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import LEAN, check_list, check_version, lean_command, proof_graph, require
from check_sources import run as check_sources


def run(direct=False):
    check_list(LEAN)
    modules = list(proof_graph())
    print(check_version(direct), flush=True)
    check_sources(lean=lean_command(direct))
    if not direct:
        subprocess.run(
            ["lake", "build", "+Challenge:olean", "+Solution:olean"],
            cwd=LEAN,
            check=True,
        )
    else:
        print(
            "Using the caller's existing LEAN_PATH and previously built objects.",
            flush=True,
        )
    tool = Path(__file__).with_name("GroupReplay.lean")
    command = lean_command(direct, "--run", tool, *modules)
    passed = []
    no_overlap = False
    with subprocess.Popen(
        command,
        cwd=LEAN,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
    ) as proc:
        for line in proc.stdout:
            print(line, end="", flush=True)
            if line.startswith("OK "):
                passed.append(line[3:].strip())
            no_overlap |= "No project overlap." in line
        status = proc.wait()
    require(
        status == 0 and passed == modules and no_overlap,
        f"Replay incomplete: {len(passed)} of {len(modules)} modules",
    )
    print(f"Replayed {len(modules)} modules ending at Solution. Challenge is separate.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--direct",
        action="store_true",
        help="For an already built tree only. Use lean and LEAN_PATH directly.",
    )
    run(parser.parse_args().direct)
