"""Reproduce the extended path rows and three-socket classification.

See extended_terminals.md. Requires an x86-64 C++20 compiler with unsigned
__int128 support. Each stream is deterministic, including the order of rows.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
from replay_circumference import ordinary_source, substitute, build

here = Path(__file__).resolve().parent


def common():
    # Use precisely the 4,8,16 version of the independent search.
    s = ordinary_source().split('int main(')[0]
    s = substitute(s, 'using Mask = std::uint64_t;', '''#include <memory>
using Mask = unsigned __int128;
static int ones(Mask a){return std::popcount((std::uint64_t)a)+std::popcount((std::uint64_t)(a>>64));}
static int ctz(Mask a){
    return (std::uint64_t)a ? std::countr_zero((std::uint64_t)a) :
        64+std::countr_zero((std::uint64_t)(a>>64));
}''')
    s = s.replace('std::popcount(seen)','ones(seen)')
    s = substitute(s,'std::popcount(g.adj[i])','ones(g.adj[i])')
    s = substitute(s,'std::countr_zero(m)','ctz(m)')
    s = substitute(s,'    Mask table[capacity][capacity];',
                   '    using Row = Mask[capacity];\n    std::unique_ptr<Row[]> table;')
    s = substitute(s,'audit(audit_) {}','audit(audit_), table(new Row[g.n]) {}')
    return s+'// Short terminal paths with one additional bivalent vertex.\n\n'


def ordinary():
    return common()+'''
int main(int argc, char** argv){
  static_assert(capacity==128);
  int lo=std::stoi(argv[1]),hi=std::stoi(argv[2]);
  for(int b=lo;b<=hi;++b)Search{2,b,b<=9}.run();
}
'''


def subcubic():
    s = ordinary()
    s = substitute(s,'if (distance == 15) return;', 'if (distance == 31) return;')
    s = substitute(s,'            ok &= ~bit(16 - distance);',
                   '            if (distance < 16) ok &= ~bit(16 - distance);\n'
                   '            ok &= ~bit(32 - distance);')
    s = substitute(s,'|| order == 16)', '|| order == 16 || order == 32)')
    s = substitute(s,'if (order == 16) return false;', 'if (order == 32) return false;')
    s = substitute(s,'struct Options {','int nmax=52;\nstruct Options {')
    s = substitute(s,'if (j != v) {\n            Mask vj',
                   'if (j != v && ones(g.adj[j])<((j==0||j==b)?2:3)) {\n            Mask vj')
    s = substitute(s,'            if (!vj) continue;',
                   '            if (!vj || g.n==nmax) continue;')
    s = substitute(s,'if (i != v) {\n                Mask vi',
                   'if (i != v && ones(g.adj[i])<((i==0||i==b)?2:3)) {\n                Mask vi')
    s = substitute(s,'if (ij & bit(y + z)) {',
                   'if (g.n + x + y + z - 2<=nmax && (ij & bit(y + z))) {')
    s = substitute(s,'        ++nodes;', '''        ++nodes;
        if(nodes % 1000000==0)std::cerr<<b<<" "<<nodes<<" "<<order<<std::endl;''')
    s = substitute(s,'if (v < 0) throw std::runtime_error("surviving branch with all degrees met");',
                   '''if (v<0){
            std::cerr<<"survivor "<<b<<" "<<g.n;
            for(int z=0;z<g.n;++z)std::cerr<<" "<<(std::uint64_t)g.adj[z];
            std::cerr<<std::endl; throw std::runtime_error("surviving branch with all degrees met");
        }''')
    return substitute(s,'  for(int b=lo;',
                      '  if(argc>3)nmax=std::stoi(argv[3]);\n  for(int b=lo;')


def spare():
    return common()+(here/'spare_table.inc').read_text(encoding='utf-8')


def sources():
    data = (ordinary(), subcubic(), spare())
    hashes = ['f43c212bb88882a2bf9d9f50b3c1cbcf3d59ac95f16d8b33e3ea5b187a32f7cc',
              '801100748cb00cbcf624d98c7bd7c6f11c21e840cb85fbff0c5ee1011ebb10cb',
              '717495474f78c1e9e157ad23da3226d009a626d846e2808fcbc5e8ff6a13e0a4']
    for s,goal in zip(data,hashes):
        if sha256(s.encode()).hexdigest()!=goal:
            raise RuntimeError('changed C++ source')
    return data


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('--part',choices=['ordinary','subcubic','spare','all'],default='all')
    p.add_argument('--through',type=int,default=19,
                   help='last spare row only, from 2 through 19')
    p.add_argument('--cxx',default='g++')
    p.add_argument('--zig',action='store_true',help='use c++ subcommand')
    p.add_argument('--native',action='store_true')
    p.add_argument('--hashes',action='store_true',help='verify sources without compiling')
    args=p.parse_args()
    if not 2<=args.through<=19:
        p.error('bad spare limit')
    cc=[args.cxx]+(['c++'] if args.zig else [])+(['-march=native'] if args.native else [])
    texts=sources()
    if args.hashes:
        for s in texts:
            print(sha256(s.encode()).hexdigest())
        return
    with TemporaryDirectory() as temp:
        for name,src,argv in zip(('ordinary','subcubic','spare'),texts,
                                 (['20','22'],['2','27','28'],[str(args.through),'9'])):
            if args.part not in ('all',name):
                continue
            prog=build(cc,Path(temp),name,src)
            job=run([prog]+argv,stdout=PIPE,stderr=PIPE,text=True)
            if job.returncode:
                raise RuntimeError('incomplete '+name+'\n'+job.stdout+'\n'+job.stderr)
            out=job.stdout.splitlines()
            print('['+name+']',flush=True)
            if name!='spare':
                if not all(row.endswith(' CLOSED') for row in out):
                    raise RuntimeError('non-closed row')
                if [int(row.split()[1]) for row in out]!=list(range(int(argv[0]),int(argv[1])+1)):
                    raise RuntimeError('missing terminal row')
            else:
                counts=job.stderr.splitlines()
                rows=[int(row.split()[1]) for row in counts if row.startswith('T ')]
                if rows!=list(range(2,args.through+1)):
                    raise RuntimeError('missing table row')
                out=counts+out
            for row in out:
                print(row,flush=True)


if __name__=='__main__':
    main()
