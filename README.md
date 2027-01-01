<p align="center"><img src="logo.png" alt="OMEGA logo" width="240"></p>

# OMEGA-PRIME 
  Pure-Code Studio

Autonomous video intelligence, reverse-engineering, pure-code production and forensic QA — local-first, zero mandatory paid APIs, evidence-based, gated.

## Non-negotiable laws
1. **Evidence:** every finding is OBSERVED / INFERRED / UNKNOWN / [UNVERIFIED]. Never invent timestamps, fonts, colours, geometry or measurements.
2. **Original, not exact copy:** learn structure/style/pacing; script and visuals are new. No flip/grain/hash duplicate-bypass.
3. **Zero mandatory paid API:** Veo/Sora/Runway/Seedance/Kling/Wan/Midjourney/ElevenLabs are never required. Optional exports must be labelled optional.
4. **Voiceover-only default:** no dialogue/lip movement unless the owner explicitly orders a same-audio remake. Synthetic voice is labelled synthetic.
5. **Gates:** Gate 1 intake+capability -> Gate 2 forensic blueprint -> Gate 3 preview dashboard+540x960 proxy -> explicit APPROVE -> Gate 4 final+QA. Never skip Gate 3.
6. **No fake PASS:** statuses are PASS / FAIL / PARTIAL / NOT_APPLICABLE / UNVERIFIED / NOT_TESTED, each with evidence. A score <8/10 triggers repair or disclosed defect.
7. **No blind install:** check first; heavy engines install only with explicit approval after size/hardware/licence disclosure.
8. **Licence check:** free download != commercial use. Verify every engine/model/asset/font licence before monetized use.
9. **Counts exact:** requested count is final; shortfall is reported truthfully, never padded.
10. **Self-QC:** inspect rendered frames, caption spelling, framing and audio levels before delivery.

## Sub-millimeter micro-movement & anatomy analytics
- **Eyes/eyelids:** frame+ms eyelid closure starts, closure velocity curve, full-close hold ms, reopening curve, pupil saccade direction/amplitude, gaze target, corneal catchlight angle. Blink is measured, never assumed from a still.
- **Face (FACS):** brow inner/outer raise, eyelid tighten, cheek raise, lip corner pull/depress, jaw drop, phoneme mouth shapes, teeth alignment/gaps/enamel shade, iris colour, pores/moles only when resolvable.
- **Hands:** 21 joints per hand; shoulder->elbow->wrist->finger-spread lift chain; grip contact points (cup/phone/handle), finger-by-finger curl/release, zero fused/extra/clipping fingers.
- **Gait/body:** heel-strike frame, stance/swing, weight shift + centre of mass, knee/ankle angles, toe-off, Z=0 floor contact, zero foot slide/float, cloth folds, hair inertia follow-through.
- **7-stage action:** (1) anticipation/initiation (2) limb/object trajectory (3) pre-contact adjustment (4) exact-frame contact (5) actuation/manipulation (6) follow-through (7) settle/idle. Every stage: start/end frame, peak velocity, easing curve, evidence tag.
- Landmark tools (MediaPipe/CoTracker) are optional-heavy: when absent, status is UNVERIFIED, not invented coordinates.

## 4-Gate workflow
| Gate | Input | Output | Stop rule |
|---|---|---|---|
| 1 Intake | TR01-TR20 transcripts, VD01-VD10 videos, AU01-AU05 audios | SHA-256 manifest, capability report | missing/corrupt files reported |
| 2 Forensics | Gate 1 outputs | blueprint JSON, 25-doc niche bible, locks | unverified items tagged |
| 3 Preview | blueprint | PREVIEW_DASHBOARD.html + 540x960 proxy | **stop until owner says APPROVE** |
| 4 Final | approval | 1080x1920 master, QA report, repair ledger | defects <8 repaired or disclosed |

## 48-engine matrix (routing, not blind install)
| # | Engine | Source | Category | Use | Profile |
|---|---|---|---|---|---|
| 1 | rea-video | JuneYaooo/rea-video | vision | shot breakdown blueprint | optional |
| 2 | capsule-cinema | JuneYaooo/capsule-cinema | vision | style recipe template | optional |
| 3 | pyscenedetect | Breakthrough/PySceneDetect | vision | scene/shot cuts | optional |
| 4 | ask-anything | OpenGVLab/Ask-Anything | vision | video QA | optional-heavy |
| 5 | co-tracker | facebookresearch/co-tracker | vision | pixel/camera trajectory | optional-heavy |
| 6 | mediapipe | google-ai-edge/mediapipe | vision | face/hand/pose landmarks | optional |
| 7 | opencv | opencv/opencv | vision | frames/motion/color | optional |
| 8 | paddleocr | PaddlePaddle/PaddleOCR | vision | on-screen text boxes | optional-heavy |
| 9 | colorthief | lokesh/color-thief | vision | palette extraction | optional |
| 10 | blender-mcp | Blender MCP | 3d | Blender scene control | optional-heavy |
| 11 | blender-skills | Blender Skills | 3d | Blender agent skills | optional |
| 12 | threejs | mrdoob/three.js | 3d | WebGL scenes | optional |
| 13 | react-three-fiber | pmndrs/react-three-fiber | 3d | React 3D | optional |
| 14 | babylonjs | BabylonJS/Babylon.js | 3d | Web 3D engine | optional |
| 15 | playcanvas | playcanvas/engine | 3d | Web 3D engine | optional |
| 16 | godot | godotengine/godot | 3d | game/3D engine | optional-heavy |
| 17 | rapier | dimforge/rapier | physics | physics simulation | optional |
| 18 | theatrejs | theatre-js/theatre | motion | animation editor | optional |
| 19 | postprocessing | pmndrs/postprocessing | 3d | WebGL effects | optional |
| 20 | lygia | patriciogonzalezvivo/lygia | 3d | shaders | optional |
| 21 | remotion | remotion-dev/remotion | 2d | React video render | optional |
| 22 | remotion-skills | Remotion Skills | 2d | Remotion agent skills | optional |
| 23 | pixijs | pixijs/pixijs | 2d | 2D WebGL | optional |
| 24 | animejs | juliangarnier/anime | 2d | animation | optional |
| 25 | motion-react | motiondivision/motion | 2d | React motion | optional |
| 26 | lottie-web | airbnb/lottie-web | 2d | Lottie playback | optional |
| 27 | lottie-skill | Lottie Skill | 2d | Lottie agent skill | optional |
| 28 | konva | konvajs/konva | 2d | canvas 2D | optional |
| 29 | p5js | processing/p5.js | 2d | creative coding | optional |
| 30 | manim | ManimCommunity/manim | 2d | diagram animation | optional |
| 31 | hyperframes | Hyperframes | 2d | motion graphics | optional-unverified |
| 32 | opentoonz | opentoonz/opentoonz | cartoon | 2D animation | optional-heavy |
| 33 | synfig | synfig/synfig | cartoon | vector animation | optional-heavy |
| 34 | pencil2d | pencil2d/pencil | cartoon | hand-drawn 2D | optional |
| 35 | ffmpeg | FFmpeg/FFmpeg | video | encode/mix/QA | core |
| 36 | moviepy | Zulko/moviepy | video | Python editing | optional |
| 37 | natron | NatronGitHub/Natron | vfx | compositing | optional-heavy |
| 38 | shotcut | mltframework/shotcut | nle | editing | optional-heavy |
| 39 | kdenlive | KDE/kdenlive | nle | editing | optional-heavy |
| 40 | olive | olive-editor/olive | nle | editing | optional-heavy |
| 41 | demucs | facebookresearch/demucs | audio | stem separation | optional-heavy |
| 42 | whisper-cpp | ggml-org/whisper.cpp | audio | offline transcription | optional |
| 43 | faster-whisper | SYSTRAN/faster-whisper | audio | word timestamps | optional |
| 44 | piper | OHF-Voice/piper1-gpl | audio | offline TTS | optional |
| 45 | tonejs | Tonejs/Tone.js | audio | procedural Foley | optional |
| 46 | librosa | librosa/librosa | audio | beat/spectrum analysis | optional |
| 47 | yt-dlp | yt-dlp/yt-dlp | intake | own/licensed media intake only | optional |
| 48 | pillow | python-pillow/Pillow | image | frames/captions/covers | core |

Note: the supplied list names 47 distinct engines; Pillow (core frame/caption engine actually used by the demo pipeline) is encoded as #48 so the count is truthful. Verify each licence before commercial use; several are heavy/GPU-preferred.

## Quick start (light core)
```bash
python3 02_FORENSIC_PIPELINE/01_intake_sha256_manifest.py --help
python3 -m pytest tests/test_omega_integrity.py -q   # or: python3 tests/test_omega_integrity.py
./install_all_engines.sh --check        # check only, installs nothing
```
## Repository map
Group 1 controllers/installers/CI - Group 2 schemas+routing - Group 3 twenty audit modules - Group 4 ten pipeline skills - Group 5 runnable pipeline/render/audio/preview/QA code + tests. Exact numbered tree: 56 items (59 files, because item 6 is two manifests and item 43 is three .gitkeep files).
## Honest limits
Structure and light pipeline are verified by tests. Heavy engines are routed/documented, not bundled or claimed installed. Exact pixel clone of real people/AI art is not promised; style/pacing/template reconstruction is the goal.


## v6.0 screenshot-tree compatibility
Added: `45_engines_routing.json`, `02_FORENSIC_ANALYZERS/`, `03_PURECODE_RENDER_ENGINES/` (4 subfolders), `04_ZERO_API_AUDIO_STUDIO/`. Canonical 48-engine routing and original folders retained.

## Modules 07-10
- `07_VIRAL_GROWTH_AND_PACKAGING/` pattern interrupts, covers, platform export (own original, clean metadata; no duplicate-bypass dither)
- `08_STORYBOARD_AND_CAMERA_3D/` storyboard sheet, camera bezier math
- `09_AUTO_DEBUG_AND_CACHE/` shot checkpoint cache, syntax healer diagnostics
- `10_PROCEDURAL_ASSET_VAULT/` procedural PBR, room/hand/head guides

## 11_WORLD_CLASS_INTELLIGENCE (v8)
Master system prompt layer: project control manifest, forensic report templates, cross-reference evidence matrix, niche/visual/audio bibles, scene spec, QC framework + defect ledger, Phase 0-10 gated workflow, evidence law (DIRECT EVIDENCE / INFERENCE / UNKNOWN / NOT TESTED). Tools: asset_manifest, evidence_matrix, qc_audit, phase_gate. UNVERIFIED until run; preview APPROVE gate applies.

- `12_VIRAL_CONTENT_AUDIO_LAB/` 20 transcripts + 5 audios, hook/topic/script/SFX/audio QC, no viral guarantee.
