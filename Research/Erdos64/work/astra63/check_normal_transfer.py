"""Independent parity checks for the normal root transfer."""
from collections import Counter

assert __debug__
stats=Counter()


def powers(x):
    return x>0 and x&(x-1)==0


def permitted(d):
    return d==2 or (d>=3 and (powers(d) or powers(d+1)))


def extracted(i,j,length):
    # Direct coefficient of the divided differences at x^-i y^-j.
    # Only nonnegative values d in the Laurent-polynomial sum are needed.
    ans = int(i+j==length-1)
    for d in range(length+2):
        if d==0 or (d>=2 and powers(d)):
            ans ^= int(i+j==length-d+1)
            ans ^= int(i+j==length-d)
    return ans


def submasks(s):
    x=s
    while True:
        yield x
        if x==0:
            break
        x=(x-1)&s


def host(n,E):
    m=len(E)
    size=1<<m
    full=size-1
    odd=[0]*size
    roots=[0]*size
    packs=[0]*size
    cycles=[0]*size
    normals=[0]*size
    normals[0]=1
    paths=[[] for _ in E]
    small=[]
    common=[]
    dyadic=[]
    for s in range(size):
        adj=[[] for _ in range(n)]
        for j,(u,v) in enumerate(E):
            if s>>j&1:
                adj[u].append(v)
                adj[v].append(u)
        if max(map(len,adj))>3:
            continue
        common.append(s)
        odd[s]=sum(1<<i for i,h in enumerate(adj) if len(h)%2)
        roots[s]=sum(1<<i for i,h in enumerate(adj) if len(h)==2)
        if max(map(len,adj))>2:
            continue
        seen=set()
        shape=[]
        for i in range(n):
            if not adj[i] or i in seen:
                continue
            q=[i]
            seen.add(i)
            for a in q:
                for b in adj[a]:
                    if b not in seen:
                        seen.add(b)
                        q.append(b)
            length=sum(len(adj[a]) for a in q)//2
            shape.append((length==len(q),length))
        if len(shape)==1:
            iscycle,length=shape[0]
            if not iscycle and (powers(length+1) or powers(length+2)):
                for j in range(m):
                    if s>>j&1:
                        paths[j].append(s)
            if iscycle and powers(length):
                dyadic.append(s)
        if all(powers(d) if cycle else permitted(d) for cycle,d in shape):
            small.append(s)

    for s in common:
        if not s:continue
        for t in paths[(s&-s).bit_length()-1]:
            if s&t==t and not odd[s^t]&odd[t]:
                normals[s]+=normals[s^t]
    for t in small:
        for s0 in submasks(full^t):
            s=s0|t
            if odd[t]&roots[s]==odd[t]:
                packs[s]+=1
                if odd[t]==0:cycles[s]+=1
    for s in common:
        assert (packs[s]-normals[s])%2==0,(n,E,s,packs[s],normals[s])
        stats["subcubic subgraphs"]+=1
        if roots[s].bit_count()==2:stats["two roots"]+=1
        if not roots[s] and s:assert (cycles[s]-normals[s])%2==0
        if cycles[s]==1:stats["dyadic free"]+=1
    if odd[full]==(1<<n)-1 and all(sum(x in (a,b) for a,b in E)==3
                                      for x in range(n)):
        singles=[normals[full^(1<<j)]%2 for j in range(m)]
        for v in range(n):
            assert sum(singles[j] for j,e in enumerate(E) if v in e)%2==cycles[full]%2
        print("cubic n, system count, marked edge bits",n,normals[full],singles)


def main():
    for h in range(3,513):
        for i in range(1,5):
            for j in range(1,5):
                a=h-i-j
                assert extracted(i,j,h)==int(a in (-1,0) or
                                               (a>=2 and (powers(a) or powers(a+1))))
                stats["Laurent extractions"]+=1
        assert extracted(1,1,h)==int(permitted(h-2))
    for n in range(1,6):
        host(n,[(i,j) for i in range(n) for j in range(i+1,n)])
    host(6,[(i,j) for i in range(3) for j in range(3,6)])
    host(8,[(i,i^(1<<j)) for i in range(8) for j in range(3)
            if i<(i^(1<<j))])
    host(10,[(0,1),(0,4),(0,7),(1,2),(1,6),(2,5),(2,8),(3,4),
             (3,6),(3,7),(4,9),(5,8),(5,9),(6,9),(7,8)])
    print(sorted(stats.items()))
    print("OK")


if __name__=="__main__":
    main()
