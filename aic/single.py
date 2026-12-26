import json,re
src=open('layout.py').read()
exec(src[:src.index("H=['Factory'")])   # page() and header() helpers
H=['Factory','Output per minute','Ore from Depot (unloaders × 30/min)','Power']
for n in ('B5_SkyKing','B6_Cardiac','B7_Xiranflow','B8_WulingCity','B9_OldDam'):
    f=f'project/{n}.dc.html';s=open(f).read()
    s=s.replace('PLAN B · arrays as in Plan A + ','Arrays + ').replace(' · Plan B','')
    for k in '56789': s=s.replace(f'>B{k}. ',f'>F{k}. ').replace(f'<title>B{k}. ',f'<title>F{k}. ').replace(f'"B{k}. ',f'"F{k}. ')
    open(f,'w').write(s)
header('HV_Valley.dc.html','#1c4e80','VALLEY IV · 4 factories','Boards H0 (totals) and F1–F4 · Valley IV runs on its own ore, power and sales, separate from Wuling',
 [('Valley IV sales per minute','1,575','HC Valley Battery · Capsule · Components'),('Power used','2,680','of 3,500')],H,
 [['F1–F4','HC Valley Battery · Buck Capsule [A] · Ferrium and Amethyst Component','Originium 540 · Ferrium 840 · Amethyst 30','2,680']],
 ['Not tested in game'],4200,640)
header('HW_Wuling.dc.html','#8a2b5c','WULING · 5 factories · all items at once','Boards H3 (totals) and F5–F9 · G0 shows water and gas sources',
 [('Goods sold per minute','1,152 bills','event items are not counted here'),('Power','4,545 / 6,600','2 SC Thermal Banks'),('Originium','516 / 540','per minute'),('Cuprium · Ferrium','420 · 120','ore per minute')],H,
 [['F5 Sky King Flats','Lucidolite Energy Brick ≈18','Cuprium ≤60 · Originium 36','525'],['F6 Cardiac Remediation','Yazhen Syringe [A] 3 · Liquid Xiranite 30','Cuprium 60','420'],['F7 Xiranflow','Separator Core 60 · Yazhen Syringe [C] 3','Cuprium 60 · Ferrium 60','410'],['F8 Wuling City','CuPKG Lumi. 15 · CuPKG Heavy IC 10 · Hetonite Part 3 · Heavy Xiranite 8 · SC Battery 6','Cuprium 120 · Originium 240 · Ferrium 30','1,675'],['F9 Old Dam','Jincao Tea 6 · SC Battery 6','Cuprium 120 · Originium 240 · Ferrium 30','1,335']],
 ['Every item is made at the same time, some at half rate, so no board ever needs swapping',
  'The SC lines use sewage from Cuprium refining: if Cuprium storage fills up, the batteries stop and power drops',
  'Depot Bus sections must run unbroken from the port: Sky King 5 · Cardiac 2 · Xiranflow 6 · Wuling City 10 · Old Dam 8',
  'After the event (7 Jan) the three event items have no other known use: the earlier all-for-sale layouts stay in the version history · not tested in game'],4200,980)
old=json.load(open('project/canvas.json'));boards={}
def size(n):
    s=open('project/'+n).read();m=re.search(r'"\$preview":\{"width":(\d+),"height":(\d+)\}',s);return int(m[1]),int(m[2])
def title(n): return re.search(r'<title>(.*?)</title>',open('project/'+n).read())[1]
def put(n,x,y,t=None):
    w,h=size(n);boards[n]=dict(x=x,y=y,w=w,h=h,expand='fill',title=t or title(n));return w,h
def row(names,y):
    x=0;hm=0
    for n in names:
        w,h=put(n,x,y);x+=w+120;hm=max(hm,h)
    return y+hm+160,x-120
y=put('HV_Valley.dc.html',0,0)[1]+80
y,x1=row(['H0_valley.dc.html','F1_ValleyCore.dc.html','F2_InfraStation.dc.html','F3_ReconHQ.dc.html','F4_RefugeeCamp.dc.html'],y)
y+=600
y+=put('HW_Wuling.dc.html',0,y)[1]+80
y,x2=row(['H3_wuling_planB.dc.html','B5_SkyKing.dc.html','B6_Cardiac.dc.html','B7_Xiranflow.dc.html','B8_WulingCity.dc.html','B9_OldDam.dc.html','G0_Resources.dc.html'],y)
boards['H3_wuling_planB.dc.html']['title']='Wuling · production totals'
x=max(x1,x2)+400;yy=0
for n in ('H2_all.dc.html','G1_Swap.dc.html','R1_Recipes_Solid.dc.html','R2_Recipes_Fluid.dc.html'):
    yy+=put(n,x,yy,old['boards'][n]['title'])[1]+160
old['boards']=boards;old['order']=list(boards)
json.dump(old,open('project/canvas.json','w'),ensure_ascii=False)
print(len(boards))
