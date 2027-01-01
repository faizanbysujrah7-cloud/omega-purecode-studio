#!/usr/bin/env python3
"""20-module QA sheet. Unmeasured = NOT_TESTED, never PASS."""
import argparse, json, pathlib, shutil, subprocess
MODULES=["subject","appearance","character_continuity","action","environment","composition","camera_position","camera_movement","motion","lighting","material","color","temporal","editing","audio","visual_style","continuity","prompt_clarity","model_compatibility","overall_completeness"]
def main():
 a=argparse.ArgumentParser(); a.add_argument("video"); a.add_argument("--out",default="outputs/QA_REPORT.json"); args=a.parse_args()
 p=pathlib.Path(args.video); tech={"exists":p.exists()}
 if p.exists() and shutil.which("ffprobe"):
  r=subprocess.run(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",str(p)],capture_output=True,text=True)
  tech["ffprobe"]=json.loads(r.stdout) if r.returncode==0 else "FAIL"
 report={"technical":tech,"modules":{m:{"score":None,"status":"NOT_TESTED","repair":"measure first; <8 triggers repair"} for m in MODULES}}
 out=pathlib.Path(args.out); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(report,indent=2)); print(out)
if __name__=="__main__": main()
