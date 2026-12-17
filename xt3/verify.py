"""Check exported X-T3 event ordering and LCD switch counts. No device access."""
import csv
import itertools
from pathlib import Path

BASE = Path(__file__).resolve().parent


def load(name):
    with (BASE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    first = load("first-view.csv")
    expected = {(v, e, s) for v, e in ((0, 0), (1, 0), (1, 1), (4, 1)) for s in (1, 2)}
    for r in first:
        expected.remove(tuple(int(r[k]) for k in ("view", "eye", "input")))
        if not (int(r["activation_event"]) < int(r["first_output_event"])
                and r["active_table"] == r["output_table"] == "FC"
                and int(r["table_bytes"]) == 32768):
            raise ValueError(f"Unexpected first output: {r}")
    if expected:
        raise ValueError(f"Missing cases: {expected}")
    print(f"First output: FC active in {len(first)} desktop cases")

    rows = load("lcd-switches.csv")
    for timing in ("menu", "settings", "late"):
        group = [r for r in rows if r["timing"] == timing]
        channels = ([1, 2], [0, 1]) if timing == "menu" else ([1], [0])
        cases = set(itertools.product(("39c", "SD39c"), (0, 1), *channels))
        for r in group:
            cases.remove((r["build"], int(r["natural_live"]), int(r["input"]), int(r["menu_route"])))
            counts = tuple(int(r[k]) for k in ("switches", "first_match", "second_match"))
            if counts != (6, 0 if timing == "late" else 6, 6):
                raise ValueError(f"Unexpected LCD result: {r}")
        if cases:
            raise ValueError(f"Missing {timing} cases: {cases}")
        totals = [sum(int(r[k]) for r in group) for k in ("switches", "first_match", "second_match")]
        print(f"{timing}: switches={totals[0]} first={totals[1]} second={totals[2]}")
    if len(rows) != 24:
        raise ValueError("Unexpected group count")


if __name__ == "__main__":
    main()
