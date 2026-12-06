// Exhaust all vertex sets of a physical positive-boundary part. A singleton
// must retain its full physical degree in the cut; no edges get contracted.
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
class AlternativeTop {
    static bool Try(int[] row, out int sizeA, out int sizeB) {
        int d=row[0], n=row[1];if(d!=8 || n>24)throw new Exception("scope");
        int[] deg=new int[n], neighbors=new int[n],idx=new int[1<<n];
        for(int i=0;i<n;i++)idx[1<<i]=i;
        for(int j=3;j<3+d;j++)deg[row[j]]++;
        for(int j=3+d;j<row.Length;j+=2){int u=row[j],v=row[j+1];neighbors[u]|=1<<v;neighbors[v]|=1<<u;deg[u]++;deg[v]++;}
        int m=1<<n;byte[] cut=new byte[m],card=new byte[m];bool[] f7=new bool[m],f8=new bool[m];
        var good=new List<int>[n+1];for(int s=0;s<=n;s++)good[s]=new List<int>();
        for(int u=1;u<m;u++){
            int bit=u&-u,v=idx[bit],t=u-bit,w=neighbors[v]&t,c=0;
            while(w!=0){w&=w-1;c++;}
            cut[u]=(byte)(cut[t]+deg[v]-2*c);card[u]=(byte)(card[t]+1);
            if(cut[u]<=8)good[card[u]].Add(u);
        }
        for(int s=1;s<n;s++)foreach(int u in good[s]){
            if(s==1){f8[u]=true;f7[u]=cut[u]<=7;continue;}
            for(int p=1;p<=s/2;p++){
                foreach(int a in good[p]){
                    if((a&u)!=a || !f8[a])continue;
                    int b=u^a;
                    if(f8[b])f8[u]=true;
                    if(cut[u]<=7 && f7[a] && f7[b])f7[u]=true;
                    if(f8[u]&&(f7[u]||cut[u]>7))break;
                }
                if(f8[u]&&(f7[u]||cut[u]>7))break;
            }
        }
        for(int s=1;s<=n/2;s++)foreach(int a in good[s]){
            int b=(m-1)^a;
            if((cut[a]==8?f8[a]:f7[a]) && (cut[b]==8?f8[b]:f7[b])){
                sizeA=s;sizeB=n-s;return true;
            }
        }
        sizeA=sizeB=0;return false;
    }
    static void Main(string[] args){
        int ok=0,bad=0;var hist=new SortedDictionary<int,int>();using(var fail=new StreamWriter(args[1])){
            foreach(string text in File.ReadLines(args[0])){
                int a,b;
                if(Try(text.Split(' ').Select(int.Parse).ToArray(),out a,out b)){
                    ok++;if(!hist.ContainsKey(a))hist[a]=0;hist[a]++;
                }else{bad++;fail.WriteLine(text);}
            }
        }
        Console.WriteLine("alternative="+ok+" indispensable="+bad+" least smaller-side orders="+string.Join(",",hist.Select(k=>k.Key+":"+k.Value)));
    }
}
