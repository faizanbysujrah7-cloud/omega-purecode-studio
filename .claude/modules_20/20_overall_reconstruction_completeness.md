# 20 Overall Reconstruction Completeness

**Purpose:** 100-point master audit, preview gate, pixel-diff, surgical repair loop — final acceptance.

**Status honesty:** Is module ke checks AUTOMATED / ASSISTED / MANUAL mein se jo sach ho wahi likho. Measure kiye bagair PASS mana hai. 100% exact-clone ka dawa kabhi nahi — original content, reference style/structure se seekha hua.

## Inputs / Outputs
- Inputs: reference video frames (dense sampling micro-motion ke liye har frame, warna 0.25s), ffprobe metadata, transcript word timestamps, audio stems, pichle modules ke locks (CHAR_LOCK_ID / LOC_LOCK_ID / omega_locks.json).
- Outputs: is module ki findings JSON + markdown section, har finding par evidence tier (OBSERVED / INFERRED / UNKNOWN / [UNVERIFIED]), frame number, timestamp ms, confidence.
- Faizan rules har output par: voiceover-only narration, bare word-by-word captions sahi spelling, face frame edge se cut nahi, audio heavy gap-free, original — exact copy nahi.

## Forensic Extraction Rules
1. Pehle poori video bina roke dekho, phir shot-by-shot. 2. Har measurement ka source likho (frame number / tool / manual). 3. Measured aur estimated alag rakho. 4. Jo nahi dikha UNKNOWN — invent karna sab se bari galti hai. 5. Dense frame sampling jab micro-movement ho. 6. Apni bani video mein wohi point dobara measure karo, sirf dekh kar PASS nahi.

## Checklist — 100-Point Audit Domains

- [ ] **Subject 5 points**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Appearance 5**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Continuity 5**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Action/movement 10**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Environment 5**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Composition 5**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Camera 10 (position+movement)**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Motion 5**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Lighting/material/colour 10**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Temporal/editing 10**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Audio 10**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Style 5**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Prompt clarity 5**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Compatibility 5**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Completeness 5**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Preview Gate

- [ ] **PREVIEW_DASHBOARD.html generate**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **540x960 proxy render**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Contact sheets shots ki**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Audio preview**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Defect summary**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Missing assets list**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **User APPROVE lazmi final se pehle**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Approval record save**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Comparison & Repair

- [ ] **Frame similarity metrics**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Shot boundary compare**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Colour distribution compare**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Motion trajectory compare**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Caption timing compare**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Audio event compare**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Single similarity score = proof nahi**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Surgical single-shot patch + re-QA**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Final Acceptance

- [ ] **Har module score >=8 ya defect disclosed**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Technical QA PASS (resolution/fps/codec)**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Loudness measured**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Captions spelling verified**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Face cut check**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Licences recorded**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Reports exported**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Original source kabhi silent overwrite nahi**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Pure-Code Implementation Directives
- Engines: QA auditor script + FFmpeg pixel-diff; preview gate dashboard builder.
- Zero mandatory paid API. Heavy engine install se pehle size/hardware batao aur approval lo. GPU na ho to CPU/headless fallback use karo aur render time estimate pehle do.
- Har generated asset traceable: kis lock/seed/settings se bana, record karo. Silent overwrite mana hai — naya version, purana preserved.

## Anti-Hallucination Guardrails
- Timestamp, font, hex, focal length, joint angle andaze se kabhi nahi.
- Occluded/hidden detail UNKNOWN hai, INFERRED bhi tab jab basis likha ho.
- Frequency/correlation ko proof mat kaho. Ek metric ko exact recreation ka saboot mat kaho.
- Synthetic voice ko synthetic kaho, clone nahi. Licence har engine/asset ki check karo — free download matlab unrestricted commercial nahi.

## Failure Conditions (ye hon to module FAIL)
- Preview skip karke final render
- Score auto 10/10 de diya
- Defect chhupaya
- Ek metric ko exact proof kaha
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
{"module":"20_overall_reconstruction_completeness.md","shot":1,"frame":0,"timestamp_ms":0,"finding":"","evidence":"OBSERVED|INFERRED|UNKNOWN","measured_value":"","reference_value":"","confidence":0.0,"severity":"critical|major|minor|none","fix":""}
```
