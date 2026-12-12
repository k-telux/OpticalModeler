#!/usr/bin/env python3
"""Check a single specular reflection and two circular apertures in world millimetres."""

import argparse
import json
import math
import sys
from pathlib import Path

from workflow_ledger import load_json


VECTORS = ("origin_mm", "direction", "mirror_center_mm", "mirror_normal",
           "receiver_center_mm", "receiver_normal")
LENGTHS = ("mirror_radius_mm", "receiver_radius_mm", "max_offset_mm")
DEMO = {
    "origin_mm": [-50, 0, 0], "direction": [1, 0, 0],
    "mirror_center_mm": [0, 0, 0], "mirror_normal": [-1, 1, 0],
    "mirror_radius_mm": 12.5,
    "receiver_center_mm": [0, 100, 0], "receiver_normal": [0, -1, 0],
    "receiver_radius_mm": 1, "max_offset_mm": 0.1,
}


def number(value):
    if type(value) not in (float, int) or not math.isfinite(value):
        raise ValueError("expected a finite number")
    return float(value)


def dot(a, b):
    return math.fsum(x * y for x, y in zip(a, b))


def add_scaled(point, direction, distance):
    return [number(x + distance * d) for x, d in zip(point, direction)]


def unit(vector):
    length = number(math.hypot(*vector))
    if length == 0:
        raise ValueError("zero direction or normal")
    return [x / length for x in vector]


def intersect(origin, direction, center, normal, label):
    # Front normals point into the incident half-space. A grazing ray is ill-conditioned.
    cosine = dot(direction, normal)
    if cosine >= -1e-12:
        raise ValueError(f"{label}: grazing or back-facing plane")
    delta = add_scaled(center, origin, -1)
    distance = number(dot(delta, normal) / cosine)
    if distance <= 0:
        raise ValueError(f"{label}: plane is not ahead of the ray")
    return add_scaled(origin, direction, distance)


def check(data):
    if set(data) != set(VECTORS + LENGTHS):
        raise ValueError("input must contain exactly the documented six vectors and three lengths")
    v = {}
    for key in VECTORS:
        if not isinstance(data[key], list) or len(data[key]) != 3:
            raise ValueError(f"{key}: expected three coordinates")
        v[key] = [number(x) for x in data[key]]
    mirror_radius, receiver_radius, tolerance = (number(data[key]) for key in LENGTHS)
    if min(mirror_radius, receiver_radius) <= 0 or tolerance < 0:
        raise ValueError("radii must be positive and tolerance nonnegative")
    incoming = unit(v["direction"])
    normal = unit(v["mirror_normal"])
    hit = intersect(v["origin_mm"], incoming, v["mirror_center_mm"], normal, "mirror")
    reflected = unit(add_scaled(incoming, normal, -2 * dot(incoming, normal)))
    target = intersect(hit, reflected, v["receiver_center_mm"], unit(v["receiver_normal"]), "receiver")
    mirror_margin = number(mirror_radius - math.dist(hit, v["mirror_center_mm"]))
    offset = number(math.dist(target, v["receiver_center_mm"]))
    receiver_margin = receiver_radius - offset
    # Continue the infinite-plane construction after a miss only to diagnose the offset.
    failures = [name for name, failed in (
        ("MIRROR_APERTURE", mirror_margin < 0),
        ("RECEIVER_APERTURE", receiver_margin < 0),
        ("RECEIVER_OFFSET", offset > tolerance),
    ) if failed]
    return {
        "scope": "SINGLE_AXIS_PLANE_GEOMETRY_ONLY",
        "status": "OUTSIDE_LIMITS" if failures else "WITHIN_LIMITS",
        "failures": failures, "mirror_plane_hit_mm": hit,
        "mirror_margin_mm": mirror_margin, "reflected_direction": reflected,
        "receiver_plane_hit_mm": target, "receiver_offset_mm": offset,
        "receiver_margin_mm": receiver_margin,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--input", type=Path, help="A JSON object using the documented millimetre fields")
    choice.add_argument("--demo", action="store_true", help="Compare two synthetic planes for a 2 mm plate")
    args = parser.parse_args()
    if args.demo:
        t = math.sqrt(0.5)
        middle = dict(DEMO, mirror_center_mm=[t, -t, 0])
        print(json.dumps({"synthetic": True, "front": check(DEMO), "midplane": check(middle)}, indent=2))
        return 0
    try:
        result = check(load_json(args.input))
    except (AssertionError, ValueError, OSError, OverflowError) as exc:
        print(json.dumps({"status": "BLOCKED", "reason": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, allow_nan=False))
    return int(bool(result["failures"]))


if __name__ == "__main__":
    sys.exit(main())
