#!/usr/bin/env python3
"""Phase gate checker: refuses final render before preview APPROVE record."""
import argparse, pathlib, sys
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--register",default="00_PROJECT_CONTROL/APPROVAL_REGISTER.md"); a=ap.parse_args()
    t=pathlib.Path(a.register).read_text() if pathlib.Path(a.register).exists() else ""
    ok="APPROVE" in t and "pending" not in t.lower().split("approve")[0][-40:]
    print("gate3_approved",bool(ok)); sys.exit(0 if ok else 2)
if __name__=="__main__": main()
