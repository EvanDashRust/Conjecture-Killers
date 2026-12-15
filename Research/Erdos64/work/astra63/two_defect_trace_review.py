"""Independent physical skeleton enumeration for the marked three-port induction."""
from functools import cache
from itertools import permutations, product, combinations
from pathlib import Path
from collections import Counter
import json
import argparse


@cache
def physical(slots, edges):
    terminals=(0,1,2)
    inside,outer=set(),set()
    for picks in product(range(-1,6),repeat=len(slots)):
        base=[]
        for j,(slot,typ) in enumerate(zip(slots,picks)):
            if typ<0:
                continue
            spare=slot[typ//2]
            a,b=[v for v in slot if v!=spare]
            private=4+2*j
            p=[a,private,spare,private+1,b] if typ%2 else [a,private,b]
            base+=list(zip(p,p[1:]))
        for num in range(len(edges)+1):
            for direct in combinations(edges,num):
                g={}
                for a,b in base+list(direct):
                    g.setdefault(a,set()).add(b)
                    g.setdefault(b,set()).add(a)
                if not g or any(len(r)>2 for r in g.values()):
                    continue
                seen={min(g)}
                for _ in g:
                    seen |=set.union(*(g[u] for u in seen))
                if len(seen)!=len(g):
                    continue
                ends=sorted(v for v,r in g.items() if len(r)==1)
                trace=(num,tuple((j,t) for j,t in enumerate(picks) if t>=0))
                if not ends:
                    inside.add(trace)
                elif len(ends)==2 and ends[1] in terminals:
                    k=3-sum(ends)
                    outer.add((2*k+int(k in g),)+trace)
    return inside,outer


def check_traces():
    import separator3_language as lib
    outside=(0,1,2)
    faces=((1,2,3),(0,2,3),(0,1,3))
    families=[((outside,outside),())]
    for n in range(4):
        for mask in range(8):
            E=tuple((i,3) for i in range(3) if mask>>i&1)
            families.append((faces[:n],E))
    for mask in range(8):
        E=tuple(e for i,e in enumerate(combinations(outside,2)) if mask>>i&1)
        families.append(((outside,),E))
    for slots,E in families:
        true=physical(slots,E)
        claimed=lib.templates(slots,E)
        assert true == (set(claimed[0]),set(claimed[1])), (slots,E)
    print("all physical itinerary families match:",len(families))


def lower_example():
    from partial3_sharp import short_cycles, replay_width
    z=json.loads(Path("partial3_two_defect_16.json").read_text())
    g={i:set() for i in range(z["vertices"])}
    for u,v in z["edges"]:
        assert u!=v and v not in g[u]
        g[u].add(v)
        g[v].add(u)
    assert min(map(len,g.values()))==2
    assert {i for i,r in g.items() if len(r)==2}==set(z["terminals"])
    order=(0,10,11,13,14,15,16,17,12,19,21,22,23,9,18,20,25,27,28,29,30,31,26,32,
           33,35,36,37,8,34,24,39,41,42,43,44,45,40,46,47,49,50,51,48,1,38,7,
           53,55,56,57,58,59,60,61,63,64,65,62,6,52,54,66,67,68,69,70,71,3,72,
           73,75,76,77,4,74,5,79,81,82,83,84,85,80,78,87,89,90,91,2,86,88,93,
           95,96,97,98,99,94,101,103,102,92,100,104,105)
    replay_width(g,order)
    s,t=z["terminals"]
    distance={s:0}
    front={s}
    while front:
        d=distance[next(iter(front))]
        front=set.union(*(g[u] for u in front))-distance.keys()
        distance.update((w,d+1) for w in front)
    assert len(distance)==len(g) and distance[t]==z["distance"]
    for k in (4,8,16):
        assert not short_cycles(g,k)
    q=z["dyadic_witnesses"]["32"]
    assert len(set(q))==len(q)==32 and all(v in g[q[i-1]] for i,v in enumerate(q))
    print("lower control degree counts",dict(Counter(map(len,g.values()))),
          "width-three elimination checked, terminal distance",distance[t],
          "C4/C8/C16 absent by paired half-paths; C32 checked")


BOUND=(1<<33)-1
POWERS=(4,8,16,32)
BAD=sum(1<<n for n in POWERS)


@cache
def convolve(a,b):
    ans=0
    while a:
        x=a&-a
        ans|=b<<(x.bit_length()-1)
        a-=x
    return ans&BOUND


def label(s,p):
    d,m=s
    return tuple(d[i] for i in p),tuple(m[2*i+j] for i in p for j in (0,1))


def canonical(s):
    return min(label(s,p) for p in permutations(range(3)))


def assignments(slots,E,ordinary,variable):
    # Early rejections use independent child paths on common sites; these two
    # paths have different private spare ports on different tetrahedral faces.
    def prices(s,p,a,b):
        i=next(j for j,v in enumerate(p) if v not in (a,b))
        return s[1][2*i]|s[1][2*i+1]
    opts=[]
    for i,slot in enumerate(slots):
        if variable and i==0:
            opts.append((None,))
        else:
            opts.append([s for s in ordinary if not any(a in slot and b in slot and
                         (prices(s,slot,a,b)<<1)&BAD for a,b in E)])
    def visit(ss):
        i=len(ss)
        if i==len(slots):
            yield ss
            return
        for state in opts[i]:
            skip=False
            for j,old in enumerate(ss):
                shared=sorted(set(slots[j])&set(slots[i]))
                if old and state and len(shared)==2:
                    a=prices(old,slots[j],*shared)
                    b=prices(state,slots[i],*shared)
                    if convolve(a,b)&BAD:
                        skip=True
                        break
            if not skip:
                yield from visit(ss+(state,))
    yield from visit(())


def build_operator(slots,E,states,variable):
    d=[sum(v in pair for pair in E) for v in range(4)]
    fixed={}
    for child,(slot,state) in enumerate(zip(slots,states)):
        if state is not None:
            for m,site in enumerate(slot):
                d[site]+=state[0][m]
            for k,menu in enumerate(state[1]):
                fixed[child,k]=menu
    def evaluate(count,trace):
        contributions=1<<count
        hole=6
        for child,k in trace:
            if (child,k) in fixed:
                contributions=convolve(contributions,fixed[child,k])
            else:
                assert variable and child==0
                hole=k
        return hole,contributions
    cycles,paths=physical(slots,E)
    ban=[0]*6
    for length,trace in cycles:
        j,m=evaluate(length,trace)
        if j==6:
            if m&BAD:
                return None
        else:
            for k in range(33):
                if (m<<k)&BAD:
                    ban[j]|=1<<k
    mat=[[0]*7 for _ in range(6)]
    for i,length,trace in paths:
        j,m=evaluate(length,trace)
        mat[i][j]|=m
    return tuple(d),tuple(ban),tuple(tuple(row) for row in mat)


def export(path):
    normal=[(tuple(d),tuple(m)) for d,m in json.loads(Path("separator3_states16.json").read_text())]
    ordinary={label(s,p) for s in normal for p in permutations(range(3))}
    seeds=set(normal)
    matrices=set()
    outer=(0,1,2)
    faces=((1,2,3),(0,2,3),(0,1,3))
    for parallel,sz in [(True,2)]+[(False,n) for n in range(4)]:
        slots=(outer,outer) if parallel else faces[:sz]
        for flags in range(1 if parallel else 8):
            E=tuple((v,3) for v in range(3) if flags>>v&1)
            for marked in ([True] if parallel else [False,True] if sz else [False]):
                for ss in assignments(slots,E,ordinary,marked):
                    op=build_operator(slots,E,ss,marked)
                    if op is None:
                        continue
                    d,ban,M=op
                    if marked:
                        matrices.add((int(parallel),)+d+ban+sum(M,()))
                    elif d[3]>=2:
                        seeds.add(canonical((tuple(min(3,n) for n in d[:3]),
                                             tuple(row[6] for row in M))))
    print("physical marked transfers and seeds:",len(matrices),len(seeds))
    assert (len(matrices),len(seeds))==(224,61)
    lines=["S "+" ".join(map(str,d+m)) for d,m in sorted(seeds)]
    lines+=["M "+" ".join(map(str,row)) for row in sorted(matrices)]
    path.write_text("\n".join(lines)+"\n",encoding="ascii")


if __name__=="__main__":
    check_traces()
    lower_example()
    p=argparse.ArgumentParser()
    p.add_argument("--operators",type=Path)
    args=p.parse_args()
    if args.operators:
        export(args.operators)
