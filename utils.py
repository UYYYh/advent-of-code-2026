import sys
from pathlib import Path

INPUTS = Path(__file__).resolve().parent / "inputs"


def _read(kind: str, caller_file: str) -> str:
    stem = Path(caller_file).stem
    return (INPUTS / kind / f"{stem}.txt").read_text(encoding="utf-8")


def test_string() -> str:
    return _read("tests", sys._getframe(1).f_globals["__file__"])


def puzzle_string() -> str:
    return _read("puzzles", sys._getframe(1).f_globals["__file__"])