#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
// guillotine split of a W x H site into blocks <=50x50: fewest buildings cut, then fewest blocks, then fewest belt/pipe crossings
int W,H; static int bv[82][82],bh[82][82],lv[82][82],lh[82][82]; // prefix sums along the line
struct S{ll c=-1;char ax;short at;};
static S memo[81][81][81][81];
ll f(int x,int y,int w,int h){
    S&m=memo[x][y][w][h]; if(m.c>=0)return m.c;
    if(w<=50&&h<=50){m.ax=0;return m.c=10000;}
    ll best=LLONG_MAX;char ax=0;int at=0;
    for(int k=1;k<w;k++){int X=x+k; ll c=1000000LL*(bv[X][y+h]-bv[X][y])+(lv[X][y+h]-lv[X][y]); if(c>=best)continue; c+=f(x,y,k,h); if(c>=best)continue; c+=f(X,y,w-k,h); if(c<best){best=c;ax='x';at=X;}}
    for(int k=1;k<h;k++){int Y=y+k; ll c=1000000LL*(bh[Y][x+w]-bh[Y][x])+(lh[Y][x+w]-lh[Y][x]); if(c>=best)continue; c+=f(x,y,w,k); if(c>=best)continue; c+=f(x,Y,w,h-k); if(c<best){best=c;ax='y';at=Y;}}
    m.ax=ax;m.at=at;return m.c=best;
}
void out(int x,int y,int w,int h){
    S&m=memo[x][y][w][h];
    if(!m.ax){printf("B %d %d %d %d\n",x,y,w,h);return;}
    if(m.ax=='x'){out(x,y,m.at-x,h);out(m.at,y,x+w-m.at,h);}else{out(x,y,w,m.at-y);out(x,m.at,w,y+h-m.at);}
}
int main(){
    int n;cin>>W>>H>>n;
    static int V[82][82],Hh[82][82],L[82][82],M[82][82];
    for(int i=0;i<n;i++){int x,y,w,h;cin>>x>>y>>w>>h;for(int X=x+1;X<x+w;X++)for(int Y=y;Y<y+h;Y++)V[X][Y]=1;for(int Y=y+1;Y<y+h;Y++)for(int X=x;X<x+w;X++)Hh[Y][X]=1;}
    int e;cin>>e;for(int i=0;i<e;i++){int ax,a,b;cin>>ax>>a>>b;if(ax==0)L[a][b]++;else M[a][b]++;}
    for(int a=0;a<=80;a++)for(int b=0;b<80;b++){bv[a][b+1]=bv[a][b]+V[a][b];bh[a][b+1]=bh[a][b]+Hh[a][b];lv[a][b+1]=lv[a][b]+L[a][b];lh[a][b+1]=lh[a][b]+M[a][b];}
    ll c=f(0,0,W,H);printf("C %lld\n",c);out(0,0,W,H);
}
