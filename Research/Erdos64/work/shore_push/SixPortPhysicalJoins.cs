// Enumerate all genuine socket gluings whose new boundary has size at most six.
// Input and output rows encode d,n,m,d socket sites,2m edge endpoints.
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;

class SixPortPhysicalJoins {
    class Part {
        public int D,N; public int[] Tips, Edges; public ulong[] Adj; public int[,] PathLengths;
        public Part(string line) {
            var a=line.Split(' ').Select(int.Parse).ToArray();
            D=a[0]; N=a[1]; Tips=a.Skip(3).Take(D).OrderBy(i=>i).ToArray();
            Edges=a.Skip(3+D).ToArray(); Adj=new ulong[N];
            for(int i=0;i<Edges.Length;i+=2) {
                Adj[Edges[i]]|=1UL<<Edges[i+1]; Adj[Edges[i+1]]|=1UL<<Edges[i];
            }
            PathLengths=new int[D,D];
            for(int i=0;i<D;i++) for(int j=0;j<=i;j++)
                PathLengths[i,j]=PathLengths[j,i]=Lengths(Tips[i],Tips[j],14,1UL<<Tips[i]);
        }
        int Lengths(int x,int y,int left,ulong seen){
            if(x==y)return 1;
            int ans=0;ulong nb=Adj[x]&~seen;
            if(left>0)while(nb!=0) {
                ulong b=nb&(~nb+1); nb-=b; ans|=Lengths(Index[b],y,left-1,seen|b)<<1;
            }
            return ans;
        }
    }
    static Dictionary<ulong,int> Index=new Dictionary<ulong,int>();
    static Part A,B; static bool[,,,] Bad; static ulong[] adj;
    static int[] ls=new int[8],rs=new int[8]; static StreamWriter output;
    static long tests,ok; static bool closingOnly;
    static bool Path(int x,int y,int left,ulong seen) {
        if(x==y)return left==0;
        if(left==0)return false;
        ulong nb=adj[x]&~seen;
        while(nb!=0){ulong b=nb&(~nb+1);nb-=b;if(Path(Index[b],y,left-1,seen|b))return true;}
        return false;
    }
    static void Save(int q,int used) {
        var sites=new List<int>(); var edges=new List<int>(A.Edges);
        edges.AddRange(B.Edges.Select(v=>v+A.N));
        int lmask=0;
        for(int j=0;j<q;j++){lmask|=1<<ls[j];edges.Add(A.Tips[ls[j]]);edges.Add(A.N+B.Tips[rs[j]]);}
        for(int j=0;j<A.D;j++)if((lmask&(1<<j))==0)sites.Add(A.Tips[j]);
        for(int j=0;j<B.D;j++)if((used&(1<<j))==0)sites.Add(A.N+B.Tips[j]);
        var row=new List<int>{sites.Count,A.N+B.N,edges.Count/2};row.AddRange(sites);row.AddRange(edges);
        output.WriteLine(string.Join(" ",row));ok++;
    }
    static void Extend(int pos,int target,int q,int used) {
        if(q==target){Save(q,used);return;}
        for(int i=pos;i<=A.D-target+q;i++){
            if(i>pos && A.Tips[i]==A.Tips[i-1])continue;
            int last=-1;
            for(int j=0;j<B.D;j++){
                if((used&(1<<j))!=0 || last==B.Tips[j])continue;
                last=B.Tips[j];
                if(q>0 && A.Tips[ls[q-1]]==A.Tips[i] && B.Tips[rs[q-1]]>=last)continue;
                bool fail=false;
                for(int h=0;h<q;h++) if(Bad[i,ls[h],j,rs[h]]){fail=true;break;}
                if(fail)continue;
                int x=A.Tips[i],y=A.N+last;tests++;
                if(q>=3 && (Path(x,y,3,1UL<<x)||Path(x,y,7,1UL<<x)||Path(x,y,15,1UL<<x)))continue;
                ls[q]=i;rs[q]=j;adj[x]|=1UL<<y;adj[y]|=1UL<<x;
                Extend(i+1,target,q+1,used|(1<<j));adj[x]^=1UL<<y;adj[y]^=1UL<<x;
            }
        }
    }
    static void Join(Part a,Part b){
        A=a;B=b;if(a.N+b.N>63)throw new Exception("Combined order exceeds checked mask capacity");
        adj=new ulong[a.N+b.N];
        for(int i=0;i<a.N;i++)adj[i]=a.Adj[i];
        for(int i=0;i<b.N;i++)adj[a.N+i]=b.Adj[i]<<a.N;
        Bad=new bool[a.D,a.D,b.D,b.D];
        foreach(int i in Enumerable.Range(0,a.D)) for(int h=0;h<a.D;h++)
            for(int j=0;j<b.D;j++)for(int k=0;k<b.D;k++){
                int one=a.PathLengths[i,h],two=b.PathLengths[j,k];
                for(int u=0;u<=14;u++)if((one&(1<<u))!=0)
                    foreach(int sum in new[]{0,1,2,6,14})if(u<=sum && (two&(1<<(sum-u)))!=0)Bad[i,h,j,k]=true;
            }
        for(int q=0;q<=Math.Min(a.D,b.D);q++)
            if(a.D+b.D-2*q<=(closingOnly?0:6))Extend(0,q,0,0);
    }
    static void Main(string[] args){
        for(int i=0;i<64;i++)Index.Add(1UL<<i,i);
        var parts=File.ReadAllLines(args[0]).Select(s=>new Part(s)).ToArray();
        int first=int.Parse(args[2]);
        int ordinary=args.Length>3 ? int.Parse(args[3]) : -1;
        closingOnly=args.Length>4 && args[4]=="close";
        using(output=new StreamWriter(args[1]))
            for(int j=first;j<parts.Length;j++)
                for(int i=closingOnly?ordinary:0;i<(ordinary<0||closingOnly?j+1:ordinary);i++)
                    Join(parts[i],parts[j]);
        Console.WriteLine("new side-pairs through type "+parts.Length+"; accepted assignments "+ok+"; passing pair tests "+tests);
    }
}

