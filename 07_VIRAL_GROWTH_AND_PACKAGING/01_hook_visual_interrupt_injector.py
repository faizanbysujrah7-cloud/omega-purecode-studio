"""Inject 2.5s pattern interrupts into timeline JSON. Original content only."""
import json,argparse
def inject(tl,interval=2.5):
    dur=float(tl.get("duration",0)); events=[]; t=interval; kinds=["zoom_punch","camera_shake_subtle","kinetic_popup","beat_transition"]; i=0
    while t<dur:
        events.append({"time":round(t,3),"type":kinds[i%len(kinds)],"duration":0.35,"evidence":"INFERRED"}); t+=interval; i+=1
    tl["pattern_interrupts"]=events; return tl
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("timeline"); p.add_argument("-o","--out",default="timeline_interrupts.json"); a=p.parse_args()
    data=json.load(open(a.timeline)); json.dump(inject(data),open(a.out,"w"),indent=2); print(a.out)
