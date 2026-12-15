"""Independent physical traces for cubic and four-connected three-site bag strips."""
from functools import cache
from itertools import combinations, permutations, product


orderings = tuple(permutations(range(3)))


def physical(old_kind, tripod, star):
    # Old ports 1,2,3, new ports 0,1,2. A real two- or four-edge path stands
    # for one old transit. Count only walks using ALL its edges, then replace
    # the dummy lengths by the actual old price. This handles a visited spare
    # port, without assuming its two old subpath lengths individually.
    g = {v:set() for v in range(7)}
    def link(u,v):
        g[u].add(v)
        g[v].add(u)
    for v in star:
        link(v,3)
    if tripod is not None:
        for v in range(4):
            if v!=tripod:
                link(v,4)
    sent=set()
    if old_kind!=6:
        other=1+old_kind//2
        a,b=sorted({1,2,3}-{other})
        p=[a,5,other,6,b] if old_kind%2 else [a,5,b]
        for u,v in zip(p,p[1:]):
            link(u,v)
            sent.add(tuple(sorted((u,v))))
    closed=set()
    opened=[set() for _ in range(6)]
    def available(path):
        edges={tuple(sorted((a,b))) for a,b in zip(path,path[1:])}
        if sent<=edges:
            return len(path)-1-len(sent)
        return None
    def walk(p,start):
        v=p[-1]
        if v>start and v<3:
            price=available(p)
            if price is not None:
                left=3-start-v
                opened[2*left+int(left in p)].add(price)
        if len(p)>=3 and start in g[v] and p[1]<v:
            price=available(p+[start])
            if price is not None:
                closed.add(price)
        for w in g[v]-set(p):
            walk(p+[w],start)
    for u in range(7):
        walk([u],u)
    return closed,opened


@cache
def operators(cubic):
    powers=(3,4,8,16) if cubic else (4,8)
    span=max(powers)
    mods=[]
    for tripod in (None,0,1,2,3) if cubic else (None,):
        for k in range(4):
            for star in combinations(range(3),k):
                deg=tuple((int(tripod is not None and v!=tripod)+
                           (k if v==3 else int(v in star))) for v in range(4))
                ban=[0]*6
                rows=[[0]*7 for _ in range(6)]
                valid=True
                for j in range(7):
                    cycles,paths=physical(j,tripod,star)
                    if j==6:
                        if set(powers)&cycles:
                            valid=False
                            break
                    else:
                        ban[j]=sum(1<<n for n in range(span+1)
                                   if any(n+d in powers for d in cycles))
                    for i in range(6):
                        rows[i][j]=sum(1<<d for d in paths[i])
                if valid:
                    mods.append((deg,ban,rows,tripod,star))
    return mods


@cache
def orientations(state):
    return set(permute(state,p) for p in orderings)


def permute(state,p):
    d,m=state
    return tuple(d[i] for i in p),tuple(m[2*i+j] for i in p for j in (0,1))


def dominates(state, actual, cubic):
    d,m=actual
    for a,b in orientations(state):
        if (a==d if cubic else all(i>=j for i,j in zip(a,d))) and all(x&y==x for x,y in zip(b,m)):
            return True
    return False


@cache
def sums(mask,extra,cap):
    ans=0
    for i in range(extra.bit_length()):
        if extra>>i&1:
            ans |= mask << i
    return ans & cap


def run(cubic):
    D=16 if cubic else 8
    cap=(1<<(D+1))-1
    limit=3 if cubic else 4
    if cubic:
        states={min(orientations((d,(0,)*6))) for d in product(range(4),repeat=3)}
    else:
        states={((4,4,4),(0,)*6)}
    expected=([19,22,28,37,52,65,80,89,84,73,60,46,35,25,19,14,8,4,1,0]
              if cubic else [1,4,14,27,23,9,0])
    history=[]
    for stage,target in enumerate(expected,1):
        candidates={}
        for state in states:
            for d,m in orientations(state):
                for inc,ban,rows,tripod,star in operators(cubic):
                    final=d[2]+inc[3]
                    if (final!=3 if cubic else final<4) or any(u&v for u,v in zip(ban,m)):
                        continue
                    counts=(inc[0],d[0]+inc[1],d[1]+inc[2])
                    if cubic and max(counts)>3:
                        continue
                    counts=tuple(min(q,limit) for q in counts)
                    menus=[]
                    for row in rows:
                        mask=row[6]
                        for x,extra in zip(m,row):
                            mask |= sums(x,extra,cap)
                        menus.append(mask)
                    raw=(counts,tuple(menus))
                    canonical=min(orientations(raw))
                    if canonical not in candidates:
                        p=next(i for i in orderings if permute(state,i)==(d,m))
                        q=next(i for i in orderings if permute(raw,i)==canonical)
                        candidates[canonical]=state,p,q,tripod,star
        # Strictly stronger states sort before states they dominate. Equal
        # total bit counts and degree sums cannot strictly dominate.
        states=[]
        for s in sorted(candidates,key=lambda q:(sum(x.bit_count() for x in q[1]),-sum(q[0]))):
            if not any(dominates(t,s,cubic) for t in states):
                states.append(s)
        print("cubic" if cubic else "four-connected", stage, len(candidates),len(states))
        assert len(states)==target
        if states:
            history.append({new:candidates[new] for new in states})
    one=next(iter(history[-1]))
    chain=[]
    for row in reversed(history):
        item=row[one]
        chain.append((one,)+item[1:])
        one=item[0]
    return one,list(reversed(chain))


if __name__=="__main__":
    run(True)
    run(False)
