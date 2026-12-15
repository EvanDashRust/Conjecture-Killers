// Independent fixed point for the two-defect physical trace data.
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;

public static partial class TwoDefectClosure {
    const ulong Limit=(1UL<<33)-1;
    const ulong Bad=(1UL<<4)|(1UL<<8)|(1UL<<16)|(1UL<<32);
    static readonly int[][] Perms={new[]{0,1,2},new[]{0,2,1},new[]{1,0,2},
                                  new[]{1,2,0},new[]{2,0,1},new[]{2,1,0}};
    static readonly Dictionary<ulong,Dictionary<ulong,ulong>> sums=new Dictionary<ulong,Dictionary<ulong,ulong>>();
    static ulong Sum(ulong x,ulong y){
        if(x==0||y==0)return 0;
        Dictionary<ulong,ulong> row;
        if(!sums.TryGetValue(x,out row)){row=new Dictionary<ulong,ulong>();sums[x]=row;}
        ulong r;
        if(row.TryGetValue(y,out r))return r;
        ulong a=x,b=y;r=0;
        while(a!=0){if((a&1)!=0)r|=b;a>>=1;b<<=1;}
        row[y]=r&Limit;
        return r&Limit;
    }
    static ulong[] Order(ulong[] s,int[] p){
        ulong[] a=new ulong[9];
        for(int i=0;i<3;i++){
            a[i]=s[p[i]];a[3+2*i]=s[3+2*p[i]];a[4+2*i]=s[4+2*p[i]];
        }
        return a;
    }
    static ulong[] Canon(ulong[] s){
        int[] p={0,1,2};
        Array.Sort(p,(a,b)=>s[a]!=s[b]?s[a].CompareTo(s[b]):s[3+2*a]!=s[3+2*b]?
                              s[3+2*a].CompareTo(s[3+2*b]):s[4+2*a].CompareTo(s[4+2*b]));
        return Order(s,p);
    }
    static int weight(ulong[] s){
        int t=-(int)(s[0]+s[1]+s[2]);
        for(int i=3;i<9;i++)for(ulong x=s[i];x!=0;x&=x-1)t++;
        return t;
    }
    static bool Dominates(ulong[] s,ulong[] t){
        foreach(var p in Perms){
            bool ok=true;
            for(int i=0;i<3&&ok;i++){
                int j=p[i];
                ok=s[j]>=t[i]&&(s[3+2*j]&t[3+2*i])==s[3+2*j]&&
                    (s[4+2*j]&t[4+2*i])==s[4+2*j];
            }
            if(ok)return true;
        }
        return false;
    }
    static List<ulong[]> Minimize(Dictionary<string,ulong[]> all){
        var outp=new List<ulong[]>();
        foreach(var s in all.Values.OrderBy(weight))
            if(!outp.Any(t=>Dominates(t,s)))outp.Add(s);
        return outp;
    }
    static void Put(Dictionary<string,ulong[]> all,ulong[] s){
        var t=Canon(s);
        all[String.Join(",",t)]=t;
    }
    static ulong[] Advance(ulong[] s,ulong[] mat){
        bool join=mat[0]==1;
        if(!join&&s[2]+mat[4]<3)return null;
        for(int i=0;i<6;i++)if((s[3+i]&mat[5+i])!=0)return null;
        ulong[] outp=new ulong[9];
        for(int i=0;i<3;i++)outp[i]=Math.Min(3UL,mat[1+i]+(join?s[i]:i==0?0UL:s[i-1]));
        for(int i=0;i<6;i++){
            int at=11+7*i;
            ulong r=mat[at+6];
            for(int j=0;j<6;j++)r|=Sum(s[3+j],mat[at+j]);
            outp[3+i]=r;
        }
        return outp;
    }
    static int CheckRoot(ulong[] s){
        int good=0;
        // E[i] denotes the possible direct edge between the two ports other
        // than i. A seam-only closing arc uses one edge or two via the spare.
        for(int edges=0;edges<8;edges++){
            bool legal=true;
            for(int k=0;k<3;k++){
                int i=(k+1)%3,j=(k+2)%3;
                ulong d=s[k]+(ulong)((edges>>i&1)+(edges>>j&1));
                if(d<(ulong)(k==0?2:3))legal=false;
            }
            if(!legal)continue;
            bool cycle=false;
            for(int k=0;k<3;k++){
                if((edges>>k&1)!=0&&((((s[3+2*k]|s[4+2*k])<<1)&Bad)!=0))cycle=true;
                int i=(k+1)%3,j=(k+2)%3;
                if((edges>>i&1)!=0&&(edges>>j&1)!=0&&(((s[3+2*k]<<2)&Bad)!=0))cycle=true;
            }
            if(!cycle)throw new Exception("unresolved eligible root");
            good++;
        }
        return good;
    }
    public static void Main(string[] args){
        var all=new Dictionary<string,ulong[]>();
        var matrices=new List<ulong[]>();
        foreach(var line in File.ReadLines(args[0])){
            ulong[] vals=line.Substring(2).Split(' ').Select(ulong.Parse).ToArray();
            if(line[0]=='S')Put(all,vals);else matrices.Add(vals);
        }
        var current=Minimize(all);
        var processed=new HashSet<string>();
        int[] expected={54,253,320,382,413,423,424,425,426,427};
        for(int depth=0;depth<expected.Length;depth++){
            Console.WriteLine("round {0} orbit representatives {1}",depth,current.Count);
            if(current.Count!=expected[depth])throw new Exception("different frontier");
            all.Clear();
            int eligible=0;
            foreach(var s in current){
                var key=String.Join(",",s);all[key]=s;
                bool fresh=processed.Add(key);
                var ordered=new HashSet<string>();
                foreach(var perm in Perms){
                    var a=Order(s,perm);
                    if(!ordered.Add(String.Join(",",a)))continue;
                    eligible+=CheckRoot(a);
                    if(!fresh)continue;
                    foreach(var mat in matrices){
                        var t=Advance(a,mat);
                        if(t!=null)Put(all,t);
                    }
                }
            }
            var next=Minimize(all);
            if(depth+1==expected.Length){
                var old=new HashSet<string>(current.Select(s=>String.Join(",",s)));
                if(!old.SetEquals(next.Select(s=>String.Join(",",s))))throw new Exception("not closed");
                Console.WriteLine("all {0} degree-feasible oriented final edge closures hit",eligible);
                // Independently check every final transition, including types
                // whose old outgoing edges were visited in an earlier round.
                var tested=new Dictionary<string,ulong[]>();
                foreach(var s in current)foreach(var p in Perms){
                    var a=Order(s,p);
                    foreach(var m in matrices){var t=Advance(a,m);if(t!=null)Put(tested,t);}
                }
                foreach(var t in tested.Values)if(!current.Any(s=>Dominates(s,t)))throw new Exception("closure failure");
                Console.WriteLine("all {0} different non-killed final transition images covered",tested.Count);
            }
            current=next;
        }
    }
}
