"""Exact simple path and disjoint two-path transfer on four physical rails."""
from argparse import ArgumentParser
from itertools import combinations,permutations

PAIRS=list(combinations(range(4),2))
MATCH=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]


def relabel(p):
    def pair(ab):
        return tuple(sorted(p[x] for x in ab))
    perm=[PAIRS.index(pair(ab)) for ab in PAIRS]
    perm.extend(6+MATCH.index(tuple(sorted(pair(q) for q in m))) for m in MATCH)
    return tuple(perm)


PERMS=[relabel(p) for p in permutations(range(4))]
SELECT=[relabel((*ab,*(i for i in range(4) if i not in ab))) for ab in PAIRS]


def canonical(state):
    return min(tuple(state[i] for i in p) for p in PERMS)


def step(s,cap,powers):
    ab,ac,ad,bc,bd,cd,abcd,acbd,adbc=s
    if (ab << 3)&powers:
        return None
    return tuple(x&cap for x in (
        2|(ab<<2), (ac<<1)|(bc<<2), (ad<<1)|(bd<<2),
        (bc<<1)|(ac<<2), (bd<<1)|(ad<<2), cd|((acbd|adbc)<<3),
        (cd<<1)|(abcd<<2),acbd<<2,adbc<<2))


def run(bound,depth):
    cap=(1<<(bound+1))-1
    powers=sum(1<<(1<<k) for k in range(2,bound.bit_length()))
    states={(0,)*9}
    for n in range(1,depth+1):
        new=set()
        for s in states:
            for p in SELECT:
                t=step(tuple(s[i] for i in p),cap,powers)
                if t is not None:
                    new.add(canonical(t))
        print(bound,n,len(new),flush=True)
        if not new:
            break
        if new==states:
            print('nonempty fixed point at bounded cutoff',flush=True)
            break
        states=new


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--bound',type=int,default=16)
    p.add_argument('--depth',type=int,default=15)
    args=p.parse_args()
    run(args.bound,args.depth)
