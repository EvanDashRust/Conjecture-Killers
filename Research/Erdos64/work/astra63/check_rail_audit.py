"""Adversarial finite controls for the matched-rail interface, Python 3.10+.

No cut, asymptotic estimate or order comparison is proved here. Use positive
integer edge prices as lengths of private subdivisions. Diagnostics do not
assume the small graphs avoid powers.
"""
from itertools import product, combinations
from collections import Counter
from random import Random

assert __debug__

def check_cycle(edges):
    G={}
    used=set()
    for a,b,w in edges:
        assert a!=b and w>0 and frozenset((a,b)) not in used
        used.add(frozenset((a,b)))
        G.setdefault(a,[]).append(b)
        G.setdefault(b,[]).append(a)
    assert all(len(v)==2 for v in G.values())
    root=next(iter(G))
    reached={root}
    todo=[root]
    for x in todo:
        for y in G[x]:
            if y not in reached:
                reached.add(y);todo.append(y)
    assert len(reached)==len(G)
    return sum(w for a,b,w in edges)

def gluing(n):
    """Independent of any pricing theorem. Model each local two-flow by
    internally private physical paths, and test the graph of the union.
    Choices 0,1,2 mean singleton, straight or swapped. All J gaps can be
    zero or positive, including those adjoining the guards."""
    count=Counter()
    for types in product(range(3),repeat=n):
        for gaps in product((0,1),repeat=n+1):
            edges=[];serial=0
            def edge(a,b,w):
                nonlocal serial
                if a==b:
                    assert w==0
                    return
                serial+=1;z=('p',serial)
                assert w>=2
                edges.extend([(a,z,1),(z,b,w-1)])
            rowa=('a',0);rowj=('j',0)
            j=0
            cost=0
            for i,t in enumerate(types,1):
                u=('a',2*i-1);v=('a',2*i)
                edge(rowa,u,3);cost+=3
                edge(rowj,('j',j+gaps[i-1]),4*gaps[i-1]);cost+=4*gaps[i-1]
                j+=gaps[i-1]
                left=('j',j)
                j+=int(t!=0)
                right=('j',j)
                # Locally assigned pair of paths. They are not assumed
                # to be the two unrestricted maxima.
                f,g=5+i,7+2*i
                if t==0:
                    edge(u,v,f);cost+=f
                elif t==1:
                    edge(u,v,f);edge(left,right,g);cost+=f+g
                else:
                    edge(u,right,f);edge(left,v,g);cost+=f+g
                rowa,rowj=v,right
            ar=('a',2*n+1)
            edge(rowa,ar,4);cost+=4
            jr=('j',j+gaps[-1])
            edge(rowj,jr,5*gaps[-1]);cost+=5*gaps[-1]
            # Close at the two guard pairs. A singleton costs no J edge.
            # A and J contacts of the two guards may lie on the
            # joining boundary itself or farther within their windows.
            # Include positive pieces of a guard's own J interval,
            # even if the J segment between the two guards is a point.
            ia=int(types[0]!=0)
            ij=int(types[-1]!=1)
            ja=int(types[-1]==2)
            jj=int(types[0]!=2)
            active=0
            for side,A,J,dx,dy,toll in [('L',('a',0),('j',0),ia,ij,5),('R',ar,jr,ja,jj,8)]:
                f=('capA',side) if dx else A
                z=('capJ',side) if dy else J
                edge(A,f,dx*6);edge(J,z,dy*7);edge(f,z,toll)
                active+=dx*6+dy*7+toll
            assert check_cycle(edges)==cost+active
            # The coordinate difference includes the straight cost w_i
            # of the entire left guard. It is subtracted exactly once.
            wi=18
            straight=sum(4+int(t!=0)*4 for t in types)
            bridge=3*n+4+sum(4*x for x in gaps[:-1])+5*gaps[-1]
            changes=sum((5+i)-4+((7+2*i)-4 if t else 0) for i,t in enumerate(types,1))
            assert wi+straight+bridge-wi+active+changes==cost+active
            count[int(jr==('j',0)),int(sum(t==2 for t in types)%2)]+=1
    return count

def rank_bound():
    """Enumerate all relative orders of two extra contacts against m
    ordered selected rungs. Use extremal placements with I stride 2H+1.
    The ordinary inversion inequality forces the following stronger bound."""
    total=0
    for H in range(1,7):
        for m in range(1,13):
            I=[(2*H+1)*(k+1) for k in range(m)]
            J=[2*k+2 for k in range(m)]
            for i,j in product(range(m+1),repeat=2):
                if i==j:continue
                if i<j:
                    x=I[i]-1;y=J[j-1]+1
                    inverted=range(i,j)
                else:
                    x=I[i-1]+1;y=J[j]-1
                    inverted=range(j,i)
                t=max([1]+[abs(x-I[k])+abs(y-J[k])-H for k in inverted])
                assert t>=abs(i-j)
                total+=1
    return total

def hull_lists(n):
    """One target bin of four atoms, each source incident to an arbitrary
    subset of them. Enforce reversal at every separated double witness
    while generating the lists. Vertices are entire atoms."""
    def rows(row,now,later):
        if len(row)==n:yield row;return
        yield from rows(row+[0],later,later)
        for m in range(1,1<<(now+1)):
            smallest=(m&-m).bit_length()-1
            yield from rows(row+[m],later,min(later,smallest))
    for row in rows([],3,3):
        occupied=[i for i,a in enumerate(row) if a]
        pairs=[(i,j) for i,j in combinations(occupied,2)
               if j-i>1 and (row[i]|row[j]).bit_count()>=2]
        Y=set();blocked=0
        for sign in [1,-1]:
            choices=[j if sign==1 else i for i,j in pairs]
            stop=(min(choices) if sign==1 else max(choices)) if choices else None
            if stop is not None:Y.add(stop)
            S=[i for i in occupied if stop is None or sign*i<sign*stop]
            if not S:continue
            if max(S)-min(S)<=3:Y.update(S)
            else:
                labels={row[i] for i in S}
                assert len(labels)==1 and next(iter(labels)).bit_count()==1
                blocked|=next(iter(labels))
        survivors=[i for i in occupied if i not in Y and row[i]&~blocked]
        for x in survivors:
            assert any(j<x for i,j in pairs)
            assert any(i>x for i,j in pairs)
        yield (pairs,survivors)

def hull_interactions(n):
    # Group equivalent records by earliest ending and latest starting
    # reversed pairs. A violation between the two destination bins must
    # give the forbidden 16,25,38,47 pattern.
    profiles=set()
    tests=0;rows=0
    for pairs,S in hull_lists(n):
        rows+=1
        if S:
            profiles.add((min(j for i,j in pairs),max(i for i,j in pairs),min(S),max(S)))
    for a,b in product(profiles,repeat=2):
        if a[2]<=b[3]:
            assert a[0]<b[1]
            tests+=1
        if a[0]>=b[1]:assert b[3]<a[2]
    assert profiles and tests
    return rows,len(profiles),tests

def four_reversal():
    e=[(1,6,1),(2,5,1),(3,8,1),(4,7,1)]
    rail=[(2,3,9),(4,5,9),(6,7,9),(8,1,9)]
    assert check_cycle(rail+e)==40
    # The formal P-closing edge can be inside any one of these retained
    # gaps, not in the gaps removed in the reversal.
    return len(rail)

def stub_trial(n,secondary,alternative,seed):
    """Inspect complete edge choices in physical center intervals. Pole
    collapse is used only to recognize promising degree assignments."""
    clients=tuple(x for i in range(n-1) for x in (i,i+1))
    m=len(clients)
    assert len(alternative)==m
    assert all(x!=y for x,y in zip(clients,alternative))
    assert not ({0,n-1}&secondary)
    assert all(x not in secondary or y not in secondary for x,y in zip(clients,alternative))
    rng=Random(seed)
    altports=[rng.randrange(4) for x in clients]
    oldports=[3 if i%2==0 else 0 for i in range(m)]
    charge=[1 if x in secondary else 12 if y in secondary else 5
            for x,y in zip(clients,alternative)]
    # Every short alternative has cost <=3. A primary landing at a
    # secondary has a larger guaranteed saving. Repeated landings allowed.
    toll=[rng.randint(1,3) for x in clients]
    old=3*n+sum(charge)+17*(n-1)
    closures=0; secondary_uses=0;trivial=0
    for bits in product((0,1),repeat=m):
        selected=tuple(alternative[j] if change else clients[j] for j,change in enumerate(bits))
        if any(selected.count(x)!=(1 if x in (0,n-1) else 2) for x in range(n)):continue
        # A detached component must be rejected, including loops.
        active={0}
        for _ in range(n):
            for a,b in zip(selected[::2],selected[1::2]):
                if a in active or b in active:active.update((a,b))
        if len(active)<n:continue
        closures+=1
        out=sum(int(change and clients[j] in secondary) for j,change in enumerate(bits))
        incoming=sum(int(change and alternative[j] in secondary) for j,change in enumerate(bits))
        assert out==incoming
        secondary_uses+=bool(out)
        contacts=[[] for x in range(n)]
        contacts[0].append(0);contacts[-1].append(3)
        # A center has physical positions 0..3; prefixes may be reversed
        # and a contact can equal another contact or a terminal.
        used=[]
        for j,x in enumerate(selected):
            i=altports[j] if bits[j] else oldports[j]
            contacts[x].append(i)
            used.append((('stub',j),('center',x,i),toll[j] if bits[j] else charge[j]))
        for j in range(n-1):
            used.append((('stub',2*j),('stub',2*j+1),17))
        for x,(a,b) in enumerate(contacts):
            trivial+=int(a==b)
            for j in range(min(a,b),max(a,b)):
                used.append((('center',x,j),('center',x,j+1),1))
        # Temporary directed closing edge, measured as one then subtracted.
        used.append((('center',n-1,3),('center',0,0),1))
        price=check_cycle(used)-1
        if any(bits):assert price<old
        else:assert price==old
    assert closures>0 and closures%2==0
    return closures,secondary_uses,trivial


def stub_tests():
    rng=Random(128349)
    totals=[0,0,0,0]
    for n in range(2,8):
        clients=tuple(x for i in range(n-1) for x in (i,i+1))
        for p in range(1<<(n-2)):
            secondary={i+1 for i in range(n-2) if p>>i&1}
            destinations=[[y for y in range(n) if y!=x and not (x in secondary and y in secondary)] for x in clients]
            if n<=4:
                alts=product(*destinations)
            else:
                alts=(tuple(rng.choice(a) for a in destinations) for _ in range(7))
            for A in alts:
                u=stub_trial(n,secondary,A,totals[0])
                totals[0]+=1
                for j,v in enumerate(u,1):totals[j]+=v
    return totals

def exponents():
    from fractions import Fraction as F
    def tiny(d):return min(F(1,10**10),d/10)
    def chi(d):return tiny(d)/(200*10**6)
    def xi(d):
        t=tiny(d)/(10**6)
        b=min(tiny(t/2)/(10**6),chi(t/10000)/10)
        return b/100
    count=0
    from itertools import chain
    for delta in chain((F(1,2**j) for j in range(0,802,10)),
                       (F(1,10**j) for j in range(5,16))):
        e=min(F(1,10**12),delta/10**5)
        b=e/100
        gamma=e/4
        lam=chi(min(delta,xi(b/3)))
        mu=min(delta,b/3,3*lam/8)
        nu=tiny(mu)
        tau=nu/10**6
        zeta=min(tau,xi(100*tau))
        last=chi(min(delta,zeta))
        a=min(tau,last/4)/2
        alpha=min(e/10,b/10,xi(gamma)/10,chi(gamma)/10,
                  chi(min(delta,xi(gamma)))/10,a/100)/2
        assert 0<alpha<a/100 and alpha/2<lam
        assert e-6*b>e/3 and e/3>e/4 and b/2>b/3
        assert max(6*e,2*e)<1-e/3 and 5*b<(1-b/2)/2
        assert 6*e<1-b/3 and 2*e<(1-b/2)/2
        assert 1-3*lam/8==(1-lam)+lam/2+lam/8
        assert min(delta,b/3,3*lam/8)>=mu
        assert mu-nu>900*tau and nu-a>900*tau
        assert 6*nu<1-900*tau
        assert 1000*tau<min(F(1,10**10),mu/1000)
        assert nu-4000*tau-2*a>900*tau
        assert 1000*tau-a>900*tau
        assert a+alpha/2<min(mu,500*tau,last,1000*tau)
        assert 3*alpha/2<a/2
        count+=1
    print("exact exponent schedules",count)

if __name__=='__main__':
    print("stub systems, closures, changing secondary, equal contacts",stub_tests())
    all_counts=Counter()
    for n in range(1,6):all_counts.update(gluing(n))
    print('guarded window choices by (collapsed J, crossing parity)',sorted(all_counts.items()))
    print('rank discrepancy samples',rank_bound())
    print('eight-source four-target rows, active profiles, forced interlaces',hull_interactions(8))
    print('four-reversal possible closure gaps',four_reversal())
    exponents()
    print('OK')
