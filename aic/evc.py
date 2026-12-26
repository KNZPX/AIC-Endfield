# Event boards: wcityev_b (CuPKG, replaces F8) and brick (Lucidolite Energy Brick, replaces F5)
import os,sys,time,subprocess,threading,copy
from concurrent.futures import ThreadPoolExecutor
from sites import *
from planb import scline
from small import inp
from render import load,validate

def wcityev(gap=1):
    s=Site('wcityev_b','Wuling · Wuling City · EVENT (CuPKG)','North of the Core AIC',80,80,gap=gap)
    L=cross(s,2,8,'LLLL');T=cross(s,2,50,'TTTT')
    gas=s.m('ConduitOut','Xiragen in',pw=0)
    s.ns.append(dict(layer=1,src=s.group(gas,3),dst=gas_cells(s,L)+gas_cells(s,T),item='Xiragen',merge=False))
    F=[forge(s) for _ in range(3)]
    w=s.m('ConduitOut','Water in 1',pw=0);s.pipe(w,F[:2],'Clean Water')
    w=s.m('ConduitOut','Water in 2',pw=0);s.pipe(w,F[2:],'Clean Water')
    E=s.m('Equil','Equilibrium');PL=s.m('Packaging','Packaging');PT=s.m('Packaging','Packaging');SP=s.m('SupplyPort','Supply Port',3,3)
    i,o=lane(s,L,'Xiranite','');net(s,s.group(F[0],1),i,'Xiranite');net(s,o,s.group(PL,0),'Luminarite')
    i,o=lane(s,L,'Xiranite','');net(s,s.group(F[1],1),i,'Xiranite');net(s,o,s.group(E,0),'Luminarite')
    i,o=lane(s,T,'Xiranite','');net(s,s.group(F[2],1),i,'Xiranite');net(s,o,s.group(E,0),'Turbidarite')
    s.belt(E,PT,'Heavy Xiranite')
    k=0;R0=[]
    for c,itm,P in ((L,'L-Cuprium',PL),(T,'T-Cuprium',PT)):
        for _ in range(2):
            k+=1;R=s.m('Refining','Refine Cu');R0.append(R);s.belt('DEPOT',R,'Cuprium Ore')
            w=s.m('ConduitOut',f'Water in Cu{k}',pw=0);s.pipe(w,[R],'Clean Water')
            i,o=lane(s,c,'Cuprium','');net(s,s.group(R,1),i,'Cuprium')
            Fi=s.m('Fitting','Fitting');net(s,o,s.group(Fi,0),itm);s.belt(Fi,P,itm+' Part')
    treat(s,R0[1:])
    s.belt(PL,SP,'CuPKG Luminarite Component');s.belt(PT,SP,'CuPKG Heavy IC')
    scline(s,9,R0[0])
    b=s.m('Bank','Bank',pw=0);s.belt('DEPOT',b,'SC Wuling Battery')
    s.prod=['CuPKG Luminarite Component 30/min','CuPKG Heavy IC 20/min','SC Wuling Battery 6/min','Thermal Bank ×1']
    return s

def brick(gap=1):
    s=Site('brick','Wuling · Sky King Flats · EVENT (Lucidolite Energy Brick)','Jingyu Valley',50,50,gap=gap)
    s.ms[s.pac].update(x=38,y=38)
    C=cross(s,1,9,'LTLT')
    gas=s.m('ConduitOut','Xiragen in',pw=0)
    s.ns.append(dict(layer=1,src=s.group(gas,3),dst=gas_cells(s,C),item='Xiragen',merge=False))
    E=s.m('Equil','Equilibrium')
    for k in range(2):
        F=forge(s);w=s.m('ConduitOut',f'Water in {k+1}',pw=0);s.pipe(w,[F],'Clean Water')
        i,o=lane(s,C,'Xiranite','');net(s,s.group(F,1),i,'Xiranite');net(s,o,s.group(E,0),'Equiranite')
    for k in range(2):
        R=s.m('Refining','Refine Cu');s.belt('DEPOT',R,'Cuprium Ore')
        w=s.m('ConduitOut',f'Water in Cu{k+1}',pw=0);s.pipe(w,[R],'Clean Water');treat(s,[R])
        i,o=lane(s,C,'Cuprium','');net(s,s.group(R,1),i,'Cuprium');net(s,o,s.group(E,0),'Equprium')
    Fi=s.m('Fitting','Fitting');s.belt(E,Fi,'Lucidolite')
    P=s.m('Packaging','Packaging');s.belt(Fi,P,'Lucidolite Part')
    sd=loop(s,'Sandleaf','Shredding','Shred Sand');s.belt(dop(s,sd),P,'Dense Originium')
    SP=s.m('SupplyPort','Supply Port',3,3);s.belt(P,SP,'Lucidolite Energy Brick')
    s.prod=['Lucidolite Energy Brick ≈18/min']
    return s

def cardx(gap=1):
    s=Site('cardiac_x','Wuling · Cardiac Remediation · Xiranite x5','Marker Stone',50,50,gap=gap)
    F=forge(s);RC=s.m('Reactor','Liq. Xir');s.belt(F,RC,'Xiranite')
    w=s.m('ConduitOut','Water in 1',pw=0);s.pipe(w,[F,RC],'Clean Water')
    s.pipe(RC,[s.m('Tank','Liquid Xir tank',pw=0)],'Liquid Xiranite')
    G=[forge(s) for _ in range(4)]
    for k in range(2):
        w=s.m('ConduitOut',f'Water in {k+2}',pw=0);s.pipe(w,G[2*k:2*k+2],'Clean Water')
    for f in G: s.belt(f,'PAC','Xiranite')
    s.prod=['Xiranite 120/min','Liquid Xiranite 30/min']
    return s
MAKE={'wcityev_b':wcityev,'brick':brick,'cardiac_x':cardx}
P=[(2000000,2,4,900),(5000000,2,4,2500),(3000000,1,4,1200),(8000000,2,6,3000),(2000000,2,8,900)]
def solve(key,budget=900):
    t0=time.time();L=threading.Lock();done=[];best=[10**9]
    if os.path.exists(key+'.out'): os.remove(key+'.out')
    def one(seed):
        if done or time.time()-t0>budget: return
        gap=2 if seed%3==0 else 1;p=P[seed%5]
        with L: s=MAKE[key](gap);txt=inp(s)
        env=dict(os.environ,PIT=str(p[0]),SP=str(p[1]),WSP=str(p[2]),IT=str(p[3]))
        try: r=subprocess.run(['./solve_p',str(seed)],input=txt,capture_output=True,text=True,timeout=200,env=env)
        except subprocess.TimeoutExpired: return
        if r.returncode:
            e=r.stderr.split();n=int(e[-1]) if e and e[-1].isdigit() else 9999
            with L:
                if n<best[0]: best[0]=n;print(key,'best',n,seed,flush=True)
            return
        with L:
            if done: return
            open(key+'.out','w').write(r.stdout)
            try: s2=MAKE[key](gap);pyl,R=load(s2);validate(s2,pyl,R)
            except AssertionError as ex: os.remove(key+'.out');print(key,seed,'postcheck',str(ex)[:120],flush=True);return
            done.append(seed);open(key+'.gap','w').write(str(gap));print(key,'OK seed',seed,'gap',gap,round(time.time()-t0),'s',flush=True)
    with ThreadPoolExecutor(2 if len(sys.argv)<3 else 1) as ex: list(ex.map(one,range(1,400)))
    print(key,'end',done,best)
if __name__=='__main__': solve(sys.argv[1],int(sys.argv[3]) if len(sys.argv)>3 else 900)
