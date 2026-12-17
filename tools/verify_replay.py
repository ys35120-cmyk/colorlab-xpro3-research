#!/usr/bin/env python3
"""Check timing and look identity in the public M43 and M45 desktop replay exports.

Look names in preview and stage columns stand for matched table fingerprints.
This checks the recorded transitions, without processing photographs or firmware.
"""
import argparse
import csv
import itertools
from collections import defaultdict
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "data" / "m43-replay.csv"
LOOKS = ("Provia", "FC", "NN", "RA", "EB", "5207", "Pt", "Ek", "Gd", "C2")
PAIRS = set(itertools.product(LOOKS, repeat=2))
HEADER = ("run group slot selected preview frozen later later_preview jpeg "
          "stage3 stage4 stage7").split()
GROUPS = {"single", "q1", "q2", "q3", "q4", "q5"}


def verify(path, version="M43"):
    pasm = version == "M45"
    column = "mode" if pasm else "run"
    groups = {"single", "q1", "q2"} if pasm else GROUPS
    pairs = {key: set() for key in ("PSAM" if pasm else "AB")}
    queues = defaultdict(list)
    frames = changes = singles = stages = 0
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != [column, *HEADER[1:]]:
            raise ValueError("unexpected replay header")
        for line, row in enumerate(reader, 2):
            run, group, slot = row[column], row["group"], row["slot"]
            before, after = row["selected"], row["later"]
            if (None in row or run not in pairs or group not in groups
                    or slot not in {"0", "1", "2"} or (before, after) not in PAIRS):
                raise ValueError(f"line {line}: invalid record")
            for field in ("preview", "frozen", "jpeg", "stage3", "stage4", "stage7"):
                if row[field] != before:
                    raise ValueError(f"line {line}: {field} must match {before}")
            if row["later_preview"] != after:
                raise ValueError(f"line {line}: later preview must match {after}")
            if group == "single":
                if (before, after) in pairs[run]:
                    raise ValueError(f"line {line}: repeated pair in run {run}")
                pairs[run].add((before, after))
                singles += 1
                changes += int(before != after)
            else:
                queues[run, group].append((slot, before, after))
            frames += 1
            stages += 3

    for run, seen in pairs.items():
        if seen != PAIRS:
            raise ValueError(f"run {run}: incomplete 10 x 10 matrix")
        for group in sorted(groups - {"single"}):
            batch = queues[run, group]
            if [event[0] for event in batch] != ["2", "0", "1"]:
                raise ValueError(f"{run}/{group}: expected slot order 2, 0, 1")
            saved = {event[1] for event in batch}
            later = {event[2] for event in batch}
            if len(saved) != 3 or len(later) != 1 or saved & later:
                raise ValueError(f"{run}/{group}: expected three looks and a new preview")

    # Each three-frame group shares one later preview.
    return dict(singles=singles, changes=changes, queued=frames - singles,
                previews=frames + singles + len(queues), jpeg_stages=stages)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", choices=("M43", "M45"), default="M43")
    parser.add_argument("csv", nargs="?", type=Path)
    args = parser.parse_args()
    try:
        path = args.csv or DEFAULT.with_name(args.version.lower() + "-replay.csv")
        result = verify(path, args.version)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(f"{args.version} desktop replay OK")
    print("  ".join(f"{name}={count}" for name, count in result.items()))


if __name__ == "__main__":
    main()
