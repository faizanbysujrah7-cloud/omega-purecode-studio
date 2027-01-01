#!/usr/bin/env python3
"""Video xray: ffprobe + optional engines. Missing => UNVERIFIED, never invented landmarks."""
import argparse, importlib.util, json, pathlib, shutil, subprocess
def main():
 a=argparse.ArgumentParser(); a.add_argument("video"); a.add_argument("--out",default="outputs/video_xray.json"); args=a.parse_args()
 p=pathlib.Path(args.video)
 r={"file":str(p),"exists":p.exists(),"optional_engines":{m:bool(importlib.util.find_spec(m)) for m in ["scenedetect","cv2","mediapipe","paddleocr","colorthief"]},"biometrics":{"eyelid_blink_ms":"UNVERIFIED","face_mesh_468":"UNVERIFIED","hand_joints_21":"UNVERIFIED","gait":"UNVERIFIED"}}
 if p.exists() and shutil.which("ffprobe"):
  x=subprocess.run(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",str(p)],capture_output=True,text=True)
  r["ffprobe"]=json.loads(x.stdout) if x.returncode==0 else {"status":"FAIL"}
 out=pathlib.Path(args.out); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(r,indent=2)); print(out)
if __name__=="__main__": main()
