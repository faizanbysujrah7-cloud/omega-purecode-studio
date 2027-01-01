#!/usr/bin/env python3
"""Route task to engines; check availability, never blind-install."""
import argparse, json, pathlib, shutil
def main():
 a=argparse.ArgumentParser(); a.add_argument("task"); a.add_argument("--routing",default="00_SCHEMAS_AND_LOCKS/48_engines_routing.json"); args=a.parse_args()
 data=json.loads(pathlib.Path(args.routing).read_text()); chosen=data["task_routing"].get(args.task,[])
 print(json.dumps({"task":args.task,"engines":chosen,"available_cli":{e:bool(shutil.which(e)) for e in chosen},"policy":data["policy"]},indent=2))
if __name__=="__main__": main()
