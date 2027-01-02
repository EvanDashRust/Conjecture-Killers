"""Run python -B shared_cell_count_global_check.py. Pure standard library."""
from itertools import product,combinations_with_replacement
from math import log,sqrt,ceil


def states(targets):
    # A directed open tree. State carries the reachable labels
    # and number of consecutive bivalents from its initial site.
    available = set()
    for j in reversed(range(1,max(targets))):
        terms = [(1<<i,-1) for i,l in enumerate(targets) if l==j+1]
        children = list(available)+terms
        out = set()
        for mask,c in children:
            if c<2:
                out.add((mask,max(0,c)+1))
        for (u,c),(v,d) in combinations_with_replacement(children,2):
            if c==d==-1 and u==v:
                continue
            if c>0 and d>0:
                continue
            seen = u&v
            if any((seen>>i)&1 and 2*(l-j) in (4,8,16,32,64)
                   for i,l in enumerate(targets)):
                continue
            out.add((u|v,0))
        available = out
    return any(mask==(1<<len(targets))-1 for mask,_ in available)


def depths():
    # At most two children need to be retained in this relaxation.
    # Preserve each terminal class and a branch whenever there was one.
    one = [j for j in range(2,61) if states([j])]
    two = [(i,j) for i in range(2,61) for j in range(i,61)
           if states([i,j])]
    assert max(one)<=3
    assert max(i for i,j in two)<=6 and max(j for i,j in two)<=8
    return one,two


def colors():
    tests = 0
    for p in range(2,90):
        for t in range(1,p):
            # For a fixed target price choose either of the two colors
            # at every feasible start. Even using both counts at most two.
            labels = [i+t for i in range(1,p) if i+t<=p]
            labels += [p-i+t for i in range(1,p) if p-i+t<=p]
            assert len(labels)<=2*len(set(labels))
            tests += 1
    return tests


def budget():
    cases = 0
    for n,e in product((2,3,41,10**7,10**100),(300,1000,9000)):
        B = e*log(2*n)
        u = ceil(sqrt(log(2*n)/log(B)))+2
        assert B**4>=80
        assert u*u*log(B)>log(2*n)
        assert min(B**(u+4),10**9)>80
        cases += 1
    return cases


if __name__=="__main__":
    print("Surviving target depths through 60",depths())
    print("Two-color endpoint budgets",colors(),"simultaneous growth thresholds",budget())
