[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) &nbsp; · &nbsp; [v2.1.0](CHANGELOG.md)

<p>
<img src="assets/readme/wordmark.svg" width="100%" align="top" alt="OpticalModeler">
<img src="assets/readme/formal-optics-detail.jpg" width="100%" align="top" alt="Mounted relay optics and beam paths in a camera render from a saved Blender scene.">
</p>

**Build an editable optical bench in Blender.** OpticalModeler guides a coding agent from a schematic or lab photos to a 3D model. Trace light through real openings, follow each mount down to the table and see exactly which assumptions still need a measurement.

[Skill](skills/thorlabs-blender-optical-path/SKILL.md) · [2D input](examples/g1g2/input/fig_s17_componentlibrary_g1g2.png) · [3D result](examples/g1g2/output/v18_nature_hero_graphite_final_4k_preview.jpg) · [Annotated top view](examples/g1g2/output/v18_nature_complete_top_annotated_final_4k_preview.jpg) · [Six worked cases](examples/v2.0/README.md)

<sub>The cover shows a separate saved model. Its geometry and beam paths are unchanged. [Image provenance](assets/readme/MANIFEST.json) · PARTIAL_SCOPED</sub>

## Start with a real task

Use an agent that can run Blender and edit files. The skill supplies instructions and a Python evidence ledger. Bring your own scene or diagram and any permitted CAD. For a compatible skills installer, run

```sh
npx skills add k-telux/OpticalModeler
```

Alternatively, copy the [entire skill folder](skills/thorlabs-blender-optical-path) into your agent’s skills directory. Keep `references/` and `scripts/` beside `SKILL.md`. Try this with a drawing and a photo of the mounts.

> Use `$thorlabs-blender-optical-path` to reconstruct the attached pump–probe setup. Keep the spectrometer fixed. Trace the pump and probe to the sample and the return to the detector. Mark estimated heights. Deliver an editable .blend, top and oblique views, and a short list of measurements I should take at the bench.

**What you should get** · The model and its views share a revision. A short guide identifies confirmed parts, proposed substitutions and unresolved interfaces. A missing focal length stays on the measurement list.

## Choose a workflow

| I want to… | What to supply | What to check |
|---|---|---|
| [Design a new measurement](skills/thorlabs-blender-optical-path/references/fresh-design-and-rendering.md) | Source, sample interaction and detector outputs | A fresh optical layout with every required branch |
| [Reconstruct a setup](examples/v2.0/WALKTHROUGHS.md#b-photograph-reconstruction-with-unknown-hardware-details) | Photos, annotations and any approved baseline | Which parts are confirmed, inferred or proposed |
| [Move a branch](examples/v2.0/WALKTHROUGHS.md#c-a-compact-layout-request-that-must-survive-user-rejection) | Fixed endpoints, allowable moves and a marked view | Relative spacing, supports, footprint and neighboring hardware |
| [Audit a saved scene](skills/thorlabs-blender-optical-path/references/evidence-contract.md) | Exact file, states and acceptance criteria | Read-only findings tied to measured surfaces and first hits |
| [Improve a figure](examples/v2.0/WALKTHROUGHS.md#d-darker-enclosures-and-readable-beams-without-geometry-drift) | Approved scene, view and output size | A separate presentation copy with unchanged optics |

## Why the working face matters

A beam can look centered and still miss its target. For a 2 mm plate at 45°, reflecting from the middle plane instead of the front coating shifts a 90° return by about **1.41 mm**. The direction stays correct. The saved surface and the next aperture reveal the error.

[Work through the geometry](skills/thorlabs-blender-optical-path/references/interface-checks.md) · [Check a shutter and two exits](examples/v2.0/WALKTHROUGHS.md#e-a-proposed-detector-two-selected-exits-and-an-entrance-shutter) · [Inspect the mounting rules](skills/thorlabs-blender-optical-path/references/physical-gates.md)

```sh
python skills/thorlabs-blender-optical-path/scripts/reflection_check.py --demo
```

Try it from the repository root with Python 3.10+. The synthetic example uses a 1 mm receiver radius. The middle-plane ray misses the aperture by **0.41 mm**. For your own coordinates use [the JSON input format](skills/thorlabs-blender-optical-path/references/interface-checks.md#try-one-reflection). Check intervening hardware and finite beam size separately.

## Try the ledger without Blender

From the repository root, use Python 3.10+ with the standard library. This read-only example needs no vendor downloads.

```sh
python skills/thorlabs-blender-optical-path/scripts/workflow_ledger.py validate --run-dir examples/end-to-end-workflow/n04-v1.0.1-replay
```

| Result | How to read it |
|---|---|
| `PASS_LEDGER_INTEGRITY` | Recorded events, files and declared checks agree. |
| `current_stage = representative_smoke` | The next step is to verify a representative assembly. |
| `aggregate_status = UNVERIFIED` · `final_or_release = false` | The public evidence ends before the complete instrument can be assessed. |

Start your own run in a **new private directory**. This writes a draft specification and an empty checks folder. Review the required evidence before initializing.

```sh
python skills/thorlabs-blender-optical-path/scripts/workflow_ledger.py scaffold --run-dir ../bench-review --writer-id builder
```

[Initialize and record a decision](skills/thorlabs-blender-optical-path/references/end-to-end-workflow.md) · [Recover from a failed audit](examples/v2.0/WALKTHROUGHS.md#f-audit-failure-and-ledger-rejection-still-produce-an-honest-result)

<details>
<summary><strong>What can I conclude from a review?</strong></summary>

`PASS` covers the declared checks with current evidence. `PARTIAL_SCOPED` lists the subset verified. `UNVERIFIED` flags missing evidence. `BLOCKED` identifies a known failure. `READY_FOR_USER_REVIEW` describes a handoff. Keep installed identity, retention, optical performance and safety separate from visual acceptance.

The [public reconstruction](examples/g1g2/README.md) includes compressed previews and historical evidence. The [multi-run results](examples/end-to-end-workflow/qualification-v1.1.0/README.md) retain failed collision checks. The [MZI preview](examples/fresh-design/mzi-preview/README.md) explains why global image statistics cannot establish branch continuity. The [original forward tests](examples/forward-tests/README.md) remain independent records.

</details>

<details>
<summary><strong>Validate or contribute</strong></summary>

Run `python scripts/validate_repository.py` from the repository root. It checks all three editions, links, package hashes, historical verdicts and software tests. The [project template](rules/OPTICAL_PATH_PROJECT_MEMORY_TEMPLATE.md) helps record scope and evidence. Keep lab photos, identity maps, CAD and private scenes outside the public tree. The [walkthroughs](examples/v2.0/WALKTHROUGHS.md) are edited teaching examples.

[Contributing](CONTRIBUTING.md) · [Privacy](skills/thorlabs-blender-optical-path/references/publication-privacy.md) · [Security](SECURITY.md) · [Chinese guide](i18n/zh-CN/SKILL.md) · [Japanese guide](i18n/ja/SKILL.md)

</details>

---

Maintained by [telux](https://github.com/k-telux) · [MIT License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
