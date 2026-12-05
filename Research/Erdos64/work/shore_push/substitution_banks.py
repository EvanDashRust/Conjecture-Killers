"""Inductive lower return banks for three-port substitutions, allowing higher degrees."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations,product
from pathlib import Path

from three_cut_substitution import LO,HI,BASE,atomic,cycles,forced,labelings,sites,unpack


def oriented_passes(graph,r,assignment):
    """Seven and Fifteen have one longer minimum. Treat its port pair adversarially."""
    turns=[]
    for i,k in enumerate(assignment):
        turns.append(list(combinations(sites(graph[i]),2)) if k in (2,3) else [None])
    paths=[]
    for s,t in combinations(sites(graph[r]),2):
        def visit(u,path):
            if u==t:
                yield (r,*path,r)
                return
            for v in sites(graph[u]):
                if v!=r and v not in path:
                    yield from visit(v,path+(v,))
        paths.append(list(visit(s,(s,))))
    rings=list(cycles(graph,1<<r))
    for long_pair in product(*turns):
        def interval(w,ring):
            p=(w[-1],*w,w[0]) if ring else w
            lo=hi=len(w) if ring else len(w)-3
            for a,b,c in zip(p,p[1:],p[2:]):
                k=assignment[b]
                lo+=LO[k] if k<2 or long_pair[b]==tuple(sorted((a,c))) else (2 if k==2 else 3)
                hi+=HI[k]
            return lo,hi
        if any(forced(*interval(w,True),0) for w in rings):
            continue
        banks=[]
        for menu in paths:
            bits=0
            for w in menu:
                a,b=interval(w,False)
                bits|=((1<<(b-a+1))-1)<<a
            banks.append(bits)
        def contains(bits,lo,hi):
            return all(bits>>k&1 for k in range(lo,hi+1))
        if all(contains(b,1,2) for b in banks):
            yield 1
            continue
        for k,lo in ((2,2),(3,3)):
            if any(all(contains(b,LO[k] if i==rare else lo,HI[k])
                       for i,b in enumerate(banks)) for rare in range(3)):
                yield k
                break
        else:
            yield tuple(banks)


def parent_bank(graph,r,assignment):
    results=[]
    for s,t in combinations(sites(graph[r]),2):
        def walk(v,used,lo,hi):
            k=assignment[v]
            lo,hi=lo+LO[k],hi+HI[k]
            if v==t:
                return ((1<<(hi-lo+1))-1)<<lo
            found=0
            for u in sites(graph[v]&~used):
                found|=walk(u,used|(1<<u),lo+1,hi+1)
            return found
        results.append(walk(s,(1<<s)|(1<<r),0,0))
    return tuple(results)


def classify(banks):
    common=banks[0]&banks[1]&banks[2]
    return tuple(k for k in (1,2,3)
                 if all(common>>i&1 for i in range(LO[k],HI[k]+1)))


def readgraphs(n,cubic):
    path=(BASE/f'cub{n:02}.g6' if cubic else BASE.parent/'constructions'/f'graph{n}c.g6')
    for token in path.read_bytes().splitlines():
        g=unpack(token)
        if min(x.bit_count() for x in g)>=3:
            yield token,g


def run(n,cubic,mode,require_atom,oriented=False,limit=4):
    counts=Counter()
    for token,g in readgraphs(n,cubic):
        if require_atom and not atomic(g):
            continue
        counts['graphs']+=1
        if mode=='ports':
            cases=((r,None) for r in range(n) if g[r].bit_count()==3)
        elif mode=='full':
            cases=((None,None),)
        else:
            cases=((None,(u,v)) for u in range(n) for v in sites(g[u]) if u<v)
        for r,e in cases:
            counts['tested']+=1
            for assignment in labelings(g,r,0,e if mode=='marked' else None,e if mode=='delete' else None):
                counts['pass_cycle_filter']+=1
                if r is not None:
                    if oriented:
                        for bank in oriented_passes(g,r,assignment):
                            if isinstance(bank,int):
                                counts['type'+str(bank)]+=1
                            else:
                                counts['unresolved']+=1
                                if counts['unresolved']<=limit:
                                    print(token.decode(),r,assignment,[tuple(sites(b)) for b in bank])
                        continue
                    banks=parent_bank(g,r,assignment)
                    classes=classify(banks)
                    if classes:
                        counts['type'+str(classes[0])]+=1
                        continue
                counts['unresolved']+=1
                if counts['unresolved']<=limit:
                    print(token.decode(),r,e,assignment,tuple(tuple(sites(x)) for x in banks)
                          if r is not None else '',flush=True)
    print(n,mode,'cubic' if cubic else 'all degrees','atomic' if require_atom else 'all torsos',
          dict(counts),flush=True)


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('n',nargs='+',type=int)
    p.add_argument('--cubic',action='store_true')
    p.add_argument('--atomic',action='store_true')
    p.add_argument('--oriented',action='store_true')
    p.add_argument('--mode',choices=['ports','full','marked','delete'],default='ports')
    args=p.parse_args()
    for n in args.n:
        run(n,args.cubic,args.mode,args.atomic,args.oriented)
