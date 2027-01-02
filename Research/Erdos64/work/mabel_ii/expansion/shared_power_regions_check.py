"""Run python -B shared_power_regions_check.py."""
from itertools import product
from random import Random

rng = Random(7032)


def local():
    tests = widths = states = 0
    for cycle, r in product((False,True), range(600)):
        q = rng.randint(2,5)
        # One fixed-label reserved interval of width w, and q variable
        # regions indexed 0..q-1. Each connector depends on two local
        # labels. At a fixed-reservoir side its dependence can instead be
        # suppressed. These abstract sums also test a disjoint outside run.
        w = rng.randint(3,10)
        options = []
        for i in range(q):
            p = rng.randint(1,9)
            menu = []
            for j in range(rng.randint(2,4)):
                menu.append((p,rng.randrange(2),rng.randrange(2)))
                p += rng.randint(1,5)
            options.append(menu)
        joins = []
        beta = []
        for j in range(q+1-int(cycle)):
            base = rng.randint(0,12)
            J = [[base+rng.randrange(3) for b in (0,1)] for a in (0,1)]
            joins.append(J)
            beta.append(max(max(t) for t in J)-min(min(t) for t in J))
        order = rng.sample(range(q),q)
        lower = w
        for h,i in enumerate(order):
            menu = options[i]
            gap = max(v[0]-u[0] for u,v in zip(menu,menu[1:]))
            delta = beta[i]+beta[(i+1)%len(beta)]
            if gap+delta > lower+1:
                break
            lower += max(0,menu[-1][0]-menu[0][0]-delta)
            buckets = {}
            for state in product(*options):
                key = tuple(state[j] for j in order[h+1:])
                terminals = [(left,right) for cost,left,right in state]
                if not cycle:
                    terminals.append((0,0))
                cost = sum(v[0] for v in state)
                for j,J in enumerate(joins):
                    cost += J[terminals[j-1][1]][terminals[j][0]]
                buckets.setdefault(key,set()).update(range(cost,cost+w+1))
                states += 1
            for values in buckets.values():
                assert max(values)-min(values)+1 == len(values)
                assert len(values) >= lower+1
                widths += 1
        else:
            tests += 1
    # Price gap alone passes while changing the connector rules leaves a hole.
    assert set(range(4)) | set(range(5,9)) != set(range(9))
    print("Full orders",tests,"conditional intervals",widths,"price states",states)


def floor_fifth(t):
    b = 1<<((t.bit_length()+4)//5)
    while True:
        a = (4*b+t//b**4)//5
        if a>=b:
            assert b**5<=t<(b+1)**5
            return b
        b = a


def growth():
    orders = clipped = maximum = 0
    n = 2**1024
    J = next(j for j in range(1,100) if 11**j>16*10**j)
    for _ in range(80):
        # T=1, a=b=1/16, lambda=1/5. Use only the conservative
        # upper price given by the coverage bound at truncated targets.
        w = 2**64
        mlist = sorted((2**rng.randint(64,1000) for _ in range(30)),
                       reverse=bool(rng.randrange(2)))
        if rng.randrange(2):
            rng.shuffle(mlist)
        changes = 0
        total = 0
        for M in mlist:
            H = min(M,floor_fifth(w**6))
            gap = floor_fifth(H**4) + 1
            assert gap+2<=w+1
            upper = M if H==M else H-2*gap
            old = w
            w += upper-1-2
            if M>H:
                changes += 1
                assert w**10 >= old**11
            assert w<=n
            total += upper
        assert changes<=J
        assert total >= sum(sorted(mlist)[:-J])
        clipped += changes
        maximum = max(maximum,changes)
        orders += 1
    print("Growth orders",orders,"truncations",clipped,"maximum",maximum,"bound",J)


if __name__=="__main__":
    local()
    growth()
