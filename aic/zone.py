# Plug-and-play Wuling City: permanent base + swappable cartridge in a fixed zone, joined at fixed belt ports.
import os,sys,time,subprocess,threading,copy
from concurrent.futures import ThreadPoolExecutor
import sites
from sites import *
from small import inp
from render import load,validate

ZX,ZY,ZW,ZH=ZONE=(56,19,22,40)           # solver coordinates (the plan is turned 180 deg when drawn)
IN=[('LumA','Luminarite',22),('LumB','Luminarite',26),('CuLA','L-Cuprium',30),('CuLB','L-Cuprium',34),
    ('TurA','Turbidarite',44),('TurB','Turbidarite',48),('CuTA','T-Cuprium',52),('CuTB','T-Cuprium',56)]
OUT=[('HvA','Heavy Xiranite',37),('HvB','Heavy Xiranite',39),('Het','Hetonite Part',41)]
Y={k:y for k,_,y in IN+OUT};ITM={k:i for k,i,_ in IN+OUT}

def stub_sink(s,k): return s.group(-1,0,[(ZX-1,Y[k],3)])   # base: belt ends next to the zone
def stub_src(s,k): return s.group(-1,1,[(ZX,Y[k],1)])      # cartridge: belt starts at the zone edge
def out_sink(s,k): return s.group(-1,0,[(ZX,Y[k],1)])      # cartridge: finished goods leave
def out_src(s,k): return s.group(-1,1,[(ZX-1,Y[k],3)])     # base: finished goods to the PAC

def base(planb=False):
    s=Site('wcbB' if planb else 'wcbA','Wuling · Wuling City','North of the Core AIC',80,80,gap=1);s.zone=ZONE
    L=cross(s,2,8,'LLLL');T=cross(s,2,50,'TTTT')
    gas=s.m('ConduitOut','Xiragen in',pw=0)
    s.ns.append(dict(layer=1,src=s.group(gas,3),dst=gas_cells(s,L)+gas_cells(s,T),item='Xiragen',merge=False))
    F=[forge(s) for _ in range(4)]
    for i,(x,y) in zip(F,((31,15),(39,15),(31,23),(39,23))): s.ms[i].update(fx=1,x=x,y=y)
    g=s.fixed('GDU',36,20,3,3,0); s.ms[g]['label']='Gas Disperser'; s.gdu=[g]
    for k in range(4):
        w=s.m('ConduitOut',f'Water in {k+1}',pw=0);s.pipe(w,F[k:k+1],'Clean Water')
    for k,c,key in ((0,L,'LumA'),(1,L,'LumB'),(2,T,'TurA'),(3,T,'TurB')):
        i,o=lane(s,c,'Xiranite','');net(s,s.group(F[k],1),i,'Xiranite');net(s,o,stub_sink(s,key),ITM[key])
    cu=0;R0=[]
    for c,keys in ((L,('CuLA','CuLB')),(T,('CuTA','CuTB'))):
        for key in keys:
            cu+=1;R=s.m('Refining','Refine Cu');R0.append(R);s.belt('DEPOT',R,'Cuprium Ore')
            w=s.m('ConduitOut',f'Water in Cu{cu}',pw=0);s.pipe(w,[R],'Clean Water')
            i,o=lane(s,c,'Cuprium','');net(s,s.group(R,1),i,'Cuprium');net(s,o,stub_sink(s,key),ITM[key])
    for k,_,_ in OUT: net(s,out_src(s,k),s.pacin,ITM[k])
    if planb:
        from planb import scline
        treat(s,R0[1:]);scline(s,9,R0[0])
        b=s.m('Bank','Bank',pw=0);s.belt('DEPOT',b,'SC Wuling Battery')
    else: treat(s,R0)
    return s

def cart(kind):
    s=Site('cart'+kind,'Plug zone','',80,80,gap=1);s.zone=None
    feed=lambda key,m: net(s,stub_src(s,key),s.group(m,0),ITM[key])
    if kind=='N':
        for a,b,o in (('LumA','TurA','HvA'),('LumB','TurB','HvB')):
            E=s.m('Equil','Equilibrium');feed(a,E);feed(b,E);net(s,s.group(E,1),out_sink(s,o),'Heavy Xiranite')
        E=s.m('Equil','Equilibrium')
        for key in ('CuLA','CuLB','CuTA','CuTB'): feed(key,E)
        F=s.m('Fitting','Fitting');s.belt(E,F,'Hetonite');net(s,s.group(F,1),out_sink(s,'Het'),'Hetonite Part')
        s.prod=['Heavy Xiranite 24/min','Hetonite Part 6/min','Forge of Sky ×4']
    else:
        PL=s.m('Packaging','Packaging');PT=s.m('Packaging','Packaging');E=s.m('Equil','Equilibrium')
        SP=s.m('SupplyPort','Supply Port',3,3)
        feed('LumA',PL);feed('LumB',E);feed('TurA',E);s.belt(E,PT,'Heavy Xiranite')
        for key,P,part in (('CuLA',PL,'L-Cuprium Part'),('CuLB',PL,'L-Cuprium Part'),('CuTA',PT,'T-Cuprium Part'),('CuTB',PT,'T-Cuprium Part')):
            F=s.m('Fitting','Fitting');feed(key,F);s.belt(F,P,part)
        s.belt(PL,SP,'CuPKG Luminarite Component');s.belt(PT,SP,'CuPKG Heavy IC')
        s.prod=['CuPKG Luminarite Component 30/min','CuPKG Heavy IC 20/min']
    return s

MK={'wcbA':lambda: base(False),'wcbB':lambda: base(True),'cartN':lambda: cart('N'),'cartE':lambda: cart('E')}

def solve(k,budget=1500):
    P=[(5000000,2,4,2500),(3000000,2,4,900),(8000000,2,6,3000),(3000000,1,4,1200),(2000000,2,8,900),(2000000,1,2,900)]
    mode=2 if k.startswith('cart') else 1
    t0=time.time();L=threading.Lock();done=[];best=[10**9]
    def one(seed):
        if done or time.time()-t0>budget: return
        pit,sp,wsp,it=P[seed%len(P)]
        s=MK[k]()
        env=dict(os.environ,PIT=str(pit),SP=str(sp),WSP=str(wsp),IT=str(it),ZONE=f'{mode} {ZX} {ZY} {ZW} {ZH}')
        try: r=subprocess.run(['./solve_z',str(seed)],input=inp(s),capture_output=True,text=True,timeout=200,env=env)
        except subprocess.TimeoutExpired: return
        if r.returncode:
            e=r.stderr.split()
            v=int(e[-1]) if e and e[-1].isdigit() else 9999
            with L:
                if v<best[0]: best[0]=v;print(k,'best',v,e[0],seed,round(time.time()-t0),flush=True)
            return
        with L:
            if done: return
            open(k+'.out','w').write(r.stdout)
            try: s2=MK[k]();pyl,R=load(s2);validate(s2,pyl,R)
            except AssertionError as ex: os.replace(k+'.out',f'{k}.{seed}.fail');print(k,seed,'postcheck',str(ex)[:120],flush=True);return
            done.append(seed);print(k,'OK',seed,round(time.time()-t0),flush=True)
    with ThreadPoolExecutor(2) as ex: list(ex.map(one,range(1,3000)))
    return bool(done)

ROT=(80-ZX-ZW,80-ZY-ZH,ZW,ZH)   # zone as drawn (plan turned 180 deg)
def merged(kind,basekey='wcbA'):
    b=MK[basekey]();pb,Rb=load(b)
    c=MK['cart'+kind]();pc,Rc=load(c)
    nm,ng,nn=len(b.ms),len(b.gs),len(b.ns)
    import types
    b.baseonly=types.SimpleNamespace(W=80,H=80,ms=list(b.ms),pyl=list(pb),R=list(Rb))
    f=lambda m: m if m<2 else m-2+nm
    b.ms+=c.ms[2:]
    b.gs+=[(f(m),side,cells) for m,side,cells in c.gs]
    b.ns+=[dict(n,src=n['src']+ng,dst=[d+ng for d in n['dst']]) for n in c.ns]
    b.prod=c.prod;b.kind=kind
    pyl=pb+pc;R=Rb+[(n+nn,d0,d1,path) for n,d0,d1,path in Rc]
    validate(b,pyl,R)
    b.key='zone'+kind;b.merged=(pyl,R)
    b.name='Wuling · Wuling City (plug zone: '+('EVENT' if kind=='E' else 'NORMAL')+')'
    return b
def ports_overlay(S):
    x,y,w,h=ROT;o=f'<rect x="{x*S}" y="{y*S}" width="{w*S}" height="{h*S}" fill="none" stroke="#1971c2" stroke-width="10"/>'
    o+=f'<rect x="{x*S+12}" y="{y*S+12}" width="560" height="44" rx="8" fill="#1971c2"/><text x="{x*S+292}" y="{y*S+42}" text-anchor="middle" font-size="24" font-weight="700" fill="#fff">PLUG ZONE {w}×{h} · one blueprint</text>'
    for i,(k,item,sy) in enumerate(sorted(IN+OUT,key=lambda a:-a[2])):
        cy=(79-sy)*S;bx=(x+w)*S
        o+=f'<circle cx="{bx}" cy="{cy+S/2}" r="17" fill="#fff" stroke="#1971c2" stroke-width="4"/><text x="{bx}" y="{cy+S/2+6}" text-anchor="middle" font-size="16" font-weight="700" fill="#17202b">{i+1}</text>'
    return o
def port_list():
    return [(i+1,item,'out of zone' if k in [o[0] for o in OUT] else 'into zone') for i,(k,item,sy) in enumerate(sorted(IN+OUT,key=lambda a:-a[2]))]
