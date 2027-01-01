#!/usr/bin/env python3
"""Audio DNA: loudnorm + optional Demucs/whisper/librosa. Missing => UNVERIFIED."""
import argparse, importlib.util, json, pathlib, re, shutil, subprocess
def main():
 a=argparse.ArgumentParser(); a.add_argument("audio"); a.add_argument("--out",default="outputs/audio_dna.json"); args=a.parse_args()
 p=pathlib.Path(args.audio)
 r={"file":str(p),"exists":p.exists(),"optional":{m:bool(importlib.util.find_spec(m)) for m in ["demucs","faster_whisper","librosa"]},"demucs_stems":"UNVERIFIED","word_timestamps":"UNVERIFIED","bands_7":"UNVERIFIED"}
 if p.exists() and shutil.which("ffmpeg"):
  x=subprocess.run(["ffmpeg","-i",str(p),"-af","loudnorm=print_format=json","-f","null","-"],capture_output=True,text=True)
  m=re.search(r"\{[^{}]*input_i[^{}]*\}",x.stderr,re.S)
  if m:
   try: r["loudnorm"]=json.loads(m.group(0))
   except Exception: r["loudnorm"]="UNVERIFIED"
 out=pathlib.Path(args.out); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(r,indent=2)); print(out)
if __name__=="__main__": main()
