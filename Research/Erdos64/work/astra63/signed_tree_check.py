"""Stress the two-tree claim in signed_graph_cover.md, section 3.

python -B signed_tree_check.py
Columns are arbitrary binary masks, not necessarily graphic. The full matrices
of cycles are tracked to check the basis pivot by a separate linear operation.
Enumeration scope is the binary inputs, not all possible runs on one input.
"""
from itertools import product
from random import Random
from collections import Counter

SEED = 640033


def components(cols, vs):
    left = set(vs)
    result = []
    while left:
        found = {min(left)}
        left -= found
        mask = cols[next(iter(found))]
        while True:
            q = {i for i in left if cols[i] & mask}
            if not q:
                break
            for i in q:
                mask |= cols[i]
            found |= q
            left -= q
        result.append(found)
    return result


def digits(v):
    while v:
        b = v & -v
        v -= b
        yield b


def check(src, height, odd, stats, rng=None):
    cols = list(src)
    rows = [1 << i for i in range(height)]
    no = [1 << (height+i) for i in range(len(src))]
    origin = list(no)
    words = [e ^ k for e, k in zip(no, src)]
    support = set(range(len(src)))
    originals = components(src, support)
    signs = sum(no[j] for j in odd)
    undo = []
    steps = 0
    protected = 0
    def pivot(z, bit):
        assert z not in odd and cols[z] & bit and not (cols[z] & protected)
        d = bit.bit_length()-1
        # Update the column masks according to the written rule.
        for k in support-{z}:
            if cols[k] & bit:
                cols[k] ^= cols[z] ^ bit
        # Independently update full cycles in original edge coordinates.
        a = rows[d]
        for k in support-{z}:
            if words[k] & a:
                words[k] ^= words[z]
        rows[d], no[z] = no[z], rows[d]
        for k,word in enumerate(words):
            assert word == no[k] | sum(rows[j.bit_length()-1] for j in digits(cols[k]))
            assert ((word & signs).bit_count() & 1) == int(k in odd)
            if k in odd:
                assert no[k] == origin[k]
    def ordered(x):
        x = sorted(x)
        if rng:
            rng.shuffle(x)
        return x

    for active in originals:
        if not active & odd:
            continue
        active = set(active)
        while True:
            # Inclusion-minimal connecting set of even columns.
            for i in ordered(active-odd):
                parts = [g for g in components(cols, active-{i}) if g & odd]
                if len(parts)==1:
                    active = parts[0]
            if active <= odd:
                break
            assert len(components(cols, active))==1
            poss = []
            for z in ordered(active-odd):
                parts = components(cols, active-{z})
                assert len(parts)>=2 and all(g & odd for g in parts)
                for g in parts:
                    if g <= odd:
                        poss.append((z,g))
            z,left = poss[0]
            p = ordered(x for x in digits(cols[z]) if any(x & cols[i] for i in left))[0]
            a = {i for i in left if p & cols[i]}
            old = list(cols)
            steps += 1
            pivot(z, p)
            finished = [g for g in components(cols, left) if not g & a]
            active -= {z}
            if finished:
                # Pick witnesses for each discarded group.
                reps = []
                for g in finished:
                    s = ordered(x for x in digits(old[z]) if
                                any(x & old[i] for i in a) and any(x & old[i] for i in g))[0]
                    assert all(not (cols[i] & s) for i in active-g)
                    reps.append((s, min(i for i in g if cols[i] & s)))
                    active -= g
                undo.append((z, p, a, reps, active.copy()))
                for s,i in reps:
                    protected |= s
                stats["groups"] += len(reps)
                stats["max_group_count"] = max(stats["max_group_count"],len(reps))
            protected |= p
            assert len(components(cols, active)) == 1
    first = list(cols)
    protected = 0
    for z,p,a,reps,active in undo:
        s,i = reps[0]
        assert all(cols[k] == first[k] for k in active)
        pivot(z,s)
        assert cols[i] & p and all(cols[k] & p for k in a)
        protected |= p
        for t,j in reps[1:]:
            assert cols[i] & cols[j] & t
            protected |= t
    for z,p,a,reps,active in undo:
        s,i = reps[0]
        assert cols[i] & p and all(cols[k] & p for k in a)
        assert all(cols[i] & cols[j] & t for t,j in reps[1:])
    # Overlaps are combined as two separate row layers.
    both = [v | (w << height) for v,w in zip(first,cols)]
    total = components(both,odd)
    for part in originals:
        need = part & odd
        assert not need or any(need <= g for g in total)
    stats["cases"] += 1
    stats["forward"] += steps
    stats["recoveries"] += len(undo)
    stats["max_recovery_depth"] = max(stats["max_recovery_depth"],len(undo))
    stats["need_recovery"] += int(len(total)<len(components(first,odd)))


def run():
    assert __debug__
    print("Two-tree binary matrix check. Seed",SEED)
    for height,width in [(3,4),(4,3)]:
        stats=Counter()
        for masks in product(range(1<<height),repeat=width):
            for bits in range(1<<width):
                check(masks,height,{i for i in range(width) if bits>>i&1},stats)
        print("All",height,"x",width,dict(sorted(stats.items())))
    rng=Random(SEED)
    stats=Counter()
    for _ in range(3000):
        h,w=rng.randrange(3,20),rng.randrange(3,20)
        p=rng.uniform(.04,.42)
        masks=[sum(1<<i for i in range(h) if rng.random()<p) for j in range(w)]
        odd={i for i in range(w) if rng.randrange(2)}
        check(masks,h,odd,stats,rng)
    print("Sampled matrices",dict(sorted(stats.items())))
    # Force pivots where one even connector meets several groups on
    # distinct rows. Concatenate these units to test multiple restorations.
    stats=Counter()
    for _ in range(1000):
        masks=[1]
        odd={0}
        height=1
        for _ in range(rng.randrange(2,10)):
            old=1<<(height-1)
            inner=0
            for j in range(rng.randrange(2,6)):
                new=1<<height
                height+=1
                inner |= new
                if j==0:
                    anchor=len(masks)
                    odd.add(anchor)
                    masks.append(inner)
                else:
                    masks[anchor] |= new
                    odd.add(len(masks))
                    masks.append(new)
            last=1<<height
            height+=1
            masks.extend([old|inner|last,last])
            odd.add(len(masks)-1)
        check(masks,height,odd,stats,rng)
    print("Sampled joined units",dict(sorted(stats.items())))
    print("PASS")


if __name__=="__main__":
    run()
