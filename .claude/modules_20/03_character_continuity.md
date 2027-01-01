# 03 Character Continuity

**Purpose:** CHAR_LOCK_ID constants se har shot mein wahi character: chehra, kapray, proportion, carried object — zero drift.

**Status honesty:** Is module ke checks AUTOMATED / ASSISTED / MANUAL mein se jo sach ho wahi likho. Measure kiye bagair PASS mana hai. 100% exact-clone ka dawa kabhi nahi — original content, reference style/structure se seekha hua.

## Inputs / Outputs
- Inputs: reference video frames (dense sampling micro-motion ke liye har frame, warna 0.25s), ffprobe metadata, transcript word timestamps, audio stems, pichle modules ke locks (CHAR_LOCK_ID / LOC_LOCK_ID / omega_locks.json).
- Outputs: is module ki findings JSON + markdown section, har finding par evidence tier (OBSERVED / INFERRED / UNKNOWN / [UNVERIFIED]), frame number, timestamp ms, confidence.
- Faizan rules har output par: voiceover-only narration, bare word-by-word captions sahi spelling, face frame edge se cut nahi, audio heavy gap-free, original — exact copy nahi.

## Forensic Extraction Rules
1. Pehle poori video bina roke dekho, phir shot-by-shot. 2. Har measurement ka source likho (frame number / tool / manual). 3. Measured aur estimated alag rakho. 4. Jo nahi dikha UNKNOWN — invent karna sab se bari galti hai. 5. Dense frame sampling jab micro-movement ho. 6. Apni bani video mein wohi point dobara measure karo, sirf dekh kar PASS nahi.

## Checklist — Character Lock Constants

- [ ] **CHAR_LOCK_ID unique**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Head proportions locked**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Face anchors locked**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Wardrobe har item locked**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Colour palette locked**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Height ratio locked**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Hair style locked**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Accessories locked**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Cross-Shot Persistence

- [ ] **Face same har shot**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Wardrobe state (sleeves up/down, buttons)**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Stain/dirt state ledger**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Injury state ledger**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Hair state (wet/dry, tied/open)**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Carried object: konsa haath**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Grip type persistence**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Hand-off frames record**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Drift Detection

- [ ] **Shot-to-shot face compare**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Wardrobe colour compare**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Proportion compare**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Prop position compare**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Lighting change ko drift mat samjho**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Camera angle change ko drift mat samjho**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Drift severity: minor/major/critical**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Repair: single-shot patch, silent overwrite mana**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Continuity Ledger

- [ ] **Har shot ka character state row**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **State change ka reason (story action)**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Forbidden drift list**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **RNG seed fixed per character**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Reference stills per character**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Turnaround views jab available**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Expression range limits**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Pose limits (rig constraints)**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Pure-Code Implementation Directives
- Engines: Blender/Three.js rig locks, Remotion/PixiJS 2D character constants; omega_locks.json single source of truth.
- Zero mandatory paid API. Heavy engine install se pehle size/hardware batao aur approval lo. GPU na ho to CPU/headless fallback use karo aur render time estimate pehle do.
- Har generated asset traceable: kis lock/seed/settings se bana, record karo. Silent overwrite mana hai — naya version, purana preserved.

## Anti-Hallucination Guardrails
- Timestamp, font, hex, focal length, joint angle andaze se kabhi nahi.
- Occluded/hidden detail UNKNOWN hai, INFERRED bhi tab jab basis likha ho.
- Frequency/correlation ko proof mat kaho. Ek metric ko exact recreation ka saboot mat kaho.
- Synthetic voice ko synthetic kaho, clone nahi. Licence har engine/asset ki check karo — free download matlab unrestricted commercial nahi.

## Failure Conditions (ye hon to module FAIL)
- Chehra shot 3 mein badal gaya
- Kapra colour drift
- Carried object haath badal gaya bina hand-off
- Stain gayab ho gaya
- Evidence tier missing kisi finding par.
- Score bina measurement ke diya gaya.

## Strict 0–10 Scoring Rubric
- **10:** Har checklist item measured evidence ke saath match, koi defect nahi. (Auto-award kabhi nahi — 10 sirf full measurement par.)
- **8–9:** Minor farq jo viewer ko nazar na aye, sab documented. Final ja sakta hai.
- **5–7:** Visible farq hai. Final se pehle surgical repair lazmi, ya Faizan ko defect saaf batao.
- **0–4:** Module ka asal kaam hi miss/invented hai. Dobara analysis, final mana hai.
- **Rule:** Score 8 se kam = repair loop: defect locate karo, sirf affected shot fix karo, re-render affected hissa, dobara score. Poori video dobara banana last option hai.

## Record Format (har finding)
```json
{"module":"03_character_continuity.md","shot":1,"frame":0,"timestamp_ms":0,"finding":"","evidence":"OBSERVED|INFERRED|UNKNOWN","measured_value":"","reference_value":"","confidence":0.0,"severity":"critical|major|minor|none","fix":""}
```
