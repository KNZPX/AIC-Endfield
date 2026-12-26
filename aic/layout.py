import json,re
from recipes import build_boards
def page(name,title,body,w,h):
    open('project/'+name,'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap">
<style>body{{margin:0}}</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script>
</body>
</html>''')
FONT="font-family:'IBM Plex Sans',system-ui,sans-serif"
def header(name,color,title,sub,stats,head,rows,notes,w,h):
    cards=''.join(f'<div style="background:#fff;color:#17202b;border-radius:14px;padding:16px 22px;min-width:300px"><div style="font-size:22px;color:#4d5866">{a}</div><div style="font-size:48px;font-weight:700">{b}</div><div style="font-size:19px;color:#4d5866">{c}</div></div>' for a,b,c in stats)
    tb=''
    if rows:
        g='display:grid;grid-template-columns:360px minmax(0,1fr) 520px 130px;gap:18px;padding:9px 0;border-bottom:1px solid #dee2e6'
        tb=f'<div style="background:#fff;color:#17202b;border-radius:14px;padding:16px 24px;font-size:23px"><div style="{g};font-weight:700">'+''.join(f'<span>{x}</span>' for x in head)+'</div>'+''.join(f'<div style="{g}">'+''.join(f'<span>{x}</span>' for x in r)+'</div>' for r in rows)+'</div>'
    nt=''.join(f'<li>{n}</li>' for n in notes)
    page(name,title,f'<div style="width:{w}px;height:{h}px;box-sizing:border-box;padding:40px 48px;background:{color};color:#fff;{FONT};display:flex;flex-direction:column;gap:22px;overflow:hidden"><div><div style="font-size:72px;font-weight:700;line-height:1.15">{title}</div><div style="font-size:28px">{sub}</div></div><div style="display:flex;gap:18px;flex-wrap:wrap">{cards}</div>{tb}<ul style="margin:0;padding-left:30px;font-size:24px;line-height:1.6">{nt}</ul></div>',w,h)
H=['Factory','Output per minute','Ore from Depot (unloaders × 30/min)','Power']
valley=['Valley IV (F1–F4)','HC Valley Battery · Buck Capsule [A] · Ferrium and Amethyst Component','Originium · Ferrium · Amethyst','2,680']
header('HA_PlanA.dc.html','#1c4e80','PLAN A · LC Wuling Battery (simpler, all lines laid out)','Boards F1–F9 below · Valley IV row, then Wuling row · F0, H1 and H2 are calculated for this plan · H0 (Valley) applies to both',
 [('Wuling sales per minute','1,693.5','outpost limit ≈1,716 (community figure)'),('Wuling power','3,435 / 5,000','3 LC Thermal Banks'),('Originium (Wuling)','540 / 540','all used'),('Cuprium · Ferrium','420 · 120','Wuling ore per minute'),('Valley IV sales','1,575','unchanged in Plan B')],H,
 [['F5 Sky King Flats','Yazhen Syringe [A] 6 · LC Wuling Battery 6','Cuprium 120 · Originium 180','755'],['F6 Cardiac Remediation','Jincao Tea 6','Cuprium 120','395'],['F7 Xiranflow','Separator Core 60 · Yazhen Syringe [C] 6','Cuprium 60 · Ferrium 120','440'],['F8 Wuling City','Heavy Xiranite 24 · Hetonite Part 6','Cuprium 120','810'],['F9 Old Dam','LC Wuling Battery 12 · Liquid Xiranite 30','Originium 360 · 3 battery unloaders','875'],valley],
 ['Power column counts machines only; water pumps add 160 in Wuling',
  'Depot Bus sections must run unbroken from the port to the farthest unloader: Sky King 6 · Cardiac 5 · Xiranflow 6 · Wuling City 5 · Old Dam 8 as drawn (30 in total). If the in-game limit of 20 is shared by all of Wuling, this is not enough'],4200,900)
header('HB_PlanB.dc.html','#8a2b5c','PLAN B · SC Wuling Battery (more value, more machines)','Boards B5–B9 below · production overview: H3 (top row) · Valley IV is the same as Plan A (F1–F4)',
 [('Wuling goods made per minute','1,794 bills','sales stop at the ≈1,716 limit (+22.5 over Plan A)'),('Wuling power','4,225 / 6,600','2 SC Thermal Banks'),('Originium (Wuling)','480 / 540','60 left over'),('Cuprium · Ferrium','420 · 120','Wuling ore per minute'),('Machines (Wuling)','173','Plan A: 153 · Forge of the Sky 10 of 16')],H,
 [['B5 Sky King Flats','Yazhen Syringe [A] 6','Cuprium 120','395'],['B6 Cardiac Remediation','Liquid Xiranite 30','none','155'],['B7 Xiranflow','Separator Core 60 · Yazhen Syringe [C] 3','Cuprium 60 · Ferrium 60','410'],['B8 Wuling City','Heavy Xiranite 24 · Hetonite Part 6 · SC Battery 6','Cuprium 120 · Originium 240 · Ferrium 30','1,750'],['B9 Old Dam','Jincao Tea 6 · SC Battery 6','Cuprium 120 · Originium 240 · Ferrium 30','1,335']],
 ['Risk: the SC lines take sewage from Cuprium refining. If Cuprium storage fills up, sewage stops, SC batteries stop and power drops',
  'The sales limit is a community figure, not confirmed after patch 1.7. If the real limit is higher, Plan B can sell up to 1,794',
  'Depot Bus sections must run unbroken from the port: Sky King 5 · Cardiac 0 (no unloaders) · Xiranflow 6 · Wuling City 10 · Old Dam 8 as drawn (29 in total). Fine if the limit of 20 is per area, not enough if it is shared',
  'Water pumps: 18 (Plan A: 16) · checked for overlaps, ports and power, not tested in game'],4200,980)
header('HE_Event.dc.html','#7a4a00','EVENT MODE · plug and play','Wuling City (Plan A): swap only the blue box. Board 8 = normal block, board 10 = event block, the base around it is the same',
 [('Event ends','7 Jan 06:00','Asia server'),('Swap','1 box · 22×40','delete it, place the other')],H,[],['Event starts: delete the normal block inside the blue box, place the event block. Event ends: do the reverse','Plan B layout (board B8) is not plug and play yet'],2420,520)
boards={};
def put(n,x,y,w,h,t): boards[n]=dict(x=x,y=y,w=w,h=h,expand='fill',title=t)
old=json.load(open('project/canvas.json'))
def size(n):
    s=open('project/'+n).read();m=re.search(r'"\$preview":\{"width":(\d+),"height":(\d+)\}',s);return int(m[1]),int(m[2])
def title(n): return re.search(r'<title>(.*?)</title>',open('project/'+n).read())[1]
def row(names,x,y):
    hmax=0
    for n in names:
        w,h=size(n);put(n,x,y,w,h,title(n));x+=w+120;hmax=max(hmax,h)
    return y+hmax+160,x-120
def hdr(n,y,w,h): put(n,0,y,w,h,title(n));return y+h+80
W=[]
y,x=row(['F0_Overview.dc.html','H0_valley.dc.html','H1_wuling.dc.html','H3_wuling_planB.dc.html','H2_all.dc.html','G0_Resources.dc.html','G1_Swap.dc.html'],0,0);W.append(x);y+=200
y=hdr('HA_PlanA.dc.html',y,4200,900)
y,x=row(['F1_ValleyCore.dc.html','F2_InfraStation.dc.html','F3_ReconHQ.dc.html','F4_RefugeeCamp.dc.html'],0,y);W.append(x)
y,x=row(['F5_SkyKing.dc.html','F6_Cardiac.dc.html','F7_Xiranflow.dc.html','F8_WulingCity.dc.html','F9_OldDam.dc.html'],0,y);W.append(x);y+=200
y=hdr('HB_PlanB.dc.html',y,4200,980)
y,x=row(['B5_SkyKing.dc.html','B6_Cardiac.dc.html','B7_Xiranflow.dc.html','B8_WulingCity.dc.html','B9_OldDam.dc.html'],0,y);W.append(x);y+=200
y=hdr('HE_Event.dc.html',y,2420,520)
y,x=row(['F10_WulingEvent.dc.html'],0,y)
rx=max(W)+400;ry=0
for n,(w,h,t,body) in build_boards().items():
    fn=n+'.dc.html'
    page(fn,t,f'<div style="width:{w}px;min-height:{h}px;box-sizing:border-box;padding:40px;background:#e9ecef;color:#17202b;{FONT}">{body}</div>',w,h)
    put(fn,rx,ry,w,h,t.split(' · ')[0]+' · '+t.split(' · ')[1]);ry+=h+160
old['boards']=boards;old['order']=list(boards)
json.dump(old,open('project/canvas.json','w'),ensure_ascii=False)
print(len(boards));
