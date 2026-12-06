// Ordinary physical gluing with exact colored isomorphism delegated to labelg.
// Every port is encoded as a fresh degree-one leaf; every true site has
// degree at least two, so these leaves are precisely recognizable.
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

class OrdinaryJoin {
    static readonly int[] Index=new int[64];
    static int Bit(ulong b){return Index[(b*0x03f79d71b4cb0a89UL)>>58];}
    static ulong Low(ulong x){return x&(~x+1);}
    static int Count(ulong x){x-=((x>>1)&0x5555555555555555UL);x=(x&0x3333333333333333UL)+((x>>2)&0x3333333333333333UL);return (int)((((x+(x>>4))&0x0f0f0f0f0f0f0f0fUL)*0x0101010101010101UL)>>56);}
    static readonly int[] Ban=new int[32768];
    static readonly int[] MaskId=new int[32768];
    static List<int> Masks=new List<int>();
    static int Intern(int mask){if(MaskId[mask]==0){Masks.Add(mask);MaskId[mask]=Masks.Count;}return MaskId[mask]-1;}
    class Part {
        public int N,D,K; public int[] Hosts,Cap,Full;public ulong[] Adj;public int[,] Menu,Ids;
        public byte[,] Compatible;
        public Part(string row) {
            int[] f=row.Split(' ').Select(int.Parse).ToArray();D=f[0];N=f[1];Adj=new ulong[N];
            if(N>=63 || D>8)throw new Exception("physical mask capacity");
            Cap=new int[N];for(int j=0;j<D;j++)Cap[f[3+j]]++;
            for(int j=3+D;j<f.Length;j+=2){int a=f[j],b=f[j+1];Adj[a]|=1UL<<b;Adj[b]|=1UL<<a;}
            Hosts=Enumerable.Range(0,N).Where(i=>Cap[i]>0).ToArray();K=Hosts.Length;
            Full=Enumerable.Range(0,N).Select(i=>Cap[i]+Count(Adj[i])).ToArray();
            Menu=new int[K,K];Ids=new int[K,K];
            for(int i=0;i<K;i++)for(int j=0;j<=i;j++) {
                int m=Lengths(Hosts[i],Hosts[j],1UL<<Hosts[i],0);
                Menu[i,j]=Menu[j,i]=m;Ids[i,j]=Ids[j,i]=Intern(m);
            }
        }
        int Lengths(int u,int v,ulong used,int n) {
            if(u==v)return 1<<n; if(n==14)return 0;int result=0;
            ulong nb=Adj[u]&~used;
            while(nb!=0){ulong b=Low(nb);nb-=b;result|=Lengths(Bit(b),v,used|b,n+1);}
            return result;
        }
        public void Build() {
            Compatible=new byte[K,Masks.Count];
            for(int j=0;j<K;j++)for(int m=0;m<Masks.Count;m++){
                int allowed=0;
                for(int k=0;k<K;k++)if((Ban[Masks[m]]&Menu[j,k])==0)allowed|=1<<k;
                Compatible[j,m]=(byte)allowed;
            }
        }
    }
    class Router {
        Part A,B;int n,max,needed;int[] remain=new int[64];ulong[] adj=new ulong[64],fit=new ulong[64];ulong ready;StreamWriter w;public long Copies,Pairs;
        public Router(StreamWriter output){w=output;}
        bool Path(int u,int v,ulong used,int k) {
            if(u==v)return k==0;if(k==0)return false;
            ulong nb=adj[u]&~used;
            while(nb!=0){ulong b=Low(nb);nb-=b;if(Path(Bit(b),v,used|b,k-1))return true;}return false;
        }
        void Emit(int d) {
            int sz=n+d;if(sz>62)throw new Exception("graph6 output capacity");
            ulong[] g=new ulong[sz];Array.Copy(adj,g,n);int c=n;
            for(int u=0;u<n;u++)for(int j=0;j<remain[u];j++){g[u]|=1UL<<c;g[c++]=1UL<<u;}
            if(c!=sz)throw new Exception("bad socket count");
            char[] line=new char[1+(sz*(sz-1)/2+5)/6];line[0]=(char)(63+sz);int at=1,acc=0,bits=0;
            for(int j=1;j<sz;j++)for(int i=0;i<j;i++){acc=(acc<<1)+(int)((g[j]>>i)&1);if(++bits==6){line[at++]=(char)(63+acc);bits=acc=0;}}
            if(bits!=0)line[at]=(char)(63+(acc<<(6-bits)));w.WriteLine(line);Copies++;
        }
        ulong Fit(int ix) {
            ulong bit=1UL<<ix;if((ready&bit)!=0)return fit[ix];ready|=bit;
            int i=ix/8,j=ix%8;ulong r=0;
            for(int k=0;k<A.K;k++)r|=(ulong)B.Compatible[j,A.Ids[i,k]]<<(8*k);
            return fit[ix]=r;
        }
        void Search(ulong menu,int q) {
            if(q>=needed)Emit(A.D+B.D-2*q);
            while(menu!=0){
                if(q+Count(menu)<needed)return;
                ulong b=Low(menu); menu-=b;int ix=Bit(b),i=ix/8,j=ix%8;
                int u=A.Hosts[i],v=A.N+B.Hosts[j];
                ulong next=menu&Fit(ix);
                if(remain[u]==1)next&=~(255UL<<(8*i));if(remain[v]==1)next&=~(0x0101010101010101UL<<j);
                if(q+1+Count(next)<needed)continue;
                // Two-link cycles are already excluded by the compatibility mask.
                if(q>=3 && (Path(u,v,1UL<<u,3)||Path(u,v,1UL<<u,7)||Path(u,v,1UL<<u,15)))continue;
                adj[u]|=1UL<<v;adj[v]|=1UL<<u;remain[u]--;remain[v]--;
                Search(next,q+1);
                remain[u]++;remain[v]++;adj[u]^=1UL<<v;adj[v]^=1UL<<u;
            }
        }
        public void Join(Part x,Part y,int bound,bool excludeHH) {
            A=x;B=y;n=x.N+y.N;max=bound;Pairs++;
            if(n>62)throw new Exception("physical capacity exceeded");ready=0;
            needed=(A.D+B.D-max+1)/2;if(needed<0)needed=0;
            if(needed>Math.Min(A.D,B.D))return;
            Array.Copy(A.Adj,adj,A.N);Array.Copy(A.Cap,remain,A.N);Array.Copy(B.Cap,0,remain,A.N,B.N);
            for(int j=0;j<B.N;j++)adj[A.N+j]=B.Adj[j]<<A.N;ulong menu=0;
            for(int i=0;i<A.K;i++)for(int j=0;j<B.K;j++)if(!excludeHH||A.Full[A.Hosts[i]]<=3||B.Full[B.Hosts[j]]<=3)menu|=1UL<<(8*i+j);
            Search(menu,0);
        }
    }
    static void Main(string[] a) {
        if(a.Length!=6 && a.Length!=7)throw new Exception("part-rows prefix order bound threads exclude-high-high [ordinary-rows]");
        for(int i=0;i<64;i++)Index[((1UL<<i)*0x03f79d71b4cb0a89UL)>>58]=i;
        for(int m=0;m<32768;m++)foreach(int t in new[]{0,1,2,6,14})for(int j=0;j<=t;j++)if((m&(1<<j))!=0)Ban[m]|=1<<(t-j);
        int n=int.Parse(a[2]),w=int.Parse(a[3]),threads=int.Parse(a[4]);bool hh=a[5]=="1";
        bool defect=a.Length==7;
        var ordinary=defect?File.ReadLines(a[6]).Select(s=>new Part(s)).ToArray():null;
        var allowedSizes=defect?new HashSet<int>(ordinary.Select(p=>n-p.N)):null;
        var parts=File.ReadLines(a[0]).Where(s=>!defect||allowedSizes.Contains(int.Parse(s.Split(new char[]{' '},3)[1]))).Select(s=>new Part(s)).ToArray();
        foreach(var p in (defect?ordinary:parts))p.Build();
        var bySize=parts.GroupBy(p=>p.N).ToDictionary(g=>g.Key,g=>g.ToArray());
        var ordinarySizes=defect?ordinary.GroupBy(p=>p.N).ToDictionary(g=>g.Key,g=>g.ToArray()):null;
        long[] pairs=new long[threads],emitted=new long[threads];
        Parallel.For(0,threads,t=>{
            using(var f=new StreamWriter(a[1]+t+".g6",false,Encoding.ASCII)){
                var router=new Router(f);
                if(defect)foreach(var group in bySize){
                    var candidates=group.Value;Part[] siblings;
                    if(!ordinarySizes.TryGetValue(n-group.Key,out siblings))continue;
                    for(int i=t;i<candidates.Length;i+=threads)foreach(var b in siblings)router.Join(candidates[i],b,w,hh);
                }else for(int s=1;s<=n/2;s++){
                    if(!bySize.ContainsKey(s)||!bySize.ContainsKey(n-s))continue;
                    var left=bySize[s];var right=bySize[n-s];
                    for(int j=t;j<right.Length;j+=threads)for(int i=0;i<(s==n-s?j+1:left.Length);i++)router.Join(left[i],right[j],w,hh);
                }
                pairs[t]=router.Pairs;emitted[t]=router.Copies;
            }
        });Console.WriteLine("pairs="+pairs.Sum()+" raw="+emitted.Sum());
    }
}

