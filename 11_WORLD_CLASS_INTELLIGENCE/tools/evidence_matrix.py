#!/usr/bin/env python3
"""Validate evidence matrix tags; reject untagged/invented findings."""
import argparse, csv, pathlib, sys
TAGS={"DIRECT EVIDENCE","OBSERVED PATTERN","TECHNICAL INFERENCE","HYPOTHESIS","UNKNOWN","NOT TESTED","CONFLICTING EVIDENCE"}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("csv"); a=ap.parse_args()
    rows=list(csv.DictReader(open(a.csv))); bad=[r for r in rows if r.get("tag","").strip() not in TAGS]
    print(f"rows={len(rows)} invalid_tag={len(bad)}")
    sys.exit(1 if bad else 0)
if __name__=="__main__": main()
