#include <bits/stdc++.h>
using namespace std;
struct M{int w,h,fx,x,y,r,pw;};           // fx=1 fixed
struct G{int m,side;vector<pair<int,int>>c;}; // side: 0 in,1 out,2 fluid in,3 fluid out ; m<0 => fixed cell list
struct N{int layer;int src;vector<int>dst;};
int W,H,gap;vector<M>ms;vector<G>gs;vector<N>ns;
const int DX[4]={0,1,0,-1},DY[4]={-1,0,1,0};
mt19937 rng;
int rn(int n){return rng()%n;}
double rf(){return (rng()%1000000)/1e6;}
int ew(const M&m){return m.r&1?m.h:m.w;} int eh(const M&m){return m.r&1?m.w:m.h;}
// side direction for machine group: in=top, out=bottom, fluid in=left, fluid out=right, rotated by r
int sdir(int side,int r){int b[4]={0,2,3,1};return (b[side]+r)%4;}
vector<pair<int,int>> ports(int g){ // (cell, outward dir)
  G&q=gs[g];vector<pair<int,int>>v;
  if(q.m<0){for(auto&p:q.c)v.push_back({p.first,p.second});return v;}
  M&m=ms[q.m];int d=sdir(q.side,m.r),w=ew(m),h=eh(m);
  int len=(d&1)?h:w;
  for(int i=0;i<len;i++){int x=d==1?m.x+w:d==3?m.x-1:m.x+i,y=d==0?m.y-1:d==2?m.y+h:m.y+i;
    if(x>=0&&y>=0&&x<W&&y<H)v.push_back({y*W+x,d});}
  return v;}
pair<double,double> gpos(int g){auto p=ports(g);if(p.empty())return{-200,-200};double x=0,y=0;for(auto&c:p){x+=c.first%W;y+=c.first/W;}return{x/p.size(),y/p.size()};}
bool fits(int i){M&a=ms[i];int w=ew(a),h=eh(a);
  if(a.x<1||a.y<1||a.x+w>W-1||a.y+h>H-1)return false;
  for(int j=0;j<(int)ms.size();j++)if(j!=i){M&b=ms[j];int g=b.fx?(b.h==5&&b.w==W?3:b.w==5&&b.x==0?3:max(2,gap)-(gap==1)):gap;
    if(a.x<b.x+ew(b)+g&&b.x<a.x+w+g&&a.y<b.y+eh(b)+g&&b.y<a.y+h+g)return false;}
  return true;}
vector<vector<int>>mn;int SP=3;double W_SP=4;
double crowd(int i){double c=0;M&a=ms[i];for(int j=0;j<(int)ms.size();j++)if(j!=i){M&b=ms[j];int dx=max(b.x-(a.x+ew(a)),a.x-(b.x+ew(b))),dy=max(b.y-(a.y+eh(a)),a.y-(b.y+eh(b)));int d=max(dx,dy);if(d<SP)c+=(SP-d)*W_SP;}return c;}
double ncost(int n){double c=0;auto a=gpos(ns[n].src);for(int d:ns[n].dst){auto b=gpos(d);
   // fixed multi-cell groups: nearest cell
   auto near=[&](int g,pair<double,double>p){if(gs[g].m>=0)return gpos(g);double best=1e9;pair<double,double>r=p;for(auto&q:gs[g].c){double x=q.first%W,y=q.first/W,dd=fabs(x-p.first)+fabs(y-p.second);if(dd<best){best=dd;r={x,y};}}return r;};
   auto aa=near(ns[n].src,b);auto bb=near(d,aa);c+=fabs(aa.first-bb.first)+fabs(aa.second-bb.second);}return c;}
bool place(){
  {vector<int>o;for(int i=0;i<(int)ms.size();i++)if(!ms[i].fx){o.push_back(i);ms[i].x=-1000-i*100;ms[i].y=-1000;}
   stable_sort(o.begin(),o.end(),[&](int a,int b){return ms[a].w*ms[a].h>ms[b].w*ms[b].h;});
   for(int i:o){vector<array<int,3>>c;for(int r=0;r<2;r++)for(int y=1;y<H;y++)for(int x=1;x<W;x++){ms[i].x=x;ms[i].y=y;ms[i].r=r;if(fits(i))c.push_back({x,y,r});}
     if(c.empty())return false;
     int k=min((int)c.size(),3);k=rn(k);ms[i].x=c[k][0];ms[i].y=c[k][1];ms[i].r=c[k][2];}}
  mn.assign(ms.size(),{});for(int n=0;n<(int)ns.size();n++){set<int>s;if(gs[ns[n].src].m>=0)s.insert(gs[ns[n].src].m);for(int d:ns[n].dst)if(gs[d].m>=0)s.insert(gs[d].m);for(int i:s)mn[i].push_back(n);}
  vector<int>mv;for(int i=0;i<(int)ms.size();i++)if(!ms[i].fx)mv.push_back(i);
  int IT=getenv("PIT")?atoi(getenv("PIT")):1500000;double T=20;if(getenv("SP"))SP=atoi(getenv("SP"));if(getenv("WSP"))W_SP=atof(getenv("WSP"));
  for(int it=0;it<IT;it++){T=20*pow(0.005,(double)it/IT);
    int i=mv[rn(mv.size())];int typ=rn(4),j=-1;M oi=ms[i],oj;
    int range=max(2,(int)(W*(1.0-(double)it/IT)/2));
    if(typ==0){ms[i].x+=rn(2*range+1)-range;ms[i].y+=rn(2*range+1)-range;}
    else if(typ==1){ms[i].r=(ms[i].r+1+rn(3))%4;}
    else if(typ==2){ms[i].x+=rn(5)-2;ms[i].y+=rn(5)-2;}
    else{j=mv[rn(mv.size())];if(j==i)continue;oj=ms[j];swap(ms[i].x,ms[j].x);swap(ms[i].y,ms[j].y);}
    set<int>s(mn[i].begin(),mn[i].end());if(j>=0)s.insert(mn[j].begin(),mn[j].end());
    if(!fits(i)||(j>=0&&!fits(j))){ms[i]=oi;if(j>=0)ms[j]=oj;continue;}
    M ni=ms[i],nj;if(j>=0)nj=ms[j];
    double after=crowd(i)+(j>=0?crowd(j):0);for(int n:s)after+=ncost(n);ms[i]=oi;if(j>=0)ms[j]=oj;double before=crowd(i)+(j>=0?crowd(j):0);for(int n:s)before+=ncost(n);
    if(after<before||rf()<exp((before-after)/T)){ms[i]=ni;if(j>=0)ms[j]=nj;}
  }
  return true;}
vector<int>pyl;vector<int>XB;
// routing
struct Path{vector<int>c;int d0,d1;}; // cells, outward dir at src, outward dir at dst
int route(vector<vector<Path>>&res){
  int NC=W*H;vector<char>blk(NC,0);
  for(auto&m:ms)for(int y=m.y;y<m.y+eh(m);y++)for(int x=m.x;x<m.x+ew(m);x++)blk[y*W+x]=1;
  for(int p:pyl)for(int k=0;k<4;k++)blk[p+(k/2)*W+k%2]=1;
  for(int c:XB)blk[c]=1;
  // per layer occupancy
  vector<int>uh[2],uv[2],ux[2];vector<double>hist[2];
  for(int l=0;l<2;l++){uh[l].assign(NC,0);uv[l].assign(NC,0);ux[l].assign(NC,0);hist[l].assign(NC,0);}
  res.assign(ns.size(),{});
  auto kinds=[&](const vector<Path>&v){map<int,int>k; // cell -> 0 h,1 v,2 exclusive
    for(auto&p:v)for(int i=0;i<(int)p.c.size();i++){int c=p.c[i];int kd;
      if(i==0||i==(int)p.c.size()-1)kd=2;else{int a=p.c[i]-p.c[i-1],b=p.c[i+1]-p.c[i];kd=a!=b?2:(abs(a)==1?0:1);}
      auto it=k.find(c);if(it==k.end())k[c]=kd;else if(it->second!=kd)it->second=2;}
    return k;};
  auto add=[&](int n,int s){int l=ns[n].layer;for(auto&kv:kinds(res[n]))(kv.second==0?uh:kv.second==1?uv:ux)[l][kv.first]+=s;};
  double pf=0.6;
  int bad=0;
  for(int iter=0;iter<(getenv("IT")?atoi(getenv("IT")):400);iter++){
    for(int n=0;n<(int)ns.size();n++){
      add(n,-1);res[n].clear();int l=ns[n].layer;
      auto excl=[&](int c){return (uh[l][c]+uv[l][c]+ux[l][c])*pf*4+hist[l][c];};
      for(int k=0;k<(int)ns[n].dst.size();k++){
        vector<double>dist(NC*4,1e18);vector<int>par(NC*4,-1),sdirv(NC*4,-1);
        priority_queue<pair<double,int>,vector<pair<double,int>>,greater<pair<double,int>>>q;
        set<int>resv;for(int j=k+1;j<(int)ns[n].dst.size();j++)for(auto&pc:ports(ns[n].dst[j]))resv.insert(pc.first);
        set<int>own;for(auto&p:res[n])for(int c:p.c)own.insert(c);
        if(k==0){for(auto&pc:ports(ns[n].src)){if(blk[pc.first])continue;int s=pc.first*4+pc.second;double v=1+excl(pc.first);if(v<dist[s]){dist[s]=v;sdirv[s]=pc.second;q.push({v,s});}}}
        else{for(auto&p:res[n])for(int i=1;i+1<(int)p.c.size();i++){int a=p.c[i]-p.c[i-1],b=p.c[i+1]-p.c[i];if(a!=b)continue;int c=p.c[i];int o=abs(a)==1?0:1;
             for(int d=0;d<4;d++){if((d&1)==(o==0))continue;int x=c%W+DX[d],y=c/W+DY[d];if(x<0||y<0||x>=W||y>=H)continue;int t=y*W+x;if(blk[t]||own.count(t)||resv.count(t))continue;
               double v=1+((o==0?uv[l][c]:uh[l][c])+ux[l][c])*pf*4+hist[l][t]; int s=t*4+d;if(v<dist[s]){dist[s]=v;par[s]=-2-c;q.push({v,s});}}}}
        map<int,int>goal;for(auto&pc:ports(ns[n].dst[k]))if(!blk[pc.first]&&!own.count(pc.first))goal[pc.first]=pc.second;
        int end=-1;double bestv=1e18;
        while(!q.empty()){auto [v,s]=q.top();q.pop();if(v>bestv)break;if(v>dist[s])continue;int c=s/4,d=s%4; // d: travel direction on entering c
          auto g=goal.find(c);
          if(g!=goal.end()){double tot=v+excl(c);if(tot<bestv){bestv=tot;end=s;}}
          bool isStart=par[s]==-1;
          for(int d2=0;d2<4;d2++){if(!isStart&&d2==(d+2)%4)continue;if(isStart&&d2==(d+2)%4)continue;
            int x=c%W+DX[d2],y=c/W+DY[d2];if(x<0||y<0||x>=W||y>=H)continue;int t=y*W+x;if(blk[t]||own.count(t)||resv.count(t))continue;
            double leave=0;
            if(!isStart){ if(d2==d){int same=(d&1)?uh[l][c]:uv[l][c],perp=(d&1)?uv[l][c]:uh[l][c];leave=(same+ux[l][c])*pf*4+perp*0.6;if(same||ux[l][c])leave+=hist[l][c];}
              else leave=excl(c)+0.2; }
            double nv=v+1+leave+hist[l][t]*1.0;int ss=t*4+d2;if(nv<dist[ss]){dist[ss]=nv;par[ss]=s;q.push({nv,ss});}}
        }
        if(end<0){if(getenv("DBG"))fprintf(stderr,"noroute net %d sink %d src %zu dst %zu\n",n,k,ports(ns[n].src).size(),goal.size());return -1;}
        Path p;p.d1=goal[end/4];int s=end;while(true){p.c.push_back(s/4);if(par[s]==-1){p.d0=sdirv[s];break;}if(par[s]<=-2){p.c.push_back(-2-par[s]);p.d0=-1;break;}s=par[s];}
        reverse(p.c.begin(),p.c.end());res[n].push_back(p);
      }
      add(n,1);
    }
    bad=0;for(int l=0;l<2;l++)for(int c=0;c<NC;c++){bool o=uh[l][c]>1||uv[l][c]>1||ux[l][c]>1||(ux[l][c]&&(uh[l][c]||uv[l][c]));if(o){bad++;hist[l][c]+=(getenv("HI")?atof(getenv("HI")):1.0);}}
    if(!bad)return 0;pf=min(pf*(getenv("PG")?atof(getenv("PG")):1.25),300.0);
    if(getenv("DBG")&&iter%50==0)fprintf(stderr,"it %d bad %d\n",iter,bad);
  }
  if(getenv("DBG")){for(int l=0;l<2;l++)for(int c=0;c<NC;c++)if(uh[l][c]>1||uv[l][c]>1||ux[l][c]>1||(ux[l][c]&&(uh[l][c]||uv[l][c]))){fprintf(stderr,"C %d %d h%d v%d x%d :",c%W,c/W,uh[l][c],uv[l][c],ux[l][c]);for(int n=0;n<(int)ns.size();n++)for(auto&p:res[n])for(int i=0;i<(int)p.c.size();i++)if(p.c[i]==c)fprintf(stderr," n%d@%d/%zu",n,i,p.c.size());fprintf(stderr,"\n");}}
  return bad;}
bool pylons(const vector<vector<Path>>&res){
  vector<char>blk(W*H,0),ring(W*H,0);
  for(auto&m:ms){for(int y=m.y-1;y<=m.y+eh(m);y++)for(int x=m.x-1;x<=m.x+ew(m);x++)if(x>=0&&y>=0&&x<W&&y<H){bool in=x>=m.x&&y>=m.y&&x<m.x+ew(m)&&y<m.y+eh(m);if(in)blk[y*W+x]=1;else ring[y*W+x]=1;}}
  for(auto&v:res)for(auto&p:v)for(int c:p.c)blk[c]=1;
  vector<int>need;for(int i=0;i<(int)ms.size();i++)if(ms[i].pw)need.push_back(i);
  set<int>un(need.begin(),need.end());pyl.clear();
  while(!un.empty()){int best=-1,bc=0,bs=1e9;vector<int>bv;
    for(int y=0;y+1<H;y++)for(int x=0;x+1<W;x++){int bad=0,soft=0;for(int k=0;k<4;k++){int c=(y+k/2)*W+x+k%2;bad|=blk[c];soft+=ring[c];}if(bad)continue;
      vector<int>v;for(int i:un){M&m=ms[i];if(m.x<=x+6&&m.x+ew(m)-1>=x-5&&m.y<=y+6&&m.y+eh(m)-1>=y-5)v.push_back(i);}
      if((int)v.size()>bc||((int)v.size()==bc&&soft<bs)){bc=v.size();bs=soft;best=y*W+x;bv=v;}}
    if(best<0||bc==0)return false;pyl.push_back(best);for(int k=0;k<4;k++)blk[best+(k/2)*W+k%2]=1;for(int i:bv)un.erase(i);}
  return true;}
int main(int argc,char**argv){
  int seed=atoi(argv[1]);rng.seed(seed);if(getenv("SP"))SP=atoi(getenv("SP"));if(getenv("WSP"))W_SP=atof(getenv("WSP"));
  int nm,ng,nn;cin>>W>>H>>gap>>nm;ms.resize(nm);for(auto&m:ms){cin>>m.w>>m.h>>m.fx>>m.x>>m.y>>m.pw;m.r=0;}
  cin>>ng;gs.resize(ng);for(auto&g:gs){int k;cin>>g.m>>g.side>>k;g.c.resize(k);for(auto&c:g.c){int x,y,d;cin>>x>>y>>d;c={y*W+x,d};}}
  cin>>nn;ns.resize(nn);for(auto&n:ns){int k;cin>>n.layer>>n.src>>k;n.dst.resize(k);for(int&d:n.dst)cin>>d;}
  if(getenv("RO")){ // route only: rotations, pylons and extra blocked cells follow; positions are kept
    for(auto&m:ms)cin>>m.r;int k;cin>>k;pyl.resize(k);for(int&p:pyl){int x,y;cin>>x>>y;p=y*W+x;}
    cin>>k;XB.resize(k);for(int&c:XB){int x,y;cin>>x>>y;c=y*W+x;}
    vector<int>keep=pyl;vector<vector<Path>>res;int b=route(res);if(b){fprintf(stderr,"unrouted %d\n",b);return 4;}
    for(auto&m:ms)printf("M %d %d %d\n",m.x,m.y,m.r);
    printf("P %zu",pyl.size());for(int p:pyl)printf(" %d %d",p%W,p/W);puts("");
    for(int n=0;n<nn;n++)for(auto&p:res[n]){printf("R %d %d %d %zu",n,p.d0,p.d1,p.c.size());for(int c:p.c)printf(" %d %d",c%W,c/W);puts("");}
    return 0;}
  if(!place()){fprintf(stderr,"noplace\n");return 2;}
  vector<vector<Path>>res;pyl.clear();int b=route(res);if(b){fprintf(stderr,"unrouted %d\n",b);return 4;}
  if(!pylons(res)){fprintf(stderr,"nopylon\n");return 3;}
  for(auto&m:ms)printf("M %d %d %d\n",m.x,m.y,m.r);
  printf("P %zu",pyl.size());for(int p:pyl)printf(" %d %d",p%W,p/W);puts("");
  for(int n=0;n<nn;n++)for(auto&p:res[n]){printf("R %d %d %d %zu",n,p.d0,p.d1,p.c.size());for(int c:p.c)printf(" %d %d",c%W,c/W);puts("");}
}
