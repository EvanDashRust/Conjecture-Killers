"""Local routing and interval checks for path_menu_cut and packed_return_core."""
from itertools import permutations, combinations, product
from random import Random
from sys import version_info

rng=Random(644603)


def straight(a,b):
    if a>b: return list(range(a,b-1,-1))
    return list(range(a,b+1))


def glue(p,new):
    assert p[-1]==new[0]
    p.extend(new[1:])


def cross(p,a,b,c,length):
    # Internal vertices are named by their own piece and position.
    glue(p,[a]+[(c,j) for j in range(length-1)]+[b])


def good(p,n):
    assert p[0]==0 and p[-1]==n and len(p)==len(set(p))


def ladder(k,options):
    n=5*k+11
    x=[3+2*i for i in range(k)]
    y=[n-3-2*i for i in range(k)]
    # Test through an unused inner piece and unused outer piece,
    # through an outside common point or one in the skipped center.
    for label in ('outside', n//2, n-1):
        outer=(label!=n-1)
        first=int(outer)
        p=straight(0,x[first])
        for i in range(first,k-1):
            left=(i-first)%2==0
            a,b=(x,y) if left else (y,x)
            cross(p,a[i],b[i],i,options[i])
            glue(p,straight(b[i],b[i+1]))
        cross(p,p[-1],label,k-1,5)
        if outer:
            cross(p,label,y[0],0,3)
        glue(p,straight(p[-1],n))
        good(p,n)
    if k%2:
        y.reverse()
        p=straight(0,x[0])
        for i in range(k):
            a,b=(x,y) if i%2==0 else (y,x)
            cross(p,a[i],b[i],i,options[i])
            if i+1<k:glue(p,straight(b[i],b[i+1]))
        glue(p,straight(y[-1],n))
        good(p,n)
    return 3+k%2


def ranks():
    cases=0
    for k in range(2,7):
        # Ranks on any three lists of distinct coordinates. The first
        # order is fixed without loss of generality.
        for b in permutations(range(k)):
            for c in permutations(range(k)):
                p=list(zip(range(k),b,c))
                labels=[[] for _ in p]
                for u,v in combinations(range(3),2):
                    dp={}
                    for j in sorted(range(k),key=lambda i:p[i][u]):
                        dp[j]=1+max((d for i,d in dp.items() if p[i][v]<p[j][v]),
                                    default=0)
                        labels[j].append(dp[j])
                assert len(set(map(tuple,labels)))==k
                cases+=1
    return cases


def chain():
    # Joint i is position 2i, link interiors are positions 2i+1.
    # Enumerate positions where an exit at the indicated label is available.
    tests=0
    for k in range(3,35):
        positions=list(range(2*k+1))
        for _ in range(4000):
            escapes=[(0,rng.randrange(3)),(2*k,rng.randrange(3))]
            escapes.extend((rng.choice(positions),rng.randrange(3))
                           for _ in range(rng.randrange(1,8)))
            if len({y for x,y in escapes})==1:continue
            def retained(i,j):
                return max(0,max(i,j)//2-(min(i,j)+1)//2)
            best=max(retained(i,j) for (i,a),(j,b) in combinations(escapes,2) if a!=b)
            assert 2*best>=k-3
            # In a ring the two arcs omit at most two partially hit links.
            i,j=sorted(rng.sample(positions,2))
            outer=i//2+k-(j+1)//2
            assert 2*max(retained(i,j),outer)>=k-2
            tests+=1
    return tests


def tree_checks():
    tests=0
    for n in range(2,23):
        for _ in range(500):
            parent=[0]+[rng.randrange(j) for j in range(1,n)]
            history=[]
            for v in range(n):
                history.append(([v] if not v else history[parent[v]]+[v]))
            routes=[]
            for j in range(9):
                x,y=rng.sample(range(n),2)
                common=set(history[x])&set(history[y])
                top=max(common)
                routes.append((top,({top}|(set(history[x])^set(history[y])))))
            marked=set()
            packed=[]
            for x,path in sorted(routes,key=lambda item:len(history[item[0]]),reverse=True):
                if not(path&marked):
                    marked.add(x)
                    packed.append(path)
            assert len(marked)==len(packed)
            assert all(path&marked for _,path in routes)
            assert all(not (a&b) for a,b in combinations(packed,2))
            tests+=1
    return tests


if __name__=='__main__':
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    print("physical path choices",sum(ladder(k,w) for k in range(3,13)
                                      for w in product([2,5],repeat=k)))
    print("triple orders",ranks())
    print("chain positions",chain())
    print("subtree packings and transversals",tree_checks())
    print("PASS. Local controls only.")
