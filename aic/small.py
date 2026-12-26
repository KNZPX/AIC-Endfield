import os,time,subprocess
from concurrent.futures import ThreadPoolExecutor
import sites
from sites import *
def mk(v,gap=1):
    base={s.key:s for s in sites.build()}
    if v in ('infra_b','recon_b'):
        nm,wh=(('Valley IV · Infra-Station','Originium Science Park') if v=='infra_b' else ('Valley IV · Reconstruction HQ','Power Plateau'))
        s=Site(v[:-2],nm,wh,40,40,gap=gap);sites.buck(s);s.prod=['Buck Capsule [A] 6/min'];return s
    if v in ('infra','recon'):
        old=sites.buck_half; sites.buck_half=sites.buck
        try: s={s.key:s for s in sites.build()}[v]
        finally: sites.buck_half=old
    else:
        s=base['refugee']; sites.buck_half(s)
    s.gap=gap; return s
def inp(s):
    t=[f'{s.W} {s.H} {s.gap}',str(len(s.ms))]+[f"{m['w']} {m['h']} {m['fx']} {m['x']} {m['y']} {m['pw']}" for m in s.ms]+[str(len(s.gs))]
    t+=[f'{m} {side} {len(c)} '+' '.join(f'{x} {y} {d}' for x,y,d in c) for m,side,c in s.gs]+[str(len(s.ns))]
    t+=[f"{n['layer']} {n['src']} {len(n['dst'])} "+' '.join(map(str,n['dst'])) for n in s.ns]
    return '\n'.join(t)
if __name__=='__main__':
    t0=time.time();done=set();best={}
    def one(j):
        seed,v,(pit,sp,wsp,it),gap=j
        if v in done or time.time()-t0>300: return
        env=dict(os.environ,PIT=str(pit),SP=str(sp),WSP=str(wsp),IT=str(it))
        try: r=subprocess.run(['./solve_p',str(seed)],input=inp(mk(v,gap)),capture_output=True,text=True,timeout=150,env=env)
        except subprocess.TimeoutExpired: return
        if r.returncode==0 and v not in done: done.add(v);open(v+'.plus','w').write(r.stdout);print('OK',v,seed,gap,flush=True);return
        e=r.stderr.strip().split()
        k=int(e[-1]) if e and e[-1].isdigit() else 9999
        if k<best.get(v,1e9): best[v]=k;print(v,'best',k,seed,round(time.time()-t0),flush=True)
    V=[(2000000,2,4,900),(1000000,1,2,900),(3000000,1,4,900)]
    with ThreadPoolExecutor(2) as ex: list(ex.map(one,[(s,v,V[s%3],g) for s in range(1,60) for v in ('infra_b',) for g in (2,1)]))
    print('done',done,best)
