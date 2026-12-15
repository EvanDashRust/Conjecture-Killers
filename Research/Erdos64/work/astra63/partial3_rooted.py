"""Certify recursion by width-compatible decorations, including the bare exterior at the final root."""
from itertools import combinations, product
from collections import Counter
from atom_width import decorated
from three_cut_language import ATOMS,itineraries
from three_cut_independent import OPTIONS,SPECTRA,classify

def test(bound):
    powers=[d for d in (4,8,16,32) if d<=bound]
    for name,edges in ATOMS.items():
        traces=itineraries(edges)
        internal=[(length,turns) for root,length,turns in traces if root is None]
        outer=[(root,length,turns) for root,length,turns in traces if root is not None]
        n=max(max(e) for e in edges)+1
        for inside in [True,False]:
            counts=Counter()
            for flags in product([False,True],repeat=n-1):
                exp=frozenset(i for i,x in enumerate((inside,)+flags) if x)
                if not decorated(name,exp):
                    continue
                pools=[OPTIONS[1:] if on else OPTIONS[:1] for on in flags]
                for c in product(*pools):
                    def extrema(length,turns):
                        prices=[c[u-1][k] for u,k in turns]
                        return length+sum(t[0] for t in prices),length+sum(t[1] for t in prices)
                    def has(a,b):
                        return any(a<=d<=b for d in powers)
                    if any(has(*extrema(k,turns)) for k,turns in internal):
                        counts["internal"]+=1
                        continue
                    ext=[set() for _ in range(3)]
                    for p,k,turns in outer:
                        a,b=extrema(k,turns)
                        ext[p].update(range(a,b+1))
                    if inside:
                        try:
                            cls=classify(ext)
                            counts["profile "+str(cls)]+=1
                        except AssertionError:
                            counts["FAIL"]+=1
                    elif all(any(d-2 in m for d in powers) for m in ext):
                        counts["each external pair"]+=1
                    else:
                        counts["FAIL"]+=1
            print(bound,name,"inner" if inside else "root",dict(counts))
            if bound==16:
                assert "FAIL" not in counts
if __name__=="__main__":
    test(16)
    test(8)
