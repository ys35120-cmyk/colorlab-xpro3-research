#!/usr/bin/env python3
"""Inspect X-Pro3 research assets without loading camera firmware."""

import argparse
import hashlib
import json
import struct
from pathlib import Path

LUT_SIDE = 16
NODE = struct.Struct("<4H")
PANEL_SIDE = 176


def read_exact(path, size):
    data = path.read_bytes()
    if len(data) != size:
        raise ValueError(f"{path}: expected {size:,} bytes, got {len(data):,}")
    return data


def index(r, g, b):
    return r + LUT_SIDE * (g + LUT_SIDE * b)


def identity_nodes():
    for b in range(LUT_SIDE):
        for g in range(LUT_SIDE):
            for r in range(LUT_SIDE):
                yield (r * 0x111, g * 0x111, b * 0x111, 0)


def write_new(path, data):
    with path.open("xb") as output:
        output.write(data)


def inspect_lut(path):
    data = read_exact(path, LUT_SIDE**3 * NODE.size)
    nodes = list(NODE.iter_unpack(data))
    if any(max(node[:3]) > 4095 for node in nodes):
        raise ValueError("a stored RGB value is outside the 12-bit range")
    print(json.dumps({
        "sha256": hashlib.sha256(data).hexdigest(),
        "nodes": len(nodes),
        "rgb_min": [min(node[i] for node in nodes) for i in range(3)],
        "rgb_max": [max(node[i] for node in nodes) for i in range(3)],
        "black": nodes[index(0, 0, 0)],
        "white": nodes[index(15, 15, 15)],
        "first_red_step": nodes[index(1, 0, 0)],
        "first_green_step": nodes[index(0, 1, 0)],
        "first_blue_step": nodes[index(0, 0, 1)],
        "nonzero_fourth_words": sum(node[3] != 0 for node in nodes),
        "matches_identity": nodes == list(identity_nodes()),
    }, indent=2))


def inspect_bitmap(path, pgm):
    data = read_exact(path, PANEL_SIDE**2 // 2)
    indices = bytearray(nibble for byte in data for nibble in (byte >> 4, byte & 15))
    if pgm is not None:
        header = f"P5\n{PANEL_SIDE} {PANEL_SIDE}\n255\n".encode("ascii")
        write_new(pgm, header + bytes(value * 17 for value in indices))
    print(json.dumps({
        "sha256": hashlib.sha256(data).hexdigest(),
        "dimensions": [PANEL_SIDE, PANEL_SIDE],
        "index_counts": {str(i): indices.count(i) for i in sorted(set(indices))},
    }, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    lut = modes.add_parser("lut", help="inspect a 16³ little-endian RGB12 table")
    lut.add_argument("input", type=Path)
    bitmap = modes.add_parser("bitmap", help="inspect a packed CLASSIC index bitmap")
    bitmap.add_argument("input", type=Path)
    bitmap.add_argument("--pgm", type=Path, help="write a grayscale index image")
    identity = modes.add_parser("identity", help="generate a synthetic identity RGB12 table")
    identity.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.mode == "lut":
            inspect_lut(args.input)
        elif args.mode == "bitmap":
            inspect_bitmap(args.input, args.pgm)
        else:
            write_new(args.output, b"".join(NODE.pack(*node) for node in identity_nodes()))
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
