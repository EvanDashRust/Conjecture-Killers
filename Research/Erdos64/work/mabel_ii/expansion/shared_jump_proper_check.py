"""Run python -B shared_jump_proper_check.py. Pure standard library."""
from itertools import product


def spanning(choices,k):
    # Return a list of (segment index, orientation) in the actual order used.
    used, order = set(), []
    x = 0
    for j in range(k):
        if x in used:
            return None
        used.add(x)
        available = []
        for i in range(k):
            a,b = choices[2*i:2*i+2]
            if a == b:
                return None
            if a == x and b not in used:
                available.append((i, b, 1))
            elif b == x and a not in used:
                available.append((i, a, -1))
        if len(available) != 1:
            return None
        i,x,orientation = available[0]
        order.append((i,orientation))
    if x != k or len({i for i,r in order}) != k:
        return None
    return order


def actual(choices, order, k, virtual):
    # Each arrival at a name hits that very checkpoint. The only allowed
    # outside site off the two original ends is the new first label -1.
    records = []
    for i in range(k):
        a,b = choices[2*i:2*i+2]
        low,high = i*40,(i+1)*40
        left = list(range(low,low+5)) if a == i else [
            -1 if virtual and a == 0 else a*40, ("left",i)]
        right = list(range(high-4,high+1)) if b == i+1 else [
            ("right",i), -1 if virtual and b == 0 else b*40]
        records.append(left+list(range(low+5,high-4))+right)
    out = []
    for i,r in order:
        row = records[i][::r]
        if not out:
            out = list(row)
        else:
            assert out[-1] == row[0]
            out.extend(row[1:])
    assert out[0] == (-1 if virtual else 0)
    assert out[-1] == 40*k
    assert not set(out[1:-1]) & {-1,0,40*k}
    assert len(out) == len(set(out))
    old = tuple(x for i in range(k) for x in (i,i+1))
    assert 40*k+1-len(out) == 3*sum(i != j for i,j in zip(old,choices))


def assignments():
    count = extra = virtual = repeated = 0
    for k in (1,2,3,4):
        for raw in product(range(k+1), repeat=2*k):
            walk = spanning(raw,k)
            if not walk:
                continue
            actual(raw,walk,k,False)
            count += 1
            old = tuple(x for i in range(k) for x in (i,i+1))
            if raw != old:
                extra += 1
            changed = [j for i,j in zip(old,raw) if i != j]
            repeated += len(changed) > len(set(changed))
            if 0 in changed:
                actual(raw,walk,k,True)
                virtual += 1
    print("Spanning endpoint assignments",count,"changed",extra,
          "repeated new arrivals",repeated,"third-label starts",virtual)


def mixed():
    count = 0
    for x,y,t in product(range(10,30),range(3,10),range(3,10)):
        if not 2*y < x:
            continue
        # The first segment starts through a virtual link from the third
        # label. The other goes through the old first segment to its base.
        first = [-1, ("private",0)] + list(range(x,41))
        second = list(range(100,59+t,-1)) + [("private",1)] + list(range(y,-1,-1))
        assert len(set(first)) == len(first) and len(set(second)) == len(second)
        assert not set(first) & set(second)
        assert 80 - (len(first)+len(second)-2) == x-y+t-4 > 0
        count += 1
    print("Mixed changes through a virtual and a real incidence",count)


def collar():
    trials = 0
    for m in range(6,20):
        for h in (1,2,9,70):
            # Main path 0 ... 6m. Rails [m,2m] and [4m,5m].
            # Outer and inner collars are singleton endpoints in this test.
            old = list(range(6*m+1))
            outer = [m,-99,5*m]
            exit_path = [3*m,-50,-1]  # Last vertex is a third label.
            exterior = [-1] + [("outside",i) for i in range(1,h)] + [0]
            forbidden = set(old[:m+1]+old[2*m:4*m+1]+old[5*m:]+outer+exit_path+exterior)
            for a,b in product((m,5*m),(2*m,4*m)):
                outer_tail = (outer[::-1] if a==5*m else [m]) + list(range(m-1,-1,-1))
                inner_tail = list(range(3*m-1,b-1,-1)) if b==2*m else list(range(3*m+1,b+1))
                walk = outer_tail + exterior[::-1][1:] + exit_path[::-1][1:] + inner_tail
                assert walk[0] == a and walk[-1] == b
                assert set(walk) <= forbidden and len(walk) == len(set(walk))
                trials += 1
    print("Ambient collar returns, including distant third labels",trials)


if __name__ == "__main__":
    assignments()
    mixed()
    collar()
