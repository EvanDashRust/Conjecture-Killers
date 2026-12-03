/* Independent direct color and binary cycle-space enumeration, n <= 16. */
typedef unsigned int uint32_t;
_Static_assert(sizeof(uint32_t)==4, "32-bit unsigned int required");
#ifdef _WIN32
#define EXPORTED __declspec(dllexport)
#else
#define EXPORTED
#endif
static int bits(uint32_t v) {
    v -= (v >> 1) & 0x55555555u;
    v = (v & 0x33333333u) + ((v >> 2) & 0x33333333u);
    return (int)((((v + (v >> 4)) & 0x0f0f0f0fu) * 0x01010101u) >> 24);
}
EXPORTED int count_raw(int n, const int *ends, int *legal, int *example) {
    const int m=3*n/2;
    uint32_t state[16]={0}, star[16]={0}, basis[16]={0}, piv[16]={0};
    uint32_t space[512]={0}, rings[512];int sizes[512],nr=0,rank=0;
    for(int i=0;i<m;i++){
        int u=ends[2*i],v=ends[2*i+1];
        uint32_t e=1u<<i,odd=(1u<<u)|(1u<<v);
        star[u]|=e;star[v]|=e;
        for(int j=n-1;j>=0;j--) if(odd&(1u<<j)){
            if(!piv[j]){piv[j]=odd;state[j]=e;break;}
            odd^=piv[j];e^=state[j];
        }
        if(!odd)basis[rank++]=e;
    }
    for(int j=0;j<rank;j++)for(int t=0;t<(1<<j);t++)
        space[t+(1<<j)]=space[t]^basis[j];
    for(int j=1;j<(1<<rank);j++) {
        uint32_t c=space[j],seen=c&-c,old=0;
        while(seen!=old){
            old=seen;
            for(int v=0;v<n;v++) if(star[v]&seen)seen|=star[v]&c;
        }
        if(seen==c){rings[nr]=c;sizes[nr++]=bits(c);}
    }
    /* Sorting by perimeter makes frequent short witnesses terminate early. */
    for(int j=1;j<nr;j++){
        int k=j,s=sizes[j];uint32_t c=rings[j];
        while(k>0 && sizes[k-1]>s){sizes[k]=sizes[k-1];rings[k]=rings[k-1];k--;}
        sizes[k]=s;rings[k]=c;
    }
    int raw=0;uint32_t crossing=0;
    *legal=0;*example=-1;
    for(unsigned k=0;k<(1u<<(n-1));k++){
        if(k){unsigned t=k;int v=1;while(!(t&1u)){v++;t>>=1;}crossing^=star[v];}
        int good=1;
        for(int j=0;j<nr && good;j++){
            int len=2*sizes[j]-bits(rings[j]&crossing);
            if(len>=4 && !(len&(len-1)))good=0;
        }
        if(good){
            unsigned col=(k^(k>>1))<<1;int side[2]={0};
            for(int j=0;j<m;j++)if(!(crossing&(1u<<j)))side[(col>>ends[2*j])&1]++;
            raw++;*example=(int)col;
            if(!(side[0]&1) && !(side[1]&1) && crossing)(*legal)++;
        }
    }
    return raw;
}
