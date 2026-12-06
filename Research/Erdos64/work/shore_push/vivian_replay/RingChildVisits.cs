using System;
using System.Linq;
using System.Collections.Generic;

// Exhaust the two alternate choices of physical rim arcs after two sockets
// at each participating color have been fixed. Each matched exterior route
// becomes its own degree-two vertex for this connectivity check.
class RingChildVisits {
    int k,np; int[] a,counts,uf; int[][] pos; int s,t;
    long primitiveWords,primitiveAll,primitiveMatching,primitiveTriangle,primitiveBad,evenFailed;
    long words,both,blocked,allBlocked,badMatching,badTriangle,evenBoth;
    bool[] printed=new bool[12];bool onlyCross;
    public RingChildVisits(int k,int np) {
        this.k=k;this.np=np;a=new int[4*k+np];counts=new int[k+1];
        uf=new int[k+1];pos=new int[k+1][];
        for(int i=0;i<=k;i++)pos[i]=new int[i==0?np:4];
    }
    int Root(int i) {while(uf[i]!=i)i=uf[i];return i;}
    bool Circuit(int mask,int offset) {
        for(int i=0;i<=k;i++)uf[i]=i;
        int first=-1,pending=-1,merges=0;
        for(int j=0;j<a.Length;j++)if((mask&(1<<j))!=0){
            int item=a[j];if(first<0){first=item;if(offset!=0)continue;}
            if(pending<0)pending=item;
            else{int x=Root(pending),y=Root(item);if(x!=y){uf[x]=y;merges++;}pending=-1;}
        }
        if(offset!=0){int x=Root(first),y=Root(pending);if(x!=y)merges++;}
        return merges==k;
    }
    bool Select(int col,int mask){
        if(col>k)return Circuit(mask,0)||Circuit(mask,1);
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)
            if(Select(col+1,mask|(1<<pos[col][i])|(1<<pos[col][j])))return true;
        return false;
    }
    void Example(int ix,string desc,int i,int j) {
        if(printed[ix])return;printed[ix]=true;
        Console.WriteLine(desc+" parent="+i+","+j+" ring="+string.Join(",",a));
    }
    bool Primitive(){
        // It suffices to check unions that omit the parent. Complements
        // of proper circular intervals are also proper circular intervals.
        for(int mask=2;mask<1<<(k+1);mask+=2){
            int transitions=0;bool singleton=false;int n=a.Length;
            for(int i=0;i<n;i++){
                bool p=(mask&(1<<a[(i+n-1)%n]))!=0;
                bool q=(mask&(1<<a[i]))!=0;
                bool r=(mask&(1<<a[(i+1)%n]))!=0;
                if(p!=q)transitions++;
                if(p!=q&&r!=q)singleton=true;
            }
            if(transitions==2||(transitions==4&&singleton))return false;
        }
        return true;
    }
    void Test() {
        words++;int[] bad=new int[np];
        bool primitive=np==4&&Primitive();
        if(primitive)primitiveWords++;
        for(int i=0;i<np;i++)for(int j=i+1;j<np;j++){
            s=pos[0][i];t=pos[0][j];
            bool crossed=true,even=true;
            for(int c=1;c<=k;c++){
                int m=0;foreach(int v in pos[c])if(v>s&&v<t)m++;
                if(m==0||m==4)crossed=false;if(m!=2)even=false;
            }
            if(crossed)both++;
            if(onlyCross&&!crossed)continue;
            if(!Select(1,(1<<s)|(1<<t))){
                blocked++;bad[i]|=1<<j;bad[j]|=1<<i;
                Example(0,"some fixed pair blocked",s,t);
                if(crossed){evenBoth++;Example(1,"some both-arcs pair blocked",s,t);}
                if(even){evenFailed++;Example(2,"some 2+2 pair blocked",s,t);}
                if(primitive){primitiveBad++;Example(6,"primitive fixed pair blocked",s,t);}
            }
        }
        if(bad.All(x=>BitCount(x)==np-1)){allBlocked++;Example(3,"all parent pairs blocked",-1,-1);
            if(primitive){primitiveAll++;Example(7,"primitive all parent pairs blocked",-1,-1);}}
        if(np==4){
            if(Enumerable.Range(1,3).Any(j=>(bad[0]&(1<<j))!=0&&
                 ((bad[Enumerable.Range(1,3).First(x=>x!=j)] &
                  (1<<Enumerable.Range(1,3).Last(x=>x!=j)))!=0))){
                badMatching++;Example(4,"infeasible graph has perfect matching",-1,-1);
                if(primitive){primitiveMatching++;Example(8,"primitive bad perfect matching",-1,-1);}}
            if(Enumerable.Range(0,4).Any(i=>Enumerable.Range(0,4).Any(j=>
                (bad[i]&(1<<j))!=0 && (bad[i]&bad[j])!=0))){
                badTriangle++;Example(5,"infeasible graph has triangle",-1,-1);
                if(primitive){primitiveTriangle++;Example(9,"primitive bad triangle",-1,-1);}}
        }
    }
    static int BitCount(int x){int n=0;while(x!=0){x&=x-1;n++;}return n;}
    void Cluster(int[] order,int index,ref long total){
        if(index==k){
            for(int majority=0;majority<(1<<k);majority++){
                int at=0;a[at++]=0;
                for(int i=0;i<k;i++){int times=(majority>>i&1)==1?3:1;
                    for(int j=0;j<times;j++)a[at++]=i+1;}
                a[at++]=0;
                foreach(int i in order){int times=(majority>>i&1)==1?1:3;
                    for(int j=0;j<times;j++)a[at++]=i+1;}
                Array.Clear(counts,0,counts.Length);
                for(int j=0;j<a.Length;j++)pos[a[j]][counts[a[j]]++]=j;
                total++;
                if(!Select(1,(1<<pos[0][0])|(1<<pos[0][1]))){
                    blocked++;Example(1,"both-arcs clustered obstruction",pos[0][0],pos[0][1]);
                    return;
                }
            }
            return;
        }
        for(int i=index;i<k;i++){int x=order[i];order[i]=order[index];order[index]=x;
            Cluster(order,index+1,ref total);
            order[index]=order[i];order[i]=x;
            if(blocked>0)return;}
    }
    void Place(int idx,int max){
        if(idx==a.Length){Test();return;}
        for(int c=0;c<=Math.Min(k,max+1);c++){
            if(counts[c]==pos[c].Length)continue;
            if(onlyCross&&counts[0]==1&&
                (c==0 && (max<k||Enumerable.Range(1,k).Any(j=>counts[j]>3))
                 || c>0 && counts[c]==3))continue;
            a[idx]=c;pos[c][counts[c]++]=idx;
            Place(idx+1,Math.Max(max,c));counts[c]--;
        }
    }
    void Run(int random,int seed){
        if(random==0){a[0]=0;pos[0][0]=0;counts[0]=1;Place(1,0);}
        else{
            var rng=new Random(seed);
            for(int z=0;z<random;z++){
                int at=0;for(int c=0;c<=k;c++)for(int p=0;p<pos[c].Length;p++)a[at++]=c;
                for(int j=a.Length-1;j>1;j--){int i=rng.Next(1,j+1),x=a[j];a[j]=a[i];a[i]=x;}
                Array.Clear(counts,0,counts.Length);
                for(int j=0;j<a.Length;j++)pos[a[j]][counts[a[j]]++]=j;
                Test();
            }
        }
        Console.WriteLine("k="+k+" parent="+np+" words="+words+" pairsBlocked="+blocked+
          " bothArcsPairs="+both+" bothArcsBlocked="+evenBoth+" noParentPair="+allBlocked+
          " badPerfectMatching="+badMatching+" badTriangle="+badTriangle+" twoTwoBlocked="+evenFailed+
          " primitiveWords="+primitiveWords+" primitiveBadPairs="+primitiveBad+" primitiveNoParent="+primitiveAll+
          " primitiveBadMatching="+primitiveMatching+" primitiveBadTriangle="+primitiveTriangle);
    }
    public static void Main(string[] args){
        var q=new RingChildVisits(int.Parse(args[0]),int.Parse(args[1]));
        if(args.Length>2&&args[2]=="both"){
            q.onlyCross=true;q.Run(0,0);return;
        }
        if(args.Length>2&&args[2]=="cluster"){
            long n=0;q.Cluster(Enumerable.Range(0,q.k).ToArray(),0,ref n);
            Console.WriteLine("clustered 3+1 block words tested="+n+" blocked="+q.blocked);return;
        }
        q.Run(args.Length>2?int.Parse(args[2]):0,args.Length>3?int.Parse(args[3]):64);
    }
}
