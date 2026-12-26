# Adds Gas Dispersing Units (Stable ENV) after routing: 3x3 unit, 13x13 area, forge fully inside.
from collections import deque
D=[(0,-1),(1,0),(0,1),(-1,0)]
def add_gas(s,pyl,R):
    from render import ports
    forges=[m for m in s.ms if m['t']=='ForgeSky']
    if not forges: return R
    occ=set()
    for m in s.ms: occ|={(x,y) for x in range(m['x'],m['x']+m['w']) for y in range(m['y'],m['y']+m['h'])}
    for x,y in pyl: occ|={(x,y),(x+1,y),(x,y+1),(x+1,y+1)}
    routed={q for r in R for q in r[3]}
    z=getattr(s,'zone',None)
    if z: occ|={(x,y) for x in range(z[0],z[0]+z[2]) for y in range(z[1],z[1]+z[3])}
    pipe={}
    for n,d0,d1,c in R:
        if s.ns[n]['layer']!=1: continue
        for i,q in enumerate(c):
            st=0<i<len(c)-1 and (c[i-1][0]==c[i+1][0] or c[i-1][1]==c[i+1][1])
            a=('v' if c[i-1][0]==q[0] else 'h') if st else 'x'
            pipe[q]='x' if q in pipe else a
    def block(x,y): return {(a,b) for a in range(x,x+3) for b in range(y,y+3)}
    def free(x,y): return x>=1 and y>=6 and x+3<s.W and y+3<s.H and not (block(x,y)&(occ|routed)) and not (s.key=='core4' and x<6)
    cover=lambda x,y: {i for i,f in enumerate(forges) if f['x']-3<=x<=f['x']+5 and f['y']-3<=y<=f['y']+5}
    fixed=getattr(s,'gdu',None)
    need=set(range(len(forges)));spots=[]
    if fixed: spots=[(s.ms[i]['x'],s.ms[i]['y']) for i in fixed];need=set()
    while need:
        best=max(((len(cover(x,y)&need),-x-y,x,y) for x in range(s.W) for y in range(s.H) if free(x,y)),default=None)
        assert best and best[0],(s.key,'no spot for Gas Dispersing Unit',need)
        _,_,x,y=best;spots.append((x,y));need-=cover(x,y);occ.update(block(x,y))
    def add(t,label,x,y):
        s.ms.append(dict(t=t,label=label,w=3,h=3,x=x,y=y,r=0,fx=0,pw=0));return len(s.ms)-1
    gdu=fixed or [add('GDU','Gas Disperser',x,y) for x,y in spots]
    def bfs(starts,goals):
        # state (cell, entry dir); a pipe can only cross another pipe straight
        q=deque();prev={}
        for c,d in starts: prev[(c,d)]=None;q.append((c,d))
        while q:
            c,d=q.popleft()
            if c in goals and c not in pipe and (c,d) in prev:
                path=[];k=(c,d)
                while k: path.append(k[0]);k=prev[k]
                return path[::-1],goals[c]
            for nd,(dx,dy) in enumerate(D):
                if d is not None and nd==(d+2)%4: continue
                if c in pipe and prev[(c,d)] is not None and nd!=d: continue
                n=(c[0]+dx,c[1]+dy)
                if not(0<=n[0]<s.W and 0<=n[1]<s.H) or n in occ: continue
                if n in pipe and pipe[n]!=('h' if dx==0 else 'v'): continue
                if (n,nd) not in prev: prev[(n,nd)]=(c,d);q.append((n,nd))
    # gas inlet: free 3x3 spot nearest the first unit
    gx,gy=spots[0]
    cands=sorted((abs(x-gx)+abs(y-gy),x,y) for x in range(s.W) for y in range(s.H) if free(x,y) and abs(x-gx)+abs(y-gy)>=5)
    last=None
    for _,x,y in cands[:200]:
        occ.update(block(x,y));src=add('ConduitOut','Inergen ENV in',x,y)
        sg=s.group(src,3);net=dict(layer=1,src=sg,dst=[],item='Inergen',merge=False);s.ns.append(net);ni=len(s.ns)-1
        new=[];tree=[];ok=True;saved=dict(pipe)
        for g in gdu:
            dg=s.group(g,2);r=None
            for rs in ([0,1,2,3] if not tree else [None]):
                if rs is not None: s.ms[src]['r']=rs
                for rg in range(4):
                    s.ms[g]['r']=rg;goals={c:d for c,d in ports(s,dg).items() if c not in occ}
                    if not tree: starts=[(c,d) for c,d in ports(s,sg).items() if c not in occ and c not in pipe]
                    else: starts=[(c,None) for c in tree if c not in saved]
                    r=bfs(starts,goals) if starts and goals else None
                    if r: break
                if r: break
            if not r: ok=False;break
            path,d1=r
            d0=ports(s,sg)[path[0]] if not tree else -1
            net['dst'].append(dg);new.append((ni,d0,d1,path));tree+=path
            for i,c in enumerate(path):
                st=0<i<len(path)-1 and (path[i-1][0]==path[i+1][0] or path[i-1][1]==path[i+1][1])
                a=('v' if path[i-1][0]==c[0] else 'h') if st else 'x'
                if c not in pipe: pipe[c]=a
        if ok: return R+new
        s.ms.pop();s.ns.pop();del s.gmap[(src,3,())];s.gs.pop();occ.difference_update(block(x,y));pipe.clear();pipe.update(saved)
        for g in gdu: 
            if (g,2,()) in s.gmap and s.gmap[(g,2,())]>=len(s.gs): del s.gmap[(g,2,())]
    raise AssertionError((s.key,'gas pipe not routable'))
