import zipfile,pickle,gc,time,os,json,re
import numpy as np
ZIP="/sessions/dreamy-amazing-euler/mnt/Thesis/01_SOURCE_MATERIALS/WESAD_ARCHIVE/WESAD.zip"
FS=700.0; W=int(60*FS); ACCEPT={1,2,3}
DONE="/tmp/wi_done.txt"; WIN="/tmp/wi_windows.jsonl"; REJ="/tmp/wi_rej.jsonl"; CNT="/tmp/wi_counts.jsonl"
def binmap(l): return "stress" if l==2 else ("non-stress" if l in (1,3) else "excluded")
order=[2,3,4,5,6,7,8,9,10,11,13,14,15,16,17]
done=set()
if os.path.exists(DONE):
    done={int(x) for x in open(DONE).read().split() if x}
zf=zipfile.ZipFile(ZIP)
nameby={}
for n in zf.namelist():
    m=re.search(r"/S(\d+)/S\d+\.pkl$",n)
    if m: nameby[int(m.group(1))]=n
# global window id offset = current line count in WIN
wid=sum(1 for _ in open(WIN)) if os.path.exists(WIN) else 0
t0=time.time()
fw=open(WIN,"a"); fr=open(REJ,"a"); fc=open(CNT,"a")
processed=[]
for sid in order:
    if sid in done: continue
    if time.time()-t0>30 and processed: break
    fh=zf.open(nameby[sid]); d=pickle.load(fh,encoding="latin1"); fh.close()
    lab=np.asarray(d["label"]).reshape(-1); del d; gc.collect()
    N=lab.shape[0]
    change=np.flatnonzero(np.diff(lab))+1
    starts=np.concatenate(([0],change)); ends=np.concatenate((change,[N]))
    s_acc=0; ns_acc=0
    for ri,(rs,re_) in enumerate(zip(starts.tolist(),ends.tolist())):
        L=int(lab[rs]); runlen=re_-rs; block=f"S{sid}_R{ri:02d}_L{L}"
        if L not in ACCEPT:
            fr.write(json.dumps([f"S{sid}",block,rs,re_,round(rs/FS,3),round(re_/FS,3),L,binmap(L),runlen,0,"excluded_label(0/4/5/6/7)"])+"\n"); continue
        nfull=runlen//W
        if nfull==0:
            fr.write(json.dumps([f"S{sid}",block,rs,re_,round(rs/FS,3),round(re_/FS,3),L,binmap(L),runlen,0,"accepted_label_run_shorter_than_60s"])+"\n"); continue
        for k in range(nfull):
            ws=rs+k*W; we=ws+W; seg=lab[ws:we]
            purity=float((seg==L).mean()); wid+=1
            fw.write(json.dumps([wid,f"S{sid}",block,ws,we,round(ws/FS,3),round(we/FS,3),L,binmap(L),round(purity,6),True,""])+"\n")
            if L==2: s_acc+=1
            else: ns_acc+=1
        rem=runlen-nfull*W
        if rem>0:
            ws=rs+nfull*W
            fr.write(json.dumps([f"S{sid}",block,ws,re_,round(ws/FS,3),round(re_/FS,3),L,binmap(L),rem,0,f"incomplete_trailing_{rem}_samples"])+"\n")
    fc.write(json.dumps({"subject":f"S{sid}","stress":s_acc,"nonstress":ns_acc,"nruns":len(starts)})+"\n")
    open(DONE,"a").write(f"{sid}\n"); processed.append(sid)
    del lab; gc.collect()
fw.close(); fr.close(); fc.close()
alldone=sorted(done|set(processed))
print("processed_this_call", processed, "total_done", len(alldone), "/15", "elapsed", round(time.time()-t0,1))
