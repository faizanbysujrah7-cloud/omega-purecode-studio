#!/usr/bin/env python3
"""Transcript DNA + 25-doc niche bible. Stdlib only."""
import argparse, json, pathlib, re
BIBLE=["01_NICHE_IDENTITY","02_AUDIENCE","03_TOPICS","04_HOOKS","05_CURIOSITY_LOOPS","06_SCRIPT_STRUCTURE","07_PACING","08_SENTENCE_STYLE","09_EMOTIONAL_ARC","10_CLAIMS_EVIDENCE","11_VISUAL_STYLE","12_CAMERA_GRAMMAR","13_EDITING_RHYTHM","14_TYPOGRAPHY","15_AUDIO_STYLE","16_VOICE_DELIVERY","17_SFX","18_MUSIC","19_ENDINGS","20_CTA","21_REPEATED_PATTERNS","22_GAPS","23_DAILY_IDEAS","24_QA_RULES","25_REFERENCE_EVIDENCE_INDEX"]
def main():
 a=argparse.ArgumentParser(); a.add_argument("--input",default="01_INPUT_REFERENCES/transcripts"); a.add_argument("--out",default="outputs/niche_bible"); args=a.parse_args()
 inp,out=pathlib.Path(args.input),pathlib.Path(args.out); out.mkdir(parents=True,exist_ok=True)
 files=sorted(inp.glob("*.txt")); stats=[]
 for p in files:
  t=p.read_text(errors="ignore"); words=re.findall(r"\S+",t); sents=[s for s in re.split(r"[.!?]+",t) if s.strip()]
  stats.append({"file":p.name,"words":len(words),"sentences":len(sents),"avg_sentence_words":round(len(words)/max(1,len(sents)),2),"questions":t.count("?"),"hook_first_15_words":" ".join(words[:15])})
 (out/"transcript_dna.json").write_text(json.dumps(stats,indent=2))
 for name in BIBLE:
  (out/f"{name}.md").write_text(f"# {name.replace('_',' ')}\n\nEvidence: {len(files)} transcripts measured; interpretations stay [UNVERIFIED] until checked.\n\n"+chr(10).join(f"- {s['file']}: {s['words']} words, hook: {s['hook_first_15_words']}" for s in stats)+"\n")
 print(f"Bible: {len(BIBLE)} docs from {len(files)} transcripts -> {out}")
if __name__=="__main__": main()
