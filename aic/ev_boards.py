import collections,json
from render import *
from icons_lib import img
MUT='#4d5866'
def W_(where,n): return ('Water','Clean Water',f'Water pump ×{-(-n//60)} (60/min each) at {where} → pipe → conduit inlet ⇢ outlet(s) in this factory · needs {n}/min')
XI=('Xiragen','Xiragen','Xiragen vent, north-west corner of the Old Dam Factory Area → Gas Extractor ×3 (20/min each on High) merged → conduit ⇢ outlet in this factory · needs about 48/min')
WATER={'sky':('the ponds around Sky King Flats',210),'cardiac':('the lake or river near Marker Stone (not the acid pool)',180),'xiran':('the right side of the Yinglung Pass base',150),
'wcity':('the water to the right of the Core AIC',240),'wcityev':('the water to the right of the Core AIC',240),'olddam':('the water edge next to the factory',120)}
def outside(s):
    if s.key not in WATER: return []
    o=[W_(*WATER[s.key])]
    if s.crosses: o.insert(0,XI)
    g=sum(m['t']=='GDU' for m in s.ms)
    n=6*g+(30 if s.key.startswith('xiran') else 0)
    if g: o.append(('Inergen','Inergen',f'Inergen vent (Yinglung Pass) → Gas Extractor → conduit ⇢ outlet here · needs {n}/min ({g} Gas Dispersing Unit(s) at 6/min'+(' + 30 for canisters)' if s.key.startswith('xiran') else ')')+' · keep each Forge of the Sky inside the teal 13×13 square (Stable ENV)'))
    w=sum(m['t']=='WTU' for m in s.ms)
    if w: o.append(('Sewage','Sewage',f'{w} Waste Treatment Units in this factory destroy all of it ({w*30}/min). Do not send sewage to storage: it fills up and blocks the Refining Units'))
    return o
EXTRA={'sky':['Medicine line: Yazhen + water → Reactor → Filling → Packaging','Second line: LC Wuling Battery 6/min (sellable, unlike HC Wuling Battery)','Put one Yazhen, Buckflower and Sandleaf seed in to start the loops'],
'cardiac':['Tea line: Jincao + water → Reactor → Filling → Packaging','Put one Jincao seed in to start the loop'],
'core4':['Lines: Buck Capsule 6/min · HC Valley Battery 6 + 3/min · 3 Thermal Banks (3,500 power)','A second full Buck line did not fit in the router, so a half battery line is used instead · possible future upgrade'],
'infra':['Buck Capsule 3/min + Ferrium Component 6/min'],
'recon':['Buck Capsule 3/min + Amethyst Component 6/min'],
'refugee':['Refugee Camp size is unknown; 40×40 is assumed'],
'xiran':['Separator Core 60/min + Yazhen Syringe [C] 6/min'],
'wcity':['Heavy Xiranite 24/min + Hetonite Part 6/min · arrays: one L cross and one T cross, 4-tile gap to the 5×5 Array (lane order is schematic)','Forge of the Sky build limit is 16 per the latest data found (whole plan uses 8)','Event running? Swap to board 10'],
'wcityev':['EVENT MODE (Exclusion Zone Rebuilding, tasks end 7 Jan 06:00 Asia) · swap back to board 8 afterwards','CuPKG Heavy IC = 15 T-Cuprium Part + 2 Heavy Xiranite → 5 · CuPKG Luminarite Component = 10 L-Cuprium Part + 5 Luminarite → 5 (10 s each)','30/min of each → 8,000 in about 4.5 hours · stop a line once its stock is full (your Luminarite Component was already 8,000)','Feed the output to the Rebuilding Supply Port through the depot','This mode pulls 150 Cuprium/min (30 more than board 8): with a 420 cap, pause one Refining Unit on board 6; with the 470 dam bonus nothing needs pausing','While swapped you sell no Heavy Xiranite or Hetonite Part (about 936 Bills/min less)'],
'olddam':['LC Wuling Battery 12/min · 3 Thermal Banks · Liquid Xiranite 30/min into a Fluid Tank','Liquid Xiranite module = Forge of Sky + Buckflower loop + Reactor + tank: it uses no ore, so it can be moved or copied to any factory with free space','Future option: add a Filling Unit after the Reactor to bottle it for drones (needs spare bottles)']}
NAMES={'core4':'ValleyCore','infra':'InfraStation','recon':'ReconHQ','refugee':'RefugeeCamp','sky':'SkyKing','cardiac':'Cardiac','xiran':'Xiranflow','wcity':'WulingCity','olddam':'OldDam','wcityev':'WulingEvent'}
def panel(t,body): return f'<div style="background:#fff;border:1px solid #d5d9df;border-radius:14px;padding:16px 18px"><div style="font-size:20px;font-weight:700;margin-bottom:8px">{t}</div>{body}</div>'
def chip(c,t,pipe=False):
    ic=img(t,24,'display:inline-block;vertical-align:middle;margin-right:8px')
    sw=f'<span style="display:inline-block;width:30px;height:{12 if pipe else 9}px;background:{c};border-radius:3px;margin-right:8px"></span>'
    return f'<div style="font-size:16px;line-height:1.8">{sw}{ic}{t}</div>'
def orient(s,m):
    box=f'<div style="border:2px solid #17202b;width:{s.W*S+2*M}px">{m}</div>'
    tag=lambda t,extra: f'<div style="background:#ffd43b;border:2px solid #17202b;border-radius:8px;font-size:18px;font-weight:700;text-align:center;{extra}">{t}</div>'
    far=tag('▲ FAR SIDE','padding:6px');near=tag('▼ NEAR SIDE (depot bus on this edge)','padding:6px')
    mid=box
    if s.key in ('wcity','wcityev','wcity_b','zoneN','zoneE'):
        far=tag('▲ FAR SIDE in the area-upgrade view','padding:6px')
        near=tag('▼ NEAR SIDE (stairs, where the upgrade camera looks from) · depot bus on this edge','padding:6px')
        mid=f'<div style="display:flex;gap:8px">{box}'+tag('AIC STEWARD (owl) is on this side ▶','writing-mode:vertical-rl;padding:10px 6px')+'</div>'
    return '<div style="align-self:center;display:flex;flex-direction:column;gap:8px">'+far+mid+near+'</div>'
from planb import MK
from blocks import split,overlay
PB=[(5,'sky_b','SkyKing'),(6,'cardiac_b','Cardiac'),(7,'xiran_b','Xiranflow'),(8,'wcity_b','WulingCity'),(9,'olddam_b1','OldDam')]
WATER.update({'sky_b':(WATER['sky'][0],180),'cardiac_b':(WATER['cardiac'][0],60),'xiran_b':(WATER['xiran'][0],150),'wcity_b':(WATER['wcity'][0],360),'olddam_b1':(WATER['olddam'][0],300)})
SC='SC line: Xiranite → Liquid Xiranite + Sewage → Xircon Effluent → Xircon (with Ferrium Powder) → SC Wuling Battery. Sewage comes from one Cuprium Refining Unit here plus the Xircon Reactor.'
EXTRA.update({'sky_b':['PLAN B · Yazhen Syringe [A] 6/min only (the LC line is removed)','Spare space: all ore is already in use, so nothing else is added'],
'cardiac_b':['PLAN B · the Liquid Xiranite module moved here; Jincao Tea moved to Old Dam','Spare space: all ore is already in use'],
'xiran_b':['PLAN B · Yazhen Syringe [C] cut from 6 to 3/min to free 60 Ferrium Ore/min for the two SC lines'],
'wcity_b':['PLAN B · arrays as in Plan A + SC Wuling Battery 6/min + 1 SC Thermal Bank',SC,'If Cuprium storage fills up, the Cuprium Refining Unit stops, sewage stops and the SC line stops'],
'olddam_b1':['PLAN B · Jincao Tea 6/min + SC Wuling Battery 6/min + 1 SC Thermal Bank',SC,'If Cuprium storage fills up, sewage stops and the SC line stops']})
for _i,_c in (('Xircon','#0ca678'),('SC Wuling Battery','#e64980'),('Ferrium Powder','#868e96')): ITEM.setdefault(_i,_c)
ORE.setdefault('SC Wuling Battery',ORE['LC Wuling Battery'])
for _i,_c in (('Sewage','#8d6e63'),('Xircon Effluent','#12b886'),('Inert Effluent','#a9a29b'),('Liquid Xiranite','#66d9e8')): PIPE.setdefault(_i,_c)
import zone
NAMES.update({'zoneN':'WulingCity','zoneE':'WulingEvent'})
MC['SupplyPort']='#8a2f2f'
for _k in ('zoneN','zoneE'): WATER[_k]=('the water to the right of the Core AIC',240)
PORTS=' · '.join(f'<b>{n}</b> {it} ({d})' for n,it,d in zone.port_list())
BASE_NOTE='PLUG AND PLAY · the blue box covers columns 3–24, rows 20–59 · everything outside the blue box is the permanent base and is identical on boards 8 and 10. To switch: delete only what is inside the blue box, then place the other blueprint. The 11 numbered connection points stay where they are.'
EXTRA['zoneN']=[BASE_NOTE,'Connection points: '+PORTS,'NORMAL block: Heavy Xiranite 24/min + Hetonite Part 6/min','Arrays: one L cross and one T cross, 4-tile gap to the 5×5 Array (lane order is schematic)','Forge of the Sky build limit is 16 per the latest data found (whole plan uses 8)','Event running? Use the block on board 10']
EXTRA['zoneE']=[BASE_NOTE,'Connection points: '+PORTS,'EVENT block (Exclusion Zone Rebuilding, tasks end 7 Jan 06:00 Asia): swap back to the board 8 block afterwards','CuPKG Heavy IC = 15 T-Cuprium Part + 2 Heavy Xiranite → 5 · CuPKG Luminarite Component = 10 L-Cuprium Part + 5 Luminarite → 5 (10 s each)','Luminarite Component 30/min (8,000 in about 4.5 hours) · Heavy IC 20/min (8,000 in about 6.7 hours) · stop a line once its stock is full','Same Cuprium and water use as the normal block, so no other factory needs a change','Connection points 3, 5, 6 and 7 have nothing connected in this block: that is intended','Rebuilding Supply Port size and belt input are assumptions (not stated in sources)','While swapped you sell no Heavy Xiranite or Hetonite Part']

import evc
for k_,n_ in (('wcityev_b','wcity'),('brick','sky'),('cardiac_x','cardiac')):
    s_=evc.MAKE[k_]();WATER[k_]=(WATER[n_][0],30*sum(len(x['dst']) for x in s_.ns if x['item']=='Clean Water'))
EXTRA.update({
'wcityev_b':['EVENT · use in place of board F8 while you need CuPKG items, then put F8 back · construction tasks end 7 Jan 06:00 Asia','CuPKG Luminarite Component 30/min (10 L-Cuprium Part + 5 Luminarite → 5) · CuPKG Heavy IC 20/min (15 T-Cuprium Part + 2 Heavy Xiranite → 5)','Same Cuprium use as F8 (4 Refining Units), so no other factory changes','SC Wuling Battery 6/min and its Thermal Bank stay, so power is unaffected','While swapped you make no Heavy Xiranite or Hetonite Part for sale','Rebuilding Supply Port size and belt input are assumptions'],
'brick':['EVENT phase 3 and later · use in place of board F5 · while swapped you make no Yazhen Syringe [A]','E-Array: research L/T Stacking, then 2 L forges + 2 T forges on the same 5×5 = E2, 80% per pulse','IP (red squares) = Item Control Port right after the array: set it to Equiranite on the two Xiranite lanes and Equprium on the two Cuprium lanes. Unconverted items wait inside the array and are tried again','About 18 Bricks/min: my estimate (80% every 10 s, 5 belt tiles inside the array), not measured in game','Uses under 60 Cuprium/min of the 120 that F5 used','Rebuilding Supply Port size and belt input are assumptions'],
'cardiac_x':['5 Forge of Sky: Xiranite 120/min to the depot + Liquid Xiranite 30/min to the tank · uses no ore','Loops run by themselves: put one Buckflower seed in each loop and keep the water connected. If the depot is full the line just waits','Forge of Sky in Wuling: 14 normally, 15 with both event boards (build limit 16 per the latest data found)']})
import evc
sizes={};sites=[evc.MAKE[k]() for k in ('wcityev_b','brick','cardiac_x')]
for k,s in enumerate(sites):
    pyl,R=getattr(s,'merged',None) or load(s);br=validate(s,pyl,R);W=max(s.W*S+2*M+180,1200)
    items=sorted({s.ns[n]['item'] for n,*_ in R if s.ns[n]['layer']==0});pipes=sorted({s.ns[n]['item'] for n,*_ in R if s.ns[n]['layer']==1})
    legend=''.join(chip(ITEM[i],i) for i in items)
    mc=collections.Counter()
    for m in s.ms:
        if m['t'] not in ('PAC','Bus','BusL','Array','Cross'):
            mc[{'ConduitOut':'Conduit outlet','ConduitIn':'Conduit inlet','Seed':'Seed-Picking','ForgeSky':'Forge of Sky','Bank':'Thermal Bank','Equil':'Forge of Equilibrium','Gearing':'Gearing Unit','WTU':'Waste Treatment Unit','GDU':'Gas Dispersing Unit (no power)','Tank':'Fluid Tank','Reactor':'Reactor Crucible'}.get(m['t'],m['t'])]+=1
    ul=collections.Counter(s.ns[n]['item'] for n,d0,d1,c in R if s.ns[n]['src']==s.depot and d0>=0)
    counts=''.join(f'<div style="display:flex;justify-content:space-between;font-size:16px;line-height:1.7"><span>{a}</span><b>×{b}</b></div>' for a,b in sorted(mc.items(),key=lambda a:-a[1]))
    if s.crosses: counts+=f'<div style="display:flex;justify-content:space-between;font-size:16px;line-height:1.7"><span>Forge of Luminance (no power)</span><b>×{4*len(s.crosses)}</b></div>'
    counts+=f'<div style="display:flex;justify-content:space-between;font-size:16px;line-height:1.7;border-top:1px solid #d5d9df;margin-top:6px;padding-top:6px"><span>Electric Pylon</span><b>×{len(pyl)}</b></div>'
    counts+=''.join(f'<div style="display:flex;justify-content:space-between;font-size:16px;line-height:1.7"><span>Depot unloader · {a}</span><b>×{b}</b></div>' for a,b in ul.items())
    pl=''.join(chip(PIPE[i],i,True) for i in pipes)
    out=''.join(f'<div style="margin-bottom:8px;font-size:16px;line-height:1.55"><b style="color:{PIPE[c]}">{a}</b><br>{b}</div>' for a,c,b in outside(s))
    marks=('<div style="font-size:16px;line-height:1.75">Arrows on lines = flow direction<br><b>B</b> (yellow) = belt / pipe bridge, lines do not merge<br><b>Y</b> = splitter / converger<br>White bar = input side · yellow bar = output side<br>Yellow dashed square = 12×12 pylon coverage<br>Solid line = belt · white-dashed line = pipe</div>')
    mp=svg(s,pyl,R,br);BS=''
    if hasattr(s,'merged'):
        bo=s.baseonly;cut=split(bo,bo.pyl,bo.R,[zone.ROT]);BS=' · these are the BASE blocks, saved with the blue box empty'
        mp=mp[:mp.rindex('</svg>')]+zone.ports_overlay(S)+'</svg>'
    else: cut=split(s,pyl,R)
    if cut:
        B,nb,nl=cut;mp=mp[:mp.rindex('</svg>')]+overlay(B)+'</svg>'
        print('SPLIT',s.key,s.W,s.H,B,'buildings cut',nb,'lines cut',nl)
    mp=rulers(s,mp)
    notes=['GRID NUMBERS · columns count left to right, rows count up from the near side (depot bus edge). A position is written (column, row) · dark boxes and heavier lines mark every 5 tiles']+EXTRA.get(s.key,[])+([f'Blueprint split (red dashed lines): {len(B)} blocks of at most 50×50, '+('no building is cut' if not nb else ('save any building on a line whole in one block' if BS else 'one Grinding Unit sits on a line: save it whole in block D'))+f' · reconnect {nl} belt/pipe crossings after placing the blocks {BS}· the depot bus is left out (place it first) · 50×50 limit not confirmed, check in game'] if cut else [])+['Port sides of each machine and the Sub-PAC, Thermal Bank and conduit sizes are assumptions','Not tested in game. If a port does not match, rotate the machine and keep the same source and destination']
    nt='<ul style="margin:0;padding-left:20px;font-size:16px;line-height:1.65">'+''.join(f'<li>{n}</li>' for n in notes)+'</ul>'
    outs=''.join(f'<span style="background:#17202b;color:#fff;border-radius:8px;padding:6px 14px;font-size:19px;font-weight:600;display:flex;align-items:center;gap:8px">{img(p.rsplit(" ",1)[0],34)}{p}</span>' for p in s.prod)
    cols=[panel('Belt colours',legend),panel('What to place',counts),panel('How to read',(pl+'<div style="height:8px"></div>' if pl else '')+marks)]
    bottom=f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start">{"".join(cols)}</div>'
    bottom+=f'<div style="display:grid;grid-template-columns:repeat({2 if out else 1},minmax(0,1fr));gap:16px;align-items:start">{panel("Outside sources · conduits",out) if out else ""}{panel("Before you build",nt)}</div>'
    rows=max(len(items)*29,(len(mc)+len(ul)+1)*28+14,len(pipes)*29+190)+75
    h=260+s.H*S+2*M+rows+(max(len(outside(s))*105,len(notes)*60)+90)+90
    name,label={'wcityev_b':('E1_WulingCity_event.dc.html','F8 EVENT. Wuling City · CuPKG'),'brick':('E2_SkyKing_brick.dc.html','F5 EVENT. Sky King Flats · Lucidolite Energy Brick'),'cardiac_x':('B6_Cardiac.dc.html','F6. Wuling · Cardiac Remediation · Xiranite x5')}[s.key]
    doc=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{s.name}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap">
<style>body{{margin:0}}</style>
</helmet>
<div style="width:{W}px;min-height:{h}px;box-sizing:border-box;padding:40px;background:#eef0f3;color:#17202b;font-family:'IBM Plex Sans',system-ui,sans-serif;display:flex;flex-direction:column;gap:18px">
<div style="display:flex;flex-direction:column;gap:10px"><div><h1 style="margin:0;font-size:36px">{label}</h1><div style="font-size:18px;color:{MUT}">{s.where} · {s.W}×{s.H} tiles · 1 square = 1 tile in game</div></div><div style="display:flex;gap:10px;flex-wrap:wrap">{outs}</div></div>
{orient(s,mp)}
{bottom}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{h}}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script>
</body>
</html>'''
    open('project/'+name,'w').write(doc);sizes[name]=(W,h,label)
json.dump(sizes,open('ev_sizes.json','w'))
for n,v in sizes.items(): print(n,v[:2])
