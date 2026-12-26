# All-items boards: wcity_all (F8) and cardiac_y (F6). F5 = brick (evc.py)
import sys
import evc
from sites import *
from planb import scline

def wcity_all(gap=2):
    s=Site('wcity_all','Wuling · Wuling City · all items','North of the Core AIC',80,80,gap=gap)
    L=cross(s,2,8,'LLLL');T=cross(s,2,50,'TTTT')
    gas=s.m('ConduitOut','Xiragen in',pw=0)
    s.ns.append(dict(layer=1,src=s.group(gas,3),dst=gas_cells(s,L)+gas_cells(s,T),item='Xiragen',merge=False))
    F=[forge(s) for _ in range(3)]
    w=s.m('ConduitOut','Water in 1',pw=0);s.pipe(w,F[:2],'Clean Water')
    w=s.m('ConduitOut','Water in 2',pw=0);s.pipe(w,F[2:],'Clean Water')
    E=s.m('Equil','Equilibrium');H=s.m('Equil','Equilibrium')
    PL=s.m('Packaging','Packaging');PT=s.m('Packaging','Packaging');SP=s.m('SupplyPort','Supply Port',3,3)
    i,o=lane(s,L,'Xiranite','');net(s,s.group(F[0],1),i,'Xiranite');net(s,o,s.group(PL,0),'Luminarite')
    i,o=lane(s,L,'Xiranite','');net(s,s.group(F[1],1),i,'Xiranite');net(s,o,s.group(E,0),'Luminarite')
    i,o=lane(s,T,'Xiranite','');net(s,s.group(F[2],1),i,'Xiranite');net(s,o,s.group(E,0),'Turbidarite')
    s.belt(E,PT,'Heavy Xiranite');s.belt(E,'PAC','Heavy Xiranite')
    k=0;R0=[]
    for c,itm,P in ((L,'L-Cuprium',PL),(T,'T-Cuprium',PT)):
        for j in range(2):
            k+=1;R=s.m('Refining','Refine Cu');R0.append(R);s.belt('DEPOT',R,'Cuprium Ore')
            w=s.m('ConduitOut',f'Water in Cu{k}',pw=0);s.pipe(w,[R],'Clean Water')
            i,o=lane(s,c,'Cuprium','');net(s,s.group(R,1),i,'Cuprium')
            if j==0:
                Fi=s.m('Fitting','Fitting');net(s,o,s.group(Fi,0),itm);s.belt(Fi,P,itm+' Part')
            else: net(s,o,s.group(H,0),itm)
    treat(s,R0[1:])
    FH=s.m('Fitting','Fitting');s.belt(H,FH,'Hetonite');s.belt(FH,'PAC','Hetonite Part')
    s.belt(PL,SP,'CuPKG Luminarite Component');s.belt(PT,SP,'CuPKG Heavy IC')
    scline(s,9,R0[0])
    b=s.m('Bank','Bank',pw=0);s.belt('DEPOT',b,'SC Wuling Battery')
    s.prod=['CuPKG Luminarite Component 15/min','CuPKG Heavy IC 10/min','Hetonite Part 3/min','Heavy Xiranite 8/min','SC Wuling Battery 6/min','Thermal Bank ×1']
    return s

def cardiac_y(gap=1,extra=0):
    s=Site('cardiac_y','Wuling · Cardiac Remediation · Yazhen + Liquid Xiranite','Marker Stone',50,50,gap=gap)
    w=s.m('ConduitOut','Water in Cu',pw=0);w2=s.m('ConduitOut','Water in Pl',pw=0)
    R=[s.m('Refining','Refine Cu') for _ in range(2)]
    for r in R: s.belt('DEPOT',r,'Cuprium Ore')
    s.pipe(w,R,'Clean Water');treat(s,R)
    PL=s.m('Planting','Planting Yazhen');SD=s.m('Seed','Seed-Picking');SH=s.m('Shredding','Shred Yazhen')
    s.belt(PL,SD,'Yazhen');s.belt(SD,PL,'Yazhen seed');s.belt(PL,SH,'Yazhen')
    RC=s.m('Reactor','Reactor');FL=s.m('Filling','Filling')
    s.belt(SH,RC,'Yazhen Powder');s.pipe(w2,[PL,RC],'Clean Water');s.pipe(RC,[FL],'Yazhen Solution')
    P=s.m('Packaging','Packaging');M=s.m('Moulding','Moulding')
    Fi=s.m('Fitting','Fitting');s.belt(R[0],Fi,'Cuprium');s.belt(Fi,P,'Cuprium Part')
    s.belt(R[1],M,'Cuprium');s.belt(M,FL,'Cuprium Bottle');s.belt(FL,P,'Filled Bottle');s.belt(P,'PAC','Yazhen Syringe [A]')
    F=forge(s);RL=s.m('Reactor','Liq. Xir');s.belt(F,RL,'Xiranite')
    w3=s.m('ConduitOut','Water in Xir',pw=0);s.pipe(w3,[F,RL],'Clean Water')
    s.pipe(RL,[s.m('Tank','Liquid Xir tank',pw=0)],'Liquid Xiranite')
    s.prod=['Yazhen Syringe [A] 3/min','Liquid Xiranite 30/min']
    return s
evc.MAKE.update({'wcity_all':wcity_all,'cardiac_y':cardiac_y})

if __name__=='__main__':
    import os
    evc.MAKE['wcity_all']=lambda gap=2: wcity_all(2)
    k=sys.argv[1];sys.argv=sys.argv[:2];evc.solve(k,int(os.environ.get('B','560')))
