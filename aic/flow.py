import collections
from sites import *
R={'Ferrium':{'Ferrium Ore':1},'Cuprium':{'Cuprium Ore':1,'Clean Water':1},'Origocrust':{'Originium Ore':1},'Amethyst Fiber':{'Amethyst Ore':1},
'Ferrium Powder':{'Ferrium':1},'Originium Powder':{'Originium Ore':1},'Sandleaf Powder':{'Sandleaf':1/3},'Buckflower Powder':{'Buckflower':.5},'Carbon':{'Buckflower':1},'Carbon Powder':{'Carbon':.5},
'Dense Ferrium':{'Ferrium Powder':2,'Sandleaf Powder':1},'Dense Originium':{'Originium Powder':2,'Sandleaf Powder':1},'Ground Buckflower':{'Buckflower Powder':2,'Sandleaf Powder':1},'Dense Carbon Powder':{'Carbon Powder':2,'Sandleaf Powder':1},
'Stabilized Carbon':{'Dense Carbon Powder':1},'Steel':{'Dense Ferrium':1},'Steel Part':{'Steel':1},'Cuprium Part':{'Cuprium':1},'Steel Bottle':{'Steel':2},'Cuprium Bottle':{'Cuprium':2},'Cuprium Canister':{'Cuprium':2,'Inergen':1},
'Xiranite':{'Carbon':1,'Clean Water':1},'Luminarite':{'Xiranite':1},'Turbidarite':{'Xiranite':1},'L-Cuprium':{'Cuprium':1},'T-Cuprium':{'Cuprium':1},'Equiranite':{'Xiranite':1.25},
'Yazhen Powder':{'Yazhen':.5},'Jincao Powder':{'Jincao':.5},'Yazhen Solution':{'Yazhen Powder':1,'Clean Water':1},'Jincao Solution':{'Jincao Powder':1,'Clean Water':1},
'Cuprium Bottle (Yazhen)':{'Cuprium Bottle':1,'Yazhen Solution':1},'Cuprium Bottle (Jincao)':{'Cuprium Bottle':1,'Jincao Solution':1},
'Buck Capsule [A]':{'Steel Bottle':10,'Ground Buckflower':10},'HC Valley Battery':{'Steel Part':10,'Dense Originium':15},'Ferrium Component':{'Origocrust':10,'Ferrium':10},'Amethyst Component':{'Origocrust':5,'Amethyst Fiber':5},
'Yazhen Syringe [A]':{'Cuprium Part':10,'Cuprium Bottle (Yazhen)':5},'Jincao Tea':{'Cuprium Part':10,'Cuprium Bottle (Jincao)':5},'Separator Core':{'Cuprium Canister':.5,'Xiranite':.5},
'Heavy Xiranite':{'Luminarite':2.5,'Turbidarite':2.5},'Hetonite':{'L-Cuprium':2,'T-Cuprium':2},'HC Wuling Battery':{'Equiranite':5,'Dense Originium':20},
'Hetonite Part':{'Hetonite':5},'LC Wuling Battery':{'Xiranite':5,'Dense Originium':15},'Ferrium Part':{'Ferrium':1},'Ferrium Bottle':{'Ferrium':2},
'Ferrium Bottle (Yazhen)':{'Ferrium Bottle':1,'Yazhen Solution':1},'Yazhen Syringe [C]':{'Ferrium Part':10,'Ferrium Bottle (Yazhen)':5},'Liquid Xiranite':{'Xiranite':1,'Clean Water':1},
'Xircon Effluent':{'Liquid Xiranite':1},'Xircon':{'Xircon Effluent':2,'Ferrium Powder':1},'SC Wuling Battery':{'Xircon':5,'Dense Originium':20}}
DRY={'Sandleaf','Buckflower'};WET={'Yazhen','Jincao'}
R.update({'CuPKG Luminarite Component':{'L-Cuprium Part':2,'Luminarite':1},'L-Cuprium Part':{'L-Cuprium':1},'T-Cuprium Part':{'T-Cuprium':1},
'CuPKG Heavy IC':{'T-Cuprium Part':3,'Heavy Xiranite':.4},'Lucidolite Energy Brick':{'Lucidolite Part':1,'Dense Originium':1},'Lucidolite Part':{'Lucidolite':1},
'Lucidolite':{'Equiranite':2,'Equprium':2},'Equiranite':{'Xiranite':1},'Equprium':{'Cuprium':1}})
ORDER=[]
def visit(i):
    if i in ORDER: return
    for j in R.get(i,{}): visit(j)
    ORDER.append(i)
for i in R: visit(i)
CAP={'Refining':30,'Grinding':30,'Fitting':30,'Moulding':30,'Reactor':30,'ForgeSky':30}
def cap(t,item):
    if item in CAP: pass
    if t=='Shredding': return 90 if item=='Sandleaf Powder' else 60 if item in ('Buckflower Powder','Carbon Powder','Yazhen Powder','Jincao Powder') else 30
    if t in CAP: return CAP[t]
    if t=='Planting': return 60 if item.split()[0] in WET else 30
    if t=='Seed': return 60
    if t=='Equil': return 12 if item=='Heavy Xiranite' else 30
    if t=='Packaging' and (item.startswith('CuPKG') or item.startswith('Lucidolite')): return 30
    if t=='Filling': return 30 if 'Bottle' in item else 6
    if t=='Packaging': return 60 if item=='Separator Core' else 6
    if t=='Gearing': return 6
PB=['brick','cardiac_y','xiran_b','wcity_all','olddam_b1']
def run():
    out={}
    from planb import MK
    for s in build()+[MK[k]() for k in PB]:
        d=collections.Counter()
        for q in s.prod:
            if '/min' in q: n,v=q.rsplit(' ',1);d[n]+=float(v.split('/')[0].lstrip('≈'))
        final=dict(d)
        if s.key=='core4': d['HC Valley Battery']+=0
        made=collections.Counter();used=collections.Counter()
        for i in reversed(ORDER):
            q=d[i]
            if not q: continue
            if i in DRY:
                made[i]+=2*q;made[i+' seed']+=2*q;used[i]+=2*q-q;used[i+' seed']+=2*q;continue
            if i in WET:
                made[i]+=2*q;made[i+' seed']+=q;used[i]+=q;used[i+' seed']+=q;used['Clean Water']+=q;continue
            if i in R:
                made[i]+=q
                for j,k in R[i].items(): d[j]+=q*k;used[j]+=q*k
        # capacity check
        have=collections.defaultdict(dict)
        for n in s.ns:
            a=n.get('a')
            if n['layer']==0 and isinstance(a,int): item=n['item']; have[item][a]=s.ms[a]['t']
            if n['layer']==1 and not n.get('merge') and n['item'].endswith('Solution'):
                m=s.gs[n['src']][0];have[n['item']][m]=s.ms[m]['t']
        for i,m in enumerate(s.ms):
            if m['t']=='Filling' and s.key in ('sky','cardiac','sky_b','cardiac_y'): have['Cuprium Bottle (%s)'%('Yazhen' if s.key.startswith('sky') or s.key=='cardiac_y' else 'Jincao')][i]='Filling';have.pop('Filled Bottle',None)
        for item,q in made.items():
            c=sum(cap(t,item) for t in have.get(item,{}).values())
            if c+0.01<q: print('SHORT',s.key,item,'need',round(q,1),'cap',c)
        out[s.key]=(s,final,made,used)
    return out
if __name__=='__main__': run()
