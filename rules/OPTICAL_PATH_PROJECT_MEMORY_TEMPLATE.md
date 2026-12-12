# Optical Path Project Memory

## Metadata

- Ruleset: `PROJECT-YYYY.MM.DD-r1`
- Updated: `YYYY-MM-DD timezone`
- Current revision: `revision-id`
- Frozen baseline: `revision-id or none`
- Current state: `BLOCKED | UNVERIFIED | PARTIAL_SCOPED | PASS`
- Governing skill: `thorlabs-blender-optical-path`
- Skill version used:

This file is the project-local source of truth. Register new user corrections here before or together with the next revision.

## Authority

1. System/developer constraints.
2. Newest explicit user wording or annotated screenshot.
3. Active project rules in this file.
4. General optical-path skill.
5. Older artifacts, audits, or PASS labels.

Preserve replaced rules as `superseded`; never silently delete history.

## Requested operation and delivery

- Operation: new measurement design / photograph or schematic reconstruction / constrained correction / presentation-only render / audit only.
- Measurement modality, source, sample interaction, and detector outputs:
- Scope: included optical/mechanical families; explicitly excluded electrical/data families if optics-only.
- Design authority, reusable component assets, and visual-only references (separate lists):
- Required component detail, full-path views, decoded output dimensions/bit depth:
- Completion cutoff and pending physical evidence:
- Installed/user-confirmed parts, manufacturer candidates, modeled parts and proposed additions (separate identity/provenance fields):
- Protected exact object/data set, rigid family vectors, fixed endpoints and allowed degrees of freedom:
- Working faces, coordinate frame, actual support footprints, operating states and active edges:
- Per-state expected and observed routes, first hits, inactive ports and closure behavior:
- Representative template IDs, checked neighbors, unclassified contacts and missing samples:
- For every apparatus image, authorized model, actual producer hash, state, camera, overrides, output hash, scope and unresolved limits:
- Private source/identity-map boundary and separately authorized public derivatives:
- Ordinary reviewer queue/checkpoints and any explicit resource stop:

A previous example used only as a quality reference must not silently become the starting scene or topology. Record local asset provenance without turning localization into a license grant.

For presentation, declare allowed appearance changes and the saved-state preservation comparison. Image receipts retain their actual producer identities; reused views need dependency-preservation evidence. A complete human-review handoff does not advance missing whole-system physical gates.

Before selecting an image tool, apply the same source requirement to covers and thumbnails. Missing model or camera provenance yields `BLOCKED_SOURCELESS_APPARATUS_IMAGE`. Never generate or retouch apparatus geometry or rays. Return a known P0 defect to an authorized source revision.

## Active rules

| Rule ID | Severity | Scope | Rule | Required evidence | Status |
|---|---|---|---|---|---|
| EXAMPLE-001 | P0 | all | Replace this row with one atomic rule. | JSON field and view path | active |

## Latest overrides

### YYYY-MM-DD / revision

- Add the newest user correction here.
- State which older rule or acceptance claim it supersedes.
- Keep one writer for shared geometry and freeze the old package.

## Required rule-compliance matrix

Every final audit records `ruleset_version`, `ruleset_sha256`, `latest_user_command_at`, `audit_scope`, `rule_compliance[]`, and `unresolved_conflicts[]`.

Whole-system PASS requires `FULL_ACTIVE_RULE_REGRESSION`. A delta-only audit is `PARTIAL_SCOPED`.

## Final delivery and public release

- Current saved model and manifest identities; actual output dimensions/bit depth:
- Scope and outcomes of geometry, image, interactive UI and intent checks:
- Unknown installed details, prescriptions, retention/preload/load/performance:
- Rendered reply confirmation: `PASS` with actual screenshot evidence, or `reply_visual_confirmation=incomplete`:
- Public aliases and publication scan outcome; private redaction policy stays outside the public repository:

Freeze one completed requested package. Keep failures/backups outside its clean delivery folder. Additional modeling, public upload, email or cleanup follows its own explicit authorization.

## Changelog

- `YYYY-MM-DD r1`: initialized project memory.
