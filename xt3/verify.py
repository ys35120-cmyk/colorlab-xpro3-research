"""Check published X-T3 research data. No device access."""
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



def require(ok, message):
    if not ok:
        raise ValueError(message)


def data(name, count):
    rows = load(f"data/{name}.csv")
    require(len(rows) == count and all(None not in r and all(r.values()) for r in rows), name)
    return rows


def check_menu():
    films = data("films", 21)
    mapping = {r["ui"]: r["saved"] for r in films}
    require(len(mapping) == len(set(mapping.values())) == 21, "film ids")
    require(mapping["30"] == "24" and mapping["28"] == "22", "FC / RA")
    for n, row in enumerate(films, 1):
        require(int(row["position"]) == n and row["ui"] == row["reopened_ui"], "menu read")
        require(int(row["natural_lut"]) == (row["ui"] == "30"), "natural view")
    for row in data("menu-comparison", 26):
        delta = {"stock_to_r10": 4, "r10_to_fc": 1}[row["change"]]
        require(int(row["after"]) - int(row["before"]) == int(row["added"]) == delta
                and row["preserved_order"] == "1" and row["lost"] == row["changed_values"]
                == row["changed_labels"] == "0", "menu comparison")
    cases = set(itertools.product("01", "01", mapping, mapping))
    touches = toggles = 0
    for r in data("menu-events", 1806):
        old, new = r["from_ui"], r["to_ui"]
        require(mapping[new] == r["saved"], "stored choice")
        if r["stage"] == "pairs":
            cases.remove((r["route"], r["natural"], old, new))
            touches += "30" in (old, new)
            require(int(r["submissions"]) == (old != new), "submission")
        else:
            require(r["stage"] == "toggle", "stage")
            toggles += 1
    require(not cases and touches == 164 and toggles == 42, "menu coverage")
    for r in data("save-read", 6):
        require(r["ui"] == r["read_1_ui"] == r["read_2_ui"]
                and mapping[r["ui"]] == r["saved"], "save/read")
    retries = data("save-retry", 22)
    require(len({(r["route"], r["scenario"]) for r in retries}) == 18, "retry scenarios")
    for r in retries:
        require(r["submissions"] != "0" or r["reopened_ui"] == "0", "failed save")
    require([r["label"] for r in data("sd28-menu", 6)] == [
        "5207 STDPRO", "PORTRA400 SP", "EKTAR100 S", "FUJI C200", "GOLD 200", "FC V2 28"
    ], "SD28 labels")
    print("Menu: 21 choices, 1764 pairs, 42 toggles, 12 saved reads")
    return mapping


def check_capture(mapping):
    names = {"FC": "24", "RA": "22", "PROVIA": "0"}
    cycles = {"2": ("24", "22"), "5": ("22", "24"), "8": ("24", "0"), "11": ("0", "24")}
    for r in data("switch-timing", 32):
        old, new = names[r["previous"]], names[r["requested"]]
        require((old, new) == cycles[r["cycle"]] and old == r["after_menu"] == r["after_send"]
                and new == r["after_process"], "setting notification")
        sequence = ("previous", "previous" if r["timing"] == "late" else "requested", "requested")
        for i, key in enumerate(sequence, 1):
            require(r[key] in r[f"display_{i}"].split("+"), "display sequence")
    cases = set(itertools.product(("39c", "SD39c"), ("0-0-0", "0-1-0", "1-0-1", "1-1-1"),
                                  ("early", "late"), cycles, ("before", "after")))
    for r in data("request-order", 128):
        cases.remove(tuple(r[key] for key in ("build", "input_group", "timing", "cycle", "phase")))
        old, new = cycles[r["cycle"]]
        require(r["selected"] == new and r["read"] == (old if r["phase"] == "before" else new),
                "request order")
    require(not cases, "missing request")
    frames = []
    for r in data("capture-queues", 23):
        batch = [r[f"ui_{i}"] for i in range(1, 5)]
        require(batch.count("30") == int(r["fc_frames"]), "queue")
        frames.extend(batch)
    require(set(frames) == set(mapping) and frames.count("30") == 29, "queue coverage")
    expected = {"relay-pick1": "24", "repeat-pick1": "24", "relay-saved1": "24",
                "relay-plain1": "0", "relay-real1": "22"}
    for r in data("jpeg-start", 5):
        choice = expected.pop(r["case"])
        require(r["saved"] == choice and int(r["fc_table"]) == (choice == "24")
                and (r["width"], r["height"], r["wakeups"]) == ("6240", "4160", "2")
                and r["main_completed"] == r["pixels_verified"] == "0", "JPEG boundary")
    require([int(r["matched"]) for r in data("refresh", 4)] == [30, 150, 160, 240], "refresh")
    require([int(r["non_lut_changed_writes"]) for r in data("white-balance", 4)]
            == [0, 0, 4, 4], "white balance")
    print("Capture: 64 request pairs, 92 frame positions, 5 JPEG starts, 0 finished images")


def check_color():
    from statistics import mean

    camera = data("camera-color", 9)
    sd39 = load("sd39c-color.csv")
    require(len(sd39) == 3 and camera[-1]["mean"] == sd39[0]["mean_de00"] == "1.5215", "SD39c")
    for r in data("panel", 4):
        require(int(r["patches"]) == 288 and int(r["different"]) ==
                (0 if r["reference"] == "SD39c_FC" else 288), "panel")
    for r in data("regions", 4):
        if r["region"].endswith("_frame"):
            for build in ("SD26", "SD28"):
                require(any(row["build"] == build and row["scene"] == r["region"].split("_")[0]
                            and row["mean"] == r[build.lower() + "_mean"] for row in camera), "region")
    require([r["petal_mean"] for r in data("orchid", 6) if r["dr"] == "400"]
            == ["4.53", "2.06", "1.42"], "petals")
    grids = data("grid", 10)
    groups = {(r["scene"], r["dr"]) for r in grids}
    require(len(groups) == 5, "scene count")
    for key in groups:
        pair = [r for r in grids if (r["scene"], r["dr"]) == key]
        require({(r["y"], r["x"]) for r in pair} == {("2", "3"), ("6", "7")}
                and all(int(r["pixels"]) == 405600 for r in pair), "grid sampling")
        require(sum(float(r["camera_33_mean"]) for r in pair) <
                sum(float(r["camera_16_mean"]) for r in pair), "grid comparison")
    raw = data("raw-model", 21)
    require(all(int(r["pixels"]) == 6240 * 4160 for r in raw), "sample size")
    result = [round(mean(float(r["mean"]) for r in raw if r["model"] == model), 2)
              for model in ("previous", "full", "interpolate")]
    require(result == [22.65, 5.46, 4.35], "full-frame means")
    require(all(r["regions"] == "96" for r in data("anchored", 20)), "regional sample")
    print("Color: 5 grid pairs, 3 full-frame RAW model means", result)


if __name__ == "__main__":
    main()
    check_capture(check_menu())
    check_color()
