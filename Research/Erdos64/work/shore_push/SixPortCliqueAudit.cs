// Independent physical six-port closure. Each selected adjacency is a pair of
// actual sites with remaining socket capacity. Test whole compatibility cliques.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;

class SixPortCliqueAudit {
    static readonly int[] BitIndex=new int[64];
    static int Index(ulong bit) {return BitIndex[(bit*0x03f79d71b4cb0a89UL)>>58];}
    static ulong Low(ulong x) {return x & (~x+1);}
    class Part {
        public int N,D;public int[] Cap,Sites; public ulong[] Adj;public int[,] Paths;
        public Part(string line) {
            int[] x=line.Split(' ').Select(int.Parse).ToArray(); D=x[0];N=x[1];Cap=new int[N];Adj=new ulong[N];
            for(int i=0;i<D;i++)Cap[x[i+3]]++;
            for(int j=3+D;j<x.Length;j+=2){int a=x[j],b=x[j+1];if(a==b || (Adj[a]&(1UL<<b))!=0)throw new Exception();Adj[a]|=1UL<<b;Adj[b]|=1UL<<a;}
            Sites=Enumerable.Range(0,N).Where(i=>Cap[i]>0).ToArray(); Paths=new int[N,N];
            foreach(int a in Sites)foreach(int b in Sites) Paths[a,b]=Lengths(a,b,1UL<<a,0);
        }
        int Lengths(int i,int end,ulong visited,int n) {
            if(i==end)return 1<<n;
            if(n==14)return 0;
            int mask=0;ulong next=Adj[i]&~visited;
            while(next!=0){ulong bit=Low(next);next-=bit;mask|=Lengths(Index(bit),end,visited|bit,n+1);}
            return mask;
        }
    }
    struct Link {public int A,B;public Link(int a,int b){A=a;B=b;}}
    static int[] Targets={0,1,2,6,14};
    static readonly int[] Incompatible = new int[1<<15];
    static Part A,B;static Link[] Links;static ulong[] Fit,Adj;
    static int[] Remaining;static StreamWriter Output;static long[] Whole=new long[7],Accepted=new long[7];
    static bool Closed(int root,int v,ulong seen,int n) {
        if((n==3 || n==4 || n==8 || n==16) && (Adj[v]&(1UL<<root))!=0) return true;
        if(n==16)return false;
        ulong next=Adj[v]&~seen&~((1UL<<root)-1);
        while(next!=0){ulong bit=Low(next);next-=bit;if(Closed(root,Index(bit),seen|bit,n+1))return true;}
        return false;
    }
    static bool Forbidden() {
        for(int i=0;i<Adj.Length;i++)if(Closed(i,i,1UL<<i,1))return true;
        return false;
    }
    static void Save(int d) {
        var ports=new List<int>();var edges=new List<int>();
        for(int i=0;i<Adj.Length;i++) {
            for(int c=0;c<Remaining[i];c++)ports.Add(i);
            ulong ns=Adj[i]&~((1UL<<(i+1))-1);
            while(ns!=0){ulong b=Low(ns);ns-=b;edges.Add(i);edges.Add(Index(b));}
        }
        if(ports.Count!=d)throw new Exception("tip count");
        var row=new List<int>{d,Adj.Length,edges.Count/2};row.AddRange(ports);row.AddRange(edges);
        Output.WriteLine(string.Join(" ",row));
    }
    static void Cliques(ulong tail,int q) {
        int d=A.D+B.D-2*q;
        if(d<=6) {
            Whole[d]++;
            // A forbidden cycle survives every further extension too.
            if(Forbidden())return;
            Save(d);Accepted[d]++;
        }
        while(tail!=0){
            ulong bit=Low(tail);tail-=bit;int id=Index(bit),x=Links[id].A,y=Links[id].B+A.N;
            if(Remaining[x]==0 || Remaining[y]==0)continue;
            Remaining[x]--;Remaining[y]--;Adj[x]|=1UL<<y;Adj[y]|=1UL<<x;
            Cliques(tail&Fit[id],q+1);
            Remaining[x]++;Remaining[y]++;Adj[x]^=1UL<<y;Adj[y]^=1UL<<x;
        }
    }
    static void Join(Part a,Part b) {
        A=a;B=b;Adj=new ulong[A.N+B.N];Remaining=a.Cap.Concat(b.Cap).ToArray();
        if(Adj.Length>=63)throw new Exception("vertex mask size");
        for(int i=0;i<a.N;i++)Adj[i]=a.Adj[i];for(int i=0;i<b.N;i++)Adj[a.N+i]=b.Adj[i]<<a.N;
        Links=(from x in a.Sites from y in b.Sites select new Link(x,y)).ToArray();Fit=new ulong[Links.Length];
        for(int i=0;i<Links.Length;i++)for(int j=i+1;j<Links.Length;j++)
            if((Incompatible[a.Paths[Links[i].A,Links[j].A]] & b.Paths[Links[i].B,Links[j].B])==0)Fit[i]|=1UL<<j;
        Cliques((1UL<<Links.Length)-1,0);
    }
    static void Main(string[] args) {
        for(int i=0;i<64;i++)BitIndex[((1UL<<i)*0x03f79d71b4cb0a89UL)>>58]=i;
        for(int x=0;x<Incompatible.Length;x++)foreach(int k in Targets)for(int i=0;i<=k;i++)
            if((x&(1<<i))!=0) Incompatible[x]|=1<<(k-i);
        var parts=File.ReadAllLines(args[0]).Select(line=>new Part(line)).ToArray();
        // In particular verify every reference model itself is clean.
        foreach(var s in parts) {Adj=s.Adj;if(Forbidden())throw new Exception("bad reference");}
        using(Output=new StreamWriter(args[1])) {
            if(args.Length==2) {
                for(int i=0;i<parts.Length;i++)for(int j=i;j<parts.Length;j++)Join(parts[i],parts[j]);
            } else {
                int ordinary=int.Parse(args[2]);
                for(int i=0;i<ordinary;i++)for(int j=ordinary;j<parts.Length;j++)Join(parts[i],parts[j]);
            }
        }
        Console.WriteLine("tested whole graphs at boundary 0..6: "+string.Join(",",Whole));
        Console.WriteLine("physical survivors at boundary 0..6: "+string.Join(",",Accepted));
    }
}
