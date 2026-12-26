# collect every factory's layout (the same data the boards are drawn from) into data.json for the viewer
import json,re,pickle,collections,os
src=open('all_boards.py').read()
exec(compile(src[:src.index('sizes={};sites=')],'all_boards_head','exec'))
import evd,evc,blocks
from render import load,validate,S,D,ITEM,PIPE,ORE,MC,label,uri,BASE
evc.MAKE['wcity_all']=lambda gap=2: evd.wcity_all(2)
base={s.key:s for s in build()}
sites_=[('F%d'%(i+1),base[k]) for i,k in enumerate(('core4','infra','recon','refugee'))]
for n,k in zip((5,6,7,8,9),('brick','cardiac_y','xiran_b','wcity_all','olddam_b1')):
    sites_.append(('F%d'%n,(evc.MAKE.get(k) or MK[k])()))
FULL={'Cu':'Cuprium ore','Fe':'Ferrium ore','Ori':'Originium ore','Am':'Amethyst ore','Batt':'Battery'}
MN={'ConduitOut':'Conduit outlet','ConduitIn':'Conduit inlet','Seed':'Seed-Picking Unit','ForgeSky':'Forge of the Sky','Bank':'Thermal Bank','Equil':'Forge of Equilibrium','Gearing':'Gearing Unit','WTU':'Waste Treatment Unit','GDU':'Gas Dispersing Unit','Tank':'Fluid Tank','Reactor':'Reactor Crucible','PAC':'PAC','Array':'Array zone','Refining':'Refining Unit','Shredding':'Shredding Unit','Planting':'Planting Unit','Grinding':'Grinding Unit','Moulding':'Moulding Unit','Fitting':'Fitting Unit','Filling':'Filling Unit','Packaging':'Packaging Unit','SupplyPort':'Rebuilding Supply Port'}
icons={};out=[]
def icon(n):
    u=uri(n) if n else None
    if u: icons[n]=u
    return n if u else ''
for code,s in sites_:
    pyl,R=load(s)
    if s.key=='wcity_all': R=pickle.load(open('wcity_all.R.pkl','rb'))
    br=validate(s,pyl,R)
    # check against the boards in project/ when they exist
    miss=None
    pf=[x for x in (os.listdir('project') if os.path.isdir('project') else []) if x.endswith('.dc.html') and x.startswith(('F' if int(code[1])<5 else 'B')+code[1])]
    if pf:
        html_=open('project/'+pf[0]).read();miss=0
        for n,d0,d1,c in R:
            P=[((q[0]+.5)*S,(q[1]+.5)*S) for q in c]
            if d0>=0: P.insert(0,(P[0][0]-D[d0][0]*S/2,P[0][1]-D[d0][1]*S/2))
            P.append((P[-1][0]-D[d1][0]*S/2,P[-1][1]-D[d1][1]*S/2))
            if ' '.join(f'{x:g},{y:g}' for x,y in P) not in html_: miss+=1
    print(code,s.name,'lines',len(R),'not on board' if miss is not None else 'no board to compare',miss if miss is not None else '')
    def port(g):
        m,side,c=s.gs[g]
        return m
    makes={}
    for gi,(gm,sd,_) in enumerate(s.gs):
        if gm>=0 and sd==1:
            for net in s.ns:
                if net['src']==gi: makes.setdefault(gm,net['item'])
    B=[];bid={}
    for i,m in enumerate(s.ms):
        if m['t'] in ('Bus','BusL','Cross'): continue
        t=m['t'];nm=MN.get(t,t)
        if t=='PAC' and s.key not in ('core4','wcity','wcityev','wcity_b','wcity_all','zoneN','zoneE'): nm='Sub-PAC'
        a,b=label(m) if t not in ('PAC','Array') else (nm,'')
        if t.startswith('Conduit'): a,b='Conduit',('out ' if t=='ConduitOut' else 'in ')+m['label'].replace(' in','').replace(' out','')
        ports=[]
        for side in (0,1):
            if any(gm==i and sd==side for gm,sd,_ in s.gs): ports.append([(BASE[side]+m['r'])%4,side])
        bid[i]=len(B)
        B.append(dict(x=m['x'],y=m['y'],w=m['w'],h=m['h'],n=nm,a=a,b=b,l=m['label'],c=MC.get(t,'#17202b' if t=='PAC' else '#efe9fa'),ic=icon(makes.get(i,'')),mk=makes.get(i,''),p=ports,t=t))
    # depot unloaders
    used={}
    for n,d0,d1,c in R:
        if s.ns[n]['src']==s.depot and d0>=0: used[c[0]]=(d0,ORE[s.ns[n]['item']],s.ns[n]['item'])
    U=[]
    for q,(d,short,item) in used.items():
        x,y=q;r=(x-1,y+1,3,1) if d==0 else (x+1,y-1,1,3)
        U.append(dict(x=r[0],y=r[1],w=r[2],h=r[3],n=FULL.get(short,short),c=ITEM[item],d=d))
    crosses=[];lanein={};laneout={}
    for c in s.crosses:
        x0,y0=c['x'],c['y'];R_=lambda x,y,w,h:[x0+23-x-w,y0+23-y-h,w,h]
        fr=[dict(r=R_(fx,fy,5,5),k=k) for (fx,fy),k in zip(((9,0),(18,9),(9,18),(0,9)),c['kinds'])]
        P=lambda x,y:[x0+22.5-x,y0+22.5-y]
        lanes=[]
        for k,itm in enumerate(c['lanes']):
            o_={'Xiranite':'Luminarite' if c['kinds'][0]=='L' else 'Turbidarite','Cuprium':'L-Cuprium' if c['kinds'][0]=='L' else 'T-Cuprium'}[itm]
            if c['kinds']=='LTLT': o_={'Xiranite':'Equiranite','Cuprium':'Equprium'}[itm]
            lanes.append(dict(i=itm,o=o_,a=[P(8-k,-.5),P(8-k,10+k),P(11.5,10+k)],b=[P(11.5,10+k),P(17-k,10+k),P(17-k,22.5)],ca=ITEM[itm],cb=ITEM.get(o_,'#5f3dc4')))
        crosses.append(dict(area=[x0,y0,23,23],core=R_(9,9,5,5),forges=fr,lanes=lanes,
            name='Array E2 (L×2 + T×2)' if c['kinds']=='LTLT' else 'Array '+c['kinds'][0]+' T4 (×4)',ip=[P(14,10+k if k<3 else 14) for k in range(len(c['lanes']))] if c['kinds']=='LTLT' else []))
    def end(g,cell,isdst):
        m=s.gs[g][0]
        if m>=0: return ['b',bid[m]]
        if g==s.depot: return ['depot']
        for ci,c in enumerate(s.crosses):
            x0,y0=c['x'],c['y']
            if x0<=cell[0]<x0+23 or True:
                for gx,gy,gd in s.gs[g][2]:
                    if (gx,gy)==cell and -1<=gx-x0<=23 and -1<=gy-y0<=23: return ['array',ci]
        return ['pt']
    L=[];per=collections.Counter()
    for n,d0,d1,c in R:
        net=s.ns[n];k=per[n];per[n]+=1;ly=net['layer']
        P=[[q[0]+.5,q[1]+.5] for q in c]
        if d0>=0: P.insert(0,[P[0][0]-D[d0][0]/2,P[0][1]-D[d0][1]/2])
        P.append([P[-1][0]-D[d1][0]/2,P[-1][1]-D[d1][1]/2])
        T_=[P[0]]
        for i in range(1,len(P)-1):
            if (P[i][0]-T_[-1][0])*(P[i+1][1]-P[i][1])!=(P[i][1]-T_[-1][1])*(P[i+1][0]-P[i][0]): T_.append(P[i])
        T_.append(P[-1])
        L.append(dict(net=n,ly=ly,i=net['item'],col=(ITEM if ly==0 else PIPE)[net['item']],p=T_,n=len(c),y=d0<0,rev=bool(net.get('merge',False)),
            f=end(net['src'],c[0],False),t=end(net['dst'][k],c[-1],True)))
        icon(net['item'])
    cut=blocks.split(s,pyl,R) if max(s.W,s.H)>50 else None
    out.append(dict(code=code,name=s.name,where=s.where,W=s.W,H=s.H,prod=s.prod,b=B,u=U,x=crosses,l=L,br=br,pyl=pyl,
        gdu=[[m['x']-5,m['y']-5,13,13] for m in s.ms if m['t']=='GDU'],cut=[list(r) for r in cut[0]] if cut else []))
json.dump(dict(sites=out,icons=icons),open('data.json','w'),separators=(',',':'))
import os;print('bytes',os.path.getsize('data.json'),'icons',len(icons))
