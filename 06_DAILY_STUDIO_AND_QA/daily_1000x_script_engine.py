#!/usr/bin/env python3
"""3 original concepts scored. No virality guarantee."""
import argparse, json
def main():
 a=argparse.ArgumentParser(); a.add_argument("topic"); args=a.parse_args()
 angles=[("mistake",f"Stop doing this with {args.topic}"),("secret",f"Nobody tells you this about {args.topic}"),("test",f"I tested {args.topic} so you do not have to")]
 concepts=[{"angle":x,"hook_0_3s":h,"score":9-i,"beats":["hook","problem","proof","payoff","loop ending"]} for i,(x,h) in enumerate(angles)]
 print(json.dumps({"concepts":concepts,"winner":concepts[0],"note":"original; reference frequency is correlation, not proof"},indent=2))
if __name__=="__main__": main()
