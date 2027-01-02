#!/usr/bin/env python3
"""Export QC via ffprobe if available; honest NOT TESTED otherwise."""
import argparse, json, shutil, subprocess, pathlib
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("media"); a=ap.parse_args(); p=pathlib.Path(a.media)
    print("exists",p.exists(),"size",p.stat().st_size if p.exists() else 0)
    if not shutil.which("ffprobe"): print("ffprobe NOT TESTED (not installed)"); return
    r=subprocess.run(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",str(p)],capture_output=True,text=True)
    d=json.loads(r.stdout or "{}"); print("streams",[(s.get("codec_type"),s.get("width"),s.get("height")) for s in d.get("streams",[])]); print("duration",d.get("format",{}).get("duration"))
if __name__=="__main__": main()
