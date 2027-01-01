"""Run render subprocess, capture stderr, syntax-check python. Diagnostics only, no silent overwrite."""
import subprocess,py_compile,json,argparse
def check_py(path):
    try: py_compile.compile(path,doraise=True); return {"file":path,"syntax":"PASS"}
    except Exception as e: return {"file":path,"syntax":"FAIL","error":str(e)}
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    return {"cmd":cmd,"returncode":r.returncode,"stdout_tail":r.stdout[-2000:],"stderr_tail":r.stderr[-4000:],"status":"PASS" if r.returncode==0 else "FAIL"}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("file"); a=p.parse_args(); print(json.dumps(check_py(a.file),indent=2))
