"""Procedural PBR maps with Pillow (numpy optional). Zero downloads."""
import argparse,random
MATERIALS={"wood":(140,95,55),"brushed_metal":(170,175,180),"scratched_glass":(190,220,230),"fabric":(90,90,140),"stone":(120,120,115)}
def make(material="wood",size=512,out_prefix="pbr"):
    from PIL import Image
    base=MATERIALS[material]; rnd=random.Random(material)
    albedo=Image.new("RGB",(size,size),base); rough=Image.new("L",(size,size),180); normal=Image.new("RGB",(size,size),(128,128,255))
    for im in (albedo,rough):
        px=im.load()
        for y in range(size):
            for x in range(0,size,4):
                n=rnd.randint(-18,18)
                if im.mode=="RGB": px[x,y]=tuple(max(0,min(255,c+n)) for c in base)
                else: px[x,y]=max(0,min(255,180+n))
    outs=[]
    for name,im in [("albedo",albedo),("roughness",rough),("normal",normal)]:
        p=f"{out_prefix}_{material}_{name}.png"; im.save(p); outs.append(p)
    return outs
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("material",choices=MATERIALS); a=p.parse_args(); print(make(a.material))
