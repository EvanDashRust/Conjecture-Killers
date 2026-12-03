"""Exact test of simultaneous two-lane routing through hexagons; D side supplies branches."""
from pathlib import Path
from itertools import permutations
from collections import Counter
import runpy,random,json,sys
here=Path(__file__).resolve().parent;par=runpy.run_path(str(here.parent/'parity'/'parity_search.py'))

def physical(rows):
    m=len(rows);t=m//2;g=[set() for _ in range(4*m)]
    def add(i,j):
        assert j not in g[i] and i!=j
        g[i].add(j);g[j].add(i)
    for h in range(t):
        start=m+6*h
        # Even index 2i and its antipodal odd index 2i+3 represent the paired coordinates.
        for i in range(6):add(start+i,start+(i+1)%6)
        for i in range(3):
            add(rows[h][i],start+2*i);add(rows[h+t][i],start+(2*i+3)%6)
    assert all(len(a)==3 for a in g);return g

def short_cycle(g,L):
    def walk(s,v,vis,left):
        if left==0:return s in g[v]
        return any(w>s and not vis>>w&1 and walk(s,w,vis|(1<<w),left-1) for w in g[v])
    return any(walk(s,s,1<<s,L-1) for s in range(len(g)))

def test(rows,system):
    m=len(rows);t=m//2;total=0;result=[]
    for root in [None,*range(m)]:
        a=system.particular(0 if root is None else 1<<root)
        if a is None:continue
        for x in system.coset(a):
            if not x:continue
            sets=[sum(1<<k for k,v in enumerate(row) if x>>v&1) for row in rows]
            for drop in ([None] if root is None else list(par['bits'](sets[root]))):
                total+=1;s=sets.copy()
                if root is not None:s[root]^=1<<drop
                assert all(z.bit_count() in (0,2) for z in s)
                if all(not (s[i] and s[i+t]) or s[i]==s[i+t] for i in range(t)):
                    result.append([x,root,drop])
    return total,result

def examples():
    reports=[]
    for t,seed in ((5,158),(6,207)):
        m=2*t
        rand=random.Random(seed)
        rows=[rand.sample([(j+h)%m for h in (0,1,3)],3) for j in range(m)]
        # Independent of pseudorandom library changes: literal orders for the two exhibits.
        expected=([[3,0,1],[1,2,4],[5,3,2],[3,6,4],[7,5,4],[5,8,6],[6,9,7],[8,7,0],[9,1,8],[9,2,0]]
            if t==5 else [[3,0,1],[1,2,4],[5,3,2],[3,4,6],[4,7,5],[6,8,5],[7,9,6],[10,7,8],[9,8,11],[0,9,10],[1,11,10],[2,11,0]])
        assert rows==expected
        mat=par['System']([sum(1<<v for v in row) for row in rows],m)
        total,good=test(rows,mat);g=physical(rows)
        from itertools import combinations
        def connected_without(bad):
            i=next(v for v in range(len(g)) if v not in bad);vis={i};q=[i]
            for v in q:
                for w in g[v]-vis-bad:vis.add(w);q.append(w)
            return len(vis)+len(bad)==len(g)
        assert all(connected_without(set(d)) for d in combinations(range(len(g)),2))
        assert all(not short_cycle(g,k) for k in (3,4,5,8)) and short_cycle(g,6) and short_cycle(g,16)
        collisions=[]
        for x,p,b in good:
            masks=[sum(1<<i for i,v in enumerate(row) if x>>v&1) for row in rows]
            if p is not None:masks[p]^=1<<b
            collisions.append(sum(bool(masks[i] and masks[i+t]) for i in range(t)))
        assert total==m and (len(good),collisions)==((2,[2,2]) if t==5 else (0,[]))
        reports.append(dict(n=len(g),rank=len(mat.pivots),routes=total,valid=good,double_uses=collisions))
    return reports

if __name__=='__main__' and '--exhibits' in sys.argv:
    print(json.dumps(examples()))
elif __name__=='__main__':
    for t in map(int,sys.argv[1:]):
        m=2*t;base=[[(j+h)%m for h in (0,1,3)] for j in range(m)]
        A=[sum(1<<v for v in a) for a in base];sys0=par['System'](A,m)
        for seed in range(5000):
            rand=random.Random(seed);rows=[rand.sample(q,3) for q in base]
            tot,res=test(rows,sys0)
            if res:continue
            g=physical(rows)
            assert not short_cycle(g,4)
            if short_cycle(g,8):continue
            assert short_cycle(g,6)
            print(t,seed,tot,rows,flush=True);break
        else:print(t,'no example',flush=True)
