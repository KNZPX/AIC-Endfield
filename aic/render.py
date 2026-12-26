import collections,html,json
from sites import *
from icons_lib import uri
from gas import add_gas
S=28;BASE={0:0,1:2,2:3,3:1};D=[(0,-1),(1,0),(0,1),(-1,0)]
ITEM={'Equprium':'#e03131','Lucidolite':'#c2255c','Lucidolite Part':'#a61e4d','Lucidolite Energy Brick':'#862e9c','Ferrium Ore':'#5b6570','Originium Ore':'#b07d12','Cuprium Ore':'#c65d21','Yazhen':'#2b8a3e','Yazhen seed':'#8ce99a','Yazhen Powder':'#5c940d','Jincao':'#087f5b','Jincao seed':'#96f2d7','Jincao Powder':'#0ca678','Filled Bottle':'#e64980','Carbon Powder':'#495057','Dense Carbon Powder':'#212529','Stabilized Carbon':'#000000','HC Valley Battery':'#d6336c','HC Wuling Battery':'#d6336c',
'Ferrium':'#7d8894','Ferrium Powder':'#3f4a56','Dense Ferrium':'#1d2b3a','Steel':'#2b6cb0','Steel Bottle':'#0b7285','Steel Part':'#1864ab',
'Cuprium':'#e8590c','Cuprium Part':'#a63d00','Cuprium Bottle':'#d9480f','Cuprium Canister':'#d9480f',
'Sandleaf':'#2f9e44','Sandleaf seed':'#94d82d','Sandleaf Powder':'#74891a','Buckflower':'#087f5b','Buckflower seed':'#63e6be','Buckflower Powder':'#0ca678','Ground Buckflower':'#055f45',
'Originium Powder':'#946200','Dense Originium':'#5c3d00','Carbon':'#343a40','Xiranite':'#6741d9','Hetonite':'#9c36b5','Equiranite':'#5f3dc4','Heavy Xiranite':'#c2255c',
'Amethyst Ore':'#8e44ad','Amethyst Fiber':'#b57edc','Origocrust':'#a98467','Ferrium Component':'#0b3d91','Amethyst Component':'#6a1b9a',
'Luminarite':'#1098ad','Turbidarite':'#087f8c','L-Cuprium':'#f76707','T-Cuprium':'#c92a7a','Buck Capsule [A]':'#c92a2a','Yazhen Syringe [A]':'#c92a2a','Jincao Tea':'#c92a2a','Separator Core':'#c92a2a','Hetonite Part':'#862e9c',
'LC Wuling Battery':'#d6336c','Yazhen Syringe [C]':'#c92a2a','Ferrium Part':'#495057','Ferrium Bottle':'#364fc7','CuPKG Luminarite Component':'#c92a2a','CuPKG Heavy IC':'#a61e4d','T-Cuprium Part':'#a61e4d','L-Cuprium Part':'#d9480f'}
PIPE={'Yazhen Solution':'#37b24d','Jincao Solution':'#099268','Clean Water':'#1c7ed6','Sewage':'#8d5524','Xiragen':'#be4bdb','Inergen':'#0ca6a0','Liquid Xiranite':'#7950f2'}
ORE={'Ferrium Ore':'Fe','Originium Ore':'Ori','Cuprium Ore':'Cu','Amethyst Ore':'Am','HC Valley Battery':'Batt','HC Wuling Battery':'Batt','LC Wuling Battery':'Batt'}
MC={'Refining':'#8a6a3f','Shredding':'#6b4f2a','Grinding':'#24527a','Planting':'#2f6b3a','Seed':'#4d7c59','Moulding':'#a14a12','Fitting':'#b35c00','Filling':'#8a2f2f','Packaging':'#8a2f2f','ForgeSky':'#5a3d8f','Bank':'#444c56','ConduitOut':'#1864ab','ConduitIn':'#6d4c41','Array':'#efe9fa','Equil':'#4527a0','Gearing':'#1b5e75','Reactor':'#0b5351','Cross':'#f4f0fc','PAC':'#17202b','WTU':'#7c5c46','GDU':'#0c8599','Tank':'#5f3dc4'}
def label(m):
    t,l=m['t'],m['label'];v=l.split()
    if t=='Refining': return ('Refine',{'Refine':'Fe','Steel':'Steel','Carbon':'C'}.get(l,l.split()[-1]))
    if t=='Shredding': return ('Shred',{'Fe':'Fe','Orig':'Ori','Sand':'Sand','Buck':'Buck','C':'C','Yazhen':'Yazhen','Jincao':'Jincao'}[v[-1]])
    if t=='Planting': return ('Plant','→Seed' if 'seed' in l else v[-1][:5])
    if t=='Seed': return ('Seed','Picking')
    if t=='Grinding': return ('Grinding','6×4')
    if t=='Moulding': return ('Mould','Canister' if l=='Canister' else 'Bottle')
    if t=='Fitting': return ('Fitting','')
    if t=='Filling': return ('Filling','6×4')
    if t=='Packaging': return ('Packaging','6×4')
    if t=='ForgeSky': return ('Forge','of Sky')
    if t=='Bank': return ('Bank','')
    if t=='Equil': return ('Forge of','Equilibrium')
    if t=='Reactor': return ('Reactor','Solution')
    if t=='Gearing': return ('Gearing','6×4')
    if t=='WTU': return ('Treat','Sewage')
    if t=='GDU': return ('Gas','Spread')
    if t=='Tank': return ('Tank','Liq. Xir')
    return (l,'')
def load(s):
    L=open(s.key+'.out').read().split('\n')
    Ms=[l.split()[1:] for l in L if l.startswith('M ')];assert len(Ms)==len(s.ms)
    for m,(x,y,r) in zip(s.ms,Ms):
        m['x'],m['y'],r=int(x),int(y),int(r);m['r']=r
        if r&1: m['w'],m['h']=m['h'],m['w']
    p=[l for l in L if l.startswith('P ')][0].split()[2:];pyl=[(int(p[i]),int(p[i+1])) for i in range(0,len(p),2)]
    R=[]
    for l in L:
        if l.startswith('R '):
            a=list(map(int,l.split()[1:]));n,d0,d1,k=a[:4];R.append((n,d0,d1,[(a[4+2*i],a[5+2*i]) for i in range(k)]))
    return rot180(s,pyl,add_gas(s,pyl,R))
def rot180(s,pyl,R):
    # turn the whole plan 180 deg so the depot bus sits on the near (bottom) edge; a rotation stays buildable, a mirror would not
    W,H=s.W,s.H
    for m in s.ms: m['x'],m['y'],m['r']=W-m['x']-m['w'],H-m['y']-m['h'],(m['r']+2)%4
    if not getattr(s,'turned',0):
        s.gs=[(m,side,[(W-1-x,H-1-y,(d+2)%4) for x,y,d in c]) for m,side,c in s.gs]
        for c in s.crosses: c['x'],c['y']=W-23-c['x'],H-23-c['y']
        s.turned=1
    f=lambda d: d if d<0 else (d+2)%4
    return [(W-2-x,H-2-y) for x,y in pyl],[(n,f(d0),f(d1),[(W-1-x,H-1-y) for x,y in c]) for n,d0,d1,c in R]
def ports(s,g):
    m,side,c=s.gs[g]
    if m<0: return {(x,y):d for x,y,d in c}
    M=s.ms[m];d=(BASE[side]+M['r'])%4;x,y,w,h=M['x'],M['y'],M['w'],M['h'];o={}
    for i in range(h if d&1 else w):
        p=(x+w,y+i) if d==1 else (x-1,y+i) if d==3 else (x+i,y-1) if d==0 else (x+i,y+h);o[p]=d
    return o
def validate(s,pyl,R):
    occ={}
    def take(x,y,w,h,who):
        for a in range(x,x+w):
            for b in range(y,y+h):
                assert 0<=a<s.W and 0<=b<s.H and (a,b) not in occ,(s.key,'overlap',who,occ.get((a,b)),a,b);occ[(a,b)]=who
    for i,m in enumerate(s.ms): take(m['x'],m['y'],m['w'],m['h'],i)
    for i,(x,y) in enumerate(pyl): take(x,y,2,2,'pylon%d'%i)
    for i,m in enumerate(s.ms):
        if m['pw']: assert any(m['x']<=x+6 and m['x']+m['w']-1>=x-5 and m['y']<=y+6 and m['y']+m['h']-1>=y-5 for x,y in pyl),(s.key,'no power',i)
    per=collections.Counter();use=[collections.defaultdict(list),collections.defaultdict(list)];tree=collections.defaultdict(set)
    for n,d0,d1,c in R:
        net=s.ns[n];k=per[n];per[n]+=1
        assert len(set(c))==len(c),(s.key,'loop',n)
        for a,b in zip(c,c[1:]): assert abs(a[0]-b[0])+abs(a[1]-b[1])==1
        for q in c: assert q not in occ,(s.key,'on block',n,q)
        if d0>=0: assert ports(s,net['src']).get(c[0])==d0,(s.key,'src port',n)
        else: assert c[0] in tree[n],(s.key,'branch',n)
        assert ports(s,net['dst'][k]).get(c[-1])==d1,(s.key,'dst port',n)
        tree[n]|=set(c)
        for i,q in enumerate(c):
            if i==0 and d0<0: continue
            st=0<i<len(c)-1 and (c[i-1][0]==c[i+1][0] or c[i-1][1]==c[i+1][1])
            ax=('v' if c[i-1][0]==q[0] else 'h') if st else 'x'
            use[net['layer']][q].append((n,ax))
    for n,net in enumerate(s.ns): assert per[n]==len(net['dst']),(s.key,'missing',n)
    bridges=[[],[]]
    for l in (0,1):
        for q,u in use[l].items():
            nets={n for n,_ in u}
            if len(nets)>1:
                assert len(u)==2 and {a for _,a in u}=={'h','v'},(s.key,'collision',l,q,u);bridges[l].append(q)
    return bridges
def esc(t): return html.escape(t)
def T(x,y,t,sz=11,fill='#fff',w=700,anc='middle',halo=None):
    h=f' stroke="{halo}" stroke-width="3" paint-order="stroke"' if halo else ''
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{anc}" font-size="{sz}" font-weight="{w}" fill="{fill}"{h}>{esc(t)}</text>'
OUT={'Xiranite':None}
def IM(n,x,y,sz):
    u=uri(n)
    return f'<image href="{u}" x="{x:g}" y="{y:g}" width="{sz}" height="{sz}"/>' if u else ''
def cross_svg(c):
    x0,y0=c['x'],c['y'];o=[]
    R=lambda x,y,w,h,f,st,extra='': f'<rect x="{(x0+23-x-w)*S+2}" y="{(y0+23-y-h)*S+2}" width="{w*S-4}" height="{h*S-4}" rx="8" fill="{f}" stroke="{st}" stroke-width="3" {extra}/>'
    P=lambda x,y:((x0+22.5-x)*S,(y0+22.5-y)*S)
    o.append(R(0,0,23,23,'#f4f0fc','#6741d9','stroke-dasharray="12 8" fill-opacity=".6"'))
    o.append(R(9,9,5,5,'#d9ccf5','#3b2a78'))
    for k,itm in enumerate(c['lanes']):
        out={'Xiranite':'Luminarite' if c['kinds'][0]=='L' else 'Turbidarite','Cuprium':'L-Cuprium' if c['kinds'][0]=='L' else 'T-Cuprium'}[itm]
        if c['kinds']=='LTLT': out={'Xiranite':'Equiranite','Cuprium':'Equprium'}[itm]
        a=[P(8-k,-.5),P(8-k,10+k),P(11.5,10+k)];b=[P(11.5,10+k),P(17-k,10+k),P(17-k,22.5)]
        for pts,col in ((a,ITEM[itm]),(b,ITEM.get(out,'#5f3dc4'))):
            o.append('<polyline points="'+' '.join(f'{x:g},{y:g}' for x,y in pts)+f'" fill="none" stroke="{col}" stroke-width="9" stroke-linejoin="round"/>')
        o.append(T(*P(8-k,3+k*.9),'▲',13))
        o.append(T(*P(17-k,17+k*.9),'▲',13))
    if c['kinds']=='LTLT':
        for k in range(len(c['lanes'])):
            x,y=P(14,10+k if k<3 else 14)
            o.append(f'<rect x="{x-13:g}" y="{y-13:g}" width="26" height="26" rx="5" fill="#fff" stroke="#c92a2a" stroke-width="4"/>'+T(x,y+4,'IP',11,'#c92a2a'))
    for (fx,fy),kind in zip(((9,0),(18,9),(9,18),(0,9)),c['kinds']):
        o.append(R(fx,fy,5,5,'#5a3d8f' if kind=='L' else '#8e3b74','#17202b'))
        o.append(T((x0+20.5-fx)*S,(y0+20-fy)*S,f'Forge of Luminance',11)+T((x0+20.5-fx)*S,(y0+21-fy)*S,f'Type {kind}',20,'#ffd43b'))
    lv='E2 (L×2 + T×2)' if c['kinds']=='LTLT' else c['kinds'][0]+' T4 (×4)'
    o.append(T(*P(11,8),'Array 5×5 · '+lv,16,'#3b2a78',halo='#fff'))
    o.append(T(*P(3.2,21),'4-tile gap between Forge and Array',12,'#3b2a78',400))
    return ''.join(o)
def svg(s,pyl,R,br):
    W,H=s.W,s.H;o=[f'<svg width="{W*S}" height="{H*S}" viewBox="0 0 {W*S} {H*S}" role="img" aria-label="{esc(s.name)}" style="background:#fff;display:block">']
    o.append(f'<defs><pattern id="g-{s.key}" width="{S}" height="{S}" patternUnits="userSpaceOnUse"><path d="M{S} 0H0V{S}" fill="none" stroke="#e1e5ea"/></pattern></defs><rect width="{W*S}" height="{H*S}" fill="url(#g-{s.key})"/>')
    for x,y in pyl:
        o.append(f'<rect x="{(x-5)*S}" y="{(y-5)*S}" width="{12*S}" height="{12*S}" fill="#ffd43b" fill-opacity=".05" stroke="#e0a800" stroke-opacity=".35" stroke-dasharray="6 6"/>')
    C=lambda q:((q[0]+.5)*S,(q[1]+.5)*S)
    for m in s.ms:
        if m['t']=='GDU': o.append(f'<rect x="{(m["x"]-5)*S}" y="{(m["y"]-5)*S}" width="{13*S}" height="{13*S}" fill="#0c8599" fill-opacity=".07" stroke="#0c8599" stroke-width="2" stroke-dasharray="10 6"/>')
    for c in s.crosses: o.append(cross_svg(c))
    for layer in (0,1):
        for n,d0,d1,c in R:
            net=s.ns[n]
            if net['layer']!=layer: continue
            col=(ITEM if layer==0 else PIPE)[net['item']]
            P=[C(q) for q in c]
            if d0>=0: P.insert(0,(P[0][0]-D[d0][0]*S/2,P[0][1]-D[d0][1]*S/2))
            P.append((P[-1][0]-D[d1][0]*S/2,P[-1][1]-D[d1][1]*S/2))
            pts=' '.join(f'{x:g},{y:g}' for x,y in P)
            if layer==0: o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="9" stroke-linejoin="round"/>')
            else: o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="13" stroke-opacity=".9" stroke-linejoin="round"/><polyline points="{pts}" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="7 5"/>')
            rev=net.get('merge',False);idx=list(range(1,len(c)-1,4)) or [0]
            for i in idx:
                a=c[i-1] if i>0 else c[i];b=c[i+1] if i+1<len(c) else c[i]
                dx,dy=b[0]-a[0],b[1]-a[1]
                if dx and dy or not (dx or dy):
                    a=c[i];dx,dy=b[0]-a[0],b[1]-a[1]
                if not (dx or dy): dx,dy=-D[d1][0],-D[d1][1]
                L=abs(dx)+abs(dy);dx,dy=dx/L,dy/L
                if rev: dx,dy=-dx,-dy
                mx,my=C(c[i])
                o.append(f'<path d="M{mx-dx*4-dy*5:g} {my-dy*4+dx*5:g}L{mx+dx*5:g} {my+dy*5:g}L{mx-dx*4+dy*5:g} {my-dy*4-dx*5:g}" fill="none" stroke="{"#fff" if layer==0 else "#000"}" stroke-width="2.5"/>')
            if d0<0:
                x,y=C(c[0]);o.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#fff" stroke="{col}" stroke-width="4"/>'+T(x,y+4,'Y',11,'#000'))
        for x,y in br[layer]:
            o.append(f'<rect x="{x*S+5}" y="{y*S+5}" width="{S-10}" height="{S-10}" rx="4" fill="#ffd43b" stroke="#17202b" stroke-width="1.5"/>'+T(x*S+S/2,y*S+S/2+4,'B',11,'#17202b'))
    # depot bus and unloaders
    bus=lambda x,y,w,h,f: f'<rect x="{x*S+1}" y="{y*S+1}" width="{w*S-2}" height="{h*S-2}" rx="4" fill="{f}" stroke="#17202b" stroke-width="1.5"/>'
    o.append(bus(W-4,H-4,4,4,'#f08c00')+T((W-2)*S,(H-2)*S-2,'Depot bus port',13,'#17202b')+T((W-2)*S,(H-2)*S+15,'4×4',12,'#17202b'))
    for x in range(4,W,8):
        w=min(8,W-x);x1=W-x-w;o.append(bus(x1,H-4,w,4,'#ffe8cc')+T((x1+w/2)*S,(H-2)*S+5,'Bus section 8×4' if w==8 else '',12,'#7a4500'))
    if s.key=='core4':
        o.append(bus(W-4,H-9,4,4,'#f08c00')+T((W-2)*S,(H-7)*S-2,'Bus port 2',13,'#17202b'))
        for y in range(9,H,8):
            h=min(8,H-y);y1=H-y-h;o.append(bus(W-4,y1,4,h,'#ffe8cc')+T((W-2)*S,(y1+h/2)*S,'Bus',12,'#7a4500'))
    used={}
    for n,d0,d1,c in R:
        if s.ns[n]['src']==s.depot and d0>=0: used[c[0]]=(d0,ORE[s.ns[n]['item']],s.ns[n]['item'])
    for k,(q,(d,short,item)) in enumerate(sorted(used.items(),key=lambda a:(a[0][1],a[0][0]))):
        x,y=q
        if d==0: o.append(bus(x-1,y+1,3,1,ITEM[item])+T((x+.5)*S,(y+1)*S+S/2+4,{'Cu':'Cuprium ore','Fe':'Ferrium ore','Ori':'Originium ore','Am':'Amethyst ore','Batt':'Battery'}.get(short,short),11))
        else: o.append(bus(x+1,y-1,1,3,ITEM[item])+T((x+1.5)*S,(y+.5)*S+4,short,10))
    makes={}
    for gi,(gm,sd,_) in enumerate(s.gs):
        if gm>=0 and sd==1:
            for net in s.ns:
                if net['src']==gi: makes.setdefault(gm,net['item'])
    for i,m in enumerate(s.ms):
        if m['t'] in ('Bus','BusL','Cross'): continue
        x,y,w,h,t=m['x']*S,m['y']*S,m['w']*S,m['h']*S,m['t'];cx,cy=x+w/2,y+h/2
        if t=='PAC':
            nm='PAC' if s.key in ('core4','wcity','wcityev','wcity_b','zoneN','zoneE') else 'Sub-PAC'
            o.append(f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="10" fill="#17202b"/><circle cx="{cx}" cy="{cy}" r="{w*.36}" fill="none" stroke="#ffd43b" stroke-width="3"/>'+T(cx,cy-2,nm,30,'#ffd43b')+T(cx,cy+24,'Core 9×9',15)+T(cx,y+18,'▼ input slots',12)+T(cx,y+h-9,'▲ input slots',12))
        elif t=='Array':
            o.append(f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="10" fill="#efe9fa" stroke="#6741d9" stroke-width="3" stroke-dasharray="12 7"/>'+T(cx,cy-16,'Reserved Forge Array zone',24,'#3b2a78')+T(cx,cy+14,f"{m['w']}×{m['h']} tiles",18,'#3b2a78')+T(cx,cy+40,'Place the inside in game (part sizes unknown)',14,'#3b2a78',400))
        else:
            a,b=label(m);f=MC[t]
            o.append(f'<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="6" fill="{f}"/>')
            if t.startswith('Conduit'):
                o.append(T(cx,cy-12,'Conduit',12)+T(cx,cy+4,'outlet' if t=='ConduitOut' else 'inlet',12)+T(cx,cy+22,m['label'].replace(' in','').replace(' out','').replace(' ENV',' ENV'),11,'#ffe066'))
            elif uri(makes.get(i,'')):
                z=44 if min(w,h)>=110 else 36
                o.append(IM(makes[i],cx-z/2,cy-z/2-10,z)+T(cx,cy+z/2+3,a,11 if w<100 else 13)+(T(cx,cy+z/2+17,b,11,'#fff',400) if min(w,h)>=110 else ''))
            else: o.append(T(cx,cy-(1 if b else -4),a,13 if w>=80 else 12)+T(cx,cy+15,b,11,'#fff',400))
            # port side marks
            for side,cc in ((0,'#ffffff'),(1,'#ffd43b')):
                if any(gm==i and sd==side for gm,sd,_ in s.gs):
                    d=(BASE[side]+m['r'])%4
                    r={0:(x+8,y+3,w-16,3),2:(x+8,y+h-6,w-16,3),3:(x+3,y+8,3,h-16),1:(x+w-6,y+8,3,h-16)}[d]
                    o.append(f'<rect x="{r[0]}" y="{r[1]}" width="{r[2]}" height="{r[3]}" fill="{cc}"/>')
    for x,y in pyl:
        o.append(f'<rect x="{x*S+2}" y="{y*S+2}" width="{2*S-4}" height="{2*S-4}" rx="12" fill="#ffd43b" stroke="#17202b" stroke-width="2"/>'+T((x+1)*S,(y+1)*S-2,'Pylon',12,'#17202b')+T((x+1)*S,(y+1)*S+14,'2×2',11,'#17202b'))
    return ''.join(o)+'</svg>'

M=34
def rulers(s,mp):
    # column numbers (left to right) and row numbers (counted from the near side), heavier grid every 5 tiles
    W,H=s.W*S,s.H*S
    head=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}"'
    assert mp.startswith(head)
    mp=f'<svg width="{W+2*M}" height="{H+2*M}" viewBox="{-M} {-M} {W+2*M} {H+2*M}"'+mp[len(head):]
    g=''.join(f'<path d="M{k*S} 0V{H}" stroke="#adb5bd" stroke-width="2"/>' for k in range(0,s.W+1,5))
    g+=''.join(f'<path d="M0 {H-k*S}H{W}" stroke="#adb5bd" stroke-width="2"/>' for k in range(0,s.H+1,5))
    tag=f'fill="url(#g-{s.key})"/>'
    assert tag in mp
    mp=mp.replace(tag,tag+g,1)
    o=''
    def num(x,y,n):
        five=n%5==0
        bg=f'<rect x="{x-13}" y="{y-12}" width="26" height="24" rx="4" fill="#17202b"/>' if five else ''
        return bg+T(x,y+5,str(n),15 if five else 13,'#fff' if five else '#495057',700 if five else 400)
    for i in range(s.W):
        x=i*S+S//2;o+=num(x,-M//2,i+1)+num(x,H+M//2,i+1)
    for j in range(s.H):
        y=H-j*S-S//2;o+=num(-M//2,y,j+1)+num(W+M//2,y,j+1)
    return mp[:mp.rindex('</svg>')]+o+'</svg>'
