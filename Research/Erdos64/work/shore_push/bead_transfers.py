"""Fixed-entry, fixed-exit path lengths of cubic four-port sections."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'physical_dichotomy'))
from blocks import graph6


def neighbors(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask^=bit


def three_connected(adj):
    mask=(1<<len(adj))-1
    for u,v in combinations(range(len(adj)),2):
        available=mask^(1<<u)^(1<<v)
        seen=0
        pending=available&-available
        while pending:
            z=(pending&-pending).bit_length()-1
            seen|=1<<z
            pending=(pending|adj[z])&available&~seen
        if seen!=available:return False
    return True


def matrix(adj,u,v):
    left=list(neighbors(adj[u]&~(1<<v)))
    right=list(neighbors(adj[v]&~(1<<u)))
    out=[[0,0],[0,0]]
    for i,s in enumerate(left):
        def walk(z,visited,k):
            if z in right:out[i][right.index(z)]|=1<<k
            for w in neighbors(adj[z]&~visited):
                walk(w,visited|1<<w,k+1)
        walk(s,(1<<u)|(1<<v)|(1<<s),0)
    return out


if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        tally=Counter()
        failures={}
        for line in (HERE.parent/'reviewer'/f'cub{n:02}.g6').read_text().splitlines():
            m,edges=graph6(line)
            assert m==n
            adj=[0]*n
            for u,v in edges:adj[u]|=1<<v;adj[v]|=1<<u
            if not three_connected(adj):continue
            for u,v in edges:
                lens=matrix(adj,u,v)
                good=sum(bool(a&((a>>1)|(a>>2))) for row in lens for a in row)
                tally[good]+=1
                if not good:
                    rep=tuple(tuple(tuple(neighbors(a)) for a in row) for row in lens)
                    failures.setdefault(rep,(line,(u,v)))
        print(n,dict(sorted(tally.items())),'failures',failures,flush=True)
