"""Storyboard contact sheet PNG from shots JSON."""
import argparse,json
def render(shots,out="STORYBOARD_SHEET.png",cols=3):
    from PIL import Image,ImageDraw
    rows=(len(shots)+cols-1)//cols; W,H=cols*360,rows*480
    im=Image.new("RGB",(W,H),(245,245,245)); d=ImageDraw.Draw(im)
    for i,s in enumerate(shots):
        x,y=(i%cols)*360,(i//cols)*480
        d.rectangle([x+10,y+10,x+350,y+330],outline=(0,0,0),width=3)
        d.text((x+20,y+345),f"Shot {s.get('id',i+1)} {s.get('duration','?')}s {s.get('camera','')}"[:48],fill=(0,0,0))
        d.text((x+20,y+380),str(s.get('voiceover',''))[:90],fill=(60,60,60))
    im.save(out); return out
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("shots"); p.add_argument("-o","--out",default="STORYBOARD_SHEET.png"); a=p.parse_args(); print(render(json.load(open(a.shots)),a.out))
