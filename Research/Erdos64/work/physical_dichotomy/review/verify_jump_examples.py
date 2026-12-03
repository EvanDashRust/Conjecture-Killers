"""Independently check positive and negative local jump examples on their
literal vertex sets, using DFS restricted to each induced physical subgraph."""
from pathlib import Path
from itertools import pairwise
import json
ROOT=Path(__file__).resolve().parent.parent


def main():
    base=json.loads((ROOT/'completion_results.json').read_text())[-1]['result']
    M={tuple(sorted(x)) for x in base['M']}
    T={tuple(sorted(x)) for x in base['T']}
    def edges(seq):
        assert len(set(seq))==len(seq)>=3
        e={tuple(sorted(x)) for x in pairwise(seq+seq[:1])}
        assert e<=M|T
        return e
    def restricted(Z):
        adj={v:[] for v in Z}
        for x,y in T|M:
            if x in Z and y in Z:
                adj[x].append((y,int((x,y) in M)))
                adj[y].append((x,int((x,y) in M)))
        lengths=set()
        for start in Z:
            def search(v,seen,m):
                for u,j in adj[v]:
                    use=m+j
                    if use>2:continue
                    if u==start:
                        n=len(seen)
                        if n>=4 and not n&(n-1) and use in (0,2):lengths.add(n)
                    elif u>start and u not in seen:
                        search(u,seen|{u},use)
            search(start,{start},0)
        return lengths
    checked=0
    for row in json.loads((ROOT/'jump_obstruction.json').read_text()):
        for key,ex in row['examples'].items():
            old,new,D=ex['old'],ex['new'],ex['exchanged']
            A,B=edges(old),edges(new)
            assert edges(D)==A^B and not (edges(D)&M)
            assert A&M==B&M and len(A&M)==2 and len(old)<row['target']<len(new)
            assert len(new)-len(old)==row['min_jump']==4
            Zd=restricted(set(D))
            Zu=restricted(set(old)|set(new))
            assert not {n for n in Zd if n<=row['target']}
            assert ('outside_union' in key)==(row['target'] not in Zu)
            assert ('none_in_union' in key)==(not Zu)
            checked+=1
    print('independently checked',checked,'minimum-jump examples and induced physical spectra')


if __name__=='__main__':main()
