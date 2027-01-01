#!/usr/bin/env python3
"""Fuse JSON outputs into OMEGA_MASTER_BLUEPRINT.json."""
import argparse, json, pathlib
def main():
 a=argparse.ArgumentParser(); a.add_argument("--inputs",nargs="*",default=[]); a.add_argument("--out",default="outputs/OMEGA_MASTER_BLUEPRINT.json"); args=a.parse_args()
 bp={"evidence_law":["OBSERVED","INFERRED","UNKNOWN","[UNVERIFIED]"],"gates":["intake","forensics","preview_approve","final_qa"],"sources":{}}
 for f in args.inputs:
  p=pathlib.Path(f); bp["sources"][str(p)]=json.loads(p.read_text()) if p.exists() and p.suffix==".json" else {"status":"UNVERIFIED"}
 out=pathlib.Path(args.out); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(bp,indent=2)); print(out)
if __name__=="__main__": main()
