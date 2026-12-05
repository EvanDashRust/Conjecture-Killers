"""Finite three-port return closure on triangular and parallel assemblies for the planar bound."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import combinations_with_replacement,permutations,product

from planar_port_extremum import DYADIC,LONG,SHORT

CAP=(1<<129)-1
POWER=sum(1<<i for i in DYADIC)


def bits(xs):
    return sum(1<<j for j in set(xs))


@lru_cache(None)
def add(x,y):
    out=0
    while x:
        low=x&-x
        out |= y<<(low.bit_length()-1)
        x-=low
    return out&CAP


@lru_cache(None)
def choices(s):
    return tuple(sorted(set(permutations(s))))


def triangle(a,b,c):
    # State order at each child: toward next, toward previous, and the internal turn.
    if add(add(a[2],b[2]),c[2])<<3&POWER:
        return
    def pair(i,j,k):
        return ((add(i[0],j[1])<<1)|(add(add(i[1],k[2]),j[0])<<2))&CAP
    return tuple(sorted((pair(a,b,c),pair(b,c,a),pair(c,a,b))))


def closed(a,b):
    return any(add(i,j)<<2&POWER for i,j in zip(a,b))


def below(a,b):
    return any(all((i&j)==i for i,j in zip(p,b)) for p in choices(a))


def run(depth, show=False):
    s0=(1,1,1)
    probe=tuple(sorted((bits(SHORT),bits(LONG),bits(LONG))))
    states={s0:('bare',),probe:('marked',)}
    history=states.copy()
    for i in range(depth+1):
        for a,b in combinations_with_replacement(states,2):
            if a==b==s0: # three parallel edges would not be a simple base
                continue
            for p in choices(b):
                if not closed(a,p):
                    print('two-pole seam without a bounded dyadic',i,'state orders',len(history))
                    def describe(s):
                        rec=history[s]
                        if len(rec)==1:
                            return rec[0]
                        return [(describe(tuple(sorted(v))),[tuple(sorted(v)).index(x) for x in v]) for v in rec]
                    print(describe(a),describe(tuple(sorted(p))),[b.index(x) for x in p])
                    return
        if i==depth:
            return
        generated=states.copy()
        for a,b,c in combinations_with_replacement(states,3):
            for p,q,r in product(choices(a),choices(b),choices(c)):
                out=triangle(p,q,r)
                if out is not None and out not in history:
                    generated[out]=(p,q,r)
        ordered=sorted(generated,key=lambda s:sum(x.bit_count() for x in s))
        retained={}
        for s in ordered:
            if not any(below(t,s) for t in retained):
                retained[s]=generated[s]
        history.update(generated)
        print('depth',i+1,'generated',len(generated),'minimal',len(retained),flush=True)
        if set(states)==set(retained):
            print('fixed point: all constructions in this grammar have a bounded numerical dyadic')
            if show:
                for s in retained:
                    print('banks',[(next(j for j in range(129) if x>>j&1),x.bit_count()) for x in s])
            return retained
        states=retained


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('depth',nargs='?',default=6,type=int)
    p.add_argument('--show',action='store_true')
    args=p.parse_args()
    run(args.depth,args.show)
