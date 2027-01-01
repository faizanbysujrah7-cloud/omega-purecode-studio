#!/usr/bin/env python3
"""Offline Piper adapter. Missing piper/model => UNVERIFIED, no fake voice."""
import argparse, pathlib, shutil, subprocess, sys
def main():
 a=argparse.ArgumentParser(); a.add_argument("--text",required=True); a.add_argument("--model",required=True); a.add_argument("--out",default="outputs/voice.wav"); a.add_argument("--wpm",type=int,default=165); args=a.parse_args()
 if not shutil.which("piper") or not pathlib.Path(args.model).exists():
  print("UNVERIFIED: piper binary or model missing; synthetic voice must be labelled."); sys.exit(2)
 out=pathlib.Path(args.out); out.parent.mkdir(parents=True,exist_ok=True)
 subprocess.run(["piper","--model",args.model,"--output_file",str(out)],input=args.text,text=True,check=True); print(out)
if __name__=="__main__": main()
