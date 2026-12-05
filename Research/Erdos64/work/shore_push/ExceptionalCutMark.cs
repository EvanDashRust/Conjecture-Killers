// Exact labelled matching search. Uses only the standard C# framework.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;

class ExceptionalCutMark
{
    class Side {
        public int D,N; public int[] Ports; public List<int>[] Adj; public int[,] Paths;
        public Side(int[] data) {
            D=data[0]; N=data[1]; Ports=data.Skip(3).Take(D).OrderBy(x=>x).ToArray();
            Adj=new List<int>[N]; for(int i=0;i<N;i++) Adj[i]=new List<int>();
            for(int i=3+D;i<data.Length;i+=2) {int u=data[i],v=data[i+1];Adj[u].Add(v);Adj[v].Add(u);}
            Paths=new int[D,D];
            for(int i=0;i<D;i++) for(int j=0;j<D;j++) Paths[i,j]=Lengths(Ports[i],Ports[j],0,1UL<<Ports[i]);
        }
        int Lengths(int u,int t,int length,ulong seen) {
            if(u==t) return 1<<length;
            int mask=0;
            if(length<14) foreach(int v in Adj[u]) if((seen&(1UL<<v))==0)
                mask |= Lengths(v,t,length+1,seen|(1UL<<v));
            return mask;
        }
    }

    static Side A,B; static int D;
    static int[,] Pair; static int[] Image; static ulong[] Adj;
    static long Nodes, Complete; static int Examples; static bool Short, TwoOnly;
    static int Forbidden(int m,int n) {
        int flag=0;
        for(int i=0;i<=14;i++) if((m&(1<<i))!=0) {
            if(i<=1 && (n&(1<<(1-i)))!=0) flag|=1; // physical triangle
            if(i==0 && (n&1)!=0) flag|=1;            // duplicate link
            foreach(int k in (Short ? new[]{2,6} : new[]{2,6,14})) if(i<=k && (n&(1<<(k-i)))!=0) flag|=2;
        }
        return flag;
    }

    static bool Path(int u,int v,int length,ulong seen) {
        if(length==1) return (Adj[u]&(1UL<<v))!=0;
        ulong available=Adj[u]&~(seen|(1UL<<v));
        while(available!=0) {
            ulong bit=available & (~available+1);available-=bit;
            int j=Bit(bit);
            if(Path(j,v,length-1,seen|bit)) return true;
        }
        return false;
    }
    static readonly int[] Index=new int[64];
    static int Bit(ulong z) {return Index[(z*0x03f79d71b4cb0a89UL)>>58];}
    static void Toggle(int u,int v) {Adj[u]^=1UL<<v;Adj[v]^=1UL<<u;}

    // The new closed route must use the newly assigned join at depth i, which
    // is currently still absent. Other links, including internal ones, are
    // the actual edges of the partial realization. Temporarily omit the mark.
    static bool NewCycle(int i,int marked,int target) {
        int a=A.Ports[i], b=A.N+B.Ports[target];
        if(marked<i) Toggle(A.Ports[marked],A.N+B.Ports[Image[marked]]);
        bool yes=Path(a,b,3,1UL<<a)||Path(a,b,7,1UL<<a)||(!Short&&Path(a,b,15,1UL<<a));
        if(marked<i) Toggle(A.Ports[marked],A.N+B.Ports[Image[marked]]);
        return yes;
    }

    static bool Search(int i,int used,int marks) {
        Nodes++;
        if(i==D) {
            Complete++;Examples++;
            if(TwoOnly) return false;
            Console.WriteLine("SURVIVOR mark mask="+marks+" physical pairs: "+string.Join(" ",
                Enumerable.Range(0,D).Select(k=>A.Ports[k]+","+(A.N+B.Ports[Image[k]]))));
            return true;
        }
        int last=-1;
        for(int y=0;y<D;y++) if((used&(1<<y))==0) {
            if(B.Ports[y]==last) continue;   // physically identical free sockets
            last=B.Ports[y];
            if(i>0 && A.Ports[i]==A.Ports[i-1] && B.Ports[y]<=B.Ports[Image[i-1]]) continue;
            int next=marks;
            for(int j=0;j<i && next!=0;j++) {
                int fail=Pair[D*i+j,D*y+Image[j]];
                if((fail&1)!=0) next=0;
                else if((fail&2)!=0) next&=(1<<i)|(1<<j);
            }
            if(next==0) continue;
            if(i>=3 && !TwoOnly) {
                // Four or more join edges may occur. All forward/unassigned
                // marked positions are equivalent in this incomplete graph.
                int future=next & ~((1<<(i+1))-1);
                if(future!=0 && NewCycle(i,D,y)) next &= ~future;
                for(int j=0;j<i;j++) if((next&(1<<j))!=0 && NewCycle(i,j,y)) next^=1<<j;
            }
            if(next!=0) {
                Image[i]=y;int u=A.Ports[i],v=A.N+B.Ports[y];
                Toggle(u,v);bool found=Search(i+1,used|(1<<y),next);Toggle(u,v);
                if(found) return true;
            }
        }
        return false;
    }

    static void Test(Side a,Side b,int ia,int ib) {
        A=a;B=b;D=a.D;Pair=new int[D*D,D*D];Image=new int[D];
        for(int i=0;i<D;i++) for(int j=0;j<i;j++) for(int k=0;k<D;k++) for(int l=0;l<D;l++)
            Pair[D*i+j,D*k+l]=Forbidden(A.Paths[i,j],B.Paths[k,l]);
        Adj=new ulong[A.N+B.N];
        for(int i=0;i<A.N;i++) foreach(int j in A.Adj[i]) Adj[i]|=1UL<<j;
        for(int i=0;i<B.N;i++) foreach(int j in B.Adj[i]) Adj[A.N+i]|=1UL<<(A.N+j);
        if(Search(0,0,(1<<D)-1)) throw new Exception("side indices "+ia+","+ib+", cut "+D);
    }

    static void Main(string[] args) {
        Short=args.Skip(1).Contains("short");
        TwoOnly=args.Skip(1).Contains("twoonly");
        for(int j=0;j<64;j++) Index[((1UL<<j)*0x03f79d71b4cb0a89UL)>>58]=j;
        var sides=File.ReadAllLines(args[0]).Select(line=>new Side(line.Split(' ').Select(int.Parse).ToArray())).ToList();
        bool widthSix=args.Skip(1).Contains("widthsix");
        for(int d=(widthSix?3:6);d<=(widthSix?6:10);d++) {
            var group=sides.Where(s=>s.D==d).ToList();Nodes=Complete=0;Examples=0;
            for(int i=0;i<group.Count;i++) for(int j=i;j<group.Count;j++) Test(group[i],group[j],i,j);
            Console.WriteLine("d="+d+" side types="+group.Count+" pairs="+group.Count*(group.Count+1)/2+
                " prefixes="+Nodes+" surviving complete gluings="+Complete);
        }
    }
}
