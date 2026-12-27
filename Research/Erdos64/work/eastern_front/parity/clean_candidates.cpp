// Necessary conditions on a tight single clean path before the route check.
// A = free, V = owner, D = both, X = neither. The owner contact set
// is enumerated first, excluding pairs at gaps 2,6,14,30.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <set>
#include <string>

using U = std::uint64_t;
constexpr U bit(int i) { return U(1) << i; }

int pack(U starts, int size) {
    int n = 0;
    while (starts) {
        ++n;
        starts >>= std::countr_zero(starts) + size;
    }
    return n;
}
int triples(U a) { return pack(a & (a >> 2),3); }
struct Run {
    int r,d,n;
    U all, ends;
    long long checks = 0;
    std::set<std::string> out;

    void test(U V,U D,U X) {
        if ((X & V) || (X & ~all)) return;
        ++checks;
        U A = (all & ~(V | X)) | D, M = A | V;
        int f = std::max(triples(A),triples(M)-2);
        if (d == 2) {
            f = std::max(f,1+triples(A & ~V));
            if (n==5 && (A & bit(2))) f=std::max(f,2);
        }
        int cap = n/3 - (r==2) - f;
        if (cap<0) return;
        U legs = (V & (A>>2)) | (A & (V>>2));
        U direct = A & (A>>6);
        if (pack(direct,7)>cap || std::min(2,pack(legs,3)-1)>cap) return;
        for (U t=direct;t;t&=t-1) {
            int a=std::countr_zero(t);
            // A triple starting anywhere in [a-2,a+6] meets [a,a+6].
            U rest=legs & ~((U(511)<<a)>>2);
            if (1+std::min(2,std::max(0,pack(rest,3)-1))>cap) return;
        }
        std::string word;
        for (int i=0;i<n;++i) word+="XAVD"[!!(A&bit(i))+2*!!(V&bit(i))];
        std::string rev(word.rbegin(),word.rend());
        out.insert(std::min(word,rev));
    }
    void owner(U V,U avail) {
        if (avail) {
            U b = avail & -avail;
            owner(V,avail^b);
            owner(V|b,(avail^b) & ~((b<<2)|(b<<6)|(b<<14)|(b<<30)));
            return;
        }
        if (std::popcount(V)<2) return;
        if (d==0) return test(V,0,0);
        if (d==1) {
            // Orient from the dual end. Site three has to be the sole hole.
            if (V & 1) test(V,1,bit(2));
            return;
        }
        if ((V & ends)!=ends) return;
        if (r==1) return test(V,ends,0);
        for (int i=1;i+2<n;++i) test(V,ends,U(3)<<i);
    }

    void go() {
        all=bit(n)-1;
        ends=1|bit(n-1);
        owner(0,all);
        std::cout<<"# "<<r<<" "<<d<<" "<<n<<" "<<checks<<" "<<out.size()<<"\n";
        for (const auto &s:out) std::cout<<s<<"\n";
    }
};
int main() {
    for (int n=4;n<=25;n+=3) Run{1,2,n,0,0,0,{}}.go();
    for (int d=0;d<=2;++d)
        for (int n=2;n<=20+7*d+(d==2);n+=3) Run{2,d,n,0,0,0,{}}.go();
}
