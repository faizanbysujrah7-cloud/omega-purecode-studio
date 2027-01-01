#!/usr/bin/env python3
"""FFmpeg loudness master -14 LUFS / -1 dBTP target."""
import argparse, pathlib, shutil, subprocess, sys
def main():
 a=argparse.ArgumentParser(); a.add_argument("input"); a.add_argument("--out",default="outputs/FINAL_AUDIO_MASTER.wav"); args=a.parse_args()
 if not shutil.which("ffmpeg"): print("FAIL: ffmpeg missing"); sys.exit(2)
 out=pathlib.Path(args.out); out.parent.mkdir(parents=True,exist_ok=True)
 subprocess.run(["ffmpeg","-y","-i",args.input,"-af","loudnorm=I=-14:TP=-1:LRA=11",str(out)],check=True,capture_output=True,text=True); print(out)
if __name__=="__main__": main()
