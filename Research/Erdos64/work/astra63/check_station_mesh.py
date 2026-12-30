"""Finite controls for station_mesh and station_large_labels."""
from math import cos, pi
from random import Random
from itertools import combinations


def nested():
    rng = Random(4229)
    checks = 0
    for g in range(7, 90):
        for a in range(5):
            x = 0
            y = (a+4)*g
            rows = []
            while y-x > (a+1)*g:
                rows.append((x, y, y-x-a*g))
                x += rng.randint(1, 5)
                y -= rng.randint(1, 6)
            last = 20*g
            for (x, y, d), (xx, yy, dd) in zip(rows[::2], rows[1::2]):
                delta = d + y - yy + dd - xx + x
                assert delta == 2*(y-xx-a*g)
                assert last > delta >= 2*dd
                last = delta
                checks += 1
    return checks


def cells():
    checks = 0
    for g in range(4, 70):
        for a in range(g):
            for length in range(1,g):
                hole = {(a+i)%g for i in range(length)}
                m=0
                longest=0
                for x in range(g):
                    m=m+1 if x in hole else 0
                    longest=max(m,longest)
                assert 2*longest >= length
                checks += 1
    return checks


def projection_cycles():
    rng = Random(51501)
    checks = 0
    for k in range(3, 11):
        for h in range(k, k+15):
            for repeat in range(10):
                edges=[set(rng.sample(range(h), k)) for _ in range(k*h+2)]
                live=set(range(len(edges)))
                todo=set(range(h))
                while True:
                    v=min(todo,key=lambda a:sum(a in edges[i] for i in live))
                    inc={i for i in live if v in edges[i]}
                    if len(inc)>k: break
                    live-=inc
                    todo.remove(v)
                    assert live and todo
                path=[v]
                used=[]
                while True:
                    ext=[(i,w) for i in live-set(used) if path[-1] in edges[i]
                         for w in edges[i] if w not in path]
                    if not ext: break
                    i,w=rng.choice(ext)
                    used.append(i)
                    path.append(w)
                close=[i for i in live-set(used) if path[-1] in edges[i]]
                if close:
                    e=close[0]
                    j=min(path.index(v) for v in edges[e])
                    cv,ce=path[j:],used[j:]+[e]
                else:
                    j=min(j for j,i in enumerate(used) if path[-1] in edges[i])
                    cv,ce=path[j+1:],used[j+1:]+[used[j]]
                assert len(cv)==len(ce)>=k
                assert len(set(cv))==len(cv) and len(set(ce))==len(ce)
                for v,w,i in zip(cv,cv[1:]+cv[:1],ce):
                    assert {v,w} <= edges[i]
                checks+=1
    return checks


def interval_test():
    checks = 0
    for mask in range(1,1<<10):
        b=[i+1 for i in range(10) if (mask>>i)&1]
        gap=max([1]+[y-x for x,y in zip(b,b[1:])])
        for l in range(1,12):
            for w in range(gap-1,12):
                for a in (1,2,5):
                    sums = {x+y+a for x in range(l,l+w+1) for y in b}
                    assert sums==set(range(min(sums),max(sums)+1))
                    if all((s&(s-1))!=0 for s in sums):
                        assert 2*w < (l+w)-max(b)+2*min(b)+a
                    checks+=1
    return checks


def groups():
    rng = Random(809379)
    checks = 0
    for g in range(2, 200):
        for h in range(1,42):
            row=[(h*rng.randrange(g))%g for _ in range(65)]
            row=[min(x,g-x) for x in row]
            s=0
            groups=0
            for d in row:
                s+=d
                if 8*s>=g:
                    assert 8*s<=5*g
                    assert abs(cos(pi*s/g))<=cos(pi/8)+1e-10
                    s=0
                    groups+=1
            assert groups+1>=sum(row)/g
            checks+=1
    return checks


if __name__=="__main__":
    print("Common subtraction on nested intervals", nested())
    print("Cyclic hole lifts", cells())
    print("Label cycles lifted from distinct records", projection_cycles())
    print("Absorption and width comparison", interval_test())
    print("Residue group angle checks", groups())
