"""Run python -B shared_anchor_rank_check.py with the standard library."""
from itertools import combinations, product


def link_test():
    count = 0
    through = 0
    for l in range(1,8):
        for tips in combinations(range(8),l):
            ranks = [sum(t < x for t in tips) for x in range(8)]
            for i,j in combinations(range(8),2):
                inside = [t for t in tips if i<t<j]
                assert ranks[j]-ranks[i] <= len(inside)+1
                count += 1
                if len(inside) >= 3:
                    for omit in inside:
                        a,b = [x for x in inside if x!=omit][:2]
                        # Forward indices on A, reflected on B.
                        u,v = 20-b,20-a
                        path = [i,21,j]+list(range(j+1,u+1))+[22,b]
                        path += list(range(b-1,a-1,-1))+[23,v]
                        assert len(path)==len(set(path))
                        assert i<a<b<j<u<v
                        assert v-i+4 - (len(path)-1) == (a-i)+(j-b)+(v-u)-2
                        through += 1
            for x,y in product(range(8),repeat=2):
                # Physical B indices decrease as these oriented indices grow.
                crossings = sum((t-x)*(t-y)<0 for t in tips)
                assert abs(ranks[x]-ranks[y]) <= crossings+1
                count += 1
    return count,through


def destination():
    trials = 0
    for h in range(6,30):
        for a,b in combinations(range(h),2):
            for x in range(h):
                if b-a>6:
                    assert max(abs(x-a),abs(x-b))>3
                trials += 1
    # Each of left/right and under/over orders of the two passive tips.
    for a,b,c in ((0,2,4),(0,4,2),(2,4,0)):
        for reverse in (True,False):
            act = (-2,-1) if c<a or c>b else (1,2)
            plain = (1,2) if c<a or c>b else (-2,-1)
            pairs = [((a,d),(b,-d)) for d in act]
            pairs += [((a,d),(c,-d if reverse else d)) for d in plain]
            order = {x:j+1 for j,x in enumerate(sorted(v for p in pairs for v in p))}
            link = {order[x]:order[y] for p in pairs for x,y in (p,p[::-1])}
            v = [1]
            while v[-1]!=8:
                y = link[v[-1]]
                assert y not in v
                v.append(y)
                if y!=8:
                    v.append(y+1 if y%2==0 else y-1)
            assert len(v) == len(set(v)) == 8
    return trials


if __name__ == "__main__":
    print("Rank tests and 3-link lifts",link_test())
    print("Destination inequalities",destination(),"direction layouts",6)
