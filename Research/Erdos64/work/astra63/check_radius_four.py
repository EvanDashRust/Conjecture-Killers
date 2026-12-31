"""Verify a complete streamed proof for the radius-four assertion.

Compile check_radius_four.c next to this file, then
   python -B check_radius_four.py ./check_radius_four
An optional second argument selects eccentricity 1, 2, 3 or 4 (default 4).
Use mark to start with just one mark over the full level range.
No cutoffs are accepted as proof. The C program selects the deficient
site, the branches to recurse on and concrete old paths for each refusal.
This verifier constructs the list of all branches from scratch by a
separate bottom-level and plateau enumeration. It checks each refusal by
inspecting edges, distinctness and the exact lengths only. It does not
need to trust the C searches for obstructions or optimal branching.
"""
from functools import lru_cache
from pathlib import Path
from subprocess import Popen, PIPE
import sys

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

mode = sys.argv[2] if len(sys.argv) == 3 else "4"
ecc = 4 if mode == "mark" else int(mode)
assert 1 <= ecc <= 4
power = {4,8,16}
counts = [0,0,0]
nodes = largest = depth = reach = 0

@lru_cache(None)
def bridges(start,end):
    # List both a unique lowest site and a central flat edge at each level.
    rows=[]
    for floor in range(min(start,end),3-ecc,-1):
        left=tuple(range(start,floor-1,-1))
        right=tuple(range(floor+1,end+1))
        for extra in [(),(floor,)]:
            w=left+extra+right
            if len(w)>1:
                rows.append(w)
    rows.sort(key=len)
    assert len(set(map(len,rows)))==len(rows)
    return rows

def verify(f,level,g,d=0):
    global nodes,largest,depth,reach
    n=len(level)
    assert all(0<=h<=3 for h in level)
    nodes+=1;largest=max(largest,n);depth=max(depth,d)
    # A missing proof byte, including truncation during a path, fails.
    x=f.read(1)[0]
    assert x<n and len(g[x])<(2 if level[x]==3 else 3)
    if mode == "mark":
        # Bound the ball used by the parent paths at this chosen x.
        reached = {0}
        for radius in range(n):
            if x in reached:
                break
            reached |= set().union(*(g[w] for w in reached))
        assert x in reached
        reach=max(reach,radius)
    def path(start):
        k=f.read(1)[0]
        q=f.read(k)
        assert q and len(q)==k and q[0]==start and len(set(q))==k
        for a,b in zip(q,q[1:]):
            assert b in g[a]
        return q
    for y in range(n+1):
        if y==x:continue
        new_mark=(y==n)
        end=3 if new_mark else level[y]
        for w in bridges(level[x],end):
            length=len(w)-1
            if not new_mark and length==1 and y in g[x]:continue
            code=f.read(1)[0]
            assert code in (0,1,2)
            counts[code]+=1
            if code==1:
                assert not new_mark
                p=path(x)
                assert p[-1]==y and len(p)-1+length in power
            elif code==2:
                p=path(x)
                assert level[p[-1]]==3
                price=len(p)-1+length
                if not new_mark:
                    q=path(y)
                    assert level[q[-1]]==3 and set(q).isdisjoint(p)
                    price+=len(q)-1
                assert price in (2,6,14)
            else:
                lev=level+(w[1:] if new_mark else w[1:-1])
                graph=[s.copy()for s in g]
                graph.extend(set() for _ in range(len(lev)-n))
                route=[x,*range(n,len(lev))]
                if not new_mark:route.append(y)
                assert len(route)==len(w)
                for a,b in zip(route,route[1:]):
                    assert a!=b and b not in graph[a]
                    graph[a].add(b);graph[b].add(a)
                verify(f,lev,graph,d+1)

def main():
    if len(sys.argv) not in (2,3):
        raise ValueError("supply the compiled proof generator")
    with Popen([str(Path(sys.argv[1]).resolve()),"--trace",mode],stdout=PIPE)as proof:
        try:
            seed = [{i-1,i+1} & set(range(ecc)) for i in range(ecc)]
            if mode == "mark":
                verify(proof.stdout,(3,),[set()])
            else:
                verify(proof.stdout,tuple(range(4-ecc,4)),seed)
            assert proof.stdout.read(1)==b""
        except BaseException:
            proof.kill()
            raise
        assert proof.wait()==0
    assert nodes==counts[0]+1
    print("verified nodes",nodes,"largest order",largest,"deepest recursion",depth)
    print("children, cycle refusals, marked refusals",*counts)
    print("full physical-path verification passed")
    if mode == "mark":
        print("maximum distance to a chosen deficient site",reach)

if __name__=='__main__':
    main()
