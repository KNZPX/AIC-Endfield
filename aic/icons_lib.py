import base64,os,re
ALIAS={'Dense Originium':'Dense Originium Powder','Dense Ferrium':'Dense Ferrium Powder','Ground Buckflower':'Ground Buckflower Powder','Filled Bottle':'Cuprium Bottle',
'Cuprium Bottle (Yazhen)':'Cuprium Bottle','Cuprium Bottle (Jincao)':'Cuprium Bottle','Cuprium Bottle (Yazhen Solution)':'Cuprium Bottle','Cuprium Bottle (Jincao Solution)':'Cuprium Bottle',
'Yazhen seed':'Yazhen Seeds'}
_c={}
def uri(n):
    if n not in _c:
        p='webicons/'+re.sub(r'[^a-z0-9]+','-',ALIAS.get(n,n).lower()).strip('-')+'.jpg'
        _c[n]='data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode() if os.path.exists(p) else None
    return _c[n]
def img(n,sz,extra=''):
    u=uri(n)
    return f'<img src="{u}" width="{sz}" height="{sz}" alt="" style="border-radius:6px;display:block;{extra}">' if u else ''
