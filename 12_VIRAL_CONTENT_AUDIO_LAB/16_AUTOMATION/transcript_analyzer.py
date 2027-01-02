import sys,json,re,pathlib
def analyze(p):
 t=pathlib.Path(p).read_text(errors="ignore"); w=t.split(); s=[x for x in re.split(r"[.!?]",t) if x.strip()]
 return {"file":str(p),"words":len(w),"sentences":len(s),"hook_first_sentence":s[0].strip()[:200] if s else "","questions":t.count("?"),"avg_sentence_words":round(len(w)/max(1,len(s)),1)}
if __name__=="__main__": print(json.dumps([analyze(p) for p in sys.argv[1:]],indent=2))
