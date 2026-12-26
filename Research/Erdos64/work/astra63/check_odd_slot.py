"""Finite checks for odd_slot.md, using only physical path enumeration.

Each logical edge is expanded into a chain. Interior letters are D or W,
not actual unit prices of the decorations. A missing test on a candidate
could only retain extra cases. No comparison graph is generated here.
"""
from itertools import product, combinations
from collections import Counter
from math import gcd


def is_power(n):
    return n >= 4 and n & (n-1) == 0


def profiles(p,k):
    for r in range(1,p+1):
        yield from product(range(r,6,p),repeat=k)


def words(n):
    for t in product('DW',repeat=n-1):
        if any(t[i]==t[i+1]=='W' for i in range(n-2)):
            continue
        if any(t[i]==t[i+2]=='D' for i in range(n-3)):
            continue
        yield ''.join(t)


WORDS={k:list(words(k)) for k in range(1,6)}
STATS=Counter()


def paths(g,root):
    # Direct DFS. Every position of a strand is a different vertex.
    prices=[set() for _ in g]
    def visit(v,used,length):
        prices[v].add(length)
        for w in g[v]:
            if w not in used:
                visit(w,used|{w},length+1)
    visit(root,{root},0)
    return prices


class System:
    def __init__(self,n):
        self.g=[set() for _ in range(n)]
        self.letter='.'*n
        self.strands=[]

    def insert(self,a,b,s):
        assert a!=b and b not in self.g[a]
        p=len(self.g)
        new=list(range(p,p+len(s)))
        chain=[a]+new+[b]
        self.letter+=s
        self.strands.append((a,b,s))
        self.g.extend(set() for _ in s)
        for x,y in zip(chain,chain[1:]):
            self.g[x].add(y)
            self.g[y].add(x)

    def pop(self):
        a,b,s=self.strands.pop()
        if not s:
            self.g[a].remove(b)
            self.g[b].remove(a)
        else:
            n=len(self.g)-len(s)
            self.g[a].remove(n)
            self.g[b].remove(len(self.g)-1)
            del self.g[n:]
            self.letter=self.letter[:n]

    def compatible(self):
        mark=self.letter
        for row in self.g:
            if sum(mark[i]=='D' for i in row)>1:
                return False
            if sum(mark[i]=='W' for i in row)>2:
                return False
        for i,z in enumerate(mark):
            if z=='D':
                costs=paths(self.g,i)
                if any(j>i and mark[j]=='D' and s & {2,6,14}
                       for j,s in enumerate(costs)):
                    return False
        return True

    def scan(self,links):
        if not links:
            yield self
            return
        a,b,possible=links[0]
        old=paths(self.g,a)[b]
        for length in possible:
            if any(is_power(length+x) for x in old):
                STATS['cycle']+=1
                continue
            for s in WORDS[length]:
                self.insert(a,b,s)
                if self.compatible():
                    STATS['kept']+=1
                    yield from self.scan(links[1:])
                else:
                    STATS['marks']+=1
                self.pop()

    def certificate(self,a,b):
        direct=[i for i,z in enumerate(self.letter) if z=='D']
        assert direct
        for root in [a,b]:
            mat=paths(self.g,root)
            for d in direct:
                assert gcd(*(p-min(mat[d]) for p in mat[d])) in (1,2)
                STATS['active']+=1
        return tuple(x[2] or '1' for x in self.strands)


def check_parallel():
    count=0
    for i,j in product(range(1,18),repeat=2):
        if i+j < 3 or is_power(i+j):
            continue
        if i!=j and not any((i-j)%q==0 for q in (3,5,7,11,13)):
            continue
        # Entrance at position 0, opposite pole at i. Ignore the
        # possible antipodal F entirely (at most one extra position).
        n=i+j
        holes=[a for a in range(1,n) if a!=i and 2*a==n]
        parts=sorted([0,i,n]+holes)
        # Any longer run of consecutive D/W would violate one of the
        # two local rules defining WORDS. Holes separate the runs.
        if any(b-a>5 for a,b in zip(parts,parts[1:])):
            continue
        sets=[WORDS[b-a] for a,b in zip(parts,parts[1:])]
        for assignment in product(*sets):
            m={a+k:t for a,s in zip(parts,assignment)
               for k,t in enumerate(s,1)}
            if any(m[x]==m.get((x+h)%n)=='D'
                   for h in (2,6,14) if h<n for x in m):
                continue
            assert not holes
            prices=[abs(n-2*x) for x in m if m[x]=='D']
            assert all(v in (1,2,3,4) for v in prices)
            for v in prices:
                if v>2:
                    assert any(u%v for u in prices)
            count+=1
    print('parallel assignments after the two local rules and direct tests',count)


def three_end(p):
    for weights in profiles(p,3):
        edges=[(1,2,[p]),(2,3,[p])]+[(0,i,[w]) for i,w in enumerate(weights,1)]
        yield from System(4).scan(edges)


def bands(p,n,closed):
    # n two-site bands. Both vertices of a band have a seam to the
    # next at interior steps. We can always name the two rows in this order.
    a,b=2*n,2*n+1
    system=System(2*n+2)
    def extend(i):
        if i<n:
            x=2*i
            for s,t in profiles(p,2):
                for _ in system.scan([(x,x+1,[p]),(x-2,x,[s]),(x-1,x+1,[t])]):
                    yield from extend(i+1)
        elif not closed:
            yield tuple(s for _,_,s in system.strands)
        else:
            for s,t in profiles(p,2):
                for _ in system.scan([(a,0,[s]),(a,1,[t])]):
                    for e,f in profiles(p,2):
                        for _ in system.scan([(b,a-2,[e]),(b,a-1,[f])]):
                            yield system.certificate(a,b)
    for _ in system.scan([(0,1,[p])]):
        yield from extend(1)

def trees():
    # No DD edge. Orient each internal edge from the D end to
    # the W end. A rooted tree of height <=2, at most two children.
    for i in (1,2):
        yield [(0,1)]+[(1,j+2) for j in range(i)]
    for i in range(3):
        for j in range(i,3):
            yield ([(0,1),(0,2)]+[(1,3+x) for x in range(i)]
                   +[(2,3+i+y) for y in range(j)])
    # Central edge DD and at most two children at each end.
    for i in range(3):
        for j in range(i,3):
            if i+j:
                yield ([(0,1)]+[(0,2+x) for x in range(i)]
                       +[(1,2+i+y) for y in range(j)])


def single(tree):
    n=len(tree)+1
    a,b=n,n+1
    deg=[sum(i in e for e in tree) for i in range(n)]
    w=System(n+2)
    for _ in w.scan([(u,v,[3]) for u,v in tree]):
        for aa,bb in product(range(1,4),repeat=2):
            sites=sorted(range(n),key=lambda j:deg[j])
            def extend(i):
                if i==n:
                    if len(w.g[a])>=2 and len(w.g[b])>=2:
                        yield w.certificate(a,b)
                    return
                z=sites[i]
                for k in range(max(0,3-deg[z]),3):
                    for selected in combinations((a,b),k):
                        arms=[(h,z,range(aa if h==a else bb,6,3)) for h in selected]
                        for _ in w.scan(arms):
                            yield from extend(i+1)
            yield from extend(0)


def main():
    print('strand words',WORDS)
    check_parallel()
    for p in (3,5):
        x=len(list(three_end(p)))
        y=len(list(bands(p,3,False)))
        assert x==y==0
        print('prime',p,'end triples',x,'middle triples',y)
    for p in (3,5):
        for n in (1,2):
            out=list(bands(p,n,True))
            print('prime',p,'closed bands',n,'assignments',len(out))
            for z in out:
                print('  '+' '.join(z))
    counter=0
    for tree in trees():
        assert not list(single(tree))
        counter+=1
    print('tree templates with at least three sites',counter,'survivors 0')
    print('partial assignments accepted',STATS['kept'],'rejected',STATS['marks'])
    print('cycles pruning whole length choices',STATS['cycle'])
    print('tested direct incidences at prescribed ends',STATS['active'])
    print('PASS. Finite templates only.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    main()
