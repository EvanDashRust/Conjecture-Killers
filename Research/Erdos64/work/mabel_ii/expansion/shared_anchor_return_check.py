"""Run python -B shared_anchor_return_check.py."""
from itertools import combinations, product


def rows():
    trails = 0
    for a,b,c in ((0,2,4),(2,4,0),(0,4,2)):
        for u in (1,-1):
            k = 1 if a<c<b else -1
            pairs = [((a,k),(b,-k)), ((a,0),(c,u)), ((b,0),(c,-u))]
            vertices = sorted(x for p in pairs for x in p)
            positions = {x:i+1 for i,x in enumerate(vertices)}
            nxt = {positions[x]:positions[y] for p in pairs for x,y in (p,p[::-1])}
            path = [1]
            while path[-1] != 6:
                x = nxt[path[-1]]
                assert x not in path
                path.append(x)
                if x != 6:
                    path.append(x+1 if x%2==0 else x-1)
            assert len(set(path)) == 6
            trails += 1
    return trails


def motion(x,y):
    step = 1 if x<=y else -1
    return list(range(x+step,y+step,step))


def weave():
    counts = 0
    for cap in (4,5,8):
        w = 2
        for j in range(2,cap+1,2):
            for chosen in combinations(range(1,cap+1), j):
                for binary in product((0,1),repeat=j):
                    route = [0,("external",0),cap+1]
                    for p,i in enumerate(reversed(chosen)):
                        a,b = i, 2*cap+2-i
                        start,end = (a,b) if p%2 else (b,a)
                        route += motion(route[-1],start)
                        if binary[p]:
                            route.append(("private",p))
                        route.append(end)
                    route += motion(route[-1],2*cap+2)
                    assert len(route) == len(set(route))
                    base = 2*cap+2-(cap+1)+w
                    assert base-cap <= len(route)-1 <= base+cap+j+sum(binary)
                    counts += 1
    return counts


def returns():
    count = 0
    for opposite in (0,1):
        for size in range(1,10):
            if size%2 != opposite:
                continue
            for changes in product((0,1),repeat=size):
                rail = 0
                path = ["hub",(rail,0)]
                for p in range(1,size+1):
                    path.append((rail,p))
                    if changes[p-1]:
                        path.append(("ear",p))
                    rail ^= 1
                    path.append((rail,p))
                path.extend([(rail,size+1),"hub"])
                assert rail == opposite
                assert len(path)-1 == len(set(path)) == 2*size+3+sum(changes)
                count += 1
    return count


if __name__ == "__main__":
    print("Opposite-rail orders",rows(),"woven alternatives",weave(),"closed returns",returns())
