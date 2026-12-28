"""Finite arithmetic and local path controls for the sparse-label arguments.

This is not an enumeration of all hub graphs or of physical bodies.
"""
from itertools import product, combinations
from random import Random


def power(x):
    return x > 0 and (x & (x-1)) == 0


def next_power(x):
    return 1 << (x-1).bit_length()


def has_hit(lo, hi):
    return next_power(lo) <= hi


def parallel():
    tested = pairs = triangles = 0
    for budget in range(1,21):
        lows = range(2*budget,257)
        # For a lower price take the smallest allowable upper making
        # some power available.  Increasing upper cannot save any cycle.
        upper = {l:max(2*l-budget, next_power(l)) for l in lows}
        after = {l:set() for l in lows}
        for a,b in combinations(lows,2):
            tested += 1
            if has_hit(a+b,upper[a]+upper[b]):
                continue
            pairs += 1
            assert next_power(a)<next_power(b)
            assert 0<a+b-next_power(b)<budget
            after[a].add(b)
        for a in lows:
            for b in after[a]:
                tandem=after[a]&after[b]
                for c in tandem:
                    triangles += 1
                    assert budget>2
                    assert not (tandem&after[c])
    assert triangles>0
    return tested,pairs,triangles


def window_check():
    rng=Random(643601)
    records=0
    worst=4
    for _ in range(40000):
        t=rng.randrange(2,300)
        a,b=rng.randint(1,t),rng.randint(1,t)
        g=rng.randint(4*t,23*t)
        pos=(0,a,a+g,a+g+b)
        width=pos[-1]+1
        p=next_power(4*width)
        lows=[max(4*width,(p << rng.randrange(6))+rng.randint(-g,g))
              for _ in range(4)]
        hits=0
        for i,j in ((0,1),(2,3),(0,2),(1,3)):
            d=pos[j]-pos[i]
            lo=lows[i]+lows[j]+d
            hi=2*(lows[i]+lows[j])-2*t+d
            hits+=has_hit(lo,hi)
            assert lo>=2*(2*t+width)
        assert hits>0
        worst=min(worst,hits)
        records+=1
    return records,worst


def complements():
    tested=0
    for a in range(1,130):
        for c in range(90):
            u=2*a+c
            powers=[1<<j for j in range(1,(2*u).bit_length())]
            paid={p for p in range(a,u+1) if any(a<=q-p<=u for q in powers)}
            assert len(paid)>=c+2
            tested+=1
    return tested


def arms():
    rng=Random(643602)
    tests=charges=survivors=0
    for _ in range(3000):
        n=rng.randint(8,170)
        cutoff=rng.randint(1,22)
        p=next_power(2*cutoff+1)
        marks=sorted(rng.sample(range(n),rng.randint(1,min(n,20))))
        menus={i:set(rng.sample(range(1,cutoff+1),rng.randint(1,min(cutoff,5))))
               for i in marks}
        windows=[]
        for i,j in combinations(marks,2):
            sums={a+b+j-i for a in menus[i] for b in menus[j]}
            hits=[x for x in sums if power(x) and x<=4*cutoff]
            if hits:
                windows.append((j-i,i,j,min(hits)))
        kept=[]; spoiled=set()
        for d,i,j,t in sorted(windows,reverse=True):
            if any(i<=b and j>=a for a,b,_ in kept):
                continue
            kept.append((i,j,t))
            spoiled.update(range(i-d,j+d+1))
        assert len(spoiled)<=sum(3*t for _,_,t in kept)
        assert all(i in spoiled and j in spoiled for _,i,j,_ in windows)
        spots=[]
        for i in set(marks)-spoiled:
            survivors+=1
            for a in menus[i]:
                if any(power(a+b) for b in menus[i]):
                    spots.extend([i+a,i+p-a])
                    charges+=1
        assert len(spots)==len(set(spots))<=n+p
        tests+=1
    return tests,survivors,charges


def residue_words(n):
    # Equality partitions modulo relabeling for first four positions.
    for root in product(range(4),repeat=4):
        if any(a>max(root[:i],default=-1)+1 for i,a in enumerate(root)):
            continue
        word=tuple(root[i%4] for i in range(n))
        if any(word[i]==word[i+2] for i in range(n-2)):
            continue
        yield word


def count_bare_eights(word):
    # Vertices on path numbered 0..n-1, contacts get larger indices.
    n=len(word)
    graph=[set() for _ in range(n+max(word)+1)]
    for i in range(n):
        for j in ([i+1] if i<n-1 else [])+[n+word[i]]:
            graph[i].add(j)
            graph[j].add(i)
    def dfs(start,x,used):
        if len(used)==8:
            return int(start in graph[x])
        return sum(dfs(start,y,used|{y}) for y in graph[x]
                   if y>start and y not in used)
    return sum(dfs(i,i,{i}) for i in range(n))//2


def local_steps():
    first=survive=0
    for a in list(range(1,20001))+[(1<<i)-3 for i in range(16,801)]:
        assert has_hit(a+3,2*a+4)
        if not has_hit(a+4,2*a+5):
            first+=1
            assert power(a+3)
            assert has_hit(a+5,2*a+6)
            survive+=int(not has_hit(a+5,2*a+6))
    counts=[count_bare_eights(w) for w in residue_words(10)]
    assert counts and min(counts)>0
    cycles=0
    for k in range(5,10):
        for w in residue_words(k):
            if any(w[i]==w[(i+2)%k] for i in range(k)):
                continue
            if all(w[i]==w[(i+4)%k] for i in range(k)):
                assert k==8
                cycles+=1
    # A triangle has three distinct contact sites. All three can
    # have a mate or an additional clean neighbor, independently.
    # Check the actual paths used for both branches.
    mate_count=outside_count=0
    for mates in product((False,True),repeat=3):
        ids=[i for i,m in enumerate(mates) if m]
        if len(ids)>=2:
            i,j=ids[:2]
            k=3-i-j
            path=['H',('mate',i),('A',i),i,k,j,('A',j),('mate',j),'H']
            assert len(path)==9 and len(set(path[:-1]))==8
            mate_count+=1
        else:
            x=next(i for i,m in enumerate(mates) if not m)
            for label in range(4):
                if label==x:
                    continue
                y=next(i for i in range(3) if i not in (label,x))
                path=['H',('A',y),y,x,('A',x),'w','z',('A',label),'H']
                assert len(path)==9 and len(set(path[:-1]))==8
                outside_count+=1
    return (first,survive),(len(counts),min(counts),cycles),(mate_count,outside_count)


if __name__=='__main__':
    print('parallel pairs tested, survivors, triples',parallel())
    print('four-position trials and minimum hits',window_check())
    print('individual complement interval counts',complements())
    print('arc trials, surviving arms and placed price pairs',arms())
    print('five/six tests, path and cycle partitions, triangle routes',local_steps())
