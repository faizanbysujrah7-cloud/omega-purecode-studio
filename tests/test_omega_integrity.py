"""Integrity: 56 numbered items = 59 files, JSON valid, 48 engines."""
import json, pathlib, py_compile
ROOT=pathlib.Path(__file__).resolve().parents[1]
EXPECTED=['README.md', 'CLAUDE.md', 'GEMINI.md', 'install_all_engines.sh', 'install_all_engines.ps1', 'pyproject.toml', 'package.json', '.github/workflows/ci_verify.yml', '00_SCHEMAS_AND_LOCKS/entity_inventory.schema.json', '00_SCHEMAS_AND_LOCKS/biometric_and_world_locks.schema.json', '00_SCHEMAS_AND_LOCKS/motion_and_timeline.schema.json', '00_SCHEMAS_AND_LOCKS/foley_event_ledger.schema.json', '00_SCHEMAS_AND_LOCKS/48_engines_routing.json', '.claude/modules_20/01_subject_accuracy.md', '.claude/modules_20/02_appearance_accuracy.md', '.claude/modules_20/03_character_continuity.md', '.claude/modules_20/04_action_accuracy.md', '.claude/modules_20/05_environment_accuracy.md', '.claude/modules_20/06_composition_accuracy.md', '.claude/modules_20/07_camera_position_accuracy.md', '.claude/modules_20/08_camera_movement_accuracy.md', '.claude/modules_20/09_motion_accuracy.md', '.claude/modules_20/10_lighting_accuracy.md', '.claude/modules_20/11_material_accuracy.md', '.claude/modules_20/12_color_accuracy.md', '.claude/modules_20/13_temporal_accuracy.md', '.claude/modules_20/14_editing_accuracy.md', '.claude/modules_20/15_audio_accuracy.md', '.claude/modules_20/16_visual_style_accuracy.md', '.claude/modules_20/17_continuity_instructions.md', '.claude/modules_20/18_prompt_clarity.md', '.claude/modules_20/19_model_compatibility.md', '.claude/modules_20/20_overall_reconstruction_completeness.md', '.claude/skills/01_intake_and_25doc_niche_bible.md', '.claude/skills/02_object_world_23cat_inventory.md', '.claude/skills/03_reverse_eng_316_steps.md', '.claude/skills/04_forensic_300_targets.md', '.claude/skills/05_biometric_eyelid_hand_gait.md', '.claude/skills/06_motion_zoom_screen_dna.md', '.claude/skills/07_physics_mechanics_kelvin.md', '.claude/skills/08_audio_demucs_foley_sfx.md', '.claude/skills/09_daily_1000x_script_engine.md', '.claude/skills/10_qa_18phase_and_preview_gate.md', '01_INPUT_REFERENCES/transcripts/.gitkeep', '01_INPUT_REFERENCES/videos/.gitkeep', '01_INPUT_REFERENCES/audios/.gitkeep', '02_FORENSIC_PIPELINE/01_intake_sha256_manifest.py', '02_FORENSIC_PIPELINE/02_transcript_20_dna_and_bible.py', '02_FORENSIC_PIPELINE/03_video_biometric_motion_xray.py', '02_FORENSIC_PIPELINE/04_audio_demucs_whisper_7band.py', '02_FORENSIC_PIPELINE/05_cross_media_master_compiler.py', '03_PURECODE_ENGINES/engine_dispatcher.py', '04_ZERO_API_AUDIO/piper_prosody_tts.py', '04_ZERO_API_AUDIO/tonejs_material_foley.js', '04_ZERO_API_AUDIO/ffmpeg_broadcast_master.py', '05_PREVIEW_GATE/build_preview_dashboard.py', '06_DAILY_STUDIO_AND_QA/daily_1000x_script_engine.py', '06_DAILY_STUDIO_AND_QA/qa_20module_perfection_auditor.py', 'tests/test_omega_integrity.py']
def test_exact_tree():
 assert len(EXPECTED)==59
 missing=[p for p in EXPECTED if not (ROOT/p).exists()]
 assert not missing, missing
def test_json_and_48():
 for p in ROOT.rglob("*.json"): json.loads(p.read_text())
 assert len(json.loads((ROOT/"00_SCHEMAS_AND_LOCKS/48_engines_routing.json").read_text())["engines"])==48
def test_detailed():
 for p in EXPECTED:
  if p.startswith(".claude/"): assert len((ROOT/p).read_text())>800, p
def test_py_compile():
 for p in ROOT.rglob("*.py"): py_compile.compile(str(p),doraise=True)
def test_no_fake():
 for n in ["README.md","CLAUDE.md","GEMINI.md"]:
  t=(ROOT/n).read_text().lower(); assert "unverified" in t and "approve" in t
if __name__=="__main__":
 for fn in [test_exact_tree,test_json_and_48,test_detailed,test_py_compile,test_no_fake]:
  fn(); print("PASS",fn.__name__)

def test_modules_07_10_exist_and_compile():
    import py_compile
    root = pathlib.Path(__file__).resolve().parents[1]
    expected = [
        "07_VIRAL_GROWTH_AND_PACKAGING/01_hook_visual_interrupt_injector.py",
        "07_VIRAL_GROWTH_AND_PACKAGING/02_thumbnail_and_cover_generator.py",
        "07_VIRAL_GROWTH_AND_PACKAGING/03_multi_platform_exporter.py",
        "08_STORYBOARD_AND_CAMERA_3D/storyboard_grid_renderer.py",
        "08_STORYBOARD_AND_CAMERA_3D/camera_rig_bezier_math.py",
        "09_AUTO_DEBUG_AND_CACHE/smart_render_checkpoint.py",
        "09_AUTO_DEBUG_AND_CACHE/auto_code_syntax_healer.py",
        "10_PROCEDURAL_ASSET_VAULT/procedural_pbr_materials.py",
        "10_PROCEDURAL_ASSET_VAULT/procedural_3d_rig_library.py",
    ]
    for rel in expected:
        p = root / rel
        assert p.exists(), rel
        py_compile.compile(str(p), doraise=True)

def test_world_class_intelligence():
    root = pathlib.Path(__file__).resolve().parents[1]
    base = root / "11_WORLD_CLASS_INTELLIGENCE"
    expected = ["README.md","00_PROJECT_CONTROL/MASTER_INSTRUCTIONS.md","00_PROJECT_CONTROL/PROJECT_MANIFEST.json",
      "02_INDIVIDUAL_FORENSIC_ANALYSIS/PDF_REPORT_TEMPLATE.md","02_INDIVIDUAL_FORENSIC_ANALYSIS/VIDEO_REPORT_TEMPLATE.md",
      "02_INDIVIDUAL_FORENSIC_ANALYSIS/AUDIO_REPORT_TEMPLATE.md","03_CROSS_REFERENCE_ANALYSIS/EVIDENCE_MATRIX.csv",
      "03_CROSS_REFERENCE_ANALYSIS/CONTRADICTION_REGISTER.md","04_NICHE_INTELLIGENCE_BIBLE/ORIGINALITY_RULES.md",
      "05_VISUAL_PRODUCTION_BIBLE/CINEMATOGRAPHY.md","07_AUDIO_INTELLIGENCE/AUDIO_SYNC_RULES.md",
      "10_SCENE_AND_SHOT_PLANNING/SCENE_SPEC_TEMPLATE.json","14_QUALITY_CONTROL/QC_FRAMEWORK.md",
      "tools/asset_manifest.py","tools/evidence_matrix.py","tools/qc_audit.py","tools/phase_gate.py"]
    for rel in expected:
        assert (base/rel).exists(), rel
    for rel in expected:
        if rel.endswith(".py"): py_compile.compile(str(base/rel), doraise=True)
        if rel.endswith(".json"): json.loads((base/rel).read_text())
    assert "DIRECT EVIDENCE" in (base/"README.md").read_text()


def test_viral_lab():
    base=ROOT/'12_VIRAL_CONTENT_AUDIO_LAB'
    assert (base/'16_AUTOMATION/transcript_analyzer.py').exists()
    assert (base/'16_AUTOMATION/audio_forensic.py').exists()
