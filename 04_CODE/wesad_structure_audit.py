#!/usr/bin/env python3
"""WESAD Phase-2 structural audit (Gates B2-B5). Storage-safe: streams each
SX.pkl from the zip, one subject at a time, releasing memory between subjects."""
import zipfile, pickle, io, json, gc, time, re
import numpy as np
ZIP="/tmp/w.zip"
OUT="/tmp/wesad_subject_audit.jsonl"; FS=700.0
def stats(a):
    a=np.asarray(a); f=a.reshape(a.shape[0],-1) if a.ndim>1 else a.reshape(-1,1)
    o={"shape":list(a.shape),"dtype":str(a.dtype)}
    o["n_nan"]=int(np.isnan(f).sum()); o["n_inf"]=int(np.isinf(f).sum())
    fin=np.isfinite(f)
    o["min"]=float(np.nanmin(f)) if fin.any() else None
    o["max"]=float(np.nanmax(f)) if fin.any() else None
    o["n_flat_channels"]=int((np.nanstd(f,axis=0)<1e-9).sum())
    return o
def audit(zf,name):
    t=time.time()
    fh=zf.open(name)
    d=pickle.load(fh,encoding="latin1"); fh.close()
    r={"pkl":name,"subject_key":d.get("subject")}
    sig=d["signal"]; r["signal_groups"]=list(sig.keys())
    for g in ("chest","wrist"):
        gg=sig.get(g,{}); r[g+"_channels"]=list(gg.keys())
        r[g+"_detail"]={c:stats(gg[c]) for c in gg}
    lab=np.asarray(d["label"]).reshape(-1)
    r["label_shape"]=list(lab.shape); r["label_dtype"]=str(lab.dtype)
    u,c=np.unique(lab,return_counts=True)
    r["label_counts"]={int(x):int(y) for x,y in zip(u,c)}
    r["label_seconds"]={int(x):round(int(y)/FS,1) for x,y in zip(u,c)}
    chest=sig.get("chest",{})
    if chest:
        a0=next(iter(chest.values()))
        r["chest_len"]=int(np.asarray(a0).shape[0]); r["label_len"]=int(lab.shape[0])
        r["chest_label_aligned"]=bool(r["chest_len"]==r["label_len"])
    r["has_stress_2"]=bool((lab==2).sum()>0); r["has_baseline_1"]=bool((lab==1).sum()>0)
    r["has_amusement_3"]=bool((lab==3).sum()>0); r["has_meditation_4"]=bool((lab==4).sum()>0)
    W=int(60*FS)
    r["stress_win60"]=int((lab==2).sum()//W)
    r["nonstress_win60"]=int((int((lab==1).sum())+int((lab==3).sum()))//W)
    r["load_secs"]=round(time.time()-t,1)
    del d,sig,lab; gc.collect(); return r
def main():
    done=set()
    import os
    if os.path.exists(OUT):
        for ln in open(OUT):
            try: done.add(__import__("json").loads(ln)["pkl"])
            except: pass
    zf=zipfile.ZipFile(ZIP)
    names=[n for n in zf.namelist() if n.endswith(".pkl")]
    names.sort(key=lambda n:(int(re.search(r"/S(\d+)/",n).group(1)) if re.search(r"/S(\d+)/",n) else 999))
    for n in names:
        if n in done: print("skip",n,flush=True); continue
        try: r=audit(zf,n)
        except Exception as e: r={"pkl":n,"error":repr(e)}
        open(OUT,"a").write(json.dumps(r)+"\n"); print("done",n,flush=True)
    open("/tmp/wesad_audit.done","w").write("DONE\n")
main()
