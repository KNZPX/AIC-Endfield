# data.json + viewer/tpl.html -> viewer/index.html (one self-contained page)
# Item icons are game art and are not in this repo: put your own copies in aic/webicons/ (see docs/UPDATING.md) and they are embedded.
import json,os
here=os.path.dirname(os.path.abspath(__file__))
d=open(os.path.join(here,'data.json')).read().replace('<','\\u003c')
t=open(os.path.join(here,'..','viewer','tpl.html')).read()
out=os.path.join(here,'..','viewer','index.html')
open(out,'w').write(t.replace('__DATA__',d));print('wrote',out,len(d)//1024,'KB of data')
