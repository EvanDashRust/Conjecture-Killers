"""Finite geometric controls for the bounded-conflict, repeated-pole and cover arguments."""
from itertools import combinations, product
from functools import lru_cache
from fractions import Fraction


def overlaps():
    # A minimal cover is characterized by removing no interval whose left
    # and right portions are entirely covered by its neighbors.
    n = 9
    choices = [(a,b) for a,b in combinations(range(n),2)]
    checks = 0
    for k in range(1,5):
        for iv in combinations(choices,k):
            union = set()
            edge_sets=[]
            for a,b in iv:
                edges=set(range(a,b))
                union.update(edges)
                edge_sets.append(edges)
            if any(set().union(*(e for j,e in enumerate(edge_sets) if j!=i)) == union
                   for i in range(k)):
                continue
            assert all(iv[j-1][1]<iv[j][1] for j in range(1,k))
            assert all(iv[j-2][1]<iv[j][0] for j in range(2,k))
            # Use a private bypass edge between each interval's two ends.
            route=[0]
            overlaps=0
            for a,b in iv:
                pos=route[-1]
                if pos>a:
                    overlaps+=pos-a
                    route.extend(range(pos-1,a-1,-1))
                else:
                    route.extend(range(pos+1,a+1))
                route.append(b)
            route.extend(range(route[-1]+1,n))
            assert len(set(route))==len(route)
            assert sum(b-a for a,b in iv)==len(union)+overlaps
            assert len(route)-1 == n-1-len(union)+k+overlaps
            checks+=1
    return checks


def power_pairs():
    checks=0
    for shift in (8,16,32,64,128):
        for a,b in product((1,2,4,8,16,32,64),repeat=2):
            if shift<=2*max(a,b):
                continue
            for j in range(1,2*shift):
                images=(a,shift-a,j+b,j+shift-b)
                assert len(set(images))>=3
                if len(set(images))==3:
                    assert a+b+j in (2*max(a,b),shift)
                checks+=1
    return checks


def laminar_intersections():
    # Check the residue-class component separation after deleting extreme STARTS.
    n=9
    choices=[(a,b) for a,b in combinations(range(n),2) if b-a>=2]
    count=0
    for iv in combinations(choices,4):
        starts={a for a,b in iv}
        ends={b for a,b in iv}
        if len(starts)!=4 or starts & ends:
            continue
        for g in (2,3,4):
            links={a:{a} for a,b in iv}
            if any((a-b)%g for a,b in iv):
                continue
            bad=False
            for (a,b),(c,d) in combinations(iv,2):
                if a<c<b<d or b==d:
                    if (a-c)%g:
                        bad=True
                    links[a].add(c)
                    links[c].add(a)
            if bad:
                continue
            remaining=set(starts)
            kept=[]
            while remaining:
                comp={min(remaining)}
                while True:
                    closed=comp.union(*(links[a] for a in comp))
                    if closed==comp:
                        break
                    comp=closed
                remaining-=comp
                kept.extend(sorted(comp)[1:-1])
            assert all(abs(a-b)>=g for a,b in combinations(kept,2))
            count+=1
    return count


@lru_cache(None)
def descendants(tree):
    if tree is None:
        return frozenset()
    p,left,right=tree
    return frozenset({p})|descendants(left)|descendants(right)


@lru_cache(None)
def misses(tree):
    if tree is None:
        return ((Fraction(1),frozenset(),frozenset()),)
    p,left,right=tree
    out=[]
    for taken,unused in ((left,right),(right,left)):
        for prob,visited,served in misses(taken):
            available=bool(descendants(unused)-{p})
            out.append((prob/2,visited|{p},served|({p} if available else set())))
    return tuple(out)


def pole_chains():
    # Opposite poles may stay put or progress inward along a given chain.
    # Distinct progress along siblings uses different pole names.
    total=0
    maxloss=Fraction(0)
    for bits in product((0,1),repeat=14):
        labels=[0]
        for j,advance in enumerate(bits,1):
            parent=(j-1)//2
            labels.append(j if advance else labels[parent])
        def make(i):
            if i>=15:
                return None
            return (labels[i],make(2*i+1),make(2*i+2))
        tree=make(0)
        rows=misses(tree)
        assert sum(p for p,_,_ in rows)==1
        loss=sum(p*len(v-s) for p,v,s in rows)
        maxloss=max(maxloss,loss)
        assert loss<=3
        total+=1
        if total%512==0:
            descendants.cache_clear()
            misses.cache_clear()
    return total,maxloss


if __name__=="__main__":
    print("minimal covers and reverse-overlap traversals:",overlaps())
    print("paired-power images:",power_pairs())
    print("congruence and tied component tests:",laminar_intersections())
    print("binary pole trees and largest expected loss:",pole_chains())
    print("PASS: elementary finite checks only")
