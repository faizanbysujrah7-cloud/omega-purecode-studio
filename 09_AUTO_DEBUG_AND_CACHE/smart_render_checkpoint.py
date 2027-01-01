"""Shot-level SHA-256 checkpoint cache."""
import hashlib,json,pathlib,argparse
def sha(path): return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()
class Checkpoint:
    def __init__(self,path="checkpoint.json"): self.path=pathlib.Path(path); self.data=json.loads(self.path.read_text()) if self.path.exists() else {}
    def done(self,shot,file): self.data[shot]={"file":file,"sha256":sha(file)}; self.path.write_text(json.dumps(self.data,indent=2))
    def is_done(self,shot):
        e=self.data.get(shot); return bool(e and pathlib.Path(e["file"]).exists() and sha(e["file"])==e["sha256"])
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("shot"); p.add_argument("file"); a=p.parse_args(); c=Checkpoint(); c.done(a.shot,a.file); print(c.is_done(a.shot))
