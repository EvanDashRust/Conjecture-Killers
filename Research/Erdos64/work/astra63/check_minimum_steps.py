"""Independent small controls for minimum_steps.md. Python 3.10+, no packages."""
from itertools import combinations, product
from random import Random


def coords(positions):
    def walk(S,G):
        if len(S)==len(positions):
            yield dict(zip(positions,S)),G
            return
        j=positions[len(S)]
        for x in range(-j-2,j+3):
            if x in S:
                continue
            gaps=[(j-i+2,abs(x-y)) for i,y in zip(positions,S)]
            H=G|{h-t for h,t in gaps}
            if any(h+t in (4,8) or t>h for h,t in gaps):
                continue
            if any(abs(a-b)<=2 for a,b in combinations(H,2)):
                continue
            yield from walk(S+[x],H)
    yield from walk([0],{0})


def frames(w):
    L=[[i for i,x in enumerate(w) if x in 'B'+s] for s in 'PQ']
    for (P,A),(Q,B) in product(*map(coords,L)):
        if any(abs(a-b)<=2 for a,b in combinations(A|B,2)):
            continue
        r=[(min(i,j),max(i,j),x,y) for i,x in P.items() for j,y in Q.items()]
        for (l,h,x,y),(a,b,z,t) in combinations(r,2):
            if max(l,a)<=min(h,b):
                continue
            H=h-l+b-a+4
            D=abs(x-z)+abs(y-t)
            if H+D in (4,8) or ((x-z)*(y-t)<0 and H<D):
                break
        else:
            yield P,Q,A|B


def tree_check():
    runs=[''.join(w) for d in range(4) for w in product('PQ',repeat=d)]
    words=(['B'+''.join(w) for w in product('PQ',repeat=4)]
           +['B'+w+'B' for w in runs]
           +['B'+u+'X'+v+'B' for u,v in product(runs,repeat=2)])
    z={w:len(p) for w in words if (p:=list(frames(w)))}
    assert z=={'BB':2,'BXB':4}
    print('Tree words',len(words),z,'with gains tested only within the original pairing')


def path(A,u,v,used):
    if u==v:
        yield (u,)
        return
    for x in sorted(A[u]-used):
        for tail in path(A,x,v,used|{x}):
            yield (u,)+tail


def model(chords):
    G=[{(i+1)%14,(i-1)%14} for i in range(14)]
    for u,v in chords:
        assert v not in G[u]
        G[u].add(v)
        G[v].add(u)
    ports=tuple(i for i in range(14) if len(G[i])==2)
    assert len(ports)==4 and max(map(len,G))==3
    for i in range(14):
        for j in G[i]:
            for p in path(G,i,j,{i}):
                assert len(p) not in (4,8)
    for i in range(14):
        for j in range(1,14):
            W={(i+k)%14 for k in range(j)}
            if not W.intersection(ports):
                assert sum(len(G[k]-W) for k in W)>=3
    a,b,c,d=ports
    M={}
    for y,z,t in [(b,c,d),(c,b,d),(d,b,c)]:
        pair=((a,y),(z,t))
        total={}
        for P in path(G,a,y,{a,z,t}):
            for Q in path(G,z,t,{z,*P}):
                assert not set(P).intersection(Q)
                total[len(P)+len(Q)-2]=(P,Q)
        M[pair]=total
    for u,v in combinations(M,2):
        opt=min(set(M[u])|set(M[v]))
        for f in (u,v):
            if opt in M[f]:
                assert any(b-a in (1,2) for a,b in combinations(sorted(M[f]),2))
    print('Port control',ports,[sorted(J) for J in M.values()])
    return M


def is_circuit(edges):
    W={}
    for x,y in edges:
        if x==y or y in W.get(x,()):
            return False
        W.setdefault(x,set()).add(y)
        W.setdefault(y,set()).add(x)
    if not W or any(len(N)!=2 for N in W.values()):
        return False
    todo=[next(iter(W))]
    seen=set(todo)
    for x in todo:
        for y in W[x]-seen:
            todo.append(y)
            seen.add(y)
    return len(seen)==len(W)


def assembly():
    models=[model(L) for L in (
        [(2,7),(3,1),(11,13),(4,8),(9,0)],
        [(3,7),(12,10),(4,2),(8,6),(13,1)]
    )]
    rng=Random(45992)
    count=changes=wrong=circuits=0
    for k in range(2,7):
        for _ in range(50):
            M=[rng.choice(models) for j in range(k)]
            idx=list(range(k))*2
            while any(i==j for i,j in zip(idx,idx[1:]+idx[:1])):
                rng.shuffle(idx)
            pair=[rng.choice([f for f in U if U[f]]) for U in M]
            visits=[]
            for i in range(k):
                q=list(pair[i])
                rng.shuffle(q)
                visits.append(q)
            arcs=[]
            for i in idx:
                a,b=visits[i].pop()
                if rng.randrange(2):
                    a,b=b,a
                arcs.append((14*i+a,14*i+b))
            outside=[(x[1],y[0]) for x,y in zip(arcs,arcs[1:]+arcs[:1])]
            def good(assignment):
                return is_circuit(outside+[(14*i+a,14*i+b)
                   for i,J in enumerate(assignment) for a,b in J])
            assert good(pair)
            naive=[min((f for f in A if A[f]),key=lambda f:min(A[f])) for A in M]
            wrong+=not good(naive)
            order=list(range(k))
            rng.shuffle(order)
            prices=[None]*k
            for i in order:
                U=M[i]
                candidates=[f for f in U if good(pair[:i]+[f]+pair[i+1:])]
                assert len(candidates)==2
                val,f=min((min(U[f]),f) for f in candidates if U[f])
                changes+=f!=pair[i]
                pair[i]=f
                assert good(pair)
                J=next((a,b) for a,b in combinations(sorted(U[f]),2) if b-a in (1,2))
                prices[i]=J
            lengths=set()
            for choice in product(*prices):
                actual=outside.copy()
                for i,(f,z) in enumerate(zip(pair,choice)):
                    for P in M[i][f][z]:
                        actual.extend((14*i+x,14*i+y) for x,y in zip(P,P[1:]))
                assert is_circuit(actual)
                assert len(actual)==len(outside)+sum(choice)
                lengths.add(len(actual))
                circuits+=1
            c=min(lengths)
            j=sum(y-x==1 for x,y in prices)
            pred=set(range(c,c+2*k-j+1,1 if j else 2))
            assert lengths==pred
            assert len({x//(x&-x) for x in lengths})>=k
            count+=1
    assert wrong and changes
    print('Double-visit assemblies',count,'actual cycles',circuits)
    print('Sequentially changed pairings',changes,'split by independent minima',wrong)


if __name__=='__main__':
    assert __debug__
    tree_check()
    assembly()
    print('PASS. The assemblies check lifting and may have dyadics.')
