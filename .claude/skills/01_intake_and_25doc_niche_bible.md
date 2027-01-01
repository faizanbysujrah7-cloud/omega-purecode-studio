# Skill: 01_intake_and_25doc_niche_bible
## Purpose
35-file intake TR01-TR20/VD01-VD10/AU01-AU05, SHA-256, duplicate/corrupt detection, 25 niche bible docs 01_NICHE_IDENTITY.md..25_REFERENCE_EVIDENCE_INDEX.md from measured patterns only.
## Inputs
Gate-approved files, schemas, capability report. Missing input = stop and report.
## Procedure
1. Validate inputs (hash, format, exact count).
2. Measure with routed engine; tag OBSERVED/INFERRED/UNKNOWN/[UNVERIFIED].
3. Write JSON + Markdown outputs traceable to source/shot IDs.
4. Self-QC vs 20 modules; score <8 = repair or disclosed defect.
## Outputs
Deterministic output files + evidence log. No silent overwrite.
## Failure handling
Optional engine missing -> UNVERIFIED + named fallback. Heavy install -> approval gate.
## Verification
Integrity tests; inspect frames/audio; counts and hashes.
## Limitations
Heavy/GPU parts routed, not bundled. Exact clone not promised.

## Sub-millimeter micro-movement & anatomy analytics
- **Eyes/eyelids:** frame+ms eyelid closure starts, closure velocity curve, full-close hold ms, reopening curve, pupil saccade direction/amplitude, gaze target, corneal catchlight angle. Blink is measured, never assumed from a still.
- **Face (FACS):** brow inner/outer raise, eyelid tighten, cheek raise, lip corner pull/depress, jaw drop, phoneme mouth shapes, teeth alignment/gaps/enamel shade, iris colour, pores/moles only when resolvable.
- **Hands:** 21 joints per hand; shoulder->elbow->wrist->finger-spread lift chain; grip contact points (cup/phone/handle), finger-by-finger curl/release, zero fused/extra/clipping fingers.
- **Gait/body:** heel-strike frame, stance/swing, weight shift + centre of mass, knee/ankle angles, toe-off, Z=0 floor contact, zero foot slide/float, cloth folds, hair inertia follow-through.
- **7-stage action:** (1) anticipation/initiation (2) limb/object trajectory (3) pre-contact adjustment (4) exact-frame contact (5) actuation/manipulation (6) follow-through (7) settle/idle. Every stage: start/end frame, peak velocity, easing curve, evidence tag.
- Landmark tools (MediaPipe/CoTracker) are optional-heavy: when absent, status is UNVERIFIED, not invented coordinates.
