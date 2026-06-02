from __future__ import annotations

import argparse
import random

from .data import COMPLIMENTS, GENERAL
from .diff import extract_files, read_diff


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate upbeat compliments for a diff.")
    parser.add_argument("--file", help="Path to a diff file")
    parser.add_argument("--seed", type=int, help="Random seed for repeatability")
    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    rng = random.Random(args.seed)

    diff_text = read_diff(args.file)
    files = extract_files(diff_text)

    if not files:
        print("No diff found. You still deserve a compliment:")
        print(rng.choice(GENERAL))
        return

    for file_path in files:
        print(f"{file_path}: {rng.choice(COMPLIMENTS)}")

    print("\n" + rng.choice(GENERAL))
