"""Finite parts of the planar bipartite six-deficiency classification."""
from collections import Counter
from itertools import combinations
import subprocess
from tangled_patches import nauty,code_graph,dyadic,generators


def triangulations():
    pairs=list(combinations(range(6),2))
    rim={e for e in pairs if e[1]-e[0] in (1,5)}
    result=Counter()
    for chords in combinations(set(pairs)-rim,3):
        intersect=any(a<c<b<d or c<a<d<b
                      for (a,b),(c,d) in combinations(chords,2))
        if intersect:continue
        adj=rim|set(chords)
        good=sum(any(x not in (a,b) and tuple(sorted((x,a))) not in adj
                     and tuple(sorted((x,b))) not in adj for x in range(6))
                 for a,b in rim)
        result[good]+=1
    assert result=={4:12,6:2}
    return dict(result)


def small_auxiliary():
    cli=nauty()
    counts={}
    for n in range(3,16):
        for d in range(3):
            if (3*n-d)%2:continue
            m=(3*n-d)//2
            if m>n*(n-1)//2:continue
            graphs=subprocess.check_output(cli+['-q','-cf','-d2','-D3',str(n),
                                                f'{m}:{m}']).splitlines()
            for raw in graphs:
                found=dyadic(code_graph(raw.decode()))
                assert found and len(found)==8,(n,d,raw,found)
            counts[n,d]=len(graphs)
    return counts


def small_balanced():
    return [code for code,g in generators() if sum(3-len(row) for row in g)==6]


if __name__=='__main__':
    print('hexagon triangulations by usable corners',triangulations(),flush=True)
    print('square-free auxiliary graphs by order and deficiency',small_auxiliary(),flush=True)
    small=small_balanced()
    assert small==['EEh_','GCOf?w']
    print('small remaining bipartite cores',small)
