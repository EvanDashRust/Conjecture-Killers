"""Reproduce the subcubic comparison in cap_order.md.

Use --marked for the independent marked-edge enumeration. Use --control
for its smaller overlap with the order-28 receipt. Requires Python 3 and C++20.
"""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from replay_circumference import build, invoke, read_source
from replay_extended_terminals import sources

here=Path(__file__).resolve().parent


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('--cxx',default='g++')
    p.add_argument('--zig',action='store_true')
    p.add_argument('--native',action='store_true')
    p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--marked',action='store_true')
    p.add_argument('--control',action='store_true')
    p.add_argument('--first',type=int,default=2)
    p.add_argument('--last',type=int,default=33)
    args=p.parse_args()
    if args.jobs<1 or not (2<=args.first<=args.last<=33):
        p.error('require positive job count and 2 <= first <= last <= 33')
    cc=[args.cxx]+(['c++'] if args.zig else [])+(['-march=native'] if args.native else [])
    if args.control or args.marked:
        src=read_source('cap_order.cpp','b50bc5f122ece24029db1d660cbd76dff99873dcf7b92d2b0456e64b3f351414')
    else:
        src=sources()[1]
    if args.control:
        rows=(here/'extended_terminals.txt').read_text().splitlines()
        data=rows[rows.index('[subcubic]')+1:rows.index('[spare]')]
        expected={int(x.split()[1]):'28 '+x for x in data}
        args.last=min(args.last,27)
        if args.first>args.last:
            p.error('control only through 27')
    else:
        rows=(here/'cap_order.txt').read_text().splitlines()
        expected={int(x.split()[2]):x for x in rows}
    with TemporaryDirectory() as tmp:
        exe=build(cc,Path(tmp),'subcubic',src)
        def check(b):
            size=28 if args.control else (52 if b<=25 else 34)
            lines=invoke([exe,str(b),str(b),str(size)])
            if len(lines)!=1:
                raise RuntimeError('row count')
            data=str(size)+' '+lines[0]
            if data!=expected[b] or data.split()[:3]!=[str(size),'2',str(b)]:
                raise RuntimeError('row mismatch at '+data)
            return data
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            for item in pool.map(check,range(args.first,args.last+1)):
                print(item,flush=True)


if __name__=='__main__':
    main()
