import sys,pathlib
def ngrams(t,n=8):
 w=t.lower().split(); return {" ".join(w[i:i+n]) for i in range(len(w)-n+1)}
def check(new,refs):
 a=ngrams(pathlib.Path(new).read_text(errors="ignore")); hits=[]
 for r in refs: hits+=sorted(a & ngrams(pathlib.Path(r).read_text(errors="ignore")))
 return hits
if __name__=="__main__": print(check(sys.argv[1],sys.argv[2:]) or "no 8-word overlap")
