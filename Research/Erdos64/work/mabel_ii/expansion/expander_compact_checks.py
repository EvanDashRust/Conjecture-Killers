"""Exact finite controls on a permitted missing station and outside offers."""
from collections import Counter
from math import gcd
from random import Random
import networkx as nx


def matching():
    for k,expected in enumerate((0,0,2,9,22,46)):
        M = 1<<k
        powers = [1<<j for j in range(1,k+1)]
        gaps = {d for a in powers for b in powers for d in
                (abs(a-b),4*M-a-b) if d>0 and d & (d-1)}
        table = [0]
        for j in range(1,6*M):
            table.append(max([table[j-1]]+[1+table[d-1]+table[j-1-d]
                                          for d in gaps if d<j]))
        assert table[-1] == expected < 2*M-1
        print("M",M,"maximum compatible pairs",expected)
    # For the small possible failure cases force all but one spoke,
    # enumerate assignments and use both signed collision images.
    out=Counter()
    for M in (1,2,4,8):
        n=6*M-1
        for skip in range(1,n+1):
            powers=[1<<j for j in range(M.bit_length())]
            # Only gaps allowing the same unused arm to cause a
            # real overlap can excuse a collision.
            def extend(row, conflicts):
                if len(row)==n:
                    raise AssertionError("surviving assignment")
                j=len(row)+1
                if j==skip:
                    extend(row+[0],conflicts)
                    return
                for b in powers:
                    out["trials"]+=1
                    curr = list(conflicts)
                    for i,a in enumerate(row,1):
                        if not a:
                            continue
                        gap=j-i
                        val=gap+a+b
                        if val & (val-1):
                            continue
                        if a==1 or b==1 or not (gap&(gap-1)):
                            break
                        if any(i in pair or j in pair or pair[0]<i<pair[1]
                               for pair in curr):
                            break
                        curr.append((i,j))
                    else:
                        extend(row+[b],curr)
            extend([],[])
            out["missing positions"]+=1
    print("Spoke tests",dict(out))


def phases():
    out=Counter()
    for s in range(3,140):
        odd=s
        while odd%2==0:
            odd//=2
        if odd==1:
            continue
        g=s//gcd(2,s)
        for pos in range(1,g):
            for other in range(1,8):
                for v in range(1,5):
                    both=[(v+e*pos+f*other)%s
                          for e in (-1,1) for f in (-1,1)]
                    for omitted in range(4):
                        assert any(x for i,x in enumerate(both) if i!=omitted)
                        out["three choices"]+=1
        for x in range(10):
            w=1<<x
            if (2*w)%(s//odd)==0:
                residues={pow(2,j,s) for j in range(512,512+s)}
                assert (2*w)%s in residues
                out["large power returns"]+=1
    print("Corrected phases",dict(out))


def gate_shifts():
    rng=Random(830261)
    out=Counter()
    for H in range(2,120):
        for s in range(1,H+1):
            if H%s:
                continue
            required=set(range(0,H,s))
            A={0}
            chosen=[]
            while A!=required:
                offers=list(required)
                rng.shuffle(offers)
                keep=[]
                gen=H
                while gen!=s:
                    x=offers.pop()
                    gen=gcd(gen,x)
                    keep.append(x)
                y=next(y for y in keep if {(x+y)%H for x in A}!=A)
                before=len(A)
                A|={(x+y)%H for x in A}
                assert len(A)>before
                chosen.append(y)
                out["adaptive offers"]+=1
            assert len(chosen)<H
            out["subgroups"]+=1
    print("Stable subgroup tests",dict(out))


def prefixes():
    # Common off-support components with many distant contacts.
    out = Counter()
    for k in range(4,21):
        graph=nx.random_labeled_tree(40,seed=k*71)
        roots=[]
        radius=12
        for i in range(k):
            end=40+100*i
            roots.append(end)
            nx.add_path(graph,[end+j for j in range(radius+1)]+[i])
        starts=set()
        for x in roots:
            row=min((nx.shortest_path(graph,x,y) for y in roots if y!=x),
                    key=len)
            assert len(row)-1>radius
            head=set(row[1:1+radius//3])
            assert not starts.intersection(head)
            starts.update(head)
            out["private prefixes"]+=1
        out["shared components"]+=1
    print("Outside distance tests",dict(out))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    matching()
    phases()
    gate_shifts()
    prefixes()
