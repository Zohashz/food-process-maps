import json,sys,io,contextlib,os,matplotlib
matplotlib.use("Agg")
ROOT=__import__("pathlib").Path(os.environ.get("SOURCE_DIR","..")).resolve()
def run(repo,nb):
    os.chdir(ROOT/repo); sys.path.insert(0,str(ROOT/repo)); g={"display":lambda *a:None}
    cells=[''.join(c['source']) for c in json.load(open(nb))['cells'] if c['cell_type']=='code']
    for i,c in enumerate(cells):
        if any(k in c for k in ("cross_validate","RandomizedSearch","TimeSeriesSplit(")) and "import" not in c: break
        try:
            with contextlib.redirect_stdout(io.StringIO()): exec("\n".join(l for l in c.split("\n") if not l.startswith(("%","!"))),g)
        except Exception as e: print("stop",i,type(e).__name__,e); break
    os.chdir(ROOT); return g
