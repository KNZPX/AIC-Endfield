import subprocess
from render import S
def split(s,pyl,R,extra=()):
    if s.W<=50 and s.H<=50: return None
    rects=[(m['x'],m['y'],m['w'],m['h']) for m in s.ms if m['t'] not in ('Bus','BusL')]+[(x,y,2,2) for x,y in pyl]+list(extra)
    E=[]
    for n,d0,d1,c in R:
        for a,b in zip(c,c[1:]):
            if a[0]!=b[0]: E.append((0,max(a[0],b[0]),a[1]))
            else: E.append((1,max(a[1],b[1]),a[0]))
    inp=f'{s.W} {s.H} {len(rects)}\n'+''.join('%d %d %d %d\n'%r for r in rects)+f'{len(E)}\n'+''.join('%d %d %d\n'%e for e in E)
    out=subprocess.run(['./cut'],input=inp,capture_output=True,text=True,check=True).stdout.split('\n')
    cost=int(out[0].split()[1]);B=[tuple(map(int,l.split()[1:])) for l in out if l.startswith('B ')]
    B.sort(key=lambda b:(b[1],b[0]))
    return B,cost//1000000,cost%10000
def overlay(B):
    o=''
    for i,(x,y,w,h) in enumerate(B):
        o+=f'<rect x="{x*S+3}" y="{y*S+3}" width="{w*S-6}" height="{h*S-6}" fill="none" stroke="#e03131" stroke-width="7" stroke-dasharray="26 14"/>'
        t=f'{"ABCDEFGHIJKLMNOPQRSTUVWXYZ"[i]} · {w}×{h}';tw=len(t)*15+24
        o+=f'<rect x="{x*S+12}" y="{y*S+12}" width="{tw}" height="40" rx="8" fill="#e03131"/><text x="{x*S+12+tw/2:g}" y="{y*S+40}" text-anchor="middle" font-size="24" font-weight="700" fill="#fff">{t}</text>'
    return o
