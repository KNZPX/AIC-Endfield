import json,collections,math,html
from flow import *
from icons_lib import uri,img
from render import ITEM,PIPE
out=run()
PW={'Refining':5,'Shredding':5,'Grinding':50,'Planting':20,'Seed':10,'Moulding':10,'Fitting':20,'Filling':20,'Gearing':10,'Packaging':20,'Equil':50,'ForgeSky':50,'Reactor':50,'WTU':50}
TH={'Sandleaf':'Sandleaf','Sandleaf seed':'Sandleaf seed','Yazhen':'Yazhen','Yazhen seed':'Yazhen seed','Buckflower seed':'Buckflower seed','Jincao seed':'Jincao seed','Xiranite':'Xiranite','Heavy Xiranite':'Heavy Xiranite'}
RAW={'Ferrium Ore':'Ferrium Ore','Originium Ore':'Originium Ore','Amethyst Ore':'Amethyst Ore','Cuprium Ore':'Cuprium Ore','Clean Water':'Clean Water','Inergen':'Inergen gas','Xiragen':'Xiragen gas (estimate)'}
MN={'Refining':'Refining','Shredding':'Shredding','Grinding':'Grinding','Planting':'Planting','Seed':'Seed-Picking','Moulding':'Moulding','Fitting':'Fitting','Filling':'Filling','Gearing':'Gearing','Packaging':'Packaging','Equil':'Equilibrium','ForgeSky':'Forge of Sky','Reactor':'Reactor','WTU':'Waste Treatment'}
FINAL=['SC Wuling Battery','CuPKG Luminarite Component','CuPKG Heavy IC','Lucidolite Energy Brick','HC Valley Battery','Buck Capsule [A]','Ferrium Component','Amethyst Component','LC Wuling Battery','Yazhen Syringe [A]','Yazhen Syringe [C]','Jincao Tea','Separator Core','Heavy Xiranite','Hetonite Part','Liquid Xiranite']
def gdus(keys):
    from sites import build
    from planb import MK
    from flow import PB
    from render import load
    n=0
    for s in build()+[MK[k]() for k in PB]:
        if s.key in keys: load(s);n+=sum(m['t']=='GDU' for m in s.ms)
    return n
def col(i): return ITEM.get(i) or PIPE.get(i) or ('#495057')
def fmt(v): return '—' if abs(v)<1e-6 else f'{v:g}' if v==int(v) else f'{v:.1f}'
def mark(i):
    if uri(i): return img(i,40)
    w=i.replace('[A]','').replace('(','').replace(')','').split()
    a=(w[0][:1]+(w[1][:1] if len(w)>1 else w[0][1:2])).upper()
    return f'<span style="width:40px;height:40px;border-radius:6px;background:{col(i)};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:14px;box-shadow:0 0 0 1px rgba(0,0,0,.25)">{a}</span>'
G='display:grid;grid-template-columns:44px minmax(0,1fr) 84px 84px 92px 190px;gap:10px;align-items:center'
def row(i,name,a,b,c,where,hi=False):
    return f'<div style="{G};background:{"#fff3bf" if hi else "#d9dce0"};border-radius:4px;padding:5px 10px;font-size:16px">{mark(i)}<span style="font-weight:600">{name}</span><span style="text-align:right;font-weight:700">{a}</span><span style="text-align:right">{b}</span><span style="text-align:right;font-weight:700">{c}</span><span style="font-size:13px;line-height:1.35;color:#343a40">{where}</span></div>'
def head(t,cols): return f'<div style="font-size:20px;font-weight:700;margin-top:14px">{t}</div><div style="{G};padding:4px 10px;font-size:13px;color:#4d5866;border-bottom:2px solid #868e96"><span></span><span>{cols[0]}</span><span style="text-align:right">{cols[1]}</span><span style="text-align:right">{cols[2]}</span><span style="text-align:right">{cols[3]}</span><span>{cols[4]}</span></div>'
def arc(cx,cy,r,a0,a1,color,w):
    p=lambda a:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
    x0,y0=p(a0);x1,y1=p(a1)
    return f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 {1 if a1-a0>180 else 0} 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{color}" stroke-width="{w}"/>'
def gauge(use,cap):
    f=use/cap;s='<svg width="420" height="420" viewBox="0 0 420 420" role="img" aria-label="Power demand against supply">'
    s+='<circle cx="210" cy="210" r="140" fill="none" stroke="#ffe600" stroke-width="14"/><circle cx="210" cy="210" r="118" fill="#e9ecef"/>'
    s+=arc(210,210,172,135,285,'#ced4da',24)+arc(210,210,172,135,135+150*f,'#f59f00',24)
    s+=arc(210,210,172,-45,105,'#74c0fc',24)
    s+=f'<text x="210" y="196" text-anchor="middle" font-size="18" fill="#4d5866">Spare power</text><text x="210" y="252" text-anchor="middle" font-size="56" font-weight="700" fill="#17202b">{cap-use:,}</text>'
    return s+'</svg>'
def box(label,v): return f'<div style="display:flex;justify-content:space-between;align-items:center;background:#212529;color:#fff;border-radius:6px;padding:10px 18px;width:340px;box-sizing:border-box"><span style="font-size:16px">{label}</span><span style="font-size:32px;font-weight:700">{v:,}</span></div>'
sizes={}
NUM=dict(core4='F1',infra='F2',recon='F3',refugee='F4',sky='F5',cardiac='F6',xiran='F7',wcity='F8',olddam='F9',sky_b='F5',cardiac_x='F6',xiran_b='F7',wcity_b='F8',brick='F5',cardiac_y='F6',wcity_all='F8',olddam_b1='F9')
for reg,keys,title,cap,capnote,extra in (
 ('valley',['core4','infra','recon','refugee'],'Valley IV · 4 factories',3500,'3 Thermal Banks × 1,100 (HC Valley) + base 200',0),
 ('wulingB',['brick','cardiac_y','xiran_b','wcity_all','olddam_b1'],'Wuling · 5 factories',6600,'2 Thermal Banks × 3,200 (SC Wuling) + base 200',180)):
    made=collections.Counter();used=collections.Counter();where=collections.defaultdict(list);power=extra;n=collections.Counter()
    for k in keys:
        s,final,m,u=out[k];num=NUM[k]
        made.update(m);used.update(u);power+=sum(PW.get(x['t'],0) for x in s.ms)
        for x in s.ms:
            if x['t'] in PW: n[x['t']]+=1
        for i,v in m.items(): where[i].append(f'{num}: {fmt(v)}')
    if reg=='valley': used['HC Valley Battery']+=4.5
    else:
        if reg=='wuling': used['LC Wuling Battery']+=4.5
        else: used['SC Wuling Battery']+=3
        used['Xiragen']=48
        water={k:30*sum(len(x['dst']) for x in out[k][0].ns if x['item']=='Clean Water') for k in keys}
        used['Clean Water']=sum(water.values())
        used['Inergen']+=6*gdus(keys)
    body=''
    if reg=='wulingB_cmp':
        C='display:grid;grid-template-columns:minmax(0,1fr) 170px 170px;gap:10px;padding:6px 0;border-bottom:1px solid #dee2e6;font-size:16px'
        cmp=[('Wuling sales, bills/min (limit ≈1,716)','1,693.5','1,716 (makes 1,794)'),('Battery made / sellable per min','LC 18 / 13.5','SC 12 / 9'),('Yazhen Syringe [C] per min','6','3'),('Power used / supply','3,435 / 5,000','4,225 / 6,600'),('Originium ore per min (cap 540)','540','480'),('Machines','153','173'),('Water pumps','16','18')]
        body+='<div style="background:#fff;border:2px solid #8a2b5c;border-radius:10px;padding:14px 18px"><div style="font-size:20px;font-weight:700">Plan A vs Plan B (Wuling only, Valley IV is the same)</div><div style="'+C+';font-weight:700"><span></span><span>Plan A</span><span>Plan B</span></div>'+''.join(f'<div style="{C}"><span>{a}</span><span>{b}</span><span style="font-weight:700">{c}</span></div>' for a,b,c in cmp)+'</div>'
    fin=[i for i in FINAL if i in made]
    cols=['Item','Made/min','Used/min','Stored/min','Made in (per min)']
    body+=head('Final products',cols)+''.join(row(i,TH.get(i,i),fmt(made[i]),fmt(used[i]),fmt(made[i]-used[i]),' · '.join(where[i]),True) for i in fin)
    body+=head('Intermediates',cols)+''.join(row(i,TH.get(i,i),fmt(made[i]),fmt(used[i]),fmt(made[i]-used[i]),' · '.join(where[i])) for i in [y for x in ORDER for y in (x,x+' seed')] if i in made and i not in fin)
    raws=[i for i in RAW if used.get(i)]
    def src(i):
        if i=='Clean Water': return ' · '.join(f'{NUM[k]}: {fmt(water[k])}' for k in keys if water[k])
        t=' · '.join(f'{NUM[k]}: {fmt(out[k][3][i])}' for k in keys if out[k][3].get(i))
        return t or (NUM[keys[3]]+': ~48' if i=='Xiragen' else 'Gas Dispersing Units + '+NUM[keys[2]])
    body+=head('Raw inputs to supply',['Input','','','Used/min','Used in'])+''.join(row(i,RAW[i],'','',fmt(used[i]),src(i)) for i in raws)
    mc=''.join(f'<div style="display:flex;justify-content:space-between;font-size:15px;line-height:1.8"><span>{MN[t]}</span><b>×{c}</b></div>' for t,c in n.most_common())
    left=f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{box("Power demand",power)}{gauge(power,cap)}{box("Power supply",cap)}<div style="font-size:14px;color:#4d5866;text-align:center;max-width:340px">{capnote}<br>Mining rigs not included</div><div style="background:#fff;border-radius:8px;padding:14px 18px;width:340px;box-sizing:border-box;margin-top:10px"><div style="font-weight:700;margin-bottom:6px">Machines in region</div>{mc}</div></div>'
    rows=len(made)+len(raws);h=rows*56+520
    name={'valley':'H0_valley','wuling':'H1_wuling','wulingB':'H3_wuling_planB'}[reg]+'.dc.html';sizes[name]=(1456,h,'Production · '+title)
    open('project/'+name,'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Production overview {title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap">
<style>body{{margin:0}}</style>
</helmet>
<div style="width:1456px;min-height:{h}px;box-sizing:border-box;padding:32px;background:#f1f3f5;color:#17202b;font-family:'IBM Plex Sans',system-ui,sans-serif">
<h1 style="margin:0 0 4px;font-size:32px">Production overview · {title}</h1>
<div style="font-size:15px;color:#4d5866;margin-bottom:18px">Planned figures with full supply and free storage, not measured in game</div>
<div style="display:grid;grid-template-columns:420px minmax(0,1fr);gap:28px;align-items:start">{left}<div style="display:flex;flex-direction:column;gap:6px">{body}</div></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1456,"height":{h}}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script>
</body>
</html>''')
    print(name,h,power,{i:(made[i],used[i]) for i in fin},{i:used[i] for i in raws})
c=json.load(open('project/canvas.json'))
x=-1500
for name,(w,h,t) in sizes.items():
    c['boards'][name]=dict(x=x,y=-(max(v[1] for v in sizes.values())+160),w=w,h=h,expand='fill',title=t);x+=w+100
c['order']=list(sizes)+[k for k in c['order'] if k not in sizes]
json.dump(c,open('project/canvas.json','w'),ensure_ascii=False)
