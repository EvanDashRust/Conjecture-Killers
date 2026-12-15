// Reachability using physical operators emitted by three_cut_corridor_independent.py.
// Compile with csc or mcs. Input is 15 decimal masks per row, as documented there.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;

public static class ThreeCutCorridorReach {
    const ulong Limit = (1UL << 33) - 1;
    static readonly int[][] Permutations = {
        new[]{0,1,2},new[]{0,2,1},new[]{1,0,2},new[]{1,2,0},new[]{2,0,1},new[]{2,1,0}
    };
    struct State : IEquatable<State> {
        public readonly ulong A, B, C;
        public State(ulong x,ulong y,ulong z) {
            if(x>y){ulong t=x;x=y;y=t;}
            if(y>z){ulong t=y;y=z;z=t;}
            if(x>y){ulong t=x;x=y;y=t;}
            A=x;B=y;C=z;
        }
        public bool Equals(State s){return A==s.A&&B==s.B&&C==s.C;}
        public override bool Equals(object s){return s is State&&Equals((State)s);}
        public override int GetHashCode(){unchecked{return (A.GetHashCode()*31+B.GetHashCode())*31+C.GetHashCode();}}
        public int Size(){return Bits(A)+Bits(B)+Bits(C);}
        public override string ToString(){return A+" "+B+" "+C;}
    }
    static int Bits(ulong mask) {
        int n=0;
        while(mask!=0){mask&=mask-1;n++;}
        return n;
    }
    static bool Sub(ulong x,ulong y){return (x&y)==x;}
    static bool Supplies(State large,State small){
        return (Sub(small.A,large.A)&&((Sub(small.B,large.B)&&Sub(small.C,large.C))||(Sub(small.C,large.B)&&Sub(small.B,large.C))))||
               (Sub(small.A,large.B)&&((Sub(small.B,large.A)&&Sub(small.C,large.C))||(Sub(small.C,large.A)&&Sub(small.B,large.C))))||
               (Sub(small.A,large.C)&&((Sub(small.B,large.A)&&Sub(small.C,large.B))||(Sub(small.C,large.A)&&Sub(small.B,large.B))));
    }
    static ulong Interval(int a,int b){return (1UL<<(b+1))-(1UL<<a);}
    static readonly State[] Ordinary={
        new State(6,6,6),
        new State(Interval(2,6),Interval(2,6),Interval(3,6)),
        new State(Interval(3,14),Interval(3,14),Interval(5,14))
    };
    static ulong Sum(ulong x,ulong y) {
        ulong s=0;
        while(x!=0){if((x&1)!=0)s|=y;x>>=1;y<<=1;}
        return s&Limit;
    }
    static readonly ulong Closing=(1UL<<2)|(1UL<<6)|(1UL<<14)|(1UL<<30);
    static bool CenterAlwaysHits(List<State> left,List<State> right){
        foreach(var a in left)foreach(var b in right){
            ulong[] p={b.A,b.B,b.C};
            foreach(var pi in Permutations){
                if(((Sum(a.A,p[pi[0]])|Sum(a.B,p[pi[1]])|Sum(a.C,p[pi[2]]))&Closing)==0)
                    return false;
            }
        }
        return true;
    }
    public static void Main(string[] args) {
        var rows=File.ReadLines(args[0]).Select(line=>line.Split(' ').Select(ulong.Parse).ToArray()).ToArray();
        var masks=rows.SelectMany(r=>r.Skip(3)).Distinct().ToArray();
        var lookup=new Dictionary<ulong,int>();
        for(int i=0;i<masks.Length;i++)lookup[masks[i]]=i;
        var index=rows.Select(row=>row.Skip(3).Select(v=>lookup[v]).ToArray()).ToArray();
        var convolution=new Dictionary<ulong,ulong[]>();
        var current=new List<State>{new State(0,0,0)};
        var levels=new List<List<State>>{new List<State>(current)};
        var parents=new List<Dictionary<State,State>>{new Dictionary<State,State>()};
        int[] expected={80,293,757,826,512,244,93,29,8,1,0};
        for(int depth=0;depth<expected.Length;depth++){
            var candidates=new HashSet<State>();
            var predecessor=new Dictionary<State,State>();
            foreach(var s in current){
                ulong[] original={s.A,s.B,s.C};
                foreach(ulong p in original)if(!convolution.ContainsKey(p))
                    convolution[p]=masks.Select(q=>Sum(p,q)).ToArray();
                var orientations=new HashSet<string>();
                foreach(var pi in Permutations){
                    var x=original[pi[0]];var y=original[pi[1]];var z=original[pi[2]];
                    if(!orientations.Add(x.ToString()+","+y+","+z))continue;
                    var cx=convolution[x];var cy=convolution[y];var cz=convolution[z];
                    for(int i=0;i<rows.Length;i++){
                        var r=rows[i];
                        if(((x&r[0])|(y&r[1])|(z&r[2]))!=0)continue;
                        var k=index[i];
                        State target=new State(
                            r[6]|cx[k[0]]|cy[k[1]]|cz[k[2]],
                            r[10]|cx[k[4]]|cy[k[5]]|cz[k[6]],
                            r[14]|cx[k[8]]|cy[k[9]]|cz[k[10]]);
                        if(!Supplies(target,Ordinary[0])&&!Supplies(target,Ordinary[1])&&!Supplies(target,Ordinary[2])
                           && candidates.Add(target))predecessor[target]=s;
                    }
                }
            }
            current.Clear();
            foreach(var state in candidates.OrderBy(t=>t.Size())){
                bool keep=true;
                foreach(var old in current)if(Supplies(state,old)){keep=false;break;}
                if(keep)current.Add(state);
            }
            Console.WriteLine("depth {0}, canonical nonstandard outputs {1}, minimal {2}",
                              depth+1,candidates.Count,current.Count);
            if(current.Count!=expected[depth])throw new Exception("different frontier");
            levels.Add(current.Concat(Ordinary).ToList());
            parents.Add(predecessor);
        }
        for(int total=2;total<=22;total++){
            var good=new List<int>();
            for(int a=1;a<=total/2;a++){
                int b=total-a;
                if(a<levels.Count&&b<levels.Count&&CenterAlwaysHits(levels[a],levels[b]))good.Add(a);
            }
            if(good.Count>0){
                Console.WriteLine("first sufficient central split: {0} = {1} + {2}", total,good[0],total-good[0]);
                break;
            }
        }
        foreach(var a in levels[5].Except(Ordinary))foreach(var b in levels[5].Except(Ordinary)){
            ulong[] p={b.A,b.B,b.C};
            foreach(var pi in Permutations)if(((Sum(a.A,p[pi[0]])|Sum(a.B,p[pi[1]])|Sum(a.C,p[pi[2]]))&Closing)==0){
                Console.WriteLine("incompatible unresolved 5+5 selectors: "+String.Join(",",pi));
                foreach(var side in new[]{a,b}){
                    var q=side;var seq=new List<State>();
                    for(int j=5;j>0;j--){seq.Add(q);q=parents[j][q];}
                    seq.Reverse();
                    foreach(var st in seq)Console.WriteLine("  "+st);
                }
                return;
            }
        }
    }
}
