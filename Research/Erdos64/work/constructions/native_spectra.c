/* Portable C implementation of finite linear-forest profiles.  The Python
   driver supplies the complete tables of labelled path unions and bag actions. */
#ifdef LONG_PROFILES
typedef unsigned long long U;
#else
typedef unsigned U;
#endif
int initializer(void *module,unsigned why,void *p) {return 1;}
#ifdef SIX_SLOTS
#define MAXSIG 440
#define MAXPERM 720
#define MAXN 6
#define MAXRULE 200000
#else
#define MAXSIG 112
#define MAXPERM 120
#define MAXN 5
#define MAXRULE 12000
#endif
static int n,nsig,nperm,cutoff;
static unsigned extras;
static int newof[MAXPERM][MAXSIG+1], inverse[MAXPERM][MAXSIG+1];
static int perm[MAXPERM][MAXN], projection[MAXN][MAXSIG+1],direct[21],ndirect;
static int projection_set[1<<MAXN][MAXSIG+1];
static int cstart[MAXSIG+2],cidx[MAXRULE],rstart[MAXSIG+2],rindex[MAXRULE],rdest[MAXRULE];
static U matches[1<<17];

__declspec(dllexport) void configure(int n_,int nsig_,int nperm_,int target,
 const int *move,const int *perms,const int *proj,const int *unions,const int *edges,int ne) {
    n=n_;nsig=nsig_;nperm=nperm_;cutoff=target;ndirect=ne;extras=0;
    for(int p=0;p<nperm;p++){
        for(int i=0;i<n;i++)perm[p][i]=perms[p*n+i];
        for(int i=1;i<=nsig;i++){
            int dest=move[p*nsig+i-1];newof[p][i]=dest;inverse[p][dest]=i;
        }
    }
    for(int x=0;x<n;x++)for(int i=1;i<=nsig;i++)projection[x][i]=proj[x*nsig+i-1];
    for(int mask=0;mask<(1<<n);mask++)for(int i=1;i<=nsig;i++){
        int idx=i;
        for(int j=0;j<n && idx;j++)if(!(mask&(1<<j)))idx=projection[j][idx];
        projection_set[mask][i]=idx;
    }
    for(int j=0;j<ne;j++)direct[j]=edges[j];
    int nc=0,nr=0;
    for(int a=1;a<=nsig;a++){
        cstart[a]=nc;rstart[a]=nr;
        for(int b=1;b<=nsig;b++){
            int d=unions[(a-1)*nsig+b-1];
            if(d==-1)cidx[nc++]=b;
            if(d>0){rindex[nr]=b;rdest[nr++]=d;}
        }
    }
    cstart[nsig+1]=nc;rstart[nsig+1]=nr;
    if(cutoff<=16)for(int m=0;m<(1<<(cutoff+1));m++){
        U allow=0;
        for(int len=1;len<=cutoff;len++) if(m&(1<<len)){
            for(int z=4;z<=cutoff;z*=2) if(z>len)allow|=1u<<(z-len);
        }
        matches[m]=allow;
    }
}
__declspec(dllexport) void extra_lengths(unsigned lengths){
    extras=lengths;
    if(cutoff<=16)for(int m=0;m<(1<<(cutoff+1));m++){
        for(int d=3;d<16;d++)if(lengths&(1u<<d))
            for(int a=1;a<d;a++)if(m&(1u<<a))matches[m]|=1u<<(d-a);
    }
}

static U conv(U a,U b){
    if(a>b){U t=a;a=b;b=t;}
    U acc=0;
    while(a){int shift=__builtin_ctzll(a);acc|=b<<shift;a&=a-1;}
    return cutoff==64?acc:acc&(((U)2<<cutoff)-1);
}

static int overlay(const U *a,const U *b,U *out,int cubic){
    U deg=0;
    for(int i=0;i<n;i++){
        int d=((a[0]>>(2*i))&3)+((b[0]>>(2*i))&3);
        if(cubic && d>3)return 0;
        if(d>3)d=3;
        deg|=(U)d<<(2*i);
    }
    for(int i=0;i<ndirect;i++)if(a[direct[i]]&b[direct[i]]&2)return 0;
    for(int i=1;i<=nsig;i++)if(a[i]){
        U m;
#ifdef LONG_PROFILES
        if(cutoff>16){
            U r=__builtin_bitreverse64(a[i]);
            m=(r>>59)|(r>>55)|(r>>47)|(r>>31);
            if(cutoff==64)m|=r<<1;
            if(extras){
                if(extras&8)m|=r>>60;
                if(extras&32)m|=r>>58;
                if(extras&64)m|=r>>57;
                if(extras&128)m|=r>>56;
            }
        }else m=matches[a[i]];
#else
        m=matches[a[i]];
#endif
        for(int j=cstart[i];j<cstart[i+1];j++)if(m&b[cidx[j]])return 0;
    }
    out[0]=deg;
    for(int i=1;i<=nsig;i++)out[i]=a[i]|b[i];
    for(int i=1;i<=nsig;i++)if(a[i]){
        for(int j=rstart[i];j<rstart[i+1];j++){
            U v=b[rindex[j]];
            if(v)out[rdest[j]]|=conv(a[i],v);
        }
    }
    return 1;
}

static U labels(const U *a,int p){
    U out=0;
    for(int j=0;j<n;j++)out|=((a[0]>>(2*perm[p][j]))&3u)<<(2*j);
    return out;
}

static int best_order(const U *a){
    int best=0;U min=labels(a,0);
    for(int p=1;p<nperm;p++){
        U d=labels(a,p);
        if(d>min)continue;
        if(d<min){min=d;best=p;continue;}
        for(int i=1;i<=nsig;i++){
            U x=a[inverse[p][i]],y=a[inverse[best][i]];
            if(x!=y){if(x<y)best=p;break;}
        }
    }
    return best;
}

static void move(const U *a,int p,U *out){
    out[0]=labels(a,p);
    for(int i=1;i<=nsig;i++)out[newof[p][i]]=a[i];
}

__declspec(dllexport) void all_orders(const U *in,U *out){
    for(int p=0;p<nperm;p++)move(in,p,out+p*(nsig+1));
}
__declspec(dllexport) int canon(const U *in,U *out){
    int p=best_order(in);move(in,p,out);return p;
}

__declspec(dllexport) int merge_batch(const U *a,const U *many,int count,int cubic,U *out){
    static U tmp[MAXSIG+1];int nout=0;
    for(int j=0;j<count;j++)if(overlay(a,many+j*(nsig+1),tmp,cubic)){
        move(tmp,best_order(tmp),out+nout*(nsig+1));
        nout++;
    }
    return nout;
}

__declspec(dllexport) int make_factor(const U *a,const U *star,int x,int cubic,U *out){
    static U temp[MAXSIG+1],after[MAXSIG+1];
    if(!overlay(a,star,temp,cubic))return 0;
    after[0]=temp[0]&~(3u<<(2*x));
    for(int i=1;i<=nsig;i++)after[i]=0;
    for(int i=1;i<=nsig;i++){
        int d=projection[x][i];
        if(d)after[d]|=temp[i];
    }
    move(after,best_order(after),out);
    return 1;
}

__declspec(dllexport) int forget_order(const U *s,int x,U *out){
    static U t[MAXSIG+1];
    t[0]=s[0]&~(3u<<(2*x));
    for(int i=1;i<=nsig;i++)t[i]=0;
    for(int i=1;i<=nsig;i++) if(projection[x][i]) t[projection[x][i]]|=s[i];
    return canon(t,out);
}
__declspec(dllexport) int factor_order(const U *s,const U *star,int x,int cubic,U *out){
    static U t[MAXSIG+1];
    if(!overlay(s,star,t,cubic))return -1;
    return forget_order(t,x,out);
}

__declspec(dllexport) int project_keep(const U *s,const U *star,int keep,int cubic,U *out){
    static U t[MAXSIG+1],new[MAXSIG+1];
    if(!overlay(s,star,t,cubic))return 0;
    new[0]=0;
    for(int x=0;x<n;x++)if(keep&(1<<x))new[0]|=t[0]&(3u<<(2*x));
    for(int i=1;i<=nsig;i++)new[i]=0;
    for(int i=1;i<=nsig;i++)if(projection_set[keep][i])new[projection_set[keep][i]]|=t[i];
    canon(new,out);return 1;
}

__declspec(dllexport) int join_witness(const U *s,const U *t,const U *child,int cubic){
    static U arg[MAXSIG+1],out[MAXSIG+1],can[MAXSIG+1];
    for(int p=0;p<nperm;p++){
        move(t,p,arg);
        if(!overlay(s,arg,out,cubic))continue;
        int q=canon(out,can),j=0;
        for(;j<=nsig && child[j]==can[j];j++);
        if(j>nsig)return 1000*p+q;
    }
    return -1;
}
