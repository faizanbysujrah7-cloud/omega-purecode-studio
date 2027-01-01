"""Parametric room + hand/head proportion guides as JSON (Blender/Three.js ready)."""
import json,argparse
def room(w=4,d=5,h=2.8):
    return {"walls":[{"id":"back","size":[w,h]},{"id":"left","size":[d,h]}],"door":{"w":0.9,"h":2.1,"hinge":"left","handle":[0.82,1.05]},"window":{"w":1.2,"h":1.0,"sill":0.9},"ceiling_fan":{"blades":3,"radius":0.65,"z":h-0.3},"floor_z":0}
def hand_guide():
    fingers={"thumb":3,"index":3,"middle":3,"ring":3,"pinky":3}
    return {"fingers":fingers,"joints_per_hand":21,"rule":"5 fingers, no fused/extra/clipping"}
def head_guide(): return {"head_units_tall":7.5,"eye_line":0.5,"rule":"proportion guide only, not identity clone"}
if __name__=="__main__":
    print(json.dumps({"room":room(),"hand":hand_guide(),"head":head_guide()},indent=2))
