#!/usr/bin/env python3
"""Gate 1 intake: SHA-256 manifest + capability report. Stdlib only."""
import argparse, csv, hashlib, importlib.util, json, pathlib, platform, shutil, subprocess
def sha(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1<<20),b""): h.update(b)
 return h.hexdigest()
def probe(p):
 if not shutil.which("ffprobe"): return {"status":"UNVERIFIED","reason":"ffprobe missing"}
 r=subprocess.run(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",str(p)],capture_output=True,text=True)
 return json.loads(r.stdout) if r.returncode==0 else {"status":"FAIL","reason":r.stderr[:300]}
def main():
 a=argparse.ArgumentParser(); a.add_argument("--input",default="01_INPUT_REFERENCES"); a.add_argument("--out",default="outputs/gate1"); args=a.parse_args()
 inp,out=pathlib.Path(args.input),pathlib.Path(args.out); out.mkdir(parents=True,exist_ok=True)
 rows=[{"file":str(p),"bytes":p.stat().st_size,"sha256":sha(p),"probe":probe(p) if p.suffix.lower() in {".mp4",".mov",".mp3",".wav",".m4a"} else "n/a"} for p in sorted(x for x in inp.rglob("*") if x.is_file() and x.name!=".gitkeep")]
 with open(out/"MASTER_FILE_MANIFEST.csv","w",newline="") as f:
  wr=csv.DictWriter(f,fieldnames=["file","bytes","sha256"]); wr.writeheader()
  for r in rows: wr.writerow({k:r[k] for k in wr.fieldnames})
 caps={c:bool(shutil.which(c)) for c in ["ffmpeg","ffprobe","node","blender","godot","piper","yt-dlp"]}
 caps.update({"py:"+m:bool(importlib.util.find_spec(m)) for m in ["PIL","cv2","librosa","faster_whisper","mediapipe"]})
 (out/"TOOL_CAPABILITY_REPORT.md").write_text("# Tool Capability Report\n\nOS: "+platform.platform()+"\n\n"+chr(10).join(f"- {k}: {'FOUND' if v else 'MISSING (optional)'}" for k,v in caps.items())+f"\n\nFiles: {len(rows)}\n")
 (out/"manifest.json").write_text(json.dumps(rows,indent=2)); print(f"Gate1: {len(rows)} files -> {out}")
if __name__=="__main__": main()
