import sys,json,subprocess
def probe(p):
 o=subprocess.run(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",p],capture_output=True,text=True)
 return json.loads(o.stdout or "{}")
if __name__=="__main__": print(json.dumps([probe(p) for p in sys.argv[1:]],indent=2)[:4000])
