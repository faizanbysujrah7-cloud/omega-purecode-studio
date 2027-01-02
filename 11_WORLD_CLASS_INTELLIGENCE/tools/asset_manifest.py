#!/usr/bin/env python3
"""Phase 0/1: inventory a source folder -> MASTER_ASSET_MANIFEST.csv + integrity report. Stdlib only."""
import argparse, csv, hashlib, pathlib, mimetypes
PREFIX={".pdf":"PDF",".mp4":"VIDEO",".mov":"VIDEO",".mkv":"VIDEO",".mp3":"AUDIO",".wav":"AUDIO",".m4a":"AUDIO",".png":"IMAGE",".jpg":"IMAGE",".jpeg":"IMAGE",".txt":"TRANSCRIPT",".md":"TRANSCRIPT",".csv":"DATASET",".json":"DATASET"}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("source"); ap.add_argument("--out",default="00_PROJECT_CONTROL"); a=ap.parse_args()
    src=pathlib.Path(a.source); out=pathlib.Path(a.out); out.mkdir(parents=True,exist_ok=True)
    rows=[]; seen={}; counters={}
    for p in sorted(x for x in src.rglob("*") if x.is_file() and x.name!=".gitkeep"):
        h=hashlib.sha256(p.read_bytes()).hexdigest()
        kind=PREFIX.get(p.suffix.lower(),"DATASET"); counters[kind]=counters.get(kind,0)+1
        dup=seen.get(h,""); seen.setdefault(h,p.name)
        rows.append({"asset_id":f"{kind}-{counters[kind]:03d}","filename":p.name,"path":str(p),"extension":p.suffix,"mime":mimetypes.guess_type(p.name)[0] or "UNKNOWN","size_bytes":p.stat().st_size,"sha256":h,"duplicate_of":dup,"readability":"readable","analysis_status":"inventory-complete","tag":"DIRECT EVIDENCE"})
    with open(out/"MASTER_ASSET_MANIFEST.csv","w",newline="") as f:
        wtr=csv.DictWriter(f,fieldnames=list(rows[0]) if rows else ["asset_id"]); wtr.writeheader(); wtr.writerows(rows)
    (out/"FILE_INTEGRITY_REPORT.md").write_text(f"# File Integrity\nAssets: {len(rows)}\nDuplicates: {sum(1 for r in rows if r['duplicate_of'])}\nMissing/unreadable: none detected by hashing (content readability NOT TESTED).\n")
    print(f"assets={len(rows)} duplicates={sum(1 for r in rows if r['duplicate_of'])} manifest={out/'MASTER_ASSET_MANIFEST.csv'}")
if __name__=="__main__": main()
