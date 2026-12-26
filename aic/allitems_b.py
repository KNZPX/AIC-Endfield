import json,collections
from flow import run
from icons_lib import img
out=run()
V=collections.Counter();W=collections.Counter()
for k,(s,final,made,used) in out.items():
    if k in ('core4','infra','recon','refugee'): V.update(made)
    elif k in ('brick','cardiac_y','xiran_b','wcity_all','olddam_b1'): W.update(made)
ALIAS={'Dense Originium Powder':'Dense Originium','Dense Ferrium Powder':'Dense Ferrium','Ground Buckflower Powder':'Ground Buckflower',
'Buckflower Seed':'Buckflower seed','Sandleaf Seed':'Sandleaf seed','Yazhen Seeds':'Yazhen seed','Jincao Seed':'Jincao seed',
'Cuprium Bottle (Yazhen Solution)':'Cuprium Bottle (Yazhen)','Cuprium Bottle (Jincao Solution)':'Cuprium Bottle (Jincao)'}
def S(rate,*rows): return [(n,r,rate) for n,r in rows]
G=[]
def g(title,items): G.append((title,items))
g('Packaging Unit',S('6',('HC Valley Battery','Steel Part + Dense Originium Powder'),('SC Valley Battery','Ferrium Part + Originium Powder'),('LC Valley Battery','Amethyst Part + Originium Powder'),('HC Wuling Battery','Equiranite + Dense Originium Powder'),('SC Wuling Battery','Xircon + Dense Originium Powder'),('LC Wuling Battery','Xiranite + Dense Originium Powder'),
('Yazhen Syringe [A]','Cuprium Part + Cuprium Bottle (Yazhen)'),('Yazhen Syringe [C]','Ferrium Part + Ferrium Bottle (Yazhen)'),('Jincao Tea','Cuprium Part + Cuprium Bottle (Jincao)'),('Jincao Drink','Ferrium Part + Ferrium Bottle (Jincao)'))+S('60',('Separator Core','Cuprium Canister + Xiranite'))+S('—',('Industrial Explosive','Amethyst Part + Aketine Powder'),('Lucidolite Energy Brick','Lucidolite Part + Dense Originium Powder'),('CuPKG Luminarite Component','L-Cuprium Part + Luminarite'),('CuPKG Heavy IC','T-Cuprium Part + Heavy Xiranite'),('Proto Cuprium Frame','Cuprium Part + Xiranite'),('Proto Xiran-Cuprium Frame','Proto Xiran-Cuprium Part + Heavy Xiranite'),('Xiranite Chubby Lung','Chubby Lung Shell + Proto Cuprium Frame'),('Heavy Xiranite Chubby Lung','Heavy Shell + Proto Xiran-Cuprium Frame'),('Xiranite Gourd','Exp. Xiranite Bottle + Part'),('Xiranite Jade Gourd','Exp. HX Bottle + Atomizer'),('Experimental Xiran-Hue Atomizer','Exp. HX Part + Hetonite')))
g('Gearing Unit (Component)',S('6',('Ferrium Component','Origocrust + Ferrium'),('Amethyst Component','Origocrust + Amethyst Fiber'),('Cryston Component','Packed Origocrust + Cryston Fiber'),('Cuprium Component','Cuprium Part + Xiranite'),('Xiranite Component','Packed Origocrust + Xiranite'),('Hetonite Component','Hetonite Part + Heavy Xiranite'),('Pyrrolite Component','Pyrrolite Part + Heavy Xiranite')))
g('Filling Unit (medicine / canned food)',S('6',('Buck Capsule [A]','Steel Bottle + Ground Buckflower Powder'),('Buck Capsule [B]','Ferrium Bottle + Buckflower Powder'),('Buck Capsule [C]','Amethyst Bottle + Buckflower Powder'),('Canned Citrome [A]','Steel Bottle + Ground Citrome Powder'),('Canned Citrome [B]','Ferrium Bottle + Citrome Powder'),('Canned Citrome [C]','Amethyst Bottle + Citrome Powder'))+S('—',('Fruit juice / milk (4 types)','Ferrium Bottle + Crunchcane, Sourberry or Milk')))
g('Forge (Array / Sky)',S('—',('Luminarite','Xiranite'),('Turbidarite','Xiranite'),('Equiranite','Xiranite'),('L-Cuprium','Cuprium'),('T-Cuprium','Cuprium'),('Equprium','Cuprium'))+S('12',('Heavy Xiranite','Luminarite + Turbidarite'))+S('30',('Hetonite','L-Cuprium + T-Cuprium'))+S('—',('Lucidolite','Equiranite + Equprium'),('Bumper-Rich','Burdo-Muck + Liquid Xiranite'))+S('30',('Xiranite','Carbon + Water')))
g('Reactor / Expanded Crucible',S('30',('Yazhen Solution','Yazhen Powder + Water'),('Jincao Solution','Jincao Powder + Water'),('Xircon Effluent','Liquid Xiranite + Sewage'),('Inert Xircon Effluent','Liquid Xiranite + Sewage'),('Xircon','Xircon Effluent + Ferrium Powder'),('Liquid Xiranite','Xiranite + Water'),('Liquid Heavy Xiranite','Heavy Xiranite + Acid'),('Cuprium Solution','Cuprium Powder + Acid'),('Hetonite','Hetonite Solution + Ferrium Powder'),('Yummy Feed','Pingtuber Leaf Powder + Water'),('Double-Yummy Feed','Ballpea Pod Powder + Water'),('Seed Oil','Oilseed Bloom + Water'))[0:0]+S('30',('Yazhen Solution','Yazhen Powder + Water'),('Jincao Solution','Jincao Powder + Water'))+S('—',('Liquid Xiranite','Xiranite + Water'),('Liquid Heavy Xiranite','Heavy Xiranite + Acid'),('Cuprium Solution','Cuprium Powder + Acid'),('Xircon Effluent','Liquid Xiranite + Sewage'),('Inert Xircon Effluent','Liquid Xiranite + Sewage'),('Xircon','Xircon Effluent + Ferrium Powder'),('Yummy Feed','Pingtuber Leaf Powder + Water'),('Double-Yummy Feed','Ballpea Pod Powder + Water'),('Seed Oil','Oilseed Bloom + Water')))
g('Refining Unit',S('30',('Ferrium','Ferrium Ore'),('Cuprium','Cuprium Ore + Water'),('Origocrust','Originium Ore'),('Amethyst Fiber','Amethyst Ore'),('Carbon','Buckflower'),('Stabilized Carbon','Dense Carbon Powder'),('Steel','Dense Ferrium Powder'),('Cryston Fiber','Cryston Powder'),('Packed Origocrust','Dense Origocrust Powder'),('Origocrust Powder','Originium Powder'),('Proto Xiranite','Xiranite'),('Proto Heavy Xiranite','Heavy Xiranite')))
g('Shredding Unit',[(a,b,r) for a,b,r in [('Originium Powder','Originium Ore','30'),('Ferrium Powder','Ferrium','30'),('Amethyst Powder','Amethyst Fiber','30'),('Cuprium Powder','Cuprium','30'),('Origocrust Powder','Origocrust','30'),('Sandleaf Powder','Sandleaf','90'),('Buckflower Powder','Buckflower','60'),('Citrome Powder','Citrome','—'),('Carbon Powder','Carbon','60'),('Yazhen Powder','Yazhen','60'),('Jincao Powder','Jincao','60'),('Aketine Powder','Aketine','—'),('Kitchen powders (6 types)','Flour, sugar, pepper etc.','—')]])
g('Grinding Unit',S('30',('Dense Originium Powder','Originium Powder + Sandleaf Powder'),('Dense Ferrium Powder','Ferrium Powder + Sandleaf Powder'),('Dense Origocrust Powder','Origocrust Powder + Sandleaf Powder'),('Dense Carbon Powder','Carbon Powder + Sandleaf Powder'),('Ground Buckflower Powder','Buckflower Powder + Sandleaf Powder'),('Ground Citrome Powder','Citrome Powder + Sandleaf Powder'),('Cryston Powder','Amethyst Powder + Sandleaf Powder')))
g('Fitting Unit (parts)',S('30',('Ferrium Part','Ferrium'),('Steel Part','Steel'),('Amethyst Part','Amethyst Fiber'),('Cryston Part','Cryston Fiber'),('Cuprium Part','Cuprium'))+S('—',('Hetonite Part','Hetonite'),('Pyrrolite Part','Pyrrolite'),('Lucidolite Part','Lucidolite'),('L-Cuprium Part','L-Cuprium'),('T-Cuprium Part','T-Cuprium'),('Proto Xiran-Cuprium Part','Proto Xiran-Cuprium'),('Experimental Xiranite Part','Xiranite'),('Experimental Heavy Xiranite Part','Heavy Xiranite')))
g('Moulding Unit (bottles / shells)',S('30',('Ferrium Bottle','Ferrium'),('Steel Bottle','Steel'),('Amethyst Bottle','Amethyst Fiber'),('Cryston Bottle','Cryston Fiber'),('Cuprium Bottle','Cuprium'),('Cuprium Canister','Cuprium + Inergen'))+S('—',('Hetonite Bottle','Hetonite'),('Experimental Xiranite Bottle','Xiranite'),('Experimental Heavy Xiranite Bottle','Heavy Xiranite'),('Proto Chubby Lung Shell','Proto Xiranite'),('Proto Chubby Lung Heavy Shell','Proto Heavy Xiranite + Inergen')))
g('Filling Unit · liquid mode',S('30',('Cuprium Bottle (Yazhen Solution)','Cuprium Bottle + solution'),('Cuprium Bottle (Jincao Solution)','Cuprium Bottle + solution'))+S('—',('Other bottles × 11 fluids','6 bottle materials × water, solutions, acid, sewage etc.'),('Gas-filled Cuprium Canister (12 types)','Canister + gas')))
g('Gas / transmuting / treatment',S('—',('Xiragen','Xiranite (transmuted) or gas vent'),('Heavy Xiragen','Heavy Xiranite'),('Equiragen','Equiranite'),('Cuprium Gas','Cuprium'),('Hetonite Gas','Hetonite'),('Equprium Gas','Equprium'),('Pyrrolite Gas','Hetonite Gas + Xiragen'),('Pyrrolite','Pyrrolite Gas'),('Proto Xiran-Cuprium','Proto Xiran-Cuprium Gas'),('Clean / Turbid Lucidolite Gas','Equprium Gas + Equiragen'),('Aquagen / Acridgen','Water / Acid'),('Precipitation Acid','Cuprium Solution'),('Hetonite Solution','Cuprium Solution'),('Inergen','Separated from canister, or gas vent')))
g('Planting / Seed-Picking',[('Sandleaf','Seed','30'),('Buckflower','Seed','30'),('Yazhen','Seed + Water','60'),('Jincao','Seed + Water','60'),('Citrome','Seed','—'),('Aketine','Seed','—'),('Sandleaf Seed','Sandleaf','60'),('Buckflower Seed','Buckflower','60'),('Yazhen Seeds','Yazhen','60'),('Jincao Seed','Jincao','60'),('Other kitchen crops + seeds','Amber Rice, Pingtuber, Ballpea etc.','—')])
def fm(v): return f'{v:g}' if v==int(v) else f'{v:.1f}'
total=have=0
def block(t,items):
    global total,have
    gr='display:grid;grid-template-columns:36px minmax(0,1fr) 56px 62px 62px;gap:8px;align-items:center'
    h=f'<div style="background:#fff;border-radius:10px;padding:14px 16px;break-inside:avoid;margin-bottom:16px"><div style="font-size:20px;font-weight:700;margin-bottom:6px">{t}</div><div style="{gr};font-size:13px;color:#4d5866;border-bottom:2px solid #868e96;padding-bottom:3px"><span></span><span>Item / inputs</span><span style="text-align:right">Per machine</span><span style="text-align:right">Valley</span><span style="text-align:right">Wuling</span></div>'
    for n,r,rate in items:
        k=ALIAS.get(n,n);v,w=V.get(k,0),W.get(k,0);total+=1;on=v or w;have+=bool(on)
        h+=f'<div style="{gr};padding:5px 6px;border-bottom:1px solid #dee2e6;background:{"#fff3bf" if on else "#fff"}"><span>{img(n,36)}</span><span><b style="font-size:15px">{n}</b><br><span style="font-size:13px;color:#4d5866">{r}</span></span><span style="text-align:right;font-size:14px">{rate}</span><b style="text-align:right;color:{"#17202b" if v else "#6c757d"}">{fm(v)}</b><b style="text-align:right;color:{"#17202b" if w else "#6c757d"}">{fm(w)}</b></div>'
    return h+'</div>'
cols=[[0,1],[2,4,3],[5,6,7],[8,9,10],[11,12]]
body=''.join('<div>'+''.join(block(*G[i]) for i in c)+'</div>' for c in cols)
heights=[sum(80+52*len(G[i][1]) for i in c) for c in cols];H=max(heights)+780;WD=2320
page=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>All AIC production items</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap">
<style>body{{margin:0}}</style>
</helmet>
<div style="width:{WD}px;min-height:{H}px;box-sizing:border-box;padding:32px;background:#e9ecef;color:#17202b;font-family:'IBM Plex Sans',system-ui,sans-serif">
<h1 style="margin:0 0 4px;font-size:34px">All AIC production items · numbers are per minute</h1>
<div style="font-size:16px;margin-bottom:16px">Yellow rows = produced by the plan ({have}) · white rows = still 0 ({total-have}) · "—" = rate not confirmed · names, recipes and icons from endfieldtools.dev, game assets © GRYPHLINE</div>
<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;align-items:start">{body}</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{WD},"height":{H}}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script>
</body>
</html>'''
open('project/H2_all.dc.html','w').write(page)
c=json.load(open('project/canvas.json'))
b=c['boards']['H3_wuling_planB.dc.html']
c['boards']['H2_all.dc.html']=dict(x=b['x']+b['w']+100,y=b['y']-(H-b['h']) if H>b['h'] else b['y'],w=WD,h=H,expand='fill',title='All production items')
c['order']=['H2_all.dc.html']+[k for k in c['order'] if k!='H2_all.dc.html']
json.dump(c,open('project/canvas.json','w'),ensure_ascii=False)
print(have,total,H)
names={ALIAS.get(n,n) for _,it in G for n,_,_ in it}
print('unlisted produced:',[k for k in {*V,*W} if k not in names])
