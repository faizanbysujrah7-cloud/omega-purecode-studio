# 12 Color Accuracy

**Purpose:** Measured RGB/hex palette, skin tone preservation, grade lock — andaze wala 'warm look' mana hai.

**Status honesty:** Is module ke checks AUTOMATED / ASSISTED / MANUAL mein se jo sach ho wahi likho. Measure kiye bagair PASS mana hai. 100% exact-clone ka dawa kabhi nahi — original content, reference style/structure se seekha hua.

## Inputs / Outputs
- Inputs: reference video frames (dense sampling micro-motion ke liye har frame, warna 0.25s), ffprobe metadata, transcript word timestamps, audio stems, pichle modules ke locks (CHAR_LOCK_ID / LOC_LOCK_ID / omega_locks.json).
- Outputs: is module ki findings JSON + markdown section, har finding par evidence tier (OBSERVED / INFERRED / UNKNOWN / [UNVERIFIED]), frame number, timestamp ms, confidence.
- Faizan rules har output par: voiceover-only narration, bare word-by-word captions sahi spelling, face frame edge se cut nahi, audio heavy gap-free, original — exact copy nahi.

## Forensic Extraction Rules
1. Pehle poori video bina roke dekho, phir shot-by-shot. 2. Har measurement ka source likho (frame number / tool / manual). 3. Measured aur estimated alag rakho. 4. Jo nahi dikha UNKNOWN — invent karna sab se bari galti hai. 5. Dense frame sampling jab micro-movement ho. 6. Apni bani video mein wohi point dobara measure karo, sirf dekh kar PASS nahi.

## Checklist — Palette Extraction

- [ ] **Dominant colours hex + frame + coords**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Accent colours**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Skin tone hex range**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Background palette**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Wardrobe palette**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Text/caption colours**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Palette per shot**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Palette change tracking**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Grade Characteristics

- [ ] **Warm/cool balance**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Saturation level**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Contrast curve impression**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Highlight tint**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Shadow tint**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Film grain amount**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Bloom/glow**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Vignette strength**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Checklist — Colour Continuity

- [ ] **Same object colour across shots**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **White balance consistency**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Grade lock file**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **LUT impression jab measurable**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Colour drift detection**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Platform compression colour shift note**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Thumbnail colour match**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.
- [ ] **Caption keyword colour rule**
  - Measure: reference mein frame/time ke saath record karo; tool output ho to value + confidence, warna manual observation tag OBSERVED/INFERRED.
  - Verify: apni video ke same shot mein dobara measure karo; farq ho to severity (critical/major/minor) + ek surgical fix, phir re-check.

## Pure-Code Implementation Directives
- Engines: OpenCV histogram + colour sampling; FFmpeg eq/colorbalance grade match; .cube LUT jab extract ho.
- Zero mandatory paid API. Heavy engine install se pehle size/hardware batao aur approval lo. GPU na ho to CPU/headless fallback use karo aur render time estimate pehle do.
- Har generated asset traceable: kis lock/seed/settings se bana, record karo. Silent overwrite mana hai — naya version, purana preserved.

## Anti-Hallucination Guardrails
- Timestamp, font, hex, focal length, joint angle andaze se kabhi nahi.
- Occluded/hidden detail UNKNOWN hai, INFERRED bhi tab jab basis likha ho.
- Frequency/correlation ko proof mat kaho. Ek metric ko exact recreation ka saboot mat kaho.
- Synthetic voice ko synthetic kaho, clone nahi. Licence har engine/asset ki check karo — free download matlab unrestricted commercial nahi.

## Failure Conditions (ye hon to module FAIL)
- Hex invent kiya
- Skin tone badal gaya
- Saturation reference se zyada
- Grade shot to shot drift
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
{"module":"12_color_accuracy.md","shot":1,"frame":0,"timestamp_ms":0,"finding":"","evidence":"OBSERVED|INFERRED|UNKNOWN","measured_value":"","reference_value":"","confidence":0.0,"severity":"critical|major|minor|none","fix":""}
```
