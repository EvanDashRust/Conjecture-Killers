// Independent check of all exact graph isomorphisms for the one-defect closure.
// Hashes only select candidates. Every successful bijection is checked edgewise.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;

class SixPortDefectBijections {
    static ulong Hash(ulong x) {
        unchecked {
            x^=x>>30; x*=0xbf58476d1ce4e5b9UL;
            x^=x>>27; x*=0x94d049bb133111ebUL;
            return x^(x>>31);
        }
    }
    class Model {
        public int N,D; public int[] Cap,Neighbors,Order; public ulong[] Color;
        public ulong Key;
        public Model(string row) {
            int[] data=row.Split(' ').Select(int.Parse).ToArray(); D=data[0];N=data[1];
            if(N>=31 || data.Length!=3+D+2*data[2])throw new Exception("format");
            Cap=new int[N];Neighbors=new int[N]; var degree=new int[N];
            for(int i=3;i<3+D;i++)Cap[data[i]]++;
            for(int i=3+D;i<data.Length;i+=2) {
                int a=data[i],b=data[i+1];
                if(a==b||(Neighbors[a]&(1<<b))!=0)throw new Exception("not simple");
                Neighbors[a]|=1<<b;Neighbors[b]|=1<<a;degree[a]++;degree[b]++;
            }
            int defects=0;
            Color=new ulong[N];
            for(int i=0;i<N;i++) {
                int total=Cap[i]+degree[i];if(total<2||total>6)throw new Exception("degree");
                if(total==2)defects++;
                Color[i]=Hash((ulong)(2+degree[i]+8*Cap[i]));
            }
            if(defects!=1)throw new Exception("defect count");
            for(int k=0;k<4;k++) {
                var next=new ulong[N];for(int i=0;i<N;i++) {
                    ulong sum=0;for(int j=0;j<N;j++)if((Neighbors[i]&(1<<j))!=0)sum+=Color[j];
                    next[i]=Hash(sum+17*Color[i]);
                }
                Color=next;
            }
            foreach(ulong c in Color) Key+=Hash(c);
            Key=Hash(Key+(ulong)(N*32+D));
            Order=Enumerable.Range(0,N).OrderBy(i=>Color.Count(x=>x==Color[i]))
                       .ThenByDescending(i=>degree[i]).ToArray();
        }
        public bool Isomorphic(Model b) {
            if(N!=b.N||D!=b.D)return false;
            var options=new int[N];for(int i=0;i<N;i++) {
                for(int j=0;j<N;j++)if(Color[i]==b.Color[j]&&Cap[i]==b.Cap[j])options[i]|=1<<j;
                if(options[i]==0)return false;
            }
            return Extend(b,options,new int[N],0,0);
        }
        bool Extend(Model b,int[] options,int[] image,int depth,int used) {
            if(depth==N) {
                for(int i=0;i<N;i++) {
                    if(Cap[i]!=b.Cap[image[i]])throw new Exception("stub mismatch");
                    for(int j=0;j<N;j++)
                        if(((Neighbors[i]>>j)&1)!=((b.Neighbors[image[i]]>>image[j])&1))
                            throw new Exception("edge mismatch");
                }
                return true;
            }
            int site=Order[depth],choices=options[site]&~used;
            for(int j=0;j<depth;j++) {
                int u=Order[j];choices &= ((Neighbors[u]&(1<<site))!=0 ?
                                            b.Neighbors[image[u]] : ~b.Neighbors[image[u]]);
            }
            for(int v=0;choices!=0;v++,choices>>=1) {
                if((choices&1)==0)continue;
                image[site]=v;
                if(Extend(b,options,image,depth+1,used|(1<<v)))return true;
            }
            return false;
        }
    }
    static void Main(string[] args) {
        var bank=new Dictionary<ulong,List<Model>>();int count=0,singleton=0;
        foreach(string line in File.ReadLines(args[0]).Skip(90)) {
            var a=new Model(line);List<Model> bucket;
            if(!bank.TryGetValue(a.Key,out bucket))bank.Add(a.Key,bucket=new List<Model>());
            if(bucket.Any(b=>a.Isomorphic(b)))throw new Exception("repeated bank model");
            bucket.Add(a);count++;
            if(a.D<=2) {
                if(a.D!=2||a.N!=1||a.Cap[0]!=2)throw new Exception("rootable defect");
                singleton++;
            }
        }
        if(singleton!=1)throw new Exception("starting leaf");
        int accepted=0;var matched=new HashSet<Model>();
        foreach(string line in File.ReadLines(args[1])) {
            var a=new Model(line);List<Model> bucket;
            if(!bank.TryGetValue(a.Key,out bucket))throw new Exception("no matching invariant");
            var witnesses=bucket.Where(b=>a.Isomorphic(b)).ToList();
            if(witnesses.Count!=1)throw new Exception("incorrect number of bijections");
            matched.Add(witnesses[0]);accepted++;
        }
        if(matched.Count+1!=count)throw new Exception("unattained models");
        Console.WriteLine("pairwise nonisomorphic one-defect models: "+count);
        Console.WriteLine("independent physical edge/stub bijections: "+accepted);
        Console.WriteLine("reached nonsingleton models: "+matched.Count);
        Console.WriteLine("sole model at boundary <=2: one site, two coincident stubs");
    }
}
