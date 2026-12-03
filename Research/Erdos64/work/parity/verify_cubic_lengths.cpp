// Compile with c++ -O3 -std=c++17. Input: n followed by its n sorted
// three-neighbor rows (zero-based). Supply the even target lengths as args.
// Two simple half-paths from root to the same midpoint form a simple cycle
// precisely when their internal vertex sets are disjoint.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
struct Search {
    vector<array<int,3>> a;
    vector<vector<int>> buckets;
    vector<uint64_t> records, path;
    int n,words,half,root;
    unsigned long long halves=0, comparisons=0;
    bool seen(int v) const {return path[v/64]>>(v%64)&1;}
    void flip(int v) {path[v/64]^=uint64_t(1)<<(v%64);}
    bool walk(int v,int depth) {
        if(depth==half) {
            ++halves;
            for(int ix:buckets[v]) {
                ++comparisons;bool disjoint=true;
                for(int k=0;k<words;++k)
                    if(records[ix+k]&path[k]) {disjoint=false;break;}
                if(disjoint)return true;
            }
            buckets[v].push_back(records.size());records.insert(records.end(),path.begin(),path.end());
            return false;
        }
        if(depth)flip(v);
        for(int w:a[v])
            if(w>root && !seen(w) && walk(w,depth+1))return true;
        if(depth)flip(v);
        return false;
    }
    bool cycle(int L) {
        if(n<L)return false;
        words=(n+63)/64;half=L/2;halves=comparisons=0;
        path.assign(words,0);buckets.resize(n);
        for(root=0;root<=n-L;++root) {
            records.clear();for(auto &b:buckets)b.clear();
            if(walk(root,0))return true;
        }
        return false;
    }
};
int main(int argc,char** argv) {
    Search s;if(!(cin>>s.n) || s.n<4)return 2;s.a.resize(s.n);
    for(int v=0;v<s.n;++v) {
        auto &row=s.a[v];for(auto &u:row)if(!(cin>>u)||u<0||u>=s.n||u==v)return 2;
        if(set<int>(row.begin(),row.end()).size()!=3)return 2;
    }
    for(int v=0;v<s.n;++v)for(int u:s.a[v])
        if(find(s.a[u].begin(),s.a[u].end(),v)==s.a[u].end())return 2;
    for(int i=1;i<argc;++i) {
        int L=atoi(argv[i]);if(L<4 || L%2)return 2;
        bool found=s.cycle(L);
        cout<<s.n<<" vertices, length "<<L<<": "<<(found?"present":"absent")<<", "
            <<s.halves<<" half-paths, "<<s.comparisons<<" pairs"<<endl;
    }
}
