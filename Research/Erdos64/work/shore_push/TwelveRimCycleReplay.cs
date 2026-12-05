// Physical simple-cycle verification on every symmetry-reduced three-rim host.
// Compile with any C# compiler. The code requires only the base framework.
using System;
using System.Collections.Generic;

public static class TwelveRimCycleReplay
{
    const int All = 4095;
    static readonly int[] Size = new int[4096], Rim = new int[4096];
    static readonly int[] Patterns = {3, 5, 6, 9, 10, 12, 15};

    static int Rotate(int x, int j, int sign) {
        int y=0;
        for(int i=0;i<12;i++) if((x&(1<<i))!=0) y |= 1<<((j+sign*i+12)%12);
        return y;
    }

    static int[] Positions(int mask) {
        var result=new List<int>();
        for(int i=0;i<12;i++) if((mask&(1<<i))!=0) result.Add(i);
        return result.ToArray();
    }

    static List<int[]> Middles() {
        var seen=new HashSet<int>(); var middle=new List<int[]>();
        for(int l=1;l<4096;l++) if(Size[l]==4)
        for(int r=1;r<4096;r++) if(Size[r]==4 && (l&r)==0) {
            if(seen.Contains(l | (r<<12))) continue;
            middle.Add(new[]{l,r});
            for(int j=0;j<12;j++) for(int s=-1;s<=1;s+=2) {
                int a=Rotate(l,j,s), b=Rotate(r,j,s);
                seen.Add(a | (b<<12)); seen.Add(b | (a<<12));
            }
        }
        if(seen.Count!=34650 || middle.Count!=792) throw new Exception("orbit coverage");
        return middle;
    }

    static bool Admissible(int l,int r) {
        int[] groups = {l,r,All^(l|r)};
        for(int length=2;length<=10;length++) for(int start=0;start<12;start++) {
            int arc=Rotate((1<<length)-1,start,1);
            for(int s=0;s<8;s++) {
                int side=0;
                for(int i=0;i<3;i++) if((s&(1<<i))!=0) side |= groups[i];
                if(Size[arc^side]<=1) return false;
            }
        }
        return true;
    }

    sealed class Cut {
        public readonly int[] A, B, RimA=new int[16], RimB=new int[16];
        public Cut(int[] a,int[] b) {
            A=a;B=b;
            for(int m=0;m<16;m++) {
                int x=0,y=0;
                for(int j=0;j<4;j++) if((m&(1<<j))!=0) {x|=1<<a[j];y|=1<<b[j];}
                RimA[m]=Rim[x]; RimB[m]=Rim[y];
            }
        }
    }

    static int[] Partners(Cut left,Cut right) {
        int[] next=new int[36];
        for(int i=0;i<36;i++) next[i]=-1;
        for(int j=0;j<4;j++) {
            int u=left.A[j],v=12+left.B[j]; next[u]=v;next[v]=u;
            if(right!=null) {u=12+right.A[j];v=24+right.B[j];next[u]=v;next[v]=u;}
        }
        return next;
    }

    static bool Single(int[] masks,int[] neighbors,int start,int length) {
        int previous=-1,u=start,count=0;
        do {
            int rim=u/12, i=u%12, left=(i+11)%12, right=(i+1)%12;
            int v=12*rim+right;
            if((masks[rim]&(1<<i))==0 || v==previous) {
                v=12*rim+left;
                if((masks[rim]&(1<<left))==0 || v==previous) v=neighbors[u];
            }
            if(v<0 || v==previous || ++count>length) throw new Exception("degree/trace");
            previous=u;u=v;
        } while(u!=start);
        return count==length;
    }

    // Enumerate parity-correct rim EDGE sets. A nonempty selected seam uses
    // one of seven even nonempty link masks. Rim solutions are complements.
    static bool Dyadic(Cut a,Cut b) {
        int[] next=Partners(a,b); int[] masks=new int[3];
        int[] right=b==null ? new[]{0} : Patterns;
        foreach(int x in Patterns) foreach(int y in right) {
            int first=0; while((x&(1<<first))==0) first++;
            int base0=a.RimA[x],base1=a.RimB[x]^(b==null ? 0 : b.RimA[y]);
            int base2=b==null ? 0 : b.RimB[y];
            int states=b==null ? 4 : 8;
            for(int s=0;s<states;s++) {
                masks[0]=base0^((s&1)!=0 ? All : 0);
                masks[1]=base1^((s&2)!=0 ? All : 0);
                masks[2]=base2^((s&4)!=0 ? All : 0);
                int length=Size[x]+Size[y]+Size[masks[0]]+Size[masks[1]]+Size[masks[2]];
                if((length&(length-1))==0 && length>=4 && Single(masks,next,a.A[first],length)) return true;
            }
        }
        return false;
    }

    static int Code(int[] a) {return a[0]+12*(a[1]+12*(a[2]+12*a[3]));}
    static List<int[]> Ends() {
        var ends=new List<int[]>();
        for(int i=1;i<12;i++) for(int j=1;j<12;j++) for(int k=1;k<12;k++)
            if(i!=j && i!=k && j!=k) {
                int[] pos={0,i,j,k}, flip={0,12-i,12-j,12-k};
                if(Code(pos)<Code(flip)) ends.Add(pos);
            }
        if(ends.Count!=495) throw new Exception("ends");
        return ends;
    }

    static void Join(List<int>[] graph,int u,int v) {graph[u].Add(v);graph[v].Add(u);}

    static bool Reach(List<int>[] graph,int start,int v,ulong seen,int remaining) {
        if(remaining==0) return graph[v].Contains(start);
        foreach(var u in graph[v]) if(u>start && (seen & (1UL<<u))==0)
            if(Reach(graph,start,u,seen|(1UL<<u),remaining-1)) return true;
        return false;
    }

    static void Four() {
        int[] w={0,9,3,6}, u={1,5,7,11}, v={0,2,4,6};
        int[] lengths={4,8,16,32}, histogram=new int[4];
        for(int x=0;x<4;x++) for(int y=0;y<4;y++) for(int z=0;z<4;z++) {
            if(x==y || x==z || y==z) continue;
            int[] p={x,y,z,6-x-y-z};
            var g=new List<int>[48]; for(int i=0;i<48;i++) g[i]=new List<int>();
            for(int a=0;a<48;a++) Join(g,a,12*(a/12)+(a+1)%12);
            for(int a=0;a<4;a++) {
                Join(g,w[a],12+u[a]); Join(g,12+v[a],24+v[p[a]]); Join(g,24+u[a],36+w[a]);
            }
            bool found=false;
            for(int j=0;j<lengths.Length && !found;j++) for(int a=0;a<48;a++) {
                if(Reach(g,a,a,1UL<<a,lengths[j]-1)) {histogram[j]++;found=true;break;}
            }
            if(!found) throw new Exception("four");
        }
        Console.WriteLine("four-ring least dyadic at 4,8,16,32 = "+string.Join(",",histogram));
        if(histogram[1]!=16 || histogram[2]!=8) throw new Exception("four hist");
    }

    public static void Main() {
        for(int i=1;i<4096;i++) Size[i]=Size[i/2]+(i&1);
        for(int m=0;m<4096;m++) if(Size[m]%2==0) {
            int z=0,bit=0;
            for(int j=0;j<12;j++) {bit^=(m>>j)&1;z|=bit<<j;}
            if(bit!=0) throw new Exception(); Rim[m]=z;
        }
        var ends=Ends(); var middles=Middles();
        long tested=0,failed=0,legalTests=0,legalFailures=0,legalMiddles=0;
        foreach(var m in middles) {
            bool legal=Admissible(m[0],m[1]); if(legal) legalMiddles++;
            var left=new List<Cut>(); var right=new List<Cut>();
            int[] l=Positions(m[0]), r=Positions(m[1]);
            foreach(var end in ends) {
                var a=new Cut(end,l); if(!Dyadic(a,null)) left.Add(a);
                var b=new Cut(r,end); if(!Dyadic(b,null)) right.Add(b);
            }
            foreach(var a in left) foreach(var b in right) {
                tested++; if(legal) legalTests++;
                if(!Dyadic(a,b)) {
                    failed++;if(legal) legalFailures++;
                    Console.WriteLine("survivor: "+string.Join(",",a.A)+" / "+string.Join(",",l)+
                        " ; "+string.Join(",",r)+" / "+string.Join(",",b.B));
                }
            }
        }
        Console.WriteLine("middle diagrams="+middles.Count+", legal="+legalMiddles+", end diagrams="+ends.Count);
        Console.WriteLine("through both pair tests="+tested+", survivors="+failed);
        Console.WriteLine("legal through both pair tests="+legalTests+", survivors="+legalFailures);
        if(tested!=264657 || failed!=2 || legalTests!=177518 || legalFailures!=0) throw new Exception("certificate mismatch");
        Four();
    }
}
