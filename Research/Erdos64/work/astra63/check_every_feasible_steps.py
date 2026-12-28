"""Small independent checks for every_feasible_steps.md. Python 3.10+."""
from itertools import combinations, permutations, product
from collections import Counter


def coords(I):
    def rec(seq, gains):
        if len(seq)==len(I):
            yield dict(zip(I,seq)),gains
            return
        j=I[len(seq)]
        for y in range(-2-j,3+j):
            if y in seq:
                continue
            rows=[(j-i+2,abs(y-x)) for i,x in zip(I,seq)]
            if any(d>h or h+d in (4,8) for h,d in rows):
                continue
            new=gains|{h-d for h,d in rows}
            if any(abs(a-b)<=2 for a,b in combinations(new,2)):
                continue
            yield from rec(seq+[y],new)
    yield from rec([0],{0})


def tree_frames(word):
    places=[[i for i,c in enumerate(word) if c in ('B',rail)] for rail in 'PQ']
    for (P,X),(Q,Y) in product(*map(coords,places)):
        if any(abs(a-b)<=2 for a,b in combinations(X|Y,2)):
            continue
        R=[(min(i,j),max(i,j),x,y) for i,x in P.items() for j,y in Q.items()]
        for (a,b,x,y),(c,d,z,w) in combinations(R,2):
            if max(a,c)<=min(b,d):
                continue
            perimeter=(b-a+2)+(d-c+2)+abs(z-x)+abs(w-y)
            if perimeter in (4,8):
                break
            # No orientation inequality at all.
        else:
            yield P,Q


def tree_check():
    arms=[''.join(w) for n in range(4) for w in product('PQ',repeat=n)]
    W=(['B'+''.join(w) for w in product('PQ',repeat=4)]
       +['B'+a+'B' for a in arms]
       +['B'+a+'X'+b+'B' for a,b in product(arms,repeat=2)])
    good={w:len(L) for w in W if (L:=list(tree_frames(w)))}
    assert good=={w:4 for w in ['BB','BXB','BXPB','BXQB','BPXB','BQXB']}
    for P,Q in tree_frames('BPXB'):
        assert abs(P[1])==3 and 3*P[3]==2*P[1] and abs(Q[3])==5
    assert not list(tree_frames('BPQP'))
    print(len(W),'tree words, survivors',good)


def N(k,i):
    return (k,i)


def rail(k,i,j):
    step=1 if i<=j else -1
    return [N(k,t) for t in range(i,j+step,step)]


def edge(a,b):
    assert a!=b
    return frozenset((a,b))


def links(P):
    return {edge(a,b) for a,b in zip(P,P[1:])}


u,v='u','v'


def patch(p,q,e,f):
    P=rail(0,min(p,0),max(p+3,3))
    Q=rail(1,min(q,0),max(q+3,3))
    E=links(P)|links(Q)|links([N(0,0),u,N(1,0)])|links([N(0,3),v,N(1,3)])|{edge(u,v)}
    direct=set(zip([1,2],[q,q+3][::e]))|set(zip([p,p+3][::f],[1,2]))
    if (len({i for i,j in direct})<len(direct) or
        len({j for i,j in direct})<len(direct) or
        any(i in (0,3) or j in (0,3) for i,j in direct)):
        return None
    E|={edge(N(0,i),N(1,j)) for i,j in direct}
    return E,P,Q,direct


def segment(E,P,Q,A,B):
    assert (A[0],A[-1])==(P[0],P[-1])
    assert (B[0],B[-1])==(Q[0],Q[-1])
    assert len(A)+len(B)==len(set(A+B))
    assert set(A+B)<=set(P+Q+[u,v])
    assert links(A)|links(B)<=E
    return len(A)+len(B)-len(P)-len(Q)


def patch_tests():
    cases=Counter()
    # Includes actual longer gaps as well as small ones.
    for p,q,e,f in product((4,5,6,8,13,25,41),(-41,-18,-6,-4),(-1,1),(-1,1)):
        E,P,Q,D=patch(p,q,e,f)
        i=next(b for a,b in D if a==p+3)
        j=next(a for a,b in D if b==q)
        A=[N(0,0),u]+rail(1,0,i)+[N(0,p+3)]
        B=[N(1,q)]+rail(0,j,3)+[v,N(1,3)]
        assert segment(E,P,Q,A,B)<=-4
        cases['opposite signs']+=1
    for p,q,e in product(range(4,19),range(4,17),(-1,1)):
        E,P,Q,D=patch(p,q,e,1)
        j=next(a for a,b in D if b==q+3)
        A=[N(0,0),u,v,N(1,3),N(1,2),N(0,p+3)]
        B=[N(1,0),N(1,1)]+rail(0,p,j)+[N(1,q+3)]
        assert segment(E,P,Q,A,B)<0
        cases['increasing direct']+=1
    for p,q,e,f in product(range(-4,5),range(-4,5),(-1,1),(-1,1)):
        W=patch(p,q,e,f)
        if W is None or min(abs(p),abs(q))>=4:
            continue
        E,P,Q,D=W
        if (1,2) in D or (2,1) in D:
            A=rail(0,1,3)+[v,u]+rail(1,0,2)
            if (1,2) not in D:
                A=[(1-a,b) if isinstance(t,tuple) else t for t in A
                   for a,b in ([t] if isinstance(t,tuple) else [(0,0)])]
            assert len(set(A))==8 and links(A+[A[0]])<=E
            cases['diagonal overlap']+=1
            continue
        if (1,1) not in D:
            D={(3-a,3-b) for a,b in D}
        assert (1,1) in D
        x=next(a for a,b in D if b==2)
        y=next(b for a,b in D if a==2)
        if x!=y:
            assert abs(x-2)+abs(y-2)+2==8
            cases['mixed overlap']+=1
        elif x==4:
            E,P,Q,D=patch(1,1,1,1)
            A=rail(0,0,1)+rail(1,1,2)+[N(0,4)]
            B=[N(1,0),u,v]+rail(0,3,2)+[N(1,4)]
            assert segment(E,P,Q,A,B)==1
            cases['positive overlap']+=1
        else:
            assert x==y==-2
            # Gap-three contact after either flip. -2 was already occupied.
            assert (set([1-3,1+3])-{a for a,b in D})=={4}
            assert (set([1-3,1+3])-{b for a,b in D})=={4}
            assert violation([2,4,-2,-1])
            cases['negative overlap']+=1
    print('Local physical checks',dict(sorted(cases.items())))


def violation(Y):
    a,b,c,d=Y
    return min(b,c)<min(a,d) and max(b,c)>max(a,d)


def direct_test():
    A=[p for p in permutations(range(1,5)) if violation(p)]
    assert A==[(2,1,4,3),(2,4,1,3),(3,1,4,2),(3,4,1,2)]
    for p in A:
        E={edge(N(0,i),N(1,j)) for i,j in enumerate(p,1)}
        P,Q=rail(0,1,4),rail(1,1,4)
        x,y=(p[0],p[3])
        i,j=(p.index(1)+1,p.index(4)+1)
        a=[P[0]]+rail(1,x,y)+[P[-1]]
        b=[Q[0]]+rail(0,i,j)+[Q[-1]]
        assert segment(E|links(P)|links(Q),P,Q,a,b)==0
    # Permutations without a consecutive pair and also without either
    # middle-extremes pattern cannot occur. Build by recursive extension.
    total=0
    def extend(seq,free):
        nonlocal total
        total+=1
        assert free
        for k in free:
            if seq and abs(k-seq[-1])==1:
                continue
            if any(violation((a,b,c,k)) for a,b,c in combinations(seq,3)):
                continue
            extend(seq+[k],free-{k})
    for n in range(2,10):
        extend([],set(range(n)))
    print('Four direct patterns',len(A),'direct prefixes through 9',total)


def roll_test():
    count=Counter()
    for a,b in product(range(4,14), repeat=2):
        for c,d in product(range(-9,a-3),range(-9,b-3)):
            if {c,c+3}&{0,3} or {d,d+3}&{0,3}:
                continue
            # Simulate the actual rail occupants after three flips.
            P={i:N(0,i) for i in range(min(c,0),a+4)}
            Q={i:N(1,i) for i in range(min(d,0),b+4)}
            E=links(list(P.values()))|links(list(Q.values()))
            E|={edge(P[0],u),edge(Q[0],u),edge(P[3],v),edge(Q[3],v),edge(u,v)}
            D=[(1,b+3),(2,b),(a,b+1),(a+3,b+2),(a+1,d+3),(a+2,d)]
            E|={edge(P[i],Q[j]) for i,j in D}
            P[1],P[2]=u,v
            Q[b+1],Q[b+2]=N(0,2),N(0,1)
            P[a+1],P[a+2]=N(1,b+1),N(1,b+2)
            assert links(list(P.values()))|links(list(Q.values()))<=E
            assert edge(P[0],Q[b+2]) in E and edge(P[3],Q[b+1]) in E
            # The final two middle sites reach P at c and c+3. At
            # least one witness survives even when other intervals overlap.
            z,j=(c,d+1) if c<0 else (c+3,d+2)
            assert P[z]==N(0,z) and Q[j]==N(1,j)
            D.append((z,j))
            F=dict(D)
            positions=(z,1,a+2,a+3) if z<0 else (2,z,a,a+1)
            assert tuple(sorted(positions))==positions and len(set(positions))==4
            assert violation([F[t] for t in positions])
            count[(abs(c)<4,abs(d)<4)]+=1
    print('Three flips by interval overlap',dict(sorted(count.items())))


if __name__=='__main__':
    assert __debug__
    tree_check()
    patch_tests()
    direct_test()
    roll_test()
    print('PASS. No use of a minimum across both matchings.')
