"""Four-port path transfer under substitution in the two rail orders.

An atom is a pair of rail substrings sharing a private color set. Blocks
can be placed in arbitrary top and bottom orders. Finite states encode
two-port paths or four-port path pairs visiting every private hub once.
"""
from itertools import permutations, product
from pathlib import Path
from both_arc_composition import signature

ports=(((0,1),),((0,2),),((0,3),),((1,2),),((1,3),),((2,3),),
       ((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))

def patterns(perm):
    # Position i of perm is the i-th block on the lower rail.
    n=len(perm)
    joins=[(4*i+1,4*(i+1)) for i in range(n-1)]
    joins.extend((4*i+3,4*j+2) for i,j in zip(perm,perm[1:]))
    boundary=[0,4*(n-1)+1,4*perm[0]+2,4*perm[-1]+3]
    ren={v:i for i,v in enumerate(boundary)}
    out=[[] for _ in ports]
    for choices in product(range(9),repeat=n):
        segments=[(4*i+x,4*i+y) for i,c in enumerate(choices) for x,y in ports[c]]
        used={v for e in segments for v in e}
        if any((x in used)!=(y in used) for x,y in joins):continue
        graph=segments+[(x,y) for x,y in joins if x in used]
        sig=signature(graph,ren)
        if sig is not None:
            out[ports.index(sig)].append(tuple(1<<c for c in choices))
    return out

def minimal(values):
    return sorted(a for a in set(values) if all(a==b or a&b!=b for b in values))

def substitutions(states,templates):
    n=len(templates[0][0])
    for ins in product(states,repeat=n):
        out=0
        for i,opts in enumerate(templates):
            if any(all(x&y for x,y in zip(ins,entry)) for entry in opts):
                out|=1<<i
        yield out,ins

def main():
    import sys
    maxsize=int(sys.argv[1]) if len(sys.argv)>1 else 4
    here=Path(__file__).resolve().parent
    actual={}
    for n in range(1,4):
        for l in (here/f'both_arc_signatures{n}.log').read_text().splitlines()[1:]:
            val,_,word=l.split()
            actual[int(val)]=word
    print('seed signatures',len(actual),'minimal',minimal(actual),flush=True)
    polys=[(0,1),(1,0)]
    # Every nonsimple template decomposes into smaller simple templates.
    for n in range(4,maxsize+1):
        for pi in permutations(range(n)):
            if any(max(pi[i:i+j])-min(pi[i:i+j])==j-1 for j in range(2,n)
                   for i in range(n-j+1)):continue
            polys.append(pi)
    for perm in polys:print('template',''.join(str(i+1) for i in perm),flush=True)
    memo={p:patterns(p) for p in polys}
    minimal_old=[]
    while (smin:=minimal(actual))!=minimal_old:
        print('minimal states',smin,flush=True)
        minimal_old=smin
        for p in polys:
            for val,ins in substitutions(smin,memo[p]):
                if val not in actual:
                    actual[val]=('('+','.join(actual[v] for v in ins)+';'+
                                 ''.join(str(i+1) for i in p)+')')
                if not val&45:
                    print('failure',val,actual[val]);return
    print('least fixed antichain',smin,flush=True)
    print('minimum exterior through choices',min((v&45).bit_count() for v in smin),flush=True)
    for v in smin:print(v,actual[v])

if __name__=='__main__':main()
