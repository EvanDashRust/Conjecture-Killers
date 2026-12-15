using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;

public class Partial3StripReach {
    static ulong limit;
    static ulong bad;
    struct P : IEquatable<P>, IComparable<P> {
        public int d; public ulong a,v;
        public P(int x,ulong y,ulong z){d=x;a=y;v=z;}
        public int CompareTo(P b){int k=d.CompareTo(b.d);if(k!=0)return k;k=a.CompareTo(b.a);return k!=0?k:v.CompareTo(b.v);}
        public bool Equals(P b){return d==b.d && a==b.a && v==b.v;}
        public bool Dom(P b){return d>=b.d && (a&b.a)==a && (v&b.v)==v;}
        public override int GetHashCode(){return (d*397+a.GetHashCode())*397+v.GetHashCode();}
    }
    struct S:IEquatable<S>{
        public P x,y,z;
        public S(P a,P b,P c){P tmp;if(a.CompareTo(b)>0){tmp=a;a=b;b=tmp;}if(b.CompareTo(c)>0){tmp=c;c=b;b=tmp;}if(a.CompareTo(b)>0){tmp=a;a=b;b=tmp;}x=a;y=b;z=c;}
        public bool Equals(S s){return x.Equals(s.x)&&y.Equals(s.y)&&z.Equals(s.z);}
        public override bool Equals(object o){return o is S && Equals((S)o);}
        public override int GetHashCode(){return (x.GetHashCode()*397+y.GetHashCode())*397+z.GetHashCode();}
        public bool Dom(S b){
            return (x.Dom(b.x)&&((y.Dom(b.y)&&z.Dom(b.z))||(y.Dom(b.z)&&z.Dom(b.y))))
                ||(x.Dom(b.y)&&((y.Dom(b.x)&&z.Dom(b.z))||(y.Dom(b.z)&&z.Dom(b.x))))
                ||(x.Dom(b.z)&&((y.Dom(b.x)&&z.Dom(b.y))||(y.Dom(b.y)&&z.Dom(b.x))));
        }
        public int Slack(){return bits(x.a)+bits(x.v)+bits(y.a)+bits(y.v)+bits(z.a)+bits(z.v)-x.d-y.d-z.d;}
    }
    static int bits(ulong x){int n=0;while(x!=0){x&=x-1;n++;}return n;}
    static ulong sum(ulong x,ulong y){
        ulong ans=0;while(x!=0){ulong bit=x&(~x+1);int shift=0;
            if((bit&0xffffffffUL)==0){shift+=32;bit>>=32;}
            if((bit&0xffffUL)==0){shift+=16;bit>>=16;}
            if((bit&0xff)==0){shift+=8;bit>>=8;}
            if((bit&0xf)==0){shift+=4;bit>>=4;}
            if((bit&3)==0){shift+=2;bit>>=2;}
            if((bit&1)==0)shift++;
            ans|=y<<shift;x&=x-1;
        }return ans&limit;
    }
    static readonly int[][] perms={new[]{0,1,2},new[]{0,2,1},new[]{1,0,2},new[]{1,2,0},new[]{2,0,1},new[]{2,1,0}};
    class Op{
        public bool same; public int[] a;public ulong[] forbid,mat;
        public Op(ulong[] row){
            same=row[0]!=0; a=row.Skip(1).Take(4).Select(t=>(int)t).ToArray();
            forbid=row.Skip(5).Take(6).ToArray();mat=row.Skip(11).ToArray();
        }
        public void Add(P[] p,ulong[] v,HashSet<S> dest){
            if(!same && p[2].d+a[3]<3)return;
            for(int j=0;j<6;j++)if((forbid[j]&v[j])!=0)return;
            P[] r=new P[3];
            for(int i=0;i<3;i++){
                int k=14*i;ulong u=mat[k+6],w=mat[k+13];
                for(int j=0;j<6;j++){if(mat[k+j]!=0)u|=sum(mat[k+j],v[j]);if(mat[k+7+j]!=0)w|=sum(mat[k+7+j],v[j]);}
                r[i]=new P(Math.Min(3,a[i]+(same?p[i].d:i==0?0:p[i-1].d)),u,w);
            }dest.Add(new S(r[0],r[1],r[2]));
        }
    }
    // Can the two lower profiles with this gluing be completed to the central
    // full degree requirement without exhibiting a simple dyadic? Optional
    // central edges are distinct independent pieces.
    static bool Open(S sa,S sb){
        P[] a={sa.x,sa.y,sa.z};P[] xyz={sb.x,sb.y,sb.z};
        foreach(var pi in perms){
            P[] b={xyz[pi[0]],xyz[pi[1]],xyz[pi[2]]};
            bool killed=false;
            for(int i=0;i<3;i++)
                if(((sum(a[i].a,b[i].a|b[i].v)|sum(a[i].v,b[i].a))&bad)!=0){killed=true;break;}
            if(killed)continue;
            for(int mask=0;mask<8;mask++){
                bool fail=false;
                for(int i=0;i<3;i++){
                    int j=(i+1)%3,k=(i+2)%3;
                    bool ij=((mask>>k)&1)!=0, ik=((mask>>j)&1)!=0, jk=((mask>>i)&1)!=0;
                    if(a[i].d+b[i].d+(ij?1:0)+(ik?1:0)<3){fail=true;break;}
                    if(jk&&(((a[i].a|b[i].a|a[i].v|b[i].v)<<1)&bad)!=0){fail=true;break;}
                    if(ij&&ik&&(((a[i].a|b[i].a)<<2)&bad)!=0){fail=true;break;}
                    if(jk&&(((sum(a[j].a,b[k].a)|sum(a[k].a,b[j].a))<<1)&bad)!=0){fail=true;break;}
                }
                if(!fail)return true;
            }
        }return false;
    }
    public static void Main(string[] args){
        int D=int.Parse(args[1]),depth=int.Parse(args[2]);limit=(1UL<<(D+1))-1;bad=(1UL<<4)|(1UL<<8)|(1UL<<16);if(D>=32)bad|=1UL<<32;
        var ops=File.ReadLines(args[0]).Select(row=>new Op(row.Split(' ').Select(ulong.Parse).ToArray())).ToArray();
        var blank=new P(3,0,0);
        var current=new List<S>{new S(blank,blank,blank)};
        for(int layer=1;layer<=depth;layer++){
            var outp=new HashSet<S>();
            foreach(S s in current){
                P[] xyz={s.x,s.y,s.z};
                foreach(var pi in perms){
                    P[] p={xyz[pi[0]],xyz[pi[1]],xyz[pi[2]]};
                    ulong[] v={p[0].a,p[0].v,p[1].a,p[1].v,p[2].a,p[2].v};
                    foreach(var op in ops)op.Add(p,v,outp);
                }
            }
            var next=new List<S>();
            foreach(S s in outp.OrderBy(v=>v.Slack())){
                if(!next.Any(v=>v.Dom(s)))next.Add(s);
            }
            bool open=false;long examined=0;
            foreach(S s in next){foreach(S t in next){examined++;if(Open(s,t)){open=true;break;}}if(open)break;}
            Console.WriteLine("layers {0} raw {1} minimal {2} open {3} joined comparisons {4}",layer,outp.Count,next.Count,open,examined);
            if(!open)break;
            current=next;
        }
    }
}
