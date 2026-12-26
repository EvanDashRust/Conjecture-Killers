"""Finite controls for recomputing cores, old losses and attached pieces.

The graph here is the graph just outside the original cut. This only
tests combinatorial accounting. No optimal packing, dyadic exclusion or
asymptotic threshold is asserted for the finite models.
"""
from itertools import combinations
from random import Random
from collections import Counter

rng=Random(645309)


def singles(x):
    while x:
        bit=x & -x
        x ^= bit
        yield bit


def subsets(x):
    mask=x
    while True:
        yield mask
        if not mask:
            break
        mask=(mask-1)&x


class Model:
    def __init__(self,n,bits,terminals):
        self.n=n
        self.all=(1<<n)-1
        self.T=terminals
        self.nei={1<<i:0 for i in range(n)}
        for i,(u,v) in enumerate(combinations(self.nei,2)):
            if bits>>i&1:
                self.nei[u] |= v
                self.nei[v] |= u
        self.cores={}
        self.pieces={}
        self.G=self.core(self.all)
        self.old_private=[part for part in self.components(self.all ^ self.G)
                          if self.boundary(part)&self.G]
        assert all((self.boundary(part)&self.G).bit_count()==1 for part in self.old_private)

    def boundary(self,U):
        N=0
        for v in singles(U):
            N|=self.nei[v]
        return N & ~U

    def edges(self,U,W):
        assert not U&W
        return sum((self.nei[v]&W).bit_count() for v in singles(U))

    def components(self,U):
        if U not in self.pieces:
            left=U
            out=[]
            while left:
                seen=front=left&-left
                while front:
                    front=self.boundary(front)&left&~seen
                    seen|=front
                out.append(seen)
                left ^= seen
            self.pieces[U]=out
        return self.pieces[U]

    def region(self,U):
        return sum(comp for comp in self.components(U) if comp&self.T)

    def core(self,U):
        if U in self.cores:
            return self.cores[U]
        T=U&self.T
        cover=T
        def walk(v,used):
            nonlocal cover
            for u in singles(self.nei[v]&U&~used):
                if u&T:
                    cover |= used
                elif cover!=U:
                    walk(u,used|u)
        for a in singles(T):
            walk(a,a)
        self.cores[U]=cover
        return cover

    def trial(self,S,Y,Q,statistics):
        G=self.G
        assert not Y&~S and not S&~G
        G1=self.core(self.all&~Y)
        assert G1==self.core(G&~Y) and not Q&~G1
        G2=self.core(self.all&~(Y|Q))
        assert G2==self.core(G1&~Q)
        V=self.region(G&~S)
        J=G2&V&~self.T
        statistics["placements"]+=1
        if S&Q:
            statistics["Q meets retained separator"]+=1
        if J:
            delta=max((self.nei[x]&G).bit_count() for x in singles(V))
            lost=self.boundary(G1&~J)&J
            assert lost.bit_count()<=delta*((self.T|Q)&V).bit_count()+self.edges(V,S&~Y)
            statistics["retained nonterminal side"]+=1
            if lost:
                statistics["nonempty losses"]+=1
        for part in self.components(G1&~(Q|G2)):
            if self.boundary(part)&J:
                assert (self.boundary(part)&G2).bit_count()==1
                assert self.boundary(part)&Q
                statistics["old parts charged to Q"]+=1
        P=rng.getrandbits(self.n)&G2
        R=self.region(G&~(S|Q|P))
        assert not R&~V
        joints=self.region(G2&~(S|P))
        assert joints==R&G2
        if not R&~G2:
            return
        missing=R&~G2
        statistics["return loss after cuts"]+=1
        for part in self.components(self.all&~(Y|Q|G2)):
            if not part&missing:
                continue
            base=self.boundary(part)&G2
            assert base.bit_count()==1 and base&joints
            assert self.nei[base]&part&R
            missing &= ~part
            # Run the loss test also at every possible deeper attachment.
            for x in singles(base | (part&R)):
                for B in self.components(part&~x):
                    if not self.nei[x]&B&R:
                        continue
                    if self.boundary(B)&~(Y|Q|x):
                        continue
                    I=B&V
                    # Give one abstract old-cut incidence to every old
                    # hanging part, at an arbitrary single interior site.
                    # Extra true incidences only raise this total budget.
                    tags=sum(bool(O&B) for O in self.old_private)
                    listed=self.edges(B,Y|Q)+tags
                    for O in self.old_private:
                        if self.boundary(O)&I:
                            assert not O&~B
                            statistics["charged old private part"]+=1
                    unkept=self.boundary(self.all&~I)&I
                    # The true old label charge here is only for sites
                    # with a neighbor outside the original bare core.
                    assert unkept.bit_count() <= (self.nei[x]&I).bit_count()+listed+self.edges(I,S&~Y)
                    if listed<=2:
                        statistics["two-label-budget sides"]+=1
        assert not missing


def check():
    exhaustive=Counter()
    n=5
    for bits in range(1<<(n*(n-1)//2)):
        for T in (3,7):
            m=Model(n,bits,T)
            for S in subsets(m.G):
                if not (T&~S):
                    continue
                for Y in subsets(S):
                    for Q in subsets(m.core(m.all&~Y)):
                        if T&~(S|Q):
                            m.trial(S,Y,Q,exhaustive)
    print("all labelled five-site graphs, two terminal sets")
    for k,c in sorted(exhaustive.items()):
        print(" ",k,c)
    sampled=Counter()
    for _ in range(6000):
        n=rng.randint(7,11)
        total=n*(n-1)//2
        bits=rng.getrandbits(total)&rng.getrandbits(total)
        T=(1<<rng.randint(3,5))-1
        m=Model(n,bits,T)
        S=rng.getrandbits(n)&rng.getrandbits(n)&m.G&~1
        Y=rng.getrandbits(n)&S
        Q=rng.getrandbits(n)&rng.getrandbits(n)&m.core(m.all&~Y)&~1
        m.trial(S,Y,Q,sampled)
    print("larger sampled graphs")
    for k,c in sorted(sampled.items()):
        print(" ",k,c)
    assert sampled["charged old private part"]>0
    print("PASS. Recomputed-core accounting only.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    check()
