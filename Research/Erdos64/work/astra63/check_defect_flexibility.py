"""Synthetic controls for the two-defect mixed tests. No instance is
asserted to avoid every dyadic. The ground truth uses only vertex sums.
"""
from itertools import combinations
from collections import Counter


def triangle_graph(base,internal):
    k=1+max(max(e) for e in base)
    edges=[(v,3*(v//3)+(v+1)%3) for v in range(3*k)]
    slots=[3*u for u in range(k)]
    for u,v in base:
        edges.append((slots[u],slots[v]))
        slots[u]+=1
        slots[v]+=1
    assert all(x==3*i+3 for i,x in enumerate(slots))
    edges.pop(0 if internal else 3*k)
    return edges


def literal(edges,nb):
    # Every nonnegative integer choice of twice the edge weights.
    rem=[4]*len(nb)
    left=list(map(len,nb))
    trial=[]
    record=[set() for _ in edges]
    def dfs(i):
        if i==len(edges):
            assert not any(rem)
            for j,val in enumerate(trial):
                record[j].add(val)
            return 1
        u,v=edges[i]
        left[u]-=1
        left[v]-=1
        count=0
        for x in range(max(0,rem[u]-2*left[u],rem[v]-2*left[v]),
                       min(2,rem[u],rem[v])+1):
            rem[u]-=x
            rem[v]-=x
            trial.append(x)
            count+=dfs(i+1)
            trial.pop()
            rem[u]+=x
            rem[v]+=x
        left[u]+=1
        left[v]+=1
        return count
    return dfs(0),record


def verify(tag,edges):
    n=1+max(max(e) for e in edges)
    V=set(range(n))
    nb=[set() for _ in V]
    for u,v in edges:
        assert u!=v and v not in nb[u]
        nb[u].add(v)
        nb[v].add(u)
    D={x for x in V if len(nb[x])==2}
    assert len(D)==2 and min(map(len,nb))==2
    s,t=sorted(D)
    assert t not in nb[s]
    assert all(len(nb[v])==3 for v in nb[s]|nb[t])
    assert max(len(nb[u]&nb[v]) for u,v in combinations(V,2))<=1
    masks=[sum(1<<v for v in N) for N in nb]
    full=(1<<n)-1
    for m in range(1,full):
        size=m.bit_count()
        bits=m
        l1=l2=l3=0
        deficit=0
        while bits:
            j=bits&-bits
            bits-=j
            N=masks[j.bit_length()-1]
            l3|=l2&N
            l2|=l1&N
            l1|=N
            deficit+=max(0,3-(m&N).bit_count())
        assert deficit>=3
        outside=full^m
        score=(outside&l2).bit_count()+(outside&l3).bit_count()
        cap=2*size-(2 if size==1 else 3 if size<=4 else 4)
        assert score<=cap
        if score==cap and 2<=size<=4:
            for u,v in combinations([i for i in V if m>>i&1],2):
                assert masks[u]&masks[v]&outside
    # In rare ties for two to four sites, T must include all shared
    # neighbors since only they have positive incidence charge.
    forced={}
    J=V-D
    for u,v in edges:
        if {u,v}&D:
            forced[u,v]=2
    if nb[s]&nb[t]:
        x,=nb[s]&nb[t]
        z,=nb[x]-D
        assert len(nb[z])==3
        J-={x,z}
        for u,v in edges:
            if {u,v}=={x,z}: forced[u,v]=0
            elif z in (u,v): forced[u,v]=2
    def walk(part,edge):
        start=min(part)
        col={start:0}
        stack=[start]
        odd=False
        while stack:
            u=stack.pop()
            for v in nb[u]&part:
                if set(edge)=={u,v}:continue
                if v not in col:
                    col[v]=1-col[u]
                    stack.append(v)
                elif col[v]==col[u]:odd=True
        return len(col)==len(part),odd
    assert walk(J,())[0]
    choices=[{forced[e]} if e in forced else {0,2} for e in edges]
    bridges=0
    for i,(u,v) in enumerate(edges):
        if (u,v) in forced:continue
        assert {u,v}<=J
        linked,odd=walk(J,(u,v))
        if linked:
            # Direct check replaces the order and nonbipartiteness proof.
            assert odd
            choices[i].add(1)
        else:
            bridges+=1
    for k in range(1,5):
        for seq in combinations(V,k):
            S=set(seq)
            loss={u:len(nb[u]-S)-2 for u in V-S}
            base=2*k+sum(min(0,x) for x in loss.values())
            for i,(u,v) in enumerate(edges):
                if (u,v) in forced:continue
                if {u,v}<=S and base==1:
                    assert nb[u]&nb[v]
                    choices[i].discard(2)
                if not {u,v}&S and base+max(0,loss[u])+max(0,loss[v])==1:
                    assert len(nb[u])==len(nb[v])==3
                    assert (nb[u]&nb[v]) or any(len({u,v,a,b,c})==5
                        for a in nb[u] for b in nb[v] for c in nb[a]&nb[b])
                    choices[i].discard(0)
    count,real=literal(edges,nb)
    assert choices==real and all(len(v)>=2 for i,v in enumerate(real)
                                 if edges[i] not in forced)
    data=Counter(''.join(str(x) for x in sorted(c)) for c in real)
    print(tag,n,count,bridges,sorted(data.items()))


if __name__=="__main__":
    for name,base in [('K4',list(combinations(range(4),2))),
                      ('K33',[(u,v) for u in range(3) for v in range(3,6)]),
                      ('prism',[(u,v) for u,v in combinations(range(6),2)
                                if u//3==v//3 or v==u+3])]:
        for mode in (False,True):
            verify(name+('-inner' if mode else '-outer'),triangle_graph(base,mode))
    verify("separated",[(0,1),(0,2),(1,2),(3,4),(4,5),(5,3),(0,3),
                        (1,6),(4,6),(2,7),(5,7)])
