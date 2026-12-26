# Plan B: SC Wuling Battery
import sites
from sites import *

def scline(s,n,cu):
    sd=[loop(s,'Sandleaf','Shredding','Shred Sand') for _ in range(2)]
    P=s.m('Packaging','Packaging')
    for i in range(4): s.belt(dop(s,sd[i//2]),P,'Dense Originium')
    F=[forge(s),forge(s)]
    RL=[s.m('Reactor','Liq. Xir') for _ in range(2)]
    RE=[s.m('Reactor','Effluent') for _ in range(2)]
    RX=s.m('Reactor','Xircon')
    w=s.m('ConduitOut',f'Water in {n}',pw=0);s.pipe(w,F+RL,'Clean Water')
    for i in range(2):
        s.belt(F[i],RL[i],'Xiranite');s.pipe(RL[i],[RE[i]],'Liquid Xiranite')
    s.pipe(RX,[RE[0]],'Sewage');s.pipe(cu,[RE[1]],'Sewage')
    s.pipe(RX,RE,'Xircon Effluent',merge=True)
    for r in RE+[RX]: s.pipe(r,[s.m('WTU','Water Treat')],'Inert Effluent')
    R=s.m('Refining','Refine Fe');S=s.m('Shredding','Shred Fe')
    s.belt('DEPOT',R,'Ferrium Ore');s.belt(R,S,'Ferrium');s.belt(S,RX,'Ferrium Powder')
    s.belt(RX,P,'Xircon');s.belt(P,'PAC','SC Wuling Battery')

def cupline(s,plant,product,taken):
    # Cuprium drink line; the first `taken` refiners send their sewage to the SC lines
    w=s.m('ConduitOut','Water in Cu',pw=0);w2=s.m('ConduitOut','Water in Pl',pw=0)
    R=[s.m('Refining','Refine Cu') for _ in range(4)]
    for r in R: s.belt('DEPOT',r,'Cuprium Ore')
    s.pipe(w,R,'Clean Water');treat(s,R[taken:])
    PL=s.m('Planting',f'Planting {plant}');SD=s.m('Seed','Seed-Picking');SH=s.m('Shredding','Shred '+plant)
    s.belt(PL,SD,plant);s.belt(SD,PL,plant+' seed');s.belt(PL,SH,plant)
    RC=s.m('Reactor','Reactor');FL=s.m('Filling','Filling')
    s.belt(SH,RC,plant+' Powder');s.pipe(w2,[PL,RC],'Clean Water');s.pipe(RC,[FL],plant+' Solution')
    P=s.m('Packaging','Packaging');M=s.m('Moulding','Moulding')
    for r in R[:2]:
        F=s.m('Fitting','Fitting');s.belt(r,F,'Cuprium');s.belt(F,P,'Cuprium Part')
    for r in R[2:]: s.belt(r,M,'Cuprium')
    s.belt(M,FL,'Cuprium Bottle');s.belt(FL,P,'Filled Bottle');s.belt(P,'PAC',product)
    return R

def olddam_b(lines=2,gap=1,drink=True):
    s=Site('olddam_b' if lines==2 else 'olddam_b1','Wuling · Old Dam · Plan B','South Wuling',65,65,gap=gap)
    R=cupline(s,'Jincao','Jincao Tea',lines) if drink else None
    for i in range(lines): scline(s,i+1,R[i])
    for _ in range(lines):
        b=s.m('Bank','Bank',pw=0);s.belt('DEPOT',b,'SC Wuling Battery')
    s.prod=[f'SC Wuling Battery {6*lines}/min','Jincao Tea 6/min',f'Thermal Bank ×{lines}'];return s

def sky_b(gap=1):
    s=cup_site('sky','Wuling · Sky King Flats · Plan B','Jingyu Valley','Yazhen Syringe [A]');s.key='sky_b';return s

def cardiac_b(gap=2):
    s=Site('cardiac_b','Wuling · Cardiac Remediation · Plan B','Marker Stone',50,50,gap=gap)
    F=forge(s);RC=s.m('Reactor','Liq. Xir');s.belt(F,RC,'Xiranite')
    w=s.m('ConduitOut','Water in 3',pw=0);s.pipe(w,[F,RC],'Clean Water')
    s.pipe(RC,[s.m('Tank','Liquid Xir tank',pw=0)],'Liquid Xiranite')
    s.prod=['Liquid Xiranite 30/min'];return s

def yazc_half(s):
    w=s.m('ConduitOut','Water in 2',pw=0)
    R=[s.m('Refining','Refine Fe') for _ in range(2)]
    for r in R: s.belt('DEPOT',r,'Ferrium Ore')
    PL=s.m('Planting','Planting Yazhen');SD=s.m('Seed','Seed-Picking');SH=s.m('Shredding','Shred Yazhen')
    s.belt(PL,SD,'Yazhen');s.belt(SD,PL,'Yazhen seed');s.belt(PL,SH,'Yazhen')
    RC=s.m('Reactor','Reactor');FL=s.m('Filling','Filling')
    s.belt(SH,RC,'Yazhen Powder');s.pipe(w,[PL,RC],'Clean Water');s.pipe(RC,[FL],'Yazhen Solution')
    P=s.m('Packaging','Packaging');M=s.m('Moulding','Moulding')
    F=s.m('Fitting','Fitting');s.belt(R[0],F,'Ferrium');s.belt(F,P,'Ferrium Part');s.belt(R[1],M,'Ferrium')
    s.belt(M,FL,'Ferrium Bottle');s.belt(FL,P,'Filled Bottle');s.belt(P,'PAC','Yazhen Syringe [C]')

def xiran_b(gap=1):
    old=sites.yazc;sites.yazc=yazc_half
    try: s=[x for x in sites.build() if x.key=='xiran'][0]
    finally: sites.yazc=old
    s.key='xiran_b';s.name='Wuling · Xiranflow Cloudseeder · Plan B';s.prod=['Separator Core 60/min','Yazhen Syringe [C] 3/min'];return s

MK={'olddam_b1':lambda gap=1: olddam_b(1,gap),'olddam_nodrink':lambda gap=1: olddam_b(2,gap),'olddam_b':olddam_b,'sky_b':sky_b,'cardiac_b':cardiac_b,'xiran_b':xiran_b}
def planb_sites(): return [f() for f in (sky_b,cardiac_b,xiran_b,olddam_b)]

def wcity_b(gap=1):
    old=sites.treat;got=[]
    def t(s,R):
        if s.key=='wcity' and not got: got.append(R[0]);return
        old(s,R)
    sites.treat=t
    try: s=[x for x in sites.build() if x.key=='wcity'][0]
    finally: sites.treat=old
    s.key='wcity_b';s.name='Wuling · Wuling City · Plan B';s.gap=gap
    scline(s,9,got[0])
    b=s.m('Bank','Bank',pw=0);s.belt('DEPOT',b,'SC Wuling Battery')
    s.prod=[q.replace('×4','×6') for q in s.prod]+['SC Wuling Battery 6/min','Thermal Bank ×1'];return s
MK['wcity_b']=wcity_b
def _cardx(gap=1):
    import evc
    return evc.cardx(gap)
MK['cardiac_x']=_cardx
def _brick(gap=1):
    import evc
    return evc.brick(int(open('brick.gap').read()))
def _cardy(gap=1):
    import evd
    return evd.cardiac_y(int(open('cardiac_y.gap').read()))
def _wall(gap=2):
    import evd
    return evd.wcity_all(2)
MK.update({'brick':_brick,'cardiac_y':_cardy,'wcity_all':_wall})
