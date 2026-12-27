// Independent replay of the finite tail of LocalProjection.md.
// Build with c++ -std=c++17 -O2 check_routes.cpp -o check_routes.
// Labels are generated left to right. Eight-edge routes are found by DFS
// on the actual interior graph, including a vertex for the owner.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using Mask = std::uint64_t;
constexpr Mask bit(int i) { return Mask(1) << i; }
long long words=0, nodes=0, rows=0, eligible=0;
struct Test {
    int n,b,d,U,f,g;
    bool cycle() const {return !b;}
    int holes() const {return U + d - b;}
    // '.' no mark, 'o' owner, 'a' free, 'x' both
    std::array<char,48> word{};
    std::array<std::vector<int>,48> graph{};
    std::vector<Mask> paths{};
    bool free(int i) const { return word[i]=='a' || word[i]=='x'; }
    bool owner(int i) const { return word[i]=='o' || word[i]=='x'; }
    void join(int i,int j) {
        graph[i].push_back(j);
        graph[j].push_back(i);
    }
    bool enough(int i,Mask used,int count) {
        if(count==7) {
            if(i==n || !free(i)) return false;
            if(g==0) return true;
            for(auto p:paths) if((used & p)==0) return true;
            paths.push_back(used);
            return false;
        }
        for(int j:graph[i])
            if(!(used & bit(j)) && enough(j,used | bit(j),count+1)) return true;
        return false;
    }
    bool checkEight() {
        for(int i=0;i<=n;++i) graph[i].clear();
        for(int i=1;i<n;++i) join(i-1,i);
        if(cycle()) join(0,n-1);
        for(int i=0;i<n;++i) if(owner(i)) join(i,n);
        paths.clear();
        for(int i=0;i<n;++i)
            if(free(i) && enough(i,bit(i),1)) return true;
        return false;
    }
    int line(int start,int len,bool all) const {
        // Maximum by considering the final triple, or skipping the last site.
        std::array<int,48> dp{};
        for(int s=3;s<=len;++s) {
            int x=(start+s-3)%n, y=(start+s-1)%n;
            dp[s]=dp[s-1];
            if((free(x) || (all && owner(x))) && (free(y) || (all && owner(y))))
                dp[s]=std::max(dp[s],1+dp[s-3]);
        }
        return dp[len];
    }
    int packing(bool all) const {
        int best=line(0,n,all);
        if(cycle()) for(int i=1;i<n;++i) best=std::max(best,line(i,n,all));
        return best;
    }
    void check() {
        ++words;
        int M=packing(true);
        if(M>f+2 || packing(false)>f || (d==2 && 1+line(1,n-2,false)>f)) return;
        if(checkEight()) return;
        std::cerr<<"Unexcluded n="<<n<<" b="<<b<<" d="<<d<<" U="<<U<<" f="<<f<<" g="<<g<<" ";
        for(int i=0;i<n;++i) std::cerr<<word[i];
        std::cerr<<"\n";
        throw std::runtime_error("unexcluded row");
    }
    void search(int k,int empty,int dual,int owns) {
        ++nodes;
        if(empty>holes() || empty+n-k<holes() || dual>d || dual+(k==0?2:k<n?1:0)<d) return;
        if(owns+n-k<2) return;
        if(k==n) {check();return;}
        for(char c : {'.','o','a','x'}) {
            if(c=='x' && (cycle() || (k && k!=n-1))) continue;
            word[k]=c;
            if(owner(k)) {
                bool bad=false;
                for(int i=0;i<k;++i) if(owner(i)) {
                    for(int gap : {2,6,14,30})
                        if(k-i==gap || (cycle() && n-(k-i)==gap)) bad=true;
                }
                if(bad) continue;
            }
            // Ignore cyclic triples at this stage. A partial linear packing suffices.
            if(k>=2 && c!='.' && (line(0,k+1,false)>f || line(0,k+1,true)>f+2)) continue;
            search(k+1,empty+(c=='.'),dual+(c=='x'),owns+owner(k));
        }
    }
};
}
int main(){
    // From (3) and M <= f+2 we have 4s+26r+6b <= 8U+12f+96.
    // A violating owned row must have U+6f+15g < 30.
    // Use both r values. Do not use the improvement when d=2 and g=0
    // until after the general M inequality and direct path caps.
    for(int b : {0,2}) for(int d=0;d<=b;++d)
    for(int U=0;U<30;++U) for(int f=0;U+6*f<30;++f)
    for(int g=0;g<=2 && U+6*f+15*g<30;++g) {
        int M=std::min(f+2,f+1+g);
        if(d==2 && !g) M=std::min(M,f);
        int stop=2*U+2*d+3*M+2-2*b;
        for(int n=b?2:3;n<=stop;++n) {
            if(n%3==0 || (b==0 && !(n & (n-1)))) continue;
            if(4*n+26*(n%3)+6*b<=66+9*U+18*f+15*g) continue;
            if(d==2 && f==0) continue;
            ++rows;
            if(n>=46) throw std::runtime_error("array bound");
            Test t{n,b,d,U,f,g};
            if(t.holes()<0 || t.holes()+d>n) continue;
            ++eligible;
            t.search(0,0,0,0);
        }
    }
    // Unowned: s <= 2U + 3f + 2 - 2b. Any violation forces U+6f<60.
    // This tests only necessary numerical conditions. None survive.
    for(int U=0;U<60;++U) for(int f=0;U+6*f<60;++f)
    for(int z=0;z<=2;++z) for(int b=0;b+z<=2;++b) {
        if(b+z==1) continue;
        bool cyc=!(b+z);
        int lim=2*U+3*f+(cyc && !f ? 0 : 2)-2*b;
        for(int n=cyc?3:1;n<=lim;++n) {
            int r=n%3, w=(r && !z), l=(r && z);
            if(4*n+26*r+6*b>18*z+39*l+78*w+9*U+18*f)
                throw std::runtime_error("unowned numerical case");
        }
    }
    std::cout << "All unowned numerical cases excluded.\n"
              << rows << " owned rows, " <<eligible<< " with feasible mask sizes.\n"
              << nodes<<" DFS nodes, "<<words<<" complete words after pruning, no violations.\n";
}
