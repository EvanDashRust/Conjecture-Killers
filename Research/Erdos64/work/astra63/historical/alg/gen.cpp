// Finite necessary-condition check for bipartite_exterior.md.
// A tuple is (S_a,S_c,y_b,y_d,y_z,L), or the color reversal.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>

using Tuple = std::array<int,6>;
using Family = std::array<Tuple,4>;
using List = std::vector<Tuple>;
int outer[16][16];

int wt(int x) { return __builtin_popcount(x); }
int dot(int x, int y) { return wt(x & y) % 2; }
bool edge(int x) { return 1 <= wt(x) && wt(x) <= 2; }

bool local(Tuple x) {
    auto [a,c,b,d,z,L] = x;
    int omitted = z ^ L;
    if (!edge(a) || !edge(c) || !edge(a ^ c) || !edge(b) ||
        !edge(d) || !edge(z) || !edge(omitted)) return false;
    for (int p=1; p<15; ++p) {
        int losses = dot(p,a) + dot(p,c) + dot(p,omitted)*(1-dot(p,z));
        if (wt(p)==2 && losses==0) return false;
        if (losses + dot(p,b) + dot(p,d) + wt(p)%2 <= 1) return false;
    }
    return true;
}

// Relabel the last three coordinates and independently exchange socket
// names on either color. The opposite tuple is not reduced.
bool representative(Tuple x) {
    std::array<int,4> perm{0,1,2,3};
    do {
        Tuple y{};
        for (int i=0; i<6; ++i)
            for (int j=0; j<4; ++j)
                if ((x[i]>>j)&1) y[i] |= 1<<perm[j];
        if (y[0]>y[1]) std::swap(y[0],y[1]);
        if (y[2]>y[3]) std::swap(y[2],y[3]);
        if (y<x) return false;
    } while (std::next_permutation(perm.begin()+1,perm.end()));
    return true;
}

List variants(Tuple x) {
    List ans;
    for (int mask=0; mask<(x[5]?32:1); ++mask) {
        Tuple y=x;
        for (int i=0; i<5; ++i) if ((mask>>i)&1) y[i] ^= x[5];
        if (local(y)) ans.push_back(y);
    }
    return ans;
}

bool coupled(Tuple x, Tuple y, int i, int k) {
    auto [a,c,b,d,z,L] = x;
    auto [B,D,A,C,H,K] = y;
    return (outer[a][A] ^ outer[c][C] ^ outer[15][H] ^ outer[L][1<<i])
        == (outer[b][B] ^ outer[d][D] ^ outer[z][15] ^ outer[1<<k][K]);
}

bool groups(const Family& x, const Family& y) {
    int L=x[0][5];
    if (!edge(L)) return true;
    int p = wt(L)==2 ? L : L^15;
    int flip[5]={};
    for (int j=0; j<5; ++j) for (int i=1; i<4; ++i)
        if (x[i][j]!=x[0][j]) flip[j] |= 1<<(i-1);
    const int tau[4]={7,1,2,4};
    for (auto opposite : y) {
        int residual[8]={};
        for (int j=0; j<4; ++j) {
            if (dot(p,x[0][j])) residual[flip[j]] ^= opposite[j^2];
            residual[flip[4]^tau[j]] ^= 1<<j;
        }
        for (int g=1; g<8; ++g) if (residual[g]) return false;
    }
    return true;
}

#include "sig.h"
bool extend(Tuple u, Tuple v, const List& us) {
    auto vs=variants(v);
    List left[4], right[4];
    for (int i=1; i<4; ++i) {
        for (auto a:us) if (coupled(a,v,i,0)) left[i].push_back(a);
        for (auto b:vs) if (coupled(u,b,0,i)) right[i].push_back(b);
        if (left[i].empty() || right[i].empty()) return false;
    }
    for (auto a:left[1]) for (auto b:left[2]) for (auto c:left[3]) {
        Family x{u,a,b,c};
        for (auto d:right[1]) for (auto e:right[2]) for (auto f:right[3]) {
            Family y{v,d,e,f};
            if(!multig(x)||!multig(y))continue;
            if (!groups(x,y) || !groups(y,x)) continue;
            bool ok=true;
            for (int i=1; i<4; ++i) for (int k=1; k<4; ++k)
                if (!coupled(x[i],y[k],i,k)) ok=false;
            if (ok) return true;
        }
    }
    return false;
}

int main(int argc, char**) {
    bool all_tuples = (argc > 1); // no quotient for the second replay
    List first, all;
    for (int x=0; x<16; ++x) for (int y=0; y<16; ++y)
        for (int i=0; i<4; ++i) if ((x>>i)&1) outer[x][y] |= y<<(4*i);
    for (int a=1; a<16; ++a) if (edge(a))
    for (int c=1; c<16; ++c) if (edge(c) && edge(a^c))
    for (int b=1; b<16; ++b) if (edge(b))
    for (int d=1; d<16; ++d) if (edge(d))
    for (int z=1; z<16; ++z) if (edge(z))
    for (int t=1; t<16; ++t) if (edge(t)) {
        Tuple u{a,c,b,d,z,t^z};
        if (!local(u)) continue;
        all.push_back(u);
        if (all_tuples || representative(u)) first.push_back(u);
    }
    long long initial=0, survived=0, table[5][5]={};
    for (auto u:first) {
        auto us=variants(u);
        for (auto v:all) {
            if (!coupled(u,v,0,0)) continue;
            ++initial;
            if (!extend(u,v,us)) continue;
            ++survived;
            for(auto x:u) std::cerr << x<<" "; for(auto x:v) std::cerr << x<<" ";std::cerr<<"\n";
            ++table[wt(u[5])][wt(v[5])];
        }
    }
    std::cout<<first.size()<<' '<<all.size()<<' '<<initial<<' '<<survived<<'\n';
    for (auto& row:table) {
        for (auto count:row) std::cout<<count<<' ';
        std::cout<<'\n';
    }
}
