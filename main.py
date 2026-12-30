"""Compare two offline file checksum manifests. Separate changes from additions and deletions, and identify unambiguous moves by matching a single old path with a single new path. Sample checksums are abbreviated."""
import argparse
import json
import sys
from pathlib import Path
from collections import defaultdict


def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    a, b = data["old"], data["new"]
    gone, fresh = a.keys() - b.keys(), b.keys() - a.keys()
    old_paths, new_paths = defaultdict(list), defaultdict(list)
    for p in gone:
        old_paths[a[p]].append(p)
    for p in fresh:
        new_paths[b[p]].append(p)
    moves = []
    for key, paths in old_paths.items():
        if len(paths) == len(new_paths[key]) == 1:
            src, dst = paths[0], new_paths[key][0]
            moves.append([src, dst])
            gone.remove(src)
            fresh.remove(dst)
    return {"moved": sorted(moves), "added": sorted(fresh), "deleted": sorted(gone),
            "changed": sorted(p for p in a.keys() & b.keys() if a[p] != b[p])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
