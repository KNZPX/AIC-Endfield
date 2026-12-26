# re-route one belt on its own (same start and end), leaving every other line where it is
import heapq,collections
D=[(0,-1),(1,0),(0,1),(-1,0)]
def axes(c,i,d0):
    if i==0 and d0<0: return None
    if 0<i<len(c)-1 and (c[i-1][0]==c[i+1][0] or c[i-1][1]==c[i+1][1]): return 'v' if c[i-1][0]==c[i][0] else 'h'
    return 'x'
def reroute(s,pyl,R,idx):
    n,d0,d1,c=R[idx];layer=s.ns[n]['layer']
    block={(x+a,y+b) for m in s.ms for x,y in [(m['x'],m['y'])] for a in range(m['w']) for b in range(m['h'])}
    block|={(x+a,y+b) for x,y in pyl for a in (0,1) for b in (0,1)}
    used=collections.defaultdict(list)
    for j,(m,e0,e1,p) in enumerate(R):
        if j==idx or s.ns[m]['layer']!=layer: continue
        for i,q in enumerate(p):
            a=axes(p,i,e0)
            if a: used[q].append(a)
    start,end=c[0],c[-1];assert start not in used and end not in used
    Q=[(0,0,start,-1,[start])];best={};k=0
    while Q:
        cost,_,q,d,path=heapq.heappop(Q)
        if q==end: break
        for nd,(dx,dy) in enumerate(D):
            if d>=0 and (nd+2)%4==d: continue
            if q in used and nd!=d: continue          # no turning on a bridge
            p=(q[0]+dx,q[1]+dy)
            if not(0<=p[0]<s.W and 0<=p[1]<s.H) or p in block or p in path: continue
            if p in used and (p==end or used[p]!=['h' if nd in (0,2) else 'v']): continue
            nc=cost+1+(0.3 if d>=0 and nd!=d else 0)+(1.5 if p in used else 0)
            if nc<best.get((p,nd),1e9):
                best[(p,nd)]=nc;k+=1;heapq.heappush(Q,(nc,k,p,nd,path+[p]))
    else: return R
    return R[:idx]+[(n,d0,d1,path)]+R[idx+1:]

def route(s,pyl,R,idx,ripped,pen=None,hist={}):
    # like reroute; with pen set, lines may be run over at a price (they are ripped up and re-laid afterwards)
    n,d0,d1,c=R[idx];layer=s.ns[n]['layer']
    block={(x+a,y+b) for m in s.ms for x,y in [(m['x'],m['y'])] for a in range(m['w']) for b in range(m['h'])}
    block|={(x+a,y+b) for x,y in pyl for a in (0,1) for b in (0,1)}
    used=collections.defaultdict(list);ends={}
    for j,(m,e0,e1,p) in enumerate(R):
        if j==idx or j in ripped or s.ns[m]['layer']!=layer: continue
        for i,q in enumerate(p):
            a=axes(p,i,e0)
            if a: used[q].append((a,j))
    from render import ports
    net=s.ns[n];kk=sum(1 for r in R[:idx] if r[0]==n)
    ports_taken={q for j,(m,e0,e1,p) in enumerate(R) if j!=idx and j not in ripped and s.ns[m]['layer']==layer for q in (p[0],p[-1])}
    starts=[q for q in ports(s,net['src']) if q not in ports_taken] if d0>=0 else [c[0]]
    ends={q for q in ports(s,net['dst'][kk]) if q not in ports_taken}
    Q=[];best={};k=0;it=0
    for q in starts:
        if q in block or not(0<=q[0]<s.W and 0<=q[1]<s.H): continue
        u=used.get(q);new=set()
        if u and d0>=0: new={j for a,j in u}
        if new and pen is None: continue
        k+=1;heapq.heappush(Q,(sum(pen*(1+hist.get(j,0)) for j in new) if new else 0,k,q,-1,(q,),tuple(new)))
    while Q and it<200000:
        cost,_,q,d,path,hit=heapq.heappop(Q);it+=1
        if q in ends and len(path)>1: return list(path),set(hit)
        for nd,(dx,dy) in enumerate(D):
            if d>=0 and (nd+2)%4==d: continue
            p=(q[0]+dx,q[1]+dy)
            if not(0<=p[0]<s.W and 0<=p[1]<s.H) or p in block or p in path or p in ports_taken: continue
            new=set()
            need='h' if nd in (0,2) else 'v'
            u=used.get(p)
            if u and (len(u)>1 or u[0][0]!=need or p in ends): new|={j for a,j in u}
            uq=used.get(q)
            if uq and nd!=d: new|={j for a,j in uq}
            new-=set(hit)
            if new and pen is None: continue
            nc=cost+1+(0.3 if d>=0 and nd!=d else 0)+(1.5 if u else 0)+sum(pen*(1+hist.get(j,0)) for j in new)
            if nc<best.get((p,nd),1e9):
                best[(p,nd)]=nc;k+=1;heapq.heappush(Q,(nc,k,p,nd,path+(p,),hit+tuple(new)))
    return None

def rip(s,pyl,R,first,caps,rounds=4000,seed=0):
    # re-lay the lines in first, each no longer than its cap, moving whatever they run over
    import random
    rnd=random.Random(seed);R=list(R);todo=list(first);hist=collections.Counter();out=set(first)
    pen=rnd.choice((2,4,8,15,30))
    for it in range(rounds):
        if not todo: return R
        j=todo.pop(rnd.randrange(len(todo)) if len(todo)>1 else 0)
        res=route(s,pyl,R,j,out,pen=pen*(0.5+rnd.random()),hist=hist)
        if res is None: return None
        path,hit=res
        if len(path)>caps[j]:
            res=route(s,pyl,R,j,set(out),pen=0.2,hist={})
            if res is None or len(res[0])>caps[j]: return None
            path,hit=res
        n,d0,d1,_=R[j];net=s.ns[n];kk=sum(1 for r in R[:j] if r[0]==n)
        from render import ports
        R[j]=(n,ports(s,net['src'])[path[0]] if d0>=0 else d0,ports(s,net['dst'][kk])[path[-1]],path);out.discard(j)
        for h in hit:
            if h not in out:
                if R[h][1]<0: return None
                out.add(h);todo.append(h);hist[h]+=1
    return None
