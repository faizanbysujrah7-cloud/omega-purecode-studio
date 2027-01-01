"""Platform export specs + clean metadata for OWN original video. No perceptual-uniqueness/dither duplicate bypass."""
import argparse,subprocess,json
SPECS={"tiktok":(1080,1920,30),"shorts":(1080,1920,30),"reels":(1080,1920,30)}
def export(src,platform,out):
    w,h,fps=SPECS[platform]
    cmd=["ffmpeg","-y","-i",src,"-vf",f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,fps={fps}","-map_metadata","-1","-c:v","libx264","-crf","18","-c:a","aac",out]
    subprocess.run(cmd,check=True); return {"platform":platform,"out":out,"size":[w,h],"fps":fps,"metadata":"cleaned_own_file"}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("src"); p.add_argument("platform",choices=SPECS); p.add_argument("out"); a=p.parse_args(); print(json.dumps(export(a.src,a.platform,a.out)))
