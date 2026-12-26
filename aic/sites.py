import json,subprocess,sys,random,os
SIZE={'WTU':(3,3),'GDU':(3,3),'Tank':(3,3),'Refining':(3,3),'Shredding':(3,3),'Moulding':(3,3),'Fitting':(3,3),'Grinding':(6,4),'Filling':(6,4),'Packaging':(6,4),'Planting':(5,5),'Seed':(5,5),'ForgeSky':(5,5),'Bank':(2,2),'ConduitOut':(3,3),'ConduitIn':(3,3),'Array':(30,26),'Equil':(5,5),'Gearing':(6,4),'Reactor':(5,5),'PAC':(9,9)}
class Site:
    def __init__(s,key,name,where,W,H,gap=2,note=()):
        s.key,s.name,s.where,s.W,s.H,s.gap=key,name,where,W,H,gap;s.note=list(note)
        s.crosses=[];s.ms=[];s.gs=[];s.ns=[];s.gmap={};s.unl={};s.loads=[];s.prod=[]
        # PAC centre, depot bus strip on top edge, unloader row below it
        s.pac=s.fixed('PAC',(W-9)//2,(H-9)//2,9,9,0)
        s.bus=s.fixed('Bus',0,0,W,5,0)
        cells=[]
        for i in range((W-(7 if key=='core4' else 2))//3):
            cells.append(((7 if key=='core4' else 2)+3*i,5,2))
        if key=='core4':
            s.fixed('BusL',0,5,5,H-5,0)
            cells+=[(5,7+3*i,1) for i in range((H-9)//3)]
        s.slots=cells
        for i,c in enumerate(cells): pass
        s.depot=s.group(-1,1,cells)
        px,py=s.ms[s.pac]['x'],s.ms[s.pac]['y']
        s.pacin=s.group(-1,0,[(px+1+i,py-1,0) for i in range(7)]+[(px+1+i,py+9,2) for i in range(7)])
    def fixed(s,t,x,y,w,h,pw):
        s.ms.append(dict(t=t,w=w,h=h,fx=1,x=x,y=y,pw=pw,label=t));return len(s.ms)-1
    def m(s,t,label=None,w=None,h=None,pw=1):
        W,H=(w,h) if w else SIZE[t]
        s.ms.append(dict(t=t,w=W,h=H,fx=0,x=0,y=0,pw=pw,label=label or t));return len(s.ms)-1
    def group(s,m,side,c=()):
        k=(m,side,tuple(c))
        if k not in s.gmap: s.gmap[k]=len(s.gs);s.gs.append((m,side,list(c)))
        return s.gmap[k]
    def inp(s,i):
        return s.pacin if i=='PAC' else s.group(i,0)
    def belt(s,a,b,item):
        src=s.depot if a=='DEPOT' else s.group(a,1)
        s.ns.append(dict(layer=0,src=src,dst=[s.inp(b)],item=item,a=a,b=b))
    def pipe(s,src,sinks,item,merge=False):
        # tree: src -> sinks (merge=True means flow runs sinks -> src)
        if merge: g=s.group(src,2); d=[s.group(x,3) for x in sinks]
        else: g=s.group(src,3); d=[s.group(x,2) for x in sinks]
        s.ns.append(dict(layer=1,src=g,dst=d,item=item,merge=merge))
    def solve(s,seed):
        t=[f'{s.W} {s.H} {s.gap}',str(len(s.ms))]
        t+=[f"{m['w']} {m['h']} {m['fx']} {m['x']} {m['y']} {m['pw']}" for m in s.ms]
        t.append(str(len(s.gs)))
        for m,side,c in s.gs: t.append(f'{m} {side} {len(c)} '+' '.join(f'{x} {y} {d}' for x,y,d in c))
        t.append(str(len(s.ns)))
        for n in s.ns: t.append(f"{n['layer']} {n['src']} {len(n['dst'])} "+' '.join(map(str,n['dst'])))
        return subprocess.run(['./solve',str(seed)],input='\n'.join(t),capture_output=True,text=True,timeout=280)

def loop(s,plant,outs_t,label):
    P1=s.m('Planting',f'Planting seed');P2=s.m('Planting',f'Planting {plant}');S=s.m('Seed','Seed-Picking');H=s.m(outs_t,label)
    s.belt(P1,S,plant);s.belt(S,P1,plant+' seed');s.belt(S,P2,plant+' seed');s.belt(P2,H,plant)
    return H
def steel(s,sand):
    G=s.m('Grinding','Grinding')
    for _ in range(2):
        R=s.m('Refining','Refine');Sh=s.m('Shredding','Shred Fe');s.belt('DEPOT',R,'Ferrium Ore');s.belt(R,Sh,'Ferrium');s.belt(Sh,G,'Ferrium Powder')
    s.belt(sand,G,'Sandleaf Powder');R=s.m('Refining','Steel');s.belt(G,R,'Dense Ferrium');return R
def dop(s,sand):
    G=s.m('Grinding','Grinding')
    for _ in range(2):
        Sh=s.m('Shredding','Shred Orig');s.belt('DEPOT',Sh,'Originium Ore');s.belt(Sh,G,'Originium Powder')
    s.belt(sand,G,'Sandleaf Powder');return G
def buck(s):
    sd=[loop(s,'Sandleaf','Shredding','Shred Sand') for _ in range(2)];outs=[x for x in sd for _ in range(3)]
    bf=[loop(s,'Buckflower','Shredding','Shred Buck') for _ in range(2)]
    st=[steel(s,outs[i]) for i in range(4)]
    g=[]
    for i in range(2):
        G=s.m('Grinding','Grinding');s.belt(bf[i],G,'Buckflower Powder');s.belt(bf[i],G,'Buckflower Powder');s.belt(outs[4+i],G,'Sandleaf Powder');g.append(G)
    F=s.m('Filling','Filling')
    for i in range(2):
        M=s.m('Moulding','Moulding');s.belt(st[2*i],M,'Steel');s.belt(st[2*i+1],M,'Steel');s.belt(M,F,'Steel Bottle')
    for G in g: s.belt(G,F,'Ground Buckflower')
    s.belt(F,'PAC','Buck Capsule [A]')
def buck_half(s):
    sd=loop(s,'Sandleaf','Shredding','Shred Sand');bf=loop(s,'Buckflower','Shredding','Shred Buck')
    st=[steel(s,sd),steel(s,sd)]
    G=s.m('Grinding','Grinding');s.belt(bf,G,'Buckflower Powder');s.belt(bf,G,'Buckflower Powder');s.belt(sd,G,'Sandleaf Powder')
    M=s.m('Moulding','Moulding');s.belt(st[0],M,'Steel');s.belt(st[1],M,'Steel')
    F=s.m('Filling','Filling');s.belt(M,F,'Steel Bottle');s.belt(G,F,'Ground Buckflower');s.belt(F,'PAC','Buck Capsule [A]')
def batt(s):
    sd=[loop(s,'Sandleaf','Shredding','Shred Sand') for _ in range(2)];outs=[x for x in sd for _ in range(3)]
    P=s.m('Packaging','Packaging')
    for i in range(2):
        st=steel(s,outs[i]);F=s.m('Fitting','Fitting');s.belt(st,F,'Steel');s.belt(F,P,'Steel Part')
    for i in range(3): s.belt(dop(s,outs[2+i]),P,'Dense Originium')
    s.belt(P,'PAC','HC Valley Battery')

def batt_half(s):
    sd=loop(s,'Sandleaf','Shredding','Shred Sand');P=s.m('Packaging','Packaging')
    st=steel(s,sd);F=s.m('Fitting','Fitting');s.belt(st,F,'Steel');s.belt(F,P,'Steel Part')
    for i in range(2): s.belt(dop(s,sd),P,'Dense Originium')
    s.belt(P,'PAC','HC Valley Battery')

def treat(s,R):
    for r in R: s.pipe(r,[s.m('WTU','Water Treat')],'Sewage')
def lc(s,n):
    sd=loop(s,'Sandleaf','Shredding','Shred Sand');F=forge(s);P=s.m('Packaging','Packaging')
    for _ in range(3): s.belt(dop(s,sd),P,'Dense Originium')
    s.belt(F,P,'Xiranite');s.belt(P,'PAC','LC Wuling Battery')
    w=s.m('ConduitOut',f'Water in {n}',pw=0);s.pipe(w,[F],'Clean Water')
def yazc(s):
    w=s.m('ConduitOut','Water in 2',pw=0)
    R=[s.m('Refining','Refine Fe') for _ in range(4)]
    for r in R: s.belt('DEPOT',r,'Ferrium Ore')
    PL=s.m('Planting','Planting Yazhen');SD=s.m('Seed','Seed-Picking');SH=s.m('Shredding','Shred Yazhen')
    s.belt(PL,SD,'Yazhen');s.belt(SD,PL,'Yazhen seed');s.belt(PL,SH,'Yazhen')
    RC=s.m('Reactor','Reactor');FL=s.m('Filling','Filling')
    s.belt(SH,RC,'Yazhen Powder');s.pipe(w,[PL,RC],'Clean Water');s.pipe(RC,[FL],'Yazhen Solution')
    P=s.m('Packaging','Packaging');M=s.m('Moulding','Moulding')
    for r in R[:2]:
        F=s.m('Fitting','Fitting');s.belt(r,F,'Ferrium');s.belt(F,P,'Ferrium Part')
    for r in R[2:]: s.belt(r,M,'Ferrium')
    s.belt(M,FL,'Ferrium Bottle');s.belt(FL,P,'Filled Bottle');s.belt(P,'PAC','Yazhen Syringe [C]')
def cup_site(key,name,where,product):
    plant='Yazhen' if key=='sky' else 'Jincao'
    s=Site(key,name,where,50,50,gap=1)
    w=s.m('ConduitOut','Water in 1',pw=0);w2=s.m('ConduitOut','Water in 2',pw=0)
    R=[s.m('Refining','Refine Cu') for _ in range(4)]
    for r in R: s.belt('DEPOT',r,'Cuprium Ore')
    s.pipe(w,R,'Clean Water');treat(s,R)
    PL=s.m('Planting',f'Planting {plant}');SD=s.m('Seed','Seed-Picking');SH=s.m('Shredding','Shred '+plant)
    s.belt(PL,SD,plant);s.belt(SD,PL,plant+' seed');s.belt(PL,SH,plant)
    RC=s.m('Reactor','Reactor');FL=s.m('Filling','Filling')
    s.belt(SH,RC,plant+' Powder');s.pipe(w2,[PL,RC],'Clean Water');s.pipe(RC,[FL],plant+' Solution')
    P=s.m('Packaging','Packaging');M=s.m('Moulding','Moulding')
    for r in R[:2]:
        F=s.m('Fitting','Fitting');s.belt(r,F,'Cuprium');s.belt(F,P,'Cuprium Part')
    for r in R[2:]: s.belt(r,M,'Cuprium')
    s.belt(M,FL,'Cuprium Bottle');s.belt(FL,P,'Filled Bottle');s.belt(P,'PAC',product);s.prod=[f'{product} 6/min'];return s
def xiranite(s,water_sinks):
    P1=s.m('Planting','Planting seed');P2=s.m('Planting','Planting Sandleaf');S=s.m('Seed','Seed-Picking');R=s.m('Refining','Carbon');F=s.m('ForgeSky','Forge of Sky')
    s.belt(P1,S,'Sandleaf');s.belt(S,P1,'Sandleaf seed');s.belt(S,P2,'Sandleaf seed');s.belt(P2,R,'Sandleaf');s.belt(R,F,'Carbon');water_sinks.append(F);return F
def cross(s,x0,y0,kinds):
    # 4 forges (N,E,S,W) around a 5x5 array with a 4 tile gap: 23x23
    m=s.fixed('Cross',x0,y0,23,23,0);c=dict(x=x0,y=y0,kinds=kinds,lanes=[]);s.crosses.append(c);return c
def lane(s,c,item,out_item):
    k=len(c['lanes']);assert k<4;c['lanes'].append(item)
    i=s.group(-1,0,[(c['x']+8-k,c['y']-1,0)]);o=s.group(-1,1,[(c['x']+17-k,c['y']+23,2)]);return i,o
def net(s,src,dst,item,a='',b=''):
    s.ns.append(dict(layer=0,src=src,dst=[dst],item=item,a=a,b=b))
def gas_cells(s,c):
    x,y=c['x'],c['y']
    return [s.group(-1,2,[(px,py,d)]) for px,py,d in ((x+11,y-1,0),(x+23,y+11,1),(x+11,y+23,2),(x-1,y+11,3))]
def sands(s,n):
    out=[]
    for i in range((n+2)//3):
        h=loop(s,'Sandleaf','Shredding','Shred Sand');out+=[h]*3
    return out
def forge(s):
    F=s.m('ForgeSky','Forge of Sky');R=loop(s,'Buckflower','Refining','Carbon');s.belt(R,F,'Carbon');return F
def gear(s,ore,metal,comp,n):
    G=s.m('Gearing','Gearing')
    for _ in range(n):
        R=s.m('Refining','Refine Ori');s.belt('DEPOT',R,'Originium Ore');s.belt(R,G,'Origocrust')
        R=s.m('Refining','Refine '+ore[:2]);s.belt('DEPOT',R,ore);s.belt(R,G,metal)
    s.belt(G,'PAC',comp)
def build():
    out=[]
    a=Site('core4','Valley IV · Core AIC','North of The Hub',70,70,gap=1);buck(a);batt(a);batt_half(a)
    for _ in range(3):
        b=a.m('Bank','Bank',pw=0);a.belt('DEPOT',b,'HC Valley Battery')
    a.prod=['Buck Capsule [A] 6/min','HC Valley Battery 9/min','Thermal Bank ×3'];out.append(a)
    for key,nm,wh in (('infra','Valley IV · Infra-Station','Originium Science Park'),('recon','Valley IV · Reconstruction HQ','Power Plateau')):
        s=Site(key,nm,wh,40,40);buck_half(s)
        if key=='infra': gear(s,'Ferrium Ore','Ferrium','Ferrium Component',2);s.prod=['Buck Capsule [A] 3/min','Ferrium Component 6/min']
        else: gear(s,'Amethyst Ore','Amethyst Fiber','Amethyst Component',1);s.prod=['Buck Capsule [A] 3/min','Amethyst Component 6/min']
        out.append(s)
    s=Site('refugee','Valley IV · Refugee Camp','Valley Pass',40,40);batt(s);s.prod=['HC Valley Battery 6/min'];s.note.append('Refugee Camp size is unknown; 40×40 is assumed');out.append(s)
    s=cup_site('sky','Wuling · Sky King Flats','Jingyu Valley','Yazhen Syringe [A]');lc(s,3);s.prod.append('LC Wuling Battery 6/min');out.append(s)
    out.append(cup_site('cardiac','Wuling · Cardiac Remediation','Marker Stone','Jincao Tea'))
    s=Site('xiran','Wuling · Xiranflow Cloudseeder','Yinglung Pass',50,50,gap=1)
    w=s.m('ConduitOut','Water in 1',pw=0);gas=s.m('ConduitOut','Inergen in',pw=0)
    F=forge(s);R=[s.m('Refining','Refine Cu') for _ in range(2)];M=s.m('Moulding','Canister');P=s.m('Packaging','Packaging')
    for r in R: s.belt('DEPOT',r,'Cuprium Ore');s.belt(r,M,'Cuprium')
    s.pipe(w,[F]+R,'Clean Water');treat(s,R);s.pipe(gas,[M],'Inergen')
    s.belt(M,P,'Cuprium Canister');s.belt(F,P,'Xiranite');s.belt(P,'PAC','Separator Core');s.belt(P,'PAC','Separator Core');yazc(s);s.prod=['Separator Core 60/min','Yazhen Syringe [C] 6/min'];out.append(s)

    NF=int(os.environ.get('NF','4'));n=NF//2
    s=Site('wcity','Wuling · Wuling City','North of the Core AIC',80,80,gap=1)
    L=cross(s,2,8,'LLLL');T=cross(s,2,50,'TTTT')
    gas=s.m('ConduitOut','Xiragen in',pw=0)
    s.ns.append(dict(layer=1,src=s.group(gas,3),dst=gas_cells(s,L)+gas_cells(s,T),item='Xiragen',merge=False))
    F=[forge(s) for _ in range(NF)]
    for k in range(0,NF,2):
        w=s.m('ConduitOut',f'Water in {k//2+1}',pw=0);s.pipe(w,F[k:k+2],'Clean Water')
    Lo=[];To=[]
    for k in range(NF):
        c,lst=(L,Lo) if k<n else (T,To)
        i,o=lane(s,c,'Xiranite','');net(s,s.group(F[k],1),i,'Xiranite');lst.append(o)
    for lo,to in zip(Lo,To):
        E=s.m('Equil','Equilibrium');net(s,lo,s.group(E,0),'Luminarite');net(s,to,s.group(E,0),'Turbidarite');s.belt(E,'PAC','Heavy Xiranite')
    E=s.m('Equil','Equilibrium');Cu=0
    for c,itm in ((L,'L-Cuprium'),(T,'T-Cuprium')):
        for _ in range(2):
            Cu+=1;R=s.m('Refining','Refine Cu');s.belt('DEPOT',R,'Cuprium Ore')
            w=s.m('ConduitOut',f'Water in Cu{Cu}',pw=0);s.pipe(w,[R],'Clean Water');treat(s,[R])
            i,o=lane(s,c,'Cuprium','');net(s,s.group(R,1),i,'Cuprium');net(s,o,s.group(E,0),itm)
    FH=s.m('Fitting','Fitting');s.belt(E,FH,'Hetonite');s.belt(FH,'PAC','Hetonite Part')
    s.prod=[f'Heavy Xiranite {12*n}/min','Hetonite Part 6/min',f'Forge of Sky ×{NF}'];out.append(s)

    s=Site('olddam','Wuling · Old Dam','South Wuling',65,65,gap=2)
    lc(s,1);lc(s,2)
    for _ in range(3):
        b=s.m('Bank','Bank',pw=0);s.belt('DEPOT',b,'LC Wuling Battery')
    F=forge(s);RC=s.m('Reactor','Liquid Xiranite');s.belt(F,RC,'Xiranite')
    w=s.m('ConduitOut','Water in 3',pw=0);s.pipe(w,[F,RC],'Clean Water')
    s.pipe(RC,[s.m('Tank','Liquid Xir tank',pw=0)],'Liquid Xiranite')
    s.prod=['LC Wuling Battery 12/min','Liquid Xiranite 30/min','Thermal Bank ×3'];out.append(s)
    return out

def event():
    s=Site('wcityev','Wuling · Wuling City (event mode: CuPKG)','North of the Core AIC',80,80,gap=1)
    L=cross(s,2,8,'LLLL');T=cross(s,2,50,'TTTT')
    gas=s.m('ConduitOut','Xiragen in',pw=0)
    s.ns.append(dict(layer=1,src=s.group(gas,3),dst=gas_cells(s,L)+gas_cells(s,T),item='Xiragen',merge=False))
    F=[forge(s) for _ in range(3)]
    w=s.m('ConduitOut','Water in 1',pw=0);s.pipe(w,F[:2],'Clean Water')
    w=s.m('ConduitOut','Water in 2',pw=0);s.pipe(w,F[2:],'Clean Water')
    E=s.m('Equil','Equilibrium');PL=s.m('Packaging','Packaging');PT=s.m('Packaging','Packaging')
    i,o=lane(s,L,'Xiranite','');net(s,s.group(F[0],1),i,'Xiranite');net(s,o,s.group(PL,0),'Luminarite')
    i,o=lane(s,L,'Xiranite','');net(s,s.group(F[1],1),i,'Xiranite');net(s,o,s.group(E,0),'Luminarite')
    i,o=lane(s,T,'Xiranite','');net(s,s.group(F[2],1),i,'Xiranite');net(s,o,s.group(E,0),'Turbidarite')
    s.belt(E,PT,'Heavy Xiranite')
    k=0
    for c,n,itm,P in ((L,2,'L-Cuprium',PL),(T,3,'T-Cuprium',PT)):
        for _ in range(n):
            k+=1;R=s.m('Refining','Refine Cu');s.belt('DEPOT',R,'Cuprium Ore')
            w=s.m('ConduitOut',f'Water in Cu{k}',pw=0);s.pipe(w,[R],'Clean Water');treat(s,[R])
            i,o=lane(s,c,'Cuprium','');net(s,s.group(R,1),i,'Cuprium')
            Fi=s.m('Fitting','Fitting');net(s,o,s.group(Fi,0),itm);s.belt(Fi,P,itm+' Part')
    s.belt(PL,'PAC','CuPKG Luminarite Component');s.belt(PT,'PAC','CuPKG Heavy IC')
    s.prod=['CuPKG Luminarite Component 30/min','CuPKG Heavy IC 30/min']
    return s
