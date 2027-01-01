#!/usr/bin/env python3
"""Gate 3 dashboard + optional 540x960 proxy. Halts for APPROVE."""
import argparse, html, pathlib, shutil, subprocess
def main():
 a=argparse.ArgumentParser(); a.add_argument("--video",default=""); a.add_argument("--out",default="outputs/preview"); args=a.parse_args()
 out=pathlib.Path(args.out); out.mkdir(parents=True,exist_ok=True); proxy=""
 if args.video and pathlib.Path(args.video).exists() and shutil.which("ffmpeg"):
  proxy=str(out/"proxy_540x960.mp4")
  subprocess.run(["ffmpeg","-y","-i",args.video,"-vf","scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2","-c:a","aac",proxy],check=True,capture_output=True)
 (out/"PREVIEW_DASHBOARD.html").write_text(f"<!doctype html><title>OMEGA Preview Gate</title><h1>Gate 3 Preview</h1><p>Proxy: {html.escape(proxy or 'UNVERIFIED')}</p><p><b>STOP:</b> final only after APPROVE.</p>")
 print(out/"PREVIEW_DASHBOARD.html")
if __name__=="__main__": main()
