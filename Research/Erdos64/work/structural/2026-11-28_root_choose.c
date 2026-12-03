/* Variable-order heuristic and a necessary forward degree check. Relabeling
   two not-yet-processed vertices is undone before restoring a search branch. */
static void swaplabels(Census *s,int a,int b,int known) {
    if(a==b)return;
    bits mb=(1ull<<a)|(1ull<<b);
    for(int j=0;j<known;++j) if(((s->adj[j]>>a)^(s->adj[j]>>b))&1) s->adj[j]^=mb;
    bits t=s->adj[a];s->adj[a]=s->adj[b];s->adj[b]=t;
    int d=s->degree[a];s->degree[a]=s->degree[b];s->degree[b]=d;
}
static int mostConstrained(Census *s,int active,int known){
    bits open=0;
    for(int w=active;w<known;w++)if(s->degree[w]<3)open|=1ull<<w;
    int best=active,bestScore=100000,unused=s->n-known;
    for(bits ws=open;ws;ws&=ws-1){
        int w=idx(ws),need=3-s->degree[w];
        bits good=open & ~(s->adj[w]|(1ull<<w));
        if(s->lengths&(1ull<<4)){
            for(bits xs=s->adj[w];xs;xs&=xs-1){
                int x=idx(xs);
                for(bits ys=s->adj[x]&~(1ull<<w);ys;ys&=ys-1) good&=~s->adj[idx(ys)];
            }
        }
        int k=__builtin_popcountll(good);
        if(k+unused<need)return -1;
        int score=0;
        if(need<=unused)score++;
        if(need>=1 && need-1<=unused)score+=k;
        if(need>=2 && need-2<=unused)score+=k*(k-1)/2;
        if(need>=3 && need-3<=unused)score+=k*(k-1)*(k-2)/6;
        if(score<bestScore){bestScore=score;best=w;}
    }
    return best;
}
