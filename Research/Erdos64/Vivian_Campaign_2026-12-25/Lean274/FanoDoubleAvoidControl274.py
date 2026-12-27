"""Independent seven-vector enumeration for two disjoint forbidden
edges crossing the unique exceptional five-exit component."""
from itertools import combinations
from collections import deque
pts=set(range(1,8))
lines=sorted({tuple(sorted((x,y,x^y))) for x,y in combinations(pts,2)})
assert len(lines)==7
def physical8(rows,real):
    # Four distinct ordinary branch rows and four distinct real
    # positions forming successive intersections yield a C8.
    from itertools import permutations
    for order in permutations(range(len(rows)),4):
        if order[0]!=min(order):continue
        meet=[set(rows[order[i]])&set(rows[order[(i+1)%4]])&real for i in range(4)]
        if all(len(x)==1 for x in meet) and len(set.union(*meet))==4:return True
    return False
def distance(rows,x,y,real):
    todo=deque([(x,0)]);seen={x}
    while todo:
        z,d=todo.popleft()
        if z==y:return d
        if z in real:nb=[8+i for i,row in enumerate(rows) if z in row]
        else:nb=[v for v in rows[z-8] if v in real]
        for v in nb:
            if v not in seen:seen.add(v);todo.append((v,d+1))
    return 999
for a in (2,3,4):
    configs=reject8=valid=0;maxdist=0
    for labels in combinations(pts,a+3):
        labels=set(labels)
        for rows in combinations([x for x in lines if set(x)<=labels],a):
            for pads in combinations(labels,2):
                supports=[[i for i,row in enumerate(rows) if p in row] for p in pads]
                if any(len(x)!=1 for x in supports) or supports[0]==supports[1]:continue
                configs+=1
                real=labels-set(pads)
                if physical8(rows,real):reject8+=1;continue
                assert set.union(*(set(x) for x in rows))==labels
                valid+=1
                for x,y in combinations(real,2):
                    d=distance(rows,x,y,real);assert d<=4;maxdist=max(maxdist,d)
                assert distance(rows,8+supports[0][0],8+supports[1][0],real)==2
    print("a",a,"configurations",configs,"C8_rejections",reject8,"valid",valid,"max_B_distance",maxdist,"errors",0)
