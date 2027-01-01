# 11 Material Accuracy

**Purpose:** PBR material properties: roughness, metallic, transparency, subsurface — aur acoustic material identity SFX ke liye.

**Status honesty:** Is module ke checks AUTOMATED / ASSISTED / MANUAL mein se jo sach ho wahi likho. Measure kiye bagair PASS mana hai. 100% exact-clone ka dawa kabhi nahi — original content, reference style/structure se seekha hua.

## Inputs / Outputs
- Inputs: reference video frames (dense sampling micro-motion ke liye har frame, warna 0.25s), ffprobe metadata, transcript word timestamps, audio stems, pichle modules ke locks (CHAR_LOCK_ID / LOC_LOCK_ID / omega_locks.json).
- Outputs: is module ki findings JSON + markdown section, har finding par evidence tier (OBSERVED / INFERRED / UNKNOWN / [UNVERIFIED]), frame number, timestamp ms, confidence.
- Faizan rules har output par: voiceover-only narration, bare word-by-word captions sahi spelling, face frame edge se cut nahi, audio heavy gap-free, original — exact copy nahi.

## Forensic Extraction Rules
1. Pehle poori video bina roke dekho, phir shot-by-shot. 2. Har measurement ka source likho (frame number / tool / manual). 3. Measured aur estimated alag rakho. 4. Jo nahi dikha UNKNOWN — invent karna sab se bari galti hai. 5. Dense frame sampling jab micro-movement ho. 6. Apni bani video mein wohi point dobara measure karo, sirf dekh kar PASS nahi.

## Checklist — PBR Properties

- [ ] **Roughness (matte/glossy scale)**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Metallic vs dielectric**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **IOR refraction glass/water**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Transparency/opacity**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Subsurface scattering skin/wax**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Clearcoat jab ho**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Anisotropy brushed metal**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Emission screens/lights**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Material Identification

- [ ] **Wood type/grain**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Metal type impression**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Fabric type**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Plastic finish**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Ceramic glaze**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Paper texture**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Leather grain**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Stone/concrete texture**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Acoustic Identity

- [ ] **Material sound class (module 15 link)**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Hardness impression**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Hollow vs solid sound**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Surface friction sound**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Weight sound impression**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Temperature impression visual**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Wet vs dry surface**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Dirty vs clean surface**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Pure-Code Implementation Directives
- Engines: Blender Principled BSDF, Three.js MeshStandardMaterial measured values se.
- Zero mandatory paid API. Heavy engine install se pehle size/hardware batao aur approval lo. GPU na ho to CPU/headless fallback use karo aur render time estimate pehle do.
- Har generated asset traceable: kis lock/seed/settings se bana, record karo. Silent overwrite mana hai — naya version, purana preserved.

## Anti-Hallucination Guardrails
- Timestamp, font, hex, focal length, joint angle andaze se kabhi nahi.
- Occluded/hidden detail UNKNOWN hai, INFERRED bhi tab jab basis likha ho.
- Frequency/correlation ko proof mat kaho. Ek metric ko exact recreation ka saboot mat kaho.
- Synthetic voice ko synthetic kaho, clone nahi. Licence har engine/asset ki check karo — free download matlab unrestricted commercial nahi.

## Failure Conditions (ye hon to module FAIL)
- Glass ko plastic jaisa bana diya
- Skin subsurface miss, plastic face
- Metal roughness galat
- Material sound galat (lakdi par sheeshe ki awaz)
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
{"module":"11_material_accuracy.md","shot":1,"frame":0,"timestamp_ms":0,"finding":"","evidence":"OBSERVED|INFERRED|UNKNOWN","measured_value":"","reference_value":"","confidence":0.0,"severity":"critical|major|minor|none","fix":""}
```
