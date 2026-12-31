// A finite search in a 2-connected square/octagon-free block, with all
// bivalents but at most one eligible as direct contacts to one apex.
// A diagnostic limit aborts with a nonzero status, never a closed row.
using System;
class MarkedCircumference {
    const int N=128;
    static int[,] e = new int[N,N];
    static int[] d = new int[N];
    static bool[] seen = new bool[N], fixedSite = new bool[N], marked = new bool[N];
    static bool Power(int x) { return x >= 4 && (x & (x-1)) == 0; }
    static int n,c,depth,peak;
    static long calls,added,cuts,leaves,cap;
    static void Add(int a,int b) {
        e[a,d[a]++]=b;
        e[b,d[b]++]=a;
    }
    static void Drop(int a,int b) {
        if (e[a,--d[a]]!=b || e[b,--d[b]]!=a) throw new Exception("stack");
    }
    static bool bad(int u,int src,int distance) {
        if (marked[u] && u!=src && Power(distance+2)) return true;
        seen[u]=true;
        for(int i=0;i<d[u];i++) {
            int v=e[u,i];
            if(!seen[v] && bad(v,src,distance+1)) {
                seen[u]=false;
                return true;
            }
        }
        seen[u]=false;
        return false;
    }
    static int[] allowed = new int[N], perm = new int[N];
    static int live;
    static void row(int u,int level) {
        if(allowed[u]!=0) {
            allowed[u] &= level<c ? perm[level] : 0;
            if(allowed[u]==0 && --live==0) return;
        }
        seen[u]=true;
        for(int i=0;i<d[u] && live!=0;i++) {
            int v=e[u,i];
            if(!seen[v])row(v,level+1);
        }
        seen[u]=false;
    }
    static void prove(int spare,int k) {
        if(++calls>cap)throw new Exception("diagnostic limit");
        depth=Math.Max(depth,k);
        peak=Math.Max(peak,n);
        if(n+c/2+1>=N)throw new Exception("storage");
        int nm=0;
        for(int x=0;x<n;x++) if(marked[x] && ++nm>1 && bad(x,x,0)) {
            cuts++;return;
        }
        int pivot=-1,best=int.MaxValue;
        int[] moves=null;
        bool markOK=false;
        for(int u=n-1;u>=0;--u)if(d[u]==2 && !fixedSite[u]) {
            bool ok=nm==0 || !bad(u,u,0);
            int tally=(ok?1:0)+spare;
            if(tally>=best)continue;
            live=0;
            for(int v=0;v<n;v++) {
                if(v==u || fixedSite[v])allowed[v]=0;
                else {
                    allowed[v]=perm[0];
                    ++live;
                }
            }
            row(u,0);
            for(int v=0;v<n && tally<best;v++)
                for(int z=allowed[v];z!=0;z&=z-1)++tally;
            if(tally<best) {
                if(tally==0){leaves++;return;}
                best=tally;
                pivot=u;
                moves=(int[])allowed.Clone();
                markOK=ok;
            }
        }
        if(pivot<0)throw new Exception("candidate completion");
        fixedSite[pivot]=true;
        if(markOK) {
            marked[pivot]=true;
            prove(spare,k+1);
            marked[pivot]=false;
        }
        if(spare==1)prove(0,k+1);
        fixedSite[pivot]=false;
        for(int v=0;v<n;v++) for(int t=1;t<=c/2;t++)if((moves[v]&(1<<t))!=0) {
            int old=n;
            if(t==1)Add(pivot,v);
            else {
                Add(pivot,n);
                for(int i=0;i<t-2;i++)Add(n+i,n+i+1);
                Add(n+t-2,v);
            }
            n+=t-1;
            added++;
            prove(spare,k+1);
            n=old;
            if(t==1)Drop(pivot,v);
            else {
                Drop(n+t-2,v);
                for(int i=t-3;i>=0;i--)Drop(n+i,n+i+1);
                Drop(pivot,n);
            }
        }
    }
    static void Main(string[] args) {
        cap=long.Parse(args[2]);
        for(c=int.Parse(args[0]);c<=int.Parse(args[1]);c++){
            if(c>45 || c<3)throw new Exception("range");
            if(Power(c))continue;
            Array.Clear(d,0,N);
            n=c;
            for(int i=0;i<c;i++)Add(i,(i+1)%c);
            calls=added=cuts=leaves=depth=peak=0;
            for(int i=0;i<c;i++) {
                perm[i]=0;
                for(int t=1;t<=c/2;t++)
                    if(i==0 || (i+t<=c && !Power(i+t) && i+t>2))
                        perm[i]|=1<<t;
            }
            prove(1,0);
            Console.WriteLine("{0} {1} {2} {3} {4} {5} {6} CLOSED",c,calls,added,cuts,leaves,depth,peak);
        }
    }
}
