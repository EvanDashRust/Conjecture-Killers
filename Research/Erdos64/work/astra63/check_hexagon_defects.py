"""Local controls for the anchored endpoint argument.
Python 3.10+ with assertions on, no third-party dependencies. The independent
four-exit and ending checks are listed separately in the accompanying note.
"""
from itertools import combinations, permutations, product

assert __debug__
H = (0,1,2,3,4,5)
R = (1,4,3,5)


def angle(i,j):
    return min((i-j)%6,(j-i)%6)


def turn(i,j):
    assert i!=j and i in R and j in R
    if 1 in (i,j):
        return "s" if 4 in (i,j) else "r"
    return "a" if 4 in (i,j) else "w"


def normal(i,j):
    return i != j and turn(i,j) in ("r","a")


def menu(site,x,y):
    # All simple internal paths, with one seam added.
    adj = {i:{(i+1)%6,(i-1)%6} for i in H}
    if site == R:
        adj[0].add(2)
        adj[2].add(0)
    out=set()
    def step(p):
        if p[-1] == y:
            out.add(len(p))
            return
        for z in adj[p[-1]]-set(p):
            step(p+(z,))
    step((x,))
    return out


def prices():
    m={}
    for site in H,R:
        for i,j in combinations(site,2):
            name=angle(i,j) if site == H else turn(i,j)
            cost=menu(site,i,j)
            assert m.setdefault(name,cost)==cost
    assert m=={1:{2,6},2:{3,5},3:{4},"r":{3,4,5,6},
               "a":{2,5,6},"s":{4,5},"w":{3,4,5}}
    miss=[]
    for n in range(1,8):
        for k in range(n+1):
            for t in m:
                values=m[t]
                for j in range(n):
                    values={x+y for x in values for y in m["r" if j<k else "a"]}
                if not values & {4,8,16,32,64}:
                    miss.append((n,k,t))
    assert set(miss)=={(1,0,3),(1,0,"s")}
    print("Normal R returns through seven turns, exceptions",miss)


def r_starts():
    # One missing socket cannot force all three live sockets of an R to
    # use the same neighbor. In that event two normal returns are tested.
    placements = 0
    for m in R:
        live = sorted(set(R)-{m})
        pairs=[p for p in combinations(live,2) if normal(*p)]
        assert len(pairs)==2 and len(set(pairs[0]) & set(pairs[1]))==1
        for site in (H,R):
            for dest in permutations(site,3):
                mapping = dict(zip(live,dest))
                attainable = {x+y for u,v in pairs for x in menu(R,u,v)
                              for y in menu(site,mapping[u],mapping[v])}
                assert attainable & {4,8}
                placements += 1
    for size in range(1,4):
        for live in combinations(R,size):
            missing = set(R)-set(live)
            assert any(normal(x,y) for x in live for y in missing)
    for site in H,R:
        for u in site:
            # Only one possible opposite in the exceptional parallel pair.
            assert sum((angle(u,x)==3 if site==H else turn(u,x)=="s")
                       for x in site if x!=u)<=1
    print("R socket partitions",14,"triple parallel placements",placements)


def sharp():
    # Two R sites, two parallel seams, two holes on each. Literal cycles.
    adj={i:set() for i in range(12)}
    def add(i,j):
        adj[i].add(j)
        adj[j].add(i)
    for h in (0,6):
        for i in H:
            add(h+i,h+(i+1)%6)
        add(h,h+2)
    add(4,6+1)
    add(3,6+4)
    values=set()
    def walk(path):
        for y in adj[path[-1]]:
            if y==path[0] and len(path)>=3:
                values.add(len(path))
            elif y not in path:
                walk(path+(y,))
    for v in adj:
        walk((v,))
    assert values=={3,5,6,7,9,10,11}
    assert sorted(len(x) for x in adj.values())==[2]*4+[3]*8
    print("Sharp two-site control, physical cycle lengths",sorted(values))


def state(word):
    p=0
    for t in word:
        if t in ("r","a"):
            continue
        if t not in (1,2):
            return None
        if not p:
            p=t
        elif p+t==3:
            p=0
        else:
            return None
    return p


def phases():
    # The three rows are the complete finite state space when departing
    # at a missing socket. The dummy turn, if needed, is at a new H.
    for p in (0,1,2):
        w=(p,) if p else ()
        assert state(w+("r",)) == state(w+("a",)) == p
        legal={d for d in (1,2) if state(w+(d,)) is not None}
        assert legal==({1,2} if not p else {3-p})
        dummy=(3-p,) if p else ()
        assert state(w+dummy)==0
        assert state((w+dummy)[::-1])==0
        for a,b in ((1,2),(2,1)):
            assert state((a,"r",b,"a")+w+dummy)==0
            assert state(((a,"r",b,"a")+w+dummy)[::-1])==0
    print("Complete and both pending phases, including reversal, checked")


def protected_end():
    # Normalize at W by fixing physical sockets, with no assumed orientation.
    # in1 goes to X2 and out1 goes to V. At X2, out2 goes to W.
    alternatives=swaps=0
    for in1,out1,in2,out2 in product(H,repeat=4):
        d,e=angle(in1,out1),angle(in2,out2)
        if d not in (1,2) or d+e!=3:
            continue
        alt=(2*in1-out1)%6
        assert alt not in (in1,out1)
        assert angle(alt,in1)==d and angle(alt,out1)==2
        assert (out1-alt)%2==0
        for hole in H:
            if (hole-out1)%2:
                assert hole!=alt
        alternatives+=1
        if d==1:
            new2=(out2+3)%6
            assert angle(in2,new2)==1 and angle(alt,out1)==2
            new_alt=(2*alt-out1)%6
            assert angle(alt,new_alt)==2 and (new_alt-out1)%2==0
            assert new_alt not in (alt,out1,in1)
            swaps+=1
    assert alternatives==288 and swaps==144
    for hole in H:
        incoming=(hole+3)%6
        assert all(i!=hole for i in H if angle(i,incoming) in (1,2))
        assert (incoming-hole)%2
    print("Penultimate orientations",alternatives,"even digon switches",swaps)


if __name__=="__main__":
    prices()
    r_starts()
    sharp()
    phases()
    protected_end()
