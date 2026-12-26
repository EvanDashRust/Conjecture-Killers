"""Build and replay the ordinary-link and circumference cases.

Usage and the mathematical reduction are in circumference_search.md.
Use --through 14 for a quick run. See --help for selecting rows.
"""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import tempfile

here = Path(__file__).resolve().parent


def read_source(name, expected):
    source = (here/name).read_text(encoding='utf-8')
    if sha256(source.encode('utf8')).hexdigest() != expected:
        raise RuntimeError('changed source '+name)
    return source


def substitute(s, old, new):
    if s.count(old) != 1:
        raise RuntimeError('unexpected source at '+old)
    return s.replace(old,new)


def ordinary_source():
    s = read_source('short_independent.cpp',
                    'd1cb847d56f970750751442019fbcf6d61ccff01f386799e304081f9ba24340c')
    s = s.split('int main(')[0]
    s = substitute(s, '            ok &= ~bit(8 - distance);',
                   '            if (distance < 8) ok &= ~bit(8 - distance);\n'
                   '            ok &= ~bit(16 - distance);')
    s = substitute(s, 'if (distance == 7)', 'if (distance == 15)')
    s = substitute(s, 'order == 4 || order == 8',
                   'order == 4 || order == 8 || order == 16')
    s = substitute(s, 'if (order == 8)', 'if (order == 16)')
    return s+'''
int main(){
 for(int b=2;b<=19;b++)Search{2,b,b<=9}.run();
}
'''


def build(cmd, folder, name, source):
    src = folder/(name+'.cpp')
    out = folder/(name+('.exe' if os.name == 'nt' else ''))
    src.write_bytes(source.encode('utf-8'))
    subprocess.run(cmd+['-O3','-std=c++20',str(src),'-o',str(out)], check=True)
    return out


def invoke(command):
    r = subprocess.run(command, stdout=subprocess.PIPE, text=True, check=True)
    lines = r.stdout.splitlines()
    if not lines or not all(x.endswith(' CLOSED') for x in lines):
        raise RuntimeError('incomplete run '+r.stdout)
    return lines


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument('--cxx', default='g++', help='C++20 compiler path')
    p.add_argument('--zig', action='store_true', help='use c++ subcommand of --cxx')
    p.add_argument('--native', action='store_true', help='compile for the current CPU')
    p.add_argument('--jobs', type=int, default=1, help='number of concurrent cases')
    p.add_argument('--through', type=int, default=38, help='last circumference to run')
    p.add_argument('--first', type=int, default=3, help='first circumference to run')
    p.add_argument('--cases', choices=['a','b','c','abc'],default='abc')
    p.add_argument('--ordinary', action='store_true', help='run just the prerequisite')
    p.add_argument('--skip-ordinary', action='store_true', help='omit the prerequisite')
    args = p.parse_args()
    if not (3 <= args.first <= args.through <= 39 and args.jobs >= 1):
        p.error('use 3 <= first <= through <= 39 and positive job count')
    if args.ordinary and args.skip_ordinary:
        p.error('incompatible prerequisite choices')
    cc = [args.cxx]+(['c++'] if args.zig else [])+(['-march=native'] if args.native else [])
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        if not args.skip_ordinary:
            prog = build(cc, root, 'ordinary', ordinary_source())
            lines = invoke([prog])
            if [int(row.split()[1]) for row in lines] != list(range(2,20)):
                raise RuntimeError('missing ordinary row')
            for row in lines:
                print(row, flush=True)
        if args.ordinary:
            return
        src = read_source('circumference_search.cpp',
                          '93f1d360445f908ca1746157a21ad2a2e9625278f9a110ca221f0bd92c1c2282')
        prog = build(cc,root,'sweep',src)
        def test(job):
            n,case = job
            lines = invoke([prog,str(n),str(n),case,'14'])
            if len(lines)!=1 or lines[0].split()[:2] != [str(n),case]:
                raise RuntimeError('row mismatch')
            return lines[0]
        jobs = [(n,kind) for n in range(args.first, args.through+1)
                if n&(n-1) for kind in args.cases]
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            for line in pool.map(test,jobs):
                print(line,flush=True)


if __name__=='__main__':
    main()
