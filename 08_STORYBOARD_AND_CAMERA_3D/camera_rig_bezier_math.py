"""Deterministic camera trajectories, cubic-bezier easing."""
import math,json,argparse
def bezier(t,p1=0.25,p2=0.75):
    return 3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3
def trajectory(kind="dolly",frames=90):
    pts=[]
    for i in range(frames):
        t=i/max(frames-1,1); e=bezier(t)
        if kind=="dolly": pos=[0,1.6,5-3*e]
        elif kind=="orbit": pos=[3*math.sin(e*math.pi),1.6,3*math.cos(e*math.pi)]
        elif kind=="crane": pos=[0,1+3*e,5]
        elif kind=="handheld": pos=[0.02*math.sin(i*0.7),1.6+0.02*math.cos(i*0.9),5]
        else: pos=[-2+4*e,1.6,5]
        pts.append({"frame":i,"t":round(t,4),"eased":round(e,4),"position":[round(x,4) for x in pos]})
    return {"kind":kind,"frames":pts,"compatible":["Blender","Three.js","Babylon.js","Remotion"]}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--kind",default="dolly"); p.add_argument("--frames",type=int,default=90); a=p.parse_args(); print(json.dumps(trajectory(a.kind,a.frames),indent=2))
