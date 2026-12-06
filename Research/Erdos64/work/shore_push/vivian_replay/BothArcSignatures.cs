using System;
using System.Collections.Generic;
using System.Linq;

// Full four-port transfer for arbitrary interleavings on two open rails.
// A selection uses exactly two sockets of each mandatory color. On each
// rail the remaining used arcs are then uniquely determined by its used
// boundary ports. Erase isolated unused sites, preserving true disjoint arcs.
class BothArcSignatures {
    int k,n,cut;
    int[] word,count,index,parent;
    int[][] at;
    int signature;
    long words;
    Dictionary<int,long> counts=new Dictionary<int,long>();
    Dictionary<int,string> examples=new Dictionary<int,string>();
    static readonly int[] masks={3,5,9,6,10,12,15};
    BothArcSignatures(int k) {
        this.k=k;n=k*4;word=new int[n];count=new int[k];index=new int[n+2];
        parent=new int[k+4];at=new int[k][];
        for(int i=0;i<k;i++)at[i]=new int[4];
    }
    int Root(int x){while(parent[x]!=x)x=parent[x];return x;}
    bool Join(int x,int y){
        int a=Root(x),b=Root(y);if(a==b)return false;
        parent[a]=b;return true;
    }
    bool Rail(int lo,int hi,int a,int b,int sel,int ports) {
        int m=0;
        if((ports&(1<<a))!=0)index[m++]=k+a;
        for(int i=lo;i<hi;i++) if((sel&(1<<i))!=0)index[m++]=word[i];
        if((ports&(1<<b))!=0)index[m++]=k+b;
        if((m&1)!=0)return false;
        for(int i=0;i<m;i+=2) if(!Join(index[i],index[i+1]))return false;
        return true;
    }
    void Check(int sel) {
        for(int i=0;i<7;i++){
            if(i<6&&(signature&(1<<i))!=0)continue;
            if(i==6&&(signature&448)==448)continue;
            for(int v=0;v<parent.Length;v++)parent[v]=v;
            if(!Rail(0,cut,0,1,sel,masks[i]))continue;
            if(!Rail(cut,n,2,3,sel,masks[i]))continue;
            if(i<6)signature|=1<<i;
            else{
                int v=1;while(Root(k)!=Root(k+v))v++;
                signature|=1<<(5+v);
            }
        }
    }
    void Select(int c,int mask){
        if(c==k){Check(mask);return;}
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
            Select(c+1,mask|(1<<at[c][i])|(1<<at[c][j]));
            if(signature==511)return;
        }
    }
    void CheckWord(){
        words++;signature=0;Select(0,0);
        if(!counts.ContainsKey(signature)){
            counts[signature]=0;
            examples[signature]=string.Join("",word.Take(cut))+"|"+string.Join("",word.Skip(cut));
        }
        counts[signature]++;
    }
    void Place(int i,int max){
        if(i==n){CheckWord();return;}
        for(int c=0;c<k&&c<=max+1;c++){
            if(count[c]==4||(i<cut&&count[c]==3))continue;
            if(i==cut-1&&Math.Max(c,max)!=k-1)continue;
            word[i]=c;at[c][count[c]++]=i;
            Place(i+1,Math.Max(c,max));count[c]--;
        }
    }
    static void Main(string[] args){
        var s=new BothArcSignatures(int.Parse(args[0]));
        for(s.cut=s.k;s.cut<=3*s.k;s.cut++)s.Place(0,-1);
        Console.WriteLine("colors="+s.k+" words="+s.words+" signatures="+s.counts.Count);
        foreach(int x in s.counts.Keys.OrderBy(i=>i))
            Console.WriteLine(x+" "+s.counts[x]+" "+s.examples[x]);
    }
}
