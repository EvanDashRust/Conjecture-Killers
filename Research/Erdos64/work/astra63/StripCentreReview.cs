// Compile with TwoDefectClosure.cs using /main:StripCentreReview.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;

public static partial class TwoDefectClosure {
    struct CentreTerm {
        public int a,b,edges;
        public CentreTerm(int i,int j,int d){a=i;b=j;edges=d;}
    }
    static void CentreEdge(int[] adj,int u,int v){adj[u]|=1<<v;adj[v]|=1<<u;}
    static void AddProbe(int[] adj,int kind,int priv){
        if(kind<0)return;
        int omitted=kind/2, u=(omitted+1)%3,v=(omitted+2)%3;
        CentreEdge(adj,u,priv);
        if(kind%2==0)CentreEdge(adj,priv,v);
        else{
            CentreEdge(adj,priv,omitted);CentreEdge(adj,omitted,priv+1);
            CentreEdge(adj,priv+1,v);
        }
    }
    static List<CentreTerm> CentreTerms(int mask){
        var result=new List<CentreTerm>();
        for(int a=-1;a<6;a++)for(int b=-1;b<6;b++)for(int selected=0;selected<8;selected++){
            if((selected&~mask)!=0)continue;
            int[] adj=new int[7];
            AddProbe(adj,a,3);AddProbe(adj,b,5);
            for(int i=0;i<3;i++)if(((selected>>i)&1)!=0)CentreEdge(adj,(i+1)%3,(i+2)%3);
            int support=0;
            bool ok=true;
            for(int i=0;i<7;i++){
                if(adj[i]==0)continue;
                if(BitsForCentre(adj[i])!=2){ok=false;break;}
                support|=1<<i;
            }
            if(!ok||support==0)continue;
            int reach=support&-support;
            for(int j=0;j<7;j++)for(int i=0;i<7;i++)if((reach>>i&1)!=0)reach|=adj[i];
            if(reach==support)result.Add(new CentreTerm(a,b,BitsForCentre(selected)));
        }
        return result;
    }
    static int BitsForCentre(int x){int n=0;while(x!=0){x&=x-1;n++;}return n;}
    class Face {
        public ulong[] s;
        public ulong[,] partners=new ulong[6,4];
        public Face(ulong[] state){
            s=state;
            for(int j=0;j<6;j++)for(int d=0;d<4;d++)for(int n=0;n<=32;n++)
                if(((s[3+j]<<(n+d))&Bad)!=0)partners[j,d]|=1UL<<n;
        }
    }
    static bool TermHits(Face x,Face y,CentreTerm t){
        if(t.a<0&&t.b<0)return ((1UL<<t.edges)&Bad)!=0;
        if(t.a<0)return ((y.s[3+t.b]<<t.edges)&Bad)!=0;
        if(t.b<0)return ((x.s[3+t.a]<<t.edges)&Bad)!=0;
        return (x.partners[t.a,t.edges]&y.s[3+t.b])!=0;
    }
    public static void IndependentStrip(string input){
        var matrices=File.ReadLines(input).Where(s=>s[0]=='M').Select(s=>
            s.Substring(2).Split(' ').Select(ulong.Parse).ToArray()).ToArray();
        var current=new List<ulong[]>{new ulong[]{3,3,3,0,0,0,0,0,0}};
        for(int i=1;i<=22;i++){
            var raw=new Dictionary<string,ulong[]>();
            foreach(var s in current)foreach(var p in Perms){
                var a=Order(s,p);
                foreach(var mat in matrices){
                    var b=Advance(a,mat);
                    if(b!=null)Put(raw,b);
                }
            }
            current=Minimize(raw);
            Console.WriteLine("arm {0} raw {1} minimal {2}",i,raw.Count,current.Count);
        }
        if(current.Count!=1361)throw new Exception("different last arm catalogue");
        var terms=Enumerable.Range(0,8).Select(CentreTerms).ToArray();
        var orient=current.Select(s=>Perms.Select(p=>new Face(Order(s,p))).ToArray()).ToArray();
        long pairs=0,placements=0,slotChecks=0;
        for(int i=0;i<current.Count;i++)for(int j=i;j<current.Count;j++){
            pairs++;
            var a=orient[i][0];
            foreach(var b in orient[j]){
                placements++;
                bool pairHit=false;
                foreach(var term in terms[0])if(TermHits(a,b,term)){pairHit=true;break;}
                if(pairHit)continue;
                for(int mask=0;mask<8;mask++){
                    bool degreeOK=true;
                    for(int k=0;k<3;k++){
                        int edges=BitsForCentre(mask&~(1<<k));
                        if(a.s[k]+b.s[k]+(ulong)edges<3)degreeOK=false;
                    }
                    if(!degreeOK)continue;
                    slotChecks++;
                    bool hit=false;
                    foreach(var term in terms[mask])if(TermHits(a,b,term)){hit=true;break;}
                    if(!hit)throw new Exception("uncovered physical centre");
                }
            }
        }
        Console.WriteLine("all {0} unordered pairs and {1} relative orientations screened",pairs,placements);
        Console.WriteLine("surviving degree-feasible centre edge selections checked: {0}",slotChecks);
    }
}
public static class StripCentreReview {
    public static void Main(string[] args){TwoDefectClosure.IndependentStrip(args[0]);}
}
