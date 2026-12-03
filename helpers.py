import os
import sys
from argparse import ArgumentParser
from pathlib import Path


def get_input():
    parser = ArgumentParser()
    parser.add_argument("-s", "--sample", action="store_true")
    args = parser.parse_args()

    filename = os.path.basename(sys.argv[0]).replace(".py", ".txt")
    dir = "sample_input" if args.sample else "puzzle_input"

    with open(Path(dir) / filename, "r") as f:
        return f.read()
