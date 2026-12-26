import ast,json,collections,os
from icons_lib import img
SRC=os.environ.get('FACTORYLIB_MAIN','factorylib/src/factorylib/endfield/main.py')   # read as text only, never executed
tree=ast.parse(open(SRC).read())
names={}
for n in ast.walk(tree):
    if isinstance(n,ast.Assign) and isinstance(n.value,ast.Call) and getattr(n.value.func,'id','').startswith('std_') and n.value.args and isinstance(n.value.args[0],ast.Constant):
        names[n.targets[0].id]=n.value.args[0].value
builds={}
for n in ast.walk(tree):
    if isinstance(n,ast.Assign) and isinstance(n.value,ast.Call) and getattr(n.value.func,'id','')=='std_building' and isinstance(n.value.args[0],ast.Constant):
        a=n.value.args
        if a[0].value not in ('Sell','Gear Crafting','Test Area Purification Node','North Wuling EZ Rebuilding: Deliver to Depot'): builds[n.targets[0].id]=(a[0].value,a[1].value)
def side(e,k=1):
    if isinstance(e,ast.Constant): return []
    if isinstance(e,ast.Name): return [(names[e.id],k)] if e.id in names else []
    if isinstance(e,ast.BinOp):
        if isinstance(e.op,ast.Add): return side(e.left,k)+side(e.right,k)
        num=lambda x: eval(compile(ast.Expression(x),'x','eval'),{'__builtins__':{}},{})
        if isinstance(e.op,ast.Mult): return side(e.right,k*num(e.left))
    raise ValueError(ast.dump(e))
R=[]
def walk(body,event=False):
    for st in body:
        if isinstance(st,ast.If):
            src=ast.unparse(st.test)
            walk(st.body,event or 'CHUBBY' in src);continue
        if isinstance(st,ast.Expr) and isinstance(st.value,ast.Call) and isinstance(st.value.func,ast.Name) and st.value.func.id in builds:
            f=st.value.func.id;a=st.value.args;b,pw=builds[f]
            R.append(dict(m=b,pw=pw,i=side(a[0]),o=side(a[1]),ev=event,env=any('ENV' in ast.unparse(k.value) for k in st.value.keywords)))
        if isinstance(st,ast.Expr) and isinstance(st.value,ast.Call) and isinstance(st.value.func,ast.Name) and st.value.func.id.startswith('std_') and st.value.func.id.endswith('_pair'):
            f=st.value.func.id[:-5];a=st.value.args;b,pw=builds[f]
            R.append(dict(m=b,pw=pw,i=side(a[0]),o=side(a[1]),ev=event,env=False,two=True))
main=[n for n in tree.body if isinstance(n,ast.FunctionDef) and any(isinstance(x,ast.FunctionDef) and x.name=='std_building' for x in n.body)][0]
walk(main.body)
# Filling Unit solid recipes (game8 576417)
for out,a,qa,b,qb in [('Buck Capsule [A]','Steel Bottle',60,'Ground Buckflower Powder',60),('Buck Capsule [B]','Ferrium Bottle',60,'Buckflower Powder',60),('Buck Capsule [C]','Amethyst Bottle',30,'Buckflower Powder',30),
 ('Canned Citrome [A]','Steel Bottle',60,'Ground Citrome Powder',60),('Canned Citrome [B]','Ferrium Bottle',60,'Citrome Powder',60),('Canned Citrome [C]','Amethyst Bottle',30,'Citrome Powder',30)]:
    R.append(dict(m='Filling Unit',pw=20,i=[(a,qa),(b,qb)],o=[(out,6)],ev=False,env=False))
# Arrays (Forge of Luminance, Xiragen-fed)
for i,o in [('Xiranite','Luminarite'),('Xiranite','Turbidarite'),('Xiranite','Equiranite'),('Cuprium','L-Cuprium'),('Cuprium','T-Cuprium'),('Cuprium','Equiprium')]:
    R.append(dict(m='Forge of Luminance (belt through Array)',pw=0,i=[(i,30)],o=[(o,'by tier')],ev=False,env=False))
ICON={'Yazhen Syringe A':'Yazhen Syringe [A]','Yazhen Syringe C':'Yazhen Syringe [C]','Amethyst Fiber':'Amethyst Fiber',
'Cuprium Bottle filled with Yazhen Solution':'Cuprium Bottle','Cuprium Bottle filled with Jincao Solution':'Cuprium Bottle','Ferrium Bottle filled with Yazhen Solution':'Ferrium Bottle',
'Ferrium Bottle filled with Jincao Solution':'Ferrium Bottle','Water':'Clean Water','Equiprium':'Equprium','Jincao Seed':'Jincao seed','Yazhen Seed':'Yazhen seed','Buckflower Seed':'Buckflower seed','Sandleaf Seed':'Sandleaf seed'}
def fm(v): return v if isinstance(v,str) else f'{v:g}'
def item(n,q):
    ic=img(ICON.get(n,n),30,'display:inline-block;vertical-align:middle')
    short=n.replace(' Bottle filled with ',' Bottle + ')
    return f'<span style="display:inline-flex;align-items:center;gap:5px;margin-right:8px">{ic}<span>{short} <b>{fm(q)}</b></span></span>'
def row(r):
    ins=''.join(item(n,q) for n,q in r['i']) or '<span style="color:#4d5866">source</span>'
    outs=''.join(item(n,q) for n,q in r['o']) or ('<span style="color:#4d5866">'+('gas environment (13×13 area)' if r['m']=='Gas Dispersing Unit' else 'destroyed')+'</span>')
    if r['m']=='Thermal Bank': outs=''  
    arrow=' ⇄ ' if r.get('two') else ' → '
    if r['m']=='Thermal Bank': arrow=' → ';outs=''
    tag=(' <span style="background:#ffd8a8;border-radius:4px;padding:0 5px">event</span>' if r['ev'] else '')+(' <span style="background:#d0ebff;border-radius:4px;padding:0 5px">needs gas ENV</span>' if r['env'] else '')
    return f'<div style="display:flex;flex-wrap:wrap;align-items:center;gap:2px 0;padding:5px 0;border-bottom:1px solid #e9ecef">{ins}<b style="margin-right:8px">{arrow}</b>{outs}{tag}</div>'
# Thermal Bank power values are written as Watt in the source
POWER={'Originium Ore':50,'LC Valley Battery':220,'SC Valley Battery':420,'HC Valley Battery':1100,'LC Wuling Battery':1600,'SC Wuling Battery':3200,'HC Wuling Battery':6400}
for r in R:
    if r['m']=='Thermal Bank':
        n,q=r['i'][0];r['o']=[('Power',POWER[n])]
def row_tb(r):
    n,q=r['i'][0]
    return f'<div style="display:flex;align-items:center;padding:5px 0;border-bottom:1px solid #e9ecef">{item(n,q)}<b style="margin-right:8px"> → </b>{r["o"][0][1]:,} power</div>'
TRANS=('Solid-Gas Transmuting Unit','Fluid-Gas Transmuting Unit')
GRID={'R1_Recipes_Solid':('Recipes 1/2 · solids · every number is per minute per building',[
 ['Refining Unit','Shredding Unit','Fitting Unit'],['Moulding Unit','Grinding Unit','Planting Unit','Seed-Picking Unit'],['Packaging Unit','Gearing Unit'],['Filling Unit','Forge of the Sky','Forge of Equilibrium','Forge of Luminance (belt through Array)']]),
'R2_Recipes_Fluid':('Recipes 2/2 · liquids, gases, power · every number is per minute per building',[
 ['Reactor Crucible','Purification Unit','Water Treatment Unit'],['Solid-Gas Transmuting Unit','Fluid-Gas Transmuting Unit'],['Gas Reactor Globe','Gas Dispersing Unit','Fluid Pump','Acid Resistant Pump Mk II'],['Thermal Bank']])}
NOTE=('Source: factorylib (GitHub), data for patch 1.7, last commit 30 Nov 2026, read on 16 Dec 2026 · Filling Unit solid recipes: game8 · '
 'AIC buildings only: manual crafting (gear, cooking, medicine at benches) is not included · Not listed because no confirmed rate: kitchen crops and powders, juices and milk, Seed Oil, feeds, '
 'Experimental Xiranite items and gourds, Bumper-Rich, empty-bottle filling with acid or sewage, gas canisters · ⇄ = runs in either direction')
R=[r for r in R if r['m']!='Forge of Luminance']
def build_boards():
    seen=set();out={}
    for name,(title,cols) in GRID.items():
        html=[];hs=[]
        for col in cols:
            h='';ht=0
            for m in col:
                rs=[r for r in R if r['m']==m];assert rs,m;seen.add(m)
                pw=rs[0]['pw'];sub='' if m.startswith('Forge of Lum') else f' · {pw:g} power' if pw>=1 else ''
                h+=f'<div style="background:#fff;border-radius:12px;padding:14px 16px;margin-bottom:16px;font-size:14px"><div style="font-size:20px;font-weight:700">{m}<span style="font-size:14px;color:#4d5866">{sub}</span></div>'
                h+=''.join(row_tb(r) if m=='Thermal Bank' else row(r) for r in rs)+'</div>'
                ht+=70+sum(40 if len(r['i'])+len(r['o'])<3 else 76 if len(r['i'])+len(r['o'])<5 else 112 for r in rs)
            html.append('<div>'+h+'</div>');hs.append(ht)
        W,H=2400,max(hs)+230
        out[name]=(W,H,title,f'<h1 style="margin:0 0 6px;font-size:34px">{title}</h1><div style="font-size:15px;margin-bottom:16px;max-width:2300px">{NOTE}</div><div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;align-items:start">{"".join(html)}</div>')
    missing={r['m'] for r in R}-seen
    assert not missing,missing
    return out
