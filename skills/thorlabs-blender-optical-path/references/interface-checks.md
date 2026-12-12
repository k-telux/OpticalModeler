# Worked interface checks

Use these examples to plan the measurements on a reopened model. The numbers below are synthetic test inputs. Substitute the measured geometry and applicable tolerances for the current job. Keep the original evidence, even when a later correction closes the issue.

## Reflect from the coating of a plate

Consider an air-side reflection at 45° from a parallel plate 2.0 mm thick. Its front surface and middle plane are 1.0 mm apart along the unit normal. Using the middle plane displaces the incident intersection by `1 / cos(45°) ≈ 1.414 mm` along the incoming ray. For this 90° turn the two outgoing axes are parallel and 1.414 mm apart. A target centered on one axis can miss the other even with a perfect reflection angle.

1. Reopen the actual file, select the state, update the dependency graph and transform evaluated vertices to world millimetres. Fit the working plane from well-spaced face points. Record the actual object, polygon IDs, point `p` and unit normal `n`. Obtain the coating side from the source or label the choice as assumed.
2. Use unit incident direction `d` from origin `o`. For a planar surface compute `t = dot(p − o, n) / dot(d, n)` and `h = o + t d`. Reject a nearly parallel ray, a nonpositive distance or a hit outside the finite working area. Record the numerical tolerance and signed clear-aperture margin.
3. Trace the ordered mesh hits up to `h`, including nearby parts in the same assembly. Require the intended face, any declared transparent transitions and no prior opaque hit. Log the exact launch face and small numerical self-hit tolerance. Never exclude the entire source family.
4. For specular reflection compute `r = d − 2 dot(d, n) n`. At the next measured port center `q`, require `s = dot(q − h, r) > 0` and measure `norm(q − h − s r)`. Independently intersect its actual receiving plane and check the aperture and intended receiving face. An angular match alone leaves translation unconstrained.
5. For transmission collect the actual faces, refractive indices, wavelength and thickness needed for refraction. Label a straight axis through unknown glass as schematic. Record a finite beam envelope separately if clipping matters.

If the hit is on the wrong face, correct the assembly transform, reanchor its support and retrace all affected paths. Moving only a beam curve conceals the defect.

### Try one reflection

From the skill folder run `python scripts/reflection_check.py --demo`. The synthetic front coating lands at the receiver center within floating-point precision. The middle plane misses the 1 mm radius aperture by about 0.414 mm. To check a different case, save the following input as `pair.json` in a private working directory. Replace the values with your measured world coordinates and run the [calculator](../scripts/reflection_check.py) with `--input pair.json`. Keep the adjacent ledger script for its strict JSON reader.

```json
{
  "origin_mm": [-50, 0, 0],
  "direction": [1, 0, 0],
  "mirror_center_mm": [0, 0, 0],
  "mirror_normal": [-1, 1, 0],
  "mirror_radius_mm": 12.5,
  "receiver_center_mm": [0, 100, 0],
  "receiver_normal": [0, -1, 0],
  "receiver_radius_mm": 1,
  "max_offset_mm": 0.1
}
```

Use one right-handed frame. Supply the **clear** radii, a direction toward the mirror and normals facing their respective incoming rays. The script normalizes the three vectors. Grazing, back-facing and non-forward intersections are rejected. The reported offset is the in-plane distance at the receiver, which can differ from the perpendicular distance to the ray. Margin is clear radius minus in-plane distance. Check the unrounded value and measurement uncertainty near a limit.

For `--input`, exit 0 means within these three limits, 1 means outside, and 2 means invalid input or unusable intersection. The demo exits 0 after printing both cases. A predicted receiver hit after a mirror miss is diagnostic extrapolation only. The calculation covers a zero-width ray and two flat circular apertures. It does not open Blender, find intervening hardware, verify a coating, trace refraction, or test finite-beam clipping. Bind input measurements to actual reopened objects and state separately.

## Verify a selectable instrument

Assume an input shutter and two **confirmed mutually exclusive** outputs. A physical port can exist even when its route is inactive. Use this table only after checking the instrument configuration.

| State | Required observation | Observation that blocks the state |
|---|---|---|
| Open, A selected | Input clears the aperture. The external A path reaches its receiver. | B also has an active edge or visible output. |
| Open, B selected | B is active and A is inactive. Keep a proposed receiver labeled as proposed. | A retained animation restores both curves. |
| Closed, either selection | The input terminates on the closure. Neither output is active. | Light passes the closed aperture or an output remains active. |

Evaluate every declared selector and shutter combination, including separate closed poses if the selector moves. Compare the expected and observed edge sets, transforms, render visibility and first-hit objects **after** frame evaluation. Repeat the visibility check on final renders. Keep unknown internal transfer as a functional edge. A camera entrance window alone cannot establish the photosensitive plane.

## Check a blind hole and a supported assembly

A modeled 8 mm blind bore and 6 mm shaft penetration leave 2 mm nominal bottom clearance when measured along the same axis from the same datum. A 9 mm insertion would penetrate the cap by 1 mm despite satisfying a minimum engagement rule. Probe the actual bottom, counterbore and shoulder at several radii. A missed probe yields `null` and an unresolved sample, never zero gap. Distinguish thread engagement from unthreaded lead-in, contact area, retention and preload.

Follow the load path from a real hole to the device. Check every relevant moved-to-fixed and moved-to-moved pair, including hardware outside the optical node. Account for every broad-phase candidate exactly once as zero overlap, allowed actual contact or illegal overlap. Require a predeclared pair, interface proof and bounded envelope for allowed contact. Check solid containment even when triangle surfaces do not cross. Retain unresolved geometry as a blocker to complete qualification.

## Separate cropping, occlusion and a missing path

For a missing lower mirror, first compare the saved edge set and evaluated visibility. Project the working face into frame. Trace camera rays through the region using parallel rays for orthographic views or rays from the camera center for perspective. Record the first occluder. If an upper deck hides the target, keep the overall view intact and add a lower angle. If an opaque wall interrupts the optical route, correct the geometry. Inspect the actual decoded image after changing the camera.

## Record one row per check

Use stable IDs across revisions. Each row needs the source and opened-scene hashes, state, object and face identifiers, expected role, observations with units, threshold and authority, verdict, unresolved assumptions and evidence paths. Example of one **failed** synthetic check:

```json
{
  "id": "plate-return-01",
  "state": "OPEN_A",
  "surface": "PLATE_1.front",
  "receiver": "PORT_A",
  "quantity": "axis_offset_mm",
  "observed": 1.414,
  "max_allowed": 0.1,
  "authority": "illustrative project tolerance",
  "verdict": "BLOCKED",
  "next_check": "Inspect coating side and retrace to the measured receiving plane"
}
```

This excerpt omits run-specific identities and files. Supply them from the actual measurement before using a row as evidence. Apply the [physical gates](physical-gates.md) and [evidence contract](evidence-contract.md) to the complete claim.
