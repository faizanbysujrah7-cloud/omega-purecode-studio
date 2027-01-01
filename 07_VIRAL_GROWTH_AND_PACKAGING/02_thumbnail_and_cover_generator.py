"""Pillow covers 1080x1920 + 1280x720, safe-zone text. No clickbait guarantee."""
import argparse
def make(title,out_prefix="cover"):
    from PIL import Image,ImageDraw
    outs=[]
    for name,size in [("vertical",(1080,1920)),("wide",(1280,720))]:
        im=Image.new("RGB",size,(18,18,28)); d=ImageDraw.Draw(im)
        d.rectangle([40,40,size[0]-40,size[1]-40],outline=(255,200,0),width=8)
        d.text((80,size[1]//2),title[:60],fill=(255,255,255))
        path=f"{out_prefix}_{name}.png"; im.save(path); outs.append(path)
    return outs
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("title"); p.add_argument("--out",default="cover"); a=p.parse_args(); print(make(a.title,a.out))
