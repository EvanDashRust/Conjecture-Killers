// End-to-end search at pathwidth five. Compile as C++20 with OpenMP.
#define main unused_main
#include "width_dp.cpp"
#undef main
#include <omp.h>
#include <deque>
constexpr int N=111;
#ifdef LONG_WINDOW
using Field=uint32_t;
constexpr unsigned one=0x80008088, two=0x40004044, pairmask=0x7fffffff;
#else
using Field=uint16_t;
constexpr unsigned one=0x8088, two=0x4044, pairmask=0x7fff;
#endif
struct Key {
    Field a[N+1];
    bool operator==(Key const &b)const{return equal(begin(a),end(a),begin(b.a));}
};
struct Frame {
    Field a[N];int d[6];
    void read(Key const&k){
        copy_n(k.a,N,a);
        for(int i=0;i<5;i++)d[i]=(k.a[N]>>(2*i))&3;
        d[5]=0;
    }
};
struct Reindex{int old[5];uint8_t row[N];};
vector<Reindex> ren;
struct Act{unsigned need;int cost;int8_t dst[N];};
vector<Act> op[6];
vector<pair<int,int>> extra;
int pairrow[6][5][5],fullrow[5][5];
bool relax=true;
void prepare(){
    p=5;limit=16;rankcap=2;defects=0;
    mask=65535;forbid=16+256+65536;
    setup();assert(typ.size()==N);
    for(auto &t:perms){
        Reindex r;copy_n(t.old.begin(),5,r.old);copy_n(t.to.begin(),N,r.row);
        ren.push_back(r);
    }
    for(int u=0;u<=p;u++)for(auto &a:ops[u]){
        Act t{};if(a.a>=0)t.need|=1u<<a.a;if(a.b>=0)t.need|=1u<<a.b;
        t.cost=popcount(t.need);copy_n(a.to.begin(),N,t.dst);
        op[u].push_back(t);
    }
    for(int i=1;i<N;i++)for(int j=0;j<5;j++)if(typ[i][j]==-1){
        M t=typ[i];t[j]=-2;extra.emplace_back(i,num.at(t));
    }
    sort(extra.begin(),extra.end(),[](auto a,auto b){
        return count(typ[a.first].begin(),typ[a.first].end(),-2)
              <count(typ[b.first].begin(),typ[b.first].end(),-2);
    });
    for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(i!=j){
        M t=typ[single[i][j]];
        for(int l=0;l<5;l++)if(l!=i&&l!=j)t[l]=-2;
        fullrow[i][j]=num.at(t);
        for(int u=0;u<6;u++)if(u!=i&&u!=j){
            M v=t;if(u<5)v[u]=-1;
            pairrow[u][i][j]=num.at(v);
        }
    }
}
Key getkey(Frame const&s){
    array<int,5> order{0,1,2,3,4};
    array<array<int,5>,5> color;
    for(int i=0;i<5;i++){
        color[i][0]=s.d[i];int k=1;
        for(int j=0;j<5;j++)if(j!=i)color[i][k++]=s.a[single[i][j]];
        sort(color[i].begin()+1,color[i].end());
    }
    sort(order.begin(),order.end(),[&](int i,int j){return color[i]<color[j];});
    int ranks[5];int r=0;
    for(int i=0;i<5;i++){
        if(i && color[order[i]]!=color[order[i-1]])r++;
        ranks[order[i]]=r;
    }
    Key best{};bool found=false;
    for(auto &t:ren){
        auto m=t.old;
        if(ranks[m[0]]>ranks[m[1]]||ranks[m[1]]>ranks[m[2]]
            ||ranks[m[2]]>ranks[m[3]]||ranks[m[3]]>ranks[m[4]])continue;
        if(found){
            int i=0;while(i<N&&s.a[t.row[i]]==best.a[i])i++;
            if(i==N||s.a[t.row[i]]>best.a[i])continue;
        }
        found=true;
        for(int i=0;i<N;i++)best.a[i]=s.a[t.row[i]];
        best.a[N]=0;
        for(int i=0;i<5;i++)best.a[N]|=s.d[m[i]]<<(2*i);
    }
    assert(found);return best;
}
void normalize(Frame &s){
    if(relax)for(auto [i,j]:extra)s.a[j]|=s.a[i];
    if(relax)for(int i=1;i<N;i++)if(rank_of[i]==2)s.a[i]&=pairmask;
}
struct Node{Key key;int parent;uint8_t u,S;};
struct Candidate{Key key;int parent;int u;unsigned S;};
using List=vector<Candidate>;
bool direct(Frame const&s,int u,unsigned S,Frame &out){
    if(s.d[u]+popcount(S)<3)return false;
    copy_n(s.d,6,out.d);
    for(int i=0;i<6;i++)if(S>>i&1)out.d[i]=min(3,out.d[i]+1);
    if(u<5)out.d[u]=out.d[5];
    out.d[5]=0;
    fill_n(out.a,N,0);
    for(auto &a:op[u])if((S&a.need)==a.need){
        int c=a.cost;
        for(int i=0;i<N;i++)if(s.a[i]){
            int j=a.dst[i];
            if(j==CYCLE){
                if((c==1?one:two)&s.a[i])return false;
            }else if(j>=0)out.a[j]|=s.a[i]<<c;
        }
    }
    normalize(out);return true;
}
void generate(Key const&k,int parent,List &v,bool check){
    Frame s,out;s.read(k);
    for(int u=0;u<6;u++){
        unsigned bad=1u<<u,conflict[6]={};
        if(relax)for(int i=0;i<5;i++)if(i!=u){
            if(u<5&&(s.a[fullrow[u][i]]&one))bad|=1u<<i;
            for(int j=0;j<i;j++)if(j!=u){
                if(s.a[pairrow[u][i][j]]&two)conflict[i]|=1u<<j;
            }
        }
        for(unsigned S=0;S<64;S++){
            if(S>>u&1)continue;
            bool reject=S&bad;
            for(unsigned m=S;!reject&&m;m&=m-1)reject=S&conflict[countr_zero(m)];
            if(!check&&reject)continue;
            bool pass=direct(s,u,S,out);
            if(check&&pass)assert(!reject);
            if(pass)v.push_back({getkey(out),parent,u,S});
        }
    }
}
uint64_t hashkey(Key const&k){
    uint64_t h=1469598103934665603ULL;
    for(auto b:k.a)h=(h^b)*1099511628211ULL;
    return h^(h>>31);
}
int main(int argc,char**argv){
    int capacity=argc>1?atoi(argv[1]):1000000;
    int init=argc>2?atoi(argv[2]):1;
    relax=argc<4||atoi(argv[3]);
    bool check=argc>4&&atoi(argv[4]);
    if(capacity<1||capacity>50000000||init<0||init>3)return 2;
    prepare();
    Frame s{};s.a[0]=1;s.d[0]=init;
    deque<Node> q;
    vector<int> dict(bit_ceil(size_t(2)*capacity),-1);
    auto put=[&](Candidate const &c){
        size_t j=hashkey(c.key)&(dict.size()-1);
        while(dict[j]>=0){
            if(q[dict[j]].key==c.key)return;
            j=(j+1)&(dict.size()-1);
        }
        if((int)q.size()>=capacity){cout<<"UNRESOLVED state cap "<<capacity<<endl;exit(3);}
        dict[j]=q.size();
        q.push_back({c.key,c.parent,(uint8_t)c.u,(uint8_t)c.S});
    };
    put({getkey(s),-1,0,0});
    int nthreads=omp_get_max_threads();
    cout<<"bits="<<8*sizeof(Field)<<" initial="<<init<<" normalized="<<relax<<" checks="<<check<<" threads="<<nthreads<<endl;
    vector<List> lists(nthreads);long long transitions=0;
    for(int lo=0,h=0;lo<(int)q.size();h++){
        int hi=q.size();
        cout<<"depth="<<h<<" layer="<<hi-lo<<" total="<<hi<<" transitions="<<transitions<<endl;
        while(lo<hi){
            int end=min(hi,lo+12000);
            #pragma omp parallel for schedule(dynamic,128)
            for(int i=lo;i<end;i++)generate(q[i].key,i,lists[omp_get_thread_num()],check);
            for(auto &v:lists){
                transitions+=v.size();
                for(auto &t:v){
                    int d=t.key.a[N],nz=0;
                    for(int i=0;i<5;i++,d>>=2)nz+=(d&3)!=0;
                    if(nz<=1){
                        cout<<"OPEN at "<<h+1<<" last="<<t.u<<","<<t.S<<endl;
                        for(int i=t.parent;i>0;i=q[i].parent)cout<<int(q[i].u)<<","<<int(q[i].S)<<" ";
                        cout<<endl;return 1;
                    }
                    put(t);
                }
                v.clear();
            }
            lo=end;
        }
    }
    cout<<"CLOSED states="<<q.size()<<" transitions="<<transitions<<endl;return 0;
}
