"""Physical five-site reconstruction and size-grammar audit at 4,8,16."""
from collections import defaultdict, Counter
from functools import cache
from graphlib import TopologicalSorter
from itertools import combinations, permutations, product
from width3_physical_audit import (canonical, profile, identify, add_edges, dirty,
                                   relabel, step)

ALL = tuple(range(5))
PAIRS = tuple(combinations(ALL,2))
FACES = tuple(combinations(ALL,3))
FULL = frozenset(PAIRS)


@cache
def scaffolds(root):
    # Enumerate the multiset of child faces first. Bare edges not covered
    # by it or by the parent boundary become compulsory; enumerate the rest.
    limited = 2 if root else 3
    allowed_faces = FACES if root else FACES[1:]
    inherited = frozenset([(0,1)]) if root else frozenset(combinations(range(3),2))
    perms = [p for p in permutations(ALL) if set(p[:limited])==set(range(limited))]
    found = set()
    def faces(i, chosen, incidences):
        if i < len(allowed_faces):
            f = allowed_faces[i]
            costs=incidences.copy()
            for copies in range(3):
                if any(costs[x]>2 for x in range(limited)):
                    break
                faces(i+1, chosen+(f,)*copies, costs)
                costs=costs.copy()
                for x in f:
                    costs[x]+=1
            return
        counts=Counter(chosen)
        edges={f:frozenset(combinations(f,2)) for f in counts}
        covered=inherited.union(*(edges.values()))
        must=FULL-covered
        opts=tuple(sorted(covered-inherited))
        for n in range(len(opts)+1):
            for extra in combinations(opts,n):
                bare=must.union(extra)
                if any(len(bare & edges[f]) > 2-count for f,count in counts.items()):
                    continue
                minima=[incidences[v]+sum(v in edge for edge in bare) for v in ALL]
                if any(not 1<=minima[v]<=2 for v in range(limited)):
                    continue
                if any(minima[v]+sum(v in f and count==1 for f,count in counts.items())<3
                       for v in ALL[limited:]):
                    continue
                if dirty(add_edges((0,)*5,bare),5):
                    continue
                def image(p):
                    order=lambda q: tuple(sorted(p[x] for x in q))
                    return tuple(sorted(map(order,bare))),tuple(sorted(map(order,chosen)))
                found.add(min(image(p) for p in perms))
    faces(0,(),[0]*5)
    return sorted(found)


def five(reps, root=False, record=None):
    limited = 2 if root else 3
    oriented={}
    for key,g in reps.items():
        for p in permutations(range(3)):
            oriented.setdefault(tuple(key[i] for i in p),relabel(g,p))
    output={}
    for bare,faces in scaffolds(root):
        start=add_edges((0,)*5,bare)
        counts=Counter(faces)
        choices={}
        for f in counts:
            barred={x for pair in bare if set(pair)<=set(f) for x in pair}
            choices[f]=[]
            for key,g in oriented.items():
                if any(key[i][0]==2 and (v in barred or counts[f]==2)
                       for i,v in enumerate(f)):
                    continue
                if dirty(identify(start,g,f),5):
                    continue
                choices[f].append((key,g))
            choices[f].sort()
        faces=tuple(sorted(faces,key=lambda f:(len(choices[f]),f)))
        def assign(g,i,body,minimum=0):
            if i==len(faces):
                if any(g[v].bit_count()<3 for v in ALL[limited:]):
                    return
                if root:
                    if g[0].bit_count()==g[1].bit_count()==2:
                        raise AssertionError(("clean five-site root",g))
                    return
                key,rep=canonical(g)
                if record is not None:
                    record(key,2,body,rep)
                if key not in output or len(rep)<len(output[key]):
                    output[key]=rep
                return
            f=faces[i]
            for a in range(minimum,len(choices[f])):
                key,piece=choices[f][a]
                if any(v<limited and g[v].bit_count()+key[j][0]>2 for j,v in enumerate(f)):
                    continue
                sewn=identify(g,piece,f)
                if not dirty(sewn,5):
                    nxt=a if i+1<len(faces) and faces[i+1]==f else 0
                    assign(sewn,i+1,body+(tuple(sorted(key)),),nxt)
        assign(start,0,())
    return output


def main():
    print("unlabelled five-site shapes",len(scaffolds(False)),len(scaffolds(True)),flush=True)
    assert (len(scaffolds(False)),len(scaffolds(True)))==(52,55)
    reps={}
    while True:
        new=step(reps)
        for key,rep in five(reps).items():
            if key not in new or len(rep)<len(new[key]):
                new[key]=rep
        print("states",len(new),flush=True)
        if new.keys()==reps.keys():
            break
        assert reps.keys()<=new.keys()
        reps=new
    assert len(reps)==30
    print("root-4",step(reps,True),"checking root-5",flush=True)
    five(reps,True)
    productions=defaultdict(set)
    def record(key,added,body,rep):
        productions[key].add((added,tuple(sorted(body))))
    step(reps,record=record)
    five(reps,record=record)
    depends={key:{a for _,body in options for a in body} for key,options in productions.items()}
    orders={}
    for key in TopologicalSorter(depends).static_order():
        orders[key]={added+sum(sizes) for added,body in productions[key]
                     for sizes in product(*(orders[a] for a in body))}
    maximum=max(max(orders[k]) for k in orders)
    assert maximum==15
    assert {next(iter(s)) for s in orders.values()}=={1,2,3,4,5,6,7,8,12,13,14,15}
    assert all(orders[k]=={len(reps[k])-3} for k in orders)
    assert sum(map(len,productions.values()))==50
    assert all(tuple(z[0] for z in k)==(1,1,1) for k in orders if orders[k]=={15})
    print("production DAG", len(orders), "distinct canonical productions",
          sum(map(len,productions.values())), "max interior order", maximum,flush=True)
    for key in sorted(orders,key=lambda k:(max(orders[k]),k)):
        print(tuple(x[0] for x in key), sorted(orders[key]))


if __name__=="__main__":
    main()
