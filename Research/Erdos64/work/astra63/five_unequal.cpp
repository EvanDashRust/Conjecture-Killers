// Adapted from four_deletions.cpp for the unbalanced five-deletion cut.
// See five_profiles.md. Nonzero binary labels are bit positions 1..31.
#include <bit>
#include <cstdint>
#include <iostream>
#include <algorithm>
#include <fstream>
#include <stdexcept>
using W=std::uint32_t;
W bt(int i){return W(1)<<i;}
int take(W& x){int v=std::countr_zero(x);x&=x-1;return v;}
int first(W x){return std::countr_zero(x);}
int last(W x){return 31-std::countl_zero(x);}
long long calls=0,checks=0,literal=0;
constexpr int lower=17,upper=26;
// adj[x] is the set of other rows on the triples at x.
// basis stores the leading-bit elimination table of incidence vectors.
struct State{
    W adj[32]{},basis[32]{},lines[32]{};
    W used=0,done=0,once=0,twice=0;
    int e=0,bound[32]{};
    bool unused(W c) const {
        while(c){
            int i=last(c);
            if(!basis[i])return true;
            c^=basis[i];
        }
        return false;
    }
    void insert(W c){
        if(e>=upper)throw std::logic_error("line storage");
        lines[e++]=c;
        used |= c;
        W r=c;
        while(r){
            int x=take(r);
            if(done&bt(x))throw std::logic_error("saturated");
            if(adj[x]&c)throw std::logic_error("square");
            adj[x]|=c^bt(x);
            if(std::popcount(adj[x])==6)done|=bt(x);
        }
        while(c){
            int i=last(c);
            if(!basis[i]){basis[i]=c;return;}
            c^=basis[i];
        }
        throw std::logic_error("dependent");
    }
};
struct Test{
    const State& s;
    W ready=0,bad[32]{};
    Test(const State& g):s(g){}
    // A turn x--y through a column cannot continue through that same
    // column to x xor y. Never forbid the third row permanently.
    void reach(int v,W left,int d,W& goal,W& mask,W blocked=0) const{
        if((d==3||d==7||d==15)&&(goal&bt(v))){
            goal &= ~bt(v);mask|=bt(v);
        }
        if(d==15||!(left&goal))return;
        W more=s.adj[v]&left&~blocked;
        while(more){
            int z=take(more);
            reach(z,left&~bt(z),d+1,goal,mask,bt(z^v));
        }
    }
    W banned(int x){
        if(!(ready&bt(x))){
            ready|=bt(x);
            W left=s.used&~bt(x);
            bad[x]=s.adj[x];
            W goal=left&~s.done&~bad[x];
            ++checks;
            reach(x,left,0,goal,bad[x]);
        }
        return bad[x];
    }
    int moves(int x, W *out,int top){
        int n=0;
        W left=~(s.done|bt(x)|bt(0)|s.adj[x]);
        while(left){
            int y=take(left);
            int z=x^y;
            if(z<y || !(left&bt(z)) || y<s.bound[x] || std::min(x,z)<s.bound[y] || std::min(x,y)<s.bound[z])continue;
            W add=bt(x)|bt(y)|bt(z);
            W rest=(add^bt(x))&s.used;
            if(rest){
                if(!(add&~s.used) && !s.unused(add))continue;
                if(banned(x)&rest)continue;
                if(std::popcount(rest)==2 && (s.adj[y]&bt(z) || (banned(y)&bt(z))))continue;
            }
            out[n++]=add;
            if(n>=top)break;
        }
        return n;
    }
};

// Walk the actual bipartite graph. Row and column visits use separate masks.
void physical(const State& s,int x,W rows,W cols,int length,W& banned){
    if(length==6||length==14||length==30)banned|=bt(x);
    if(length==30)return;
    for(int j=0;j<s.e;++j)if(!(cols&bt(j))&&(s.lines[j]&bt(x))){
        W y=s.lines[j]&~rows;
        while(y){
            int z=take(y);
            physical(s,z,rows|bt(z),cols|bt(j),length+2,banned);
        }
    }
}
void audit(const State&s){
    Test opt(s);
    W u=s.used&~s.done;
    while(u){
        int x=take(u);
        W no=s.adj[x];
        physical(s,x,bt(x),0,0,no);
        if((no^opt.banned(x))&s.used&~s.done&~bt(x))
            throw std::runtime_error("disagreement on forbidden paths");
        ++literal;
    }
}

bool can_stop(const State&s,int x){
    int d=std::popcount(s.adj[x]);
    int a=std::popcount(s.once), b=std::popcount(s.twice);
    if(d==4)++b;
    else if(d==2)++a;
    else return false;
    return (a<=3&&b<=9)||(a<=4&&b<=7);
}
void search(const State&s){
    ++calls;
    if(calls%65537==1)audit(s);
    int t=std::popcount(s.used);
    W open=s.used&~s.done;
    if(!open){
        int a=std::popcount(s.once), b=std::popcount(s.twice);
        if(s.e>=lower&&t==s.e+5&&((a==3&&b==9)||(a==4&&b==7))){
            throw std::runtime_error("candidate meeting every local test");
        }
        return;
    }
    if(s.e==upper && t!=s.e+5)return;
    Test opt(s);
    // Close the chosen row or add each legal new incident line.
    // A list truncated at best can never become the next pivot list.
    int best=100,x=-1,ns=0;
    W options[17],out[17];
    bool finish=false;
    while(open){
        int i=take(open);
        bool discard=can_stop(s,i);
        int n=s.e<upper?opt.moves(i,out,best):0;
        int value=n+discard;
        if(value==0)return;
        if(value<best){
            best=value;x=i;finish=discard;ns=n;
            std::copy_n(out,n,options);
            if(best==1)break;
        }
    }
    if(finish){
        State child=s;child.done|=bt(x);
        if(std::popcount(s.adj[x])==2)child.once|=bt(x);else child.twice|=bt(x);
        search(child);
    }
    for(int j=0;j<ns;j++){
        W c=options[j];
        State child=s;
        // For a designation at x use the least remaining pair there.
        child.bound[x]=first(c^bt(x))+1;
        child.insert(c);
        search(child);
    }
}
int main(int argc,char**argv){
    try{
        if(argc!=2)throw std::logic_error("give the path to the seed table");
        std::ifstream f(argv[1]);
        if(!f)throw std::logic_error("input");
        int n,a,rows=0;
        while(f>>n){
            if(!(f>>a)||(n!=7&&n!=15)||a<1||a>31)throw std::logic_error("bad seed");
            State s;
            for(int i=0;i<n;i++){
                W c;
                if(!(f>>c)||(c&1)||std::popcount(c)!=3)
                    throw std::logic_error("bad triple");
                W tmp=c;
                int x=take(tmp),y=take(tmp),z=take(tmp);
                if((x^y^z)!=0)throw std::logic_error("label sum");
                s.insert(c);
            }
            if(std::popcount(s.adj[a])!=2||s.done)
                throw std::logic_error("bad virtual row");
            s.done=s.once=bt(a);
            long long start=calls;
            search(s);
            ++rows;
            if(rows<=9)std::cout<<"seed "<<rows<<" calls "<<calls-start<<std::endl;
        }
        if(!f.eof()||rows!=576)throw std::logic_error("incomplete seed table");
        std::cout<<"seeds "<<rows<<" calls "<<calls<<" masks "<<checks
                 <<" literal rows "<<literal<<"\n";
        std::cout<<"CLOSED\n";
    }catch(const std::exception&e){
        std::cerr<<"INCOMPLETE "<<e.what()<<" after "<<calls<<" calls\n";
        return 1;
    }
}
