"""Exercise the installed-style CLI with synthetic measurements only."""

import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/thorlabs-blender-optical-path/scripts/reflection_check.py"


class ReflectionTest(unittest.TestCase):
    def invoke(self, **overrides):
        # A different incidence direction and an oblique receiver.
        data = {"origin_mm": [0, -10, 0], "direction": [0, 2, 0],
                "mirror_center_mm": [0, 0, 0], "mirror_normal": [1, -1, 0],
                "mirror_radius_mm": 3, "receiver_center_mm": [20, 1, 0],
                "receiver_normal": [-1, 1, 0], "receiver_radius_mm": 2, "max_offset_mm": 1.5}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "case.json"
            path.write_text(json.dumps(dict(data, **overrides)), encoding="utf-8")
            result = subprocess.run([sys.executable, "-B", str(SCRIPT), "--input", str(path)],
                                    cwd=directory, capture_output=True, text=True)
            return result.returncode, json.loads(result.stdout or result.stderr)

    def test_plate_demo(self):
        report = json.loads(subprocess.check_output([sys.executable, "-B", str(SCRIPT), "--demo"]))
        self.assertTrue(report["synthetic"])
        self.assertAlmostEqual(report["front"]["receiver_offset_mm"], 0)
        self.assertAlmostEqual(report["midplane"]["receiver_offset_mm"], math.sqrt(2))
        self.assertAlmostEqual(report["midplane"]["receiver_margin_mm"], 1 - math.sqrt(2))
        self.assertEqual(report["midplane"]["failures"], ["RECEIVER_APERTURE", "RECEIVER_OFFSET"])

    def test_oblique_in_plane_distance_and_distinct_limits(self):
        code, result = self.invoke()
        self.assertEqual(code, 0)
        self.assertAlmostEqual(result["receiver_offset_mm"], math.sqrt(2))
        self.assertAlmostEqual(result["receiver_plane_hit_mm"][0], 19)
        self.assertEqual(self.invoke(max_offset_mm=1)[1]["failures"], ["RECEIVER_OFFSET"])
        self.assertEqual(self.invoke(receiver_radius_mm=1)[1]["failures"], ["RECEIVER_APERTURE"])
        code, result = self.invoke(mirror_center_mm=[0, 0, 4])
        self.assertEqual(code, 1)
        self.assertEqual(result["failures"], ["MIRROR_APERTURE"])

    def test_invalid_inputs_are_blocked(self):
        for change in ({"direction": [0, 0, 0]}, {"mirror_normal": [-1, 1, 0]},
                       {"receiver_normal": [0, 0, 1]}, {"receiver_center_mm": [-4, 0, 0]},
                       {"origin_mm": [0, 1]}, {"max_offset_mm": False}, {"receiver_radius_mm": 0},
                       {"extra": 2}, {"mirror_radius_mm": math.nan}):
            with self.subTest(change=change):
                code, result = self.invoke(**change)
                self.assertEqual((code, result["status"]), (2, "BLOCKED"))
