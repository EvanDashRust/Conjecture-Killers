"""A layout-independent exit test for a cut-eight physical bank."""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
from check_roots import read

def take(n,tips,adj):
    dock=Counter(tips)
    def one_or_two(X):
        T=set(X)
        out=[len(adj[v]-T) for v in X]
        ext=[dock[v] for v in X]
        bor=sum(out)+sum(ext)
        if bor>7 or sum(out)!=sum(ext):
            return False
        if len(X)==2 and max(len(adj[v])+dock[v] for v in X)>7:
            return False
        # Each proper nonempty Y is a singleton when |X| <= 2.
        return all(a<=b+len(adj[v]&T) for v,a,b in zip(X,out,ext))
    for k in (1,2):
        for X in combinations(range(n),k):
            if one_or_two(X):return X

def main(files):
    for file in files:
        sums=Counter(); first=None
        for n,d,tips,adj in read(file):
            if d!=8:continue
            x=take(n,tips,adj)
            sums[0 if not x else len(x)]+=1
            if x is None and first is None:first=(n,tips,sorted((u,v) for u in range(n) for v in adj[u] if u<v))
        print(file.name,'balanced small peel',dict(sorted(sums.items())),'first failure',first)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('rows',nargs='+',type=Path)
    main(p.parse_args().rows)
