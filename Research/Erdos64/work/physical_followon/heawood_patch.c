/* Local search. No condition on the exterior of a subcubic patch is used. */
typedef unsigned int U;
typedef unsigned long long Count;
#ifdef _WIN32
#define EXPORTED __declspec(dllexport)
#else
#define EXPORTED
#endif
static int bits(U x){
    x-=(x>>1)&0x55555555u;
    x=(x&0x33333333u)+((x>>2)&0x33333333u);
    return (int)((((x+(x>>4))&0x0f0f0f0fu)*0x01010101u)>>24);
}
/* col bit zero is fixed. The supplied circuits and three-edge paths
   are masks of ordinary edges. weights = 2 - crossing + 2*heavy. */
EXPORTED void search(int n,int m,const int* E,int nc,const U* C,int np,const U* P,
                     int full,int key_limit,Count* tally,U* keep) {
    U star[16]={0},unitset=0;
    int L[512];for(int j=0;j<nc;j++)L[j]=bits(C[j]);
    for(int i=0;i<m;i++) star[E[2*i]]|=1u<<i,star[E[2*i+1]]|=1u<<i;
    for(U c=0;c<(1u<<(n-1));c++){
        if(c){U t=c;int j=1;while(!(t&1)){j++;t>>=1;}unitset^=star[j];}
        U col=(c^(c>>1))<<1, ban=0;
        /* At a degree-three branch with only one odd link, that link
           cannot be heavy: the forbidden star would have weights 3,2,2. */
        for(int j=0;j<n;j++)if(bits(star[j])==3 && bits(star[j]&unitset)==1)
            ban|=star[j]&unitset;
        U allowable=unitset&~ban;
        for(U h=allowable;;h=(h-1)&allowable){
            tally[0]++;
            int good=!full || 2*bits(h)<bits(unitset);
            if(good)for(int j=0;j<n;j++)if(bits(star[j]&h)==3){good=0;break;}
            if(good)for(int j=0;j<np;j++)if((P[j]&h)==P[j]){good=0;break;}
            if(good){
                tally[1]++;
                for(int j=0;j<nc;j++){
                    int len=2*L[j]-bits(C[j]&unitset)+2*bits(C[j]&h);
                    if(len>=4 && !(len&(len-1))){good=0;break;}
                }
            }
            if(good){
                if(tally[2]<(Count)key_limit){
                    keep[2*tally[2]]=col;keep[2*tally[2]+1]=h;
                }
                tally[2]++;
            }
            if(!h)break;
        }
    }
}
