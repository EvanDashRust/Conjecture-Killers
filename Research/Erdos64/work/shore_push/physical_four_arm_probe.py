"""Look for equal-length pairs of rail segments with either orientation, on the actual open rails."""
import argparse
from gzip import open as gzip_open
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def stored_matching(name,n):
    pi=[-1]*n
    u=v=0
    with gzip_open(ROOT/(name+'.edges.gz'),'rt') as f:
        next(f)
        for line in f:
            a,b=map(int,line.split());u+=a;v+=b
            if 0<=u<n<=v<2*n and (u,v)!=(n-1,2*n-1):
                pi[u]=v-n
    assert sorted(pi)==list(range(n))
    return pi


def segment(x,y):
    step=1 if x<y else -1
    return list(range(x,y+step,step))


def four_arm_cycle(pi,target):
    """Complete within this equal-width four-arm rule, which need not give every four-arm cycle."""
    if target<8 or target%2: return None
    n=len(pi); inverse=[0]*n
    for i,y in enumerate(pi): inverse[y]=i
    for p in range(1,min(n,(target-4)//2)):
        q=(target-4)//2-p
        if q>=n: continue
        for x in range(n-p):
            y,z=pi[x],pi[x+p]
            for b in (q,-q):
                if not 0<=y+b<n: continue
                xx=inverse[y+b]
                for c in (q,-q):
                    if not 0<=z+c<n: continue
                    zz=inverse[z+c]
                    if abs(zz-xx)!=p: continue
                    if max(xx,zz)>=x and min(xx,zz)<=x+p: continue
                    if max(y,y+b)>=min(z,z+c) and min(y,y+b)<=max(z,z+c): continue
                    walk=(segment(x,x+p)+[n+i for i in segment(z,z+c)]
                          +segment(zz,xx)+[n+i for i in segment(y+b,y)])
                    assert len(walk)==len(set(walk))==target
                    return dict(top_width=p,bottom_width=q,top_second_signed=xx-zz,
                                bottom_signed=[c,-b],cycle=walk)
    return None


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('name',choices=['lifted_shore_170','reflected_shore_16','scrambled_shore_34'])
    parser.add_argument('target',type=int)
    parser.add_argument('--save',action='store_true')
    args=parser.parse_args()
    n=json.loads((ROOT/(args.name+'.json')).read_text())['rail_sites']
    answer=four_arm_cycle(stored_matching(args.name,n),args.target)
    if answer is not None:
        print('physical cycle',len(answer['cycle']),'widths',answer['top_width'],answer['bottom_width'])
        if args.save:
            file=ROOT/(args.name+'_four_'+str(args.target)+'.json')
            file.write_text(json.dumps(answer,separators=(',',':'))+'\n',encoding='ascii')
    else:
        print('Equal-width four-arm rule exhausted without a hit.')
