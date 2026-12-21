// Enumerate actual graphs with a distinguished independent frontier.
// c++ -std=c++20 -O3 generate.cpp -o generate
#include <algorithm>
#include <fstream>
#include <utility>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;
using Word=uint64_t;
using Graph=vector<Word>;
Word bit(int v) { if(v<0 || v>=64) throw runtime_error("capacity"); return Word(1)<<v; }
int take(Word &x) { int u=countr_zero(x); x &= x-1; return u; }
using Cells=vector<Word>;

// Split color classes by neighbor counts, individualizing if needed.
// Only equality of the complete relabelled graph is used for merging.
using Labels=vector<int>;
pair<Graph,Labels> label(const Graph &a, Cells cells) {
    for(size_t i=0;i<cells.size();++i) {
        Word splitter=cells[i];
        Cells refined;
        for(Word cell:cells) {
            if(has_single_bit(cell)) {refined.push_back(cell);continue;}
            Word buckets[65]={}; int hi=0;
            while(cell) {
                int u=take(cell), k=popcount(a[u]&splitter);
                buckets[k]|=bit(u); hi=max(hi,k);
            }
            for(int k=0;k<=hi;k++) if(buckets[k]) refined.push_back(buckets[k]);
        }
        if(refined.size()!=cells.size()) return label(a,refined);
    }
    for(size_t i=0;i<cells.size();++i) if(!has_single_bit(cells[i])) {
        pair<Graph,Labels> best;
        Word options=cells[i];
        while(options) {
            int v=take(options);
            Cells b=cells;
            b[i]^=bit(v);
            b.insert(b.begin()+i,bit(v));
            auto current=label(a,b);
            if(best.first.empty() || current<best) best=current;
        }
        return best;
    }
    Graph result(a.size());
    for(size_t i=0;i<a.size();++i) for(size_t j=0;j<a.size();++j)
        if(a[countr_zero(cells[i])] & cells[j]) result[i]|=bit(j);
    Labels order;
    for(Word cell:cells) order.push_back(countr_zero(cell));
    return {result,order};
}

// Search for a simple cycle through root in the actual new graph.
int path_vertices[16], cycle_length;
bool forbidden(const Graph &a,int root,int v,Word seen,int length) {
    path_vertices[length]=v;
    int close=length+1;
    if((close==4 || close==8 || close==16) && (a[v]&bit(root))) {cycle_length=close; return true;}
    if(close==16) return false;
    Word options=a[v]&~seen;
    while(options) {
        int w=take(options);
        if(forbidden(a,root,w,seen|bit(w),length+1)) return true;
    }
    return false;
}
int main() {
    ofstream cert("proof.bin",ios::binary);
    cert.exceptions(ios::badbit | ios::failbit);
    set<pair<int,Graph>> layer,next;
    layer.emplace(0,Graph{});
    cout<<"processed n0 n1 n2 n3 n4 n5 candidates rejected retained"<<endl;
    for(int t=0;!layer.empty();++t) {
        long long counts[6]={}, attempts=0,rejections=0;
        for(const auto &[b,g]:layer) {
            if(g.size()!=size_t(b+t) || b<0 || b>5) throw runtime_error("layer error");
            ++counts[b];
            // Process a frontier vertex (0..b-1) or a fresh vertex (b).
            for(int x=0;x<=b;x++) {
                bool fresh=(x==b);
                int u=fresh?int(g.size()):x;
                Word eligible=(bit(b)-1)&~bit(u);
                vector<Word> blocked;
                for(Word s=0;s<bit(b);s++) if(!(s&~eligible))
                for(int k=0;k<=5-b+(!fresh);k++) {
                    if((fresh?0:popcount(g[u]))+popcount(s)+k<3) continue;
                    ++attempts;
                    // A recorded cycle survives in any superset of its new edges.
                    bool skip=false;
                    for(auto mask:blocked) if((mask&s)==mask) skip=true;
                    if(skip) {++rejections; continue;}
                    Graph a=g;
                    if(fresh) a.push_back(0);
                    Word add=s;
                    for(int j=0;j<k;j++) {add|=bit(a.size()); a.push_back(0);}
                    a[u]|=add;
                    while(add) a[take(add)] |= bit(u);
                    if(forbidden(a,u,u,bit(u),0)) {
                        ++rejections;
                        cert.put(char(cycle_length));
                        for(int i=0;i<cycle_length;i++) cert.put(char(path_vertices[i]));
                        Word ends=bit(path_vertices[1])|bit(path_vertices[cycle_length-1]);
                        blocked.push_back(ends&s);
                        continue;
                    }
                    Word boundary=eligible;
                    for(size_t j=g.size()+fresh;j<a.size();j++) boundary|=bit(j);
                    if(popcount(boundary)<3) throw runtime_error("small boundary found");
                    auto [h,order]=label(a,{boundary,(bit(a.size())-1)^boundary});
                    cert.put(0);
                    for(int v:order) cert.put(char(v));
                    next.emplace(popcount(boundary),move(h));
                }
            }
        }
        cout<<t;
        for(auto c:counts) cout<<" "<<c;
        cout<<" "<<attempts<<" "<<rejections<<" "<<attempts-rejections<<endl;
        layer.swap(next); next.clear();
    }
    cert.close();
}
