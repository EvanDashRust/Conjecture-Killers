"""Replay for blue_pairs.md. Run in work/astra63 via python3 -B blue_replay.py."""
import hashlib
import pathlib
import subprocess
import tempfile

def rep(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new)

for filename, digest in {
        "short_independent.cpp": "d1cb847d56f970750751442019fbcf6d61ccff01f386799e304081f9ba24340c",
        "spare.cpp": "9f90cc683addeeb45b53fedfe0ea17594afdaaa395023c888a5670e962c4a60f"
        }.items():
    if hashlib.sha256(pathlib.Path(filename).read_bytes()).hexdigest()!=digest:
        raise RuntimeError("source changed: "+filename)

src = pathlib.Path("short_independent.cpp").read_text().split("int main(")[0]
src = rep(src, "            ok &= ~bit(8 - distance);",
          "            if (distance < 8) ok &= ~bit(8 - distance);\n"
          "            ok &= ~bit(16 - distance);")
src = rep(src, "if (distance == 7)", "if (distance == 15)")
src = rep(src, "order == 4 || order == 8", "order == 4 || order == 8 || order == 16")
src = rep(src, "if (order == 8)", "if (order == 16)")
ordinary = rep(src, "        if (!(known[i] & bit(j))) {", r'''        if((i==0 || i==b) && std::popcount(g.adj[i])>=2) return 0;
        if((j==0 || j==b) && std::popcount(g.adj[j])>=2) return 0;
        if (!(known[i] & bit(j))) {''') + r'''
int main() {
    for(int b=2;b<=18;++b) Search{2,b,b<=10}.run();
}
'''
src = rep(src, "struct EarTest {", r'''
static bool clashes(Mask s) {
    for(int d : {4,8,16,32,64}) {
        Mask c=s;
        while(c) {
            int j=d-4-pop(c);
            if(j>=0 && (s&bit(j))) return true;
        }
    }
    return false;
}
static Mask paths_of(const Graph&g,int b,int v,Mask seen) {
    if(v==b) return bit(std::popcount(seen)-1);
    Mask left=g.adj[v]&~seen,r=0;
    while(left) {int j=pop(left);r|=paths_of(g,b,j,seen|bit(j));}
    return r;
}
struct EarTest {''')
src = rep(src, "    int least = capacity, most = -1;",
          "    Mask active;\n    int least = capacity, most = -1;\n    Mask extra=0;")
src = rep(src, "least = std::min(least, outside);",
          "extra |= bit(outside);\n                least = std::min(least, outside);")
src = rep(src, "        cycles(u, bit(u), 0, ok);", r'''        for(Mask a=ok;a;){
            int i=pop(a);
            if(clashes(active | (extra<<i))) ok &= ~bit(i);
        }
        cycles(u, bit(u), 0, ok);''')
src = rep(src, "    bool audit;\n    std::array<Mask, capacity> known{};",
          "    bool audit;\n    Mask active;\n    std::array<Mask, capacity> known{};")
src = rep(src, "audit(audit_) {}", "audit(audit_), active(paths_of(g,b,0,bit(0))) {}")
src = rep(src, "EarTest{g, i, j, lo, b}", "EarTest{g, i, j, lo, b,active}")
# Direct independent small-instance test. Insert the ear, build full paths
# physically and compare every pair of lengths by an ordinary arithmetic test.
src = rep(src, 'struct Move {', r'''
static void full_lengths(const Graph&g,int b,int v,Mask seen,int depth,std::vector<int>& dest) {
    if(v==b){dest.push_back(depth);return;}
    for(int u=0;u<g.n;++u)
        if(g.adj[v]&bit(u) && !(seen&bit(u)))
            full_lengths(g,b,u,seen|bit(u),depth+1,dest);
}
static bool forbidden_pair(const Graph&g,int b){
    std::vector<int> prices;
    full_lengths(g,b,0,bit(0),0,prices);
    for(int a:prices) for(int t:prices)
        if(std::has_single_bit(static_cast<unsigned>(4+a+t))) return true;
    return false;
}
struct Move {''')
a = src.index('static Mask direct(')
# The checker is defined after direct, so give its declaration first.
src = src[:a] + 'static bool forbidden_pair(const Graph&,int);\n' + src[a:]
src = rep(src, '!path_violation(h, lo, b, 0, bit(0)))',
          '!path_violation(h, lo, b, 0, bit(0)) && !forbidden_pair(h,b))')
spare = pathlib.Path("spare.cpp").read_text().split("int main(")[0]
spare = rep(spare, '#include "ear64.hpp"', '')
spare = rep(spare, '        Options opt(g,adjacent ? 1 : 2,b,audit);',
            '        Options opt(g,adjacent ? 1 : 2,b,audit);\n        if(clashes(opt.active)) return;')
spare = rep(spare, '        if(v<0) {\n            ++complete;',
            '        if(v<0) {\n            throw std::runtime_error("candidate reached");\n            ++complete;')
spare = rep(spare, 'b>13', 'b>19')
spare = rep(spare, 'if(adjacent && (b==3 || b==7))', 'if(adjacent && (b==3 || b==7 || b==15))')
paired = src + spare + r'''
int main() {
    for(int b=2;b<=19;++b) for(bool a:{false,true}) Spare{b,a,b<=10}.run();
}
'''

with tempfile.TemporaryDirectory() as tmp:
    for name, text in [('ordinary',ordinary),('paired',paired)]:
        code=pathlib.Path(tmp)/(name+'.cpp')
        exe=pathlib.Path(tmp)/name
        code.write_text(text)
        subprocess.run(['g++','-O3','-std=c++20','-Wall','-Wextra','-pedantic',code,'-o',exe],check=True)
        print(name,flush=True)
        subprocess.run([exe],check=True,stderr=subprocess.STDOUT)
