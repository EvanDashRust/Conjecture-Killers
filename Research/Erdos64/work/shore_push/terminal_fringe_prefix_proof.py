"""Exhaustive physical-prefix covers, using only the Python standard library."""
import itertools
from collections import Counter


def classify(a,b,top_open,bottom_open):
    # Sites 1..a,b. An open side extends at least one more interior site.
    def side(which,i):
        return i if which==0 else a+i
    candidates=[]
    for x,y in itertools.product(range(1,a+1),range(1,b+1)):
        candidates.append(('r',(x,),(y,)))
        for dx,dy in itertools.product(range(2),repeat=2):
            if x+dx>a or y+dy>b:
                continue
            if dx+dy==0 and not ((top_open and x==a) or (bottom_open and y==b)):
                continue
            candidates.append(('h',tuple(range(x,x+dx+1)),tuple(range(y,y+dy+1))))
    if bottom_open:
        candidates.extend(('q',(x,),()) for x in range(1,a+1))
    if top_open:
        candidates.extend(('p',(),(y,)) for y in range(1,b+1))
    outside=a+b+2
    def data(i,c):
        typ,X,Y=c
        feet={side(s,u) for s,coords in enumerate((X,Y)) for u in coords}
        links=[]
        if typ=='h':
            links=[(outside+i,u) for u in feet]
        elif typ=='r':
            links=[(X[0],a+Y[0])]
        return feet,links,list(itertools.product(X or (a+1,), Y or (b+1,))),1 if typ=='r' else 2
    ms=[data(i,c) for i,c in enumerate(candidates)]
    incompatible=[set() for _ in ms]
    for i,(feet,_,ports,cost) in enumerate(ms):
        for j in range(i):
            fo,_,po,co=ms[j]
            clash=(candidates[i][0]==candidates[j][0]=='h' and len(feet & fo)>=2)
            for (x,y),(u,v) in itertools.product(ports,po):
                if (x-u)*(y-v)<0 and abs(x-u)+abs(y-v)>cost+co:
                    clash=True
            if clash:
                incompatible[i].add(j)
                incompatible[j].add(i)
    graph={i:set() for i in range(outside+len(ms))}
    def add(u,v):
        graph[u].add(v)
        graph[v].add(u)
    for length,offset in ((a,0),(b,a)):
        add(0,offset+1)
        for j in range(1,length):
            add(j+offset,j+offset+1)
    if not top_open:
        add(a,a+b+1)
    if not bottom_open:
        add(a+b,a+b+1)
    def length_path(s,t,remaining,used):
        if remaining==0:
            return s==t
        if s==t:
            return False
        return any(length_path(u,t,remaining-1,used|{u}) for u in graph[s] if u not in used)
    def obstruction(links):
        # Every new cycle uses at least one of these edges.
        for u,v in links:
            graph[u].remove(v)
            graph[v].remove(u)
            found=any(length_path(u,v,d-1,{u}) for d in (4,8))
            add(u,v)
            if found:
                return True
        return False
    counts=Counter()
    if not(top_open or bottom_open) and a+b+2 in (4,8):
        return False,{'base cycle':1}
    def visit(uncovered,allowed):
        counts['nodes']+=1
        if not uncovered:
            return True
        choices=min(([i for i in allowed if u in ms[i][0]] for u in sorted(uncovered)),key=len)
        for i in choices:
            feet,links,_,_=ms[i]
            for u,v in links:
                add(u,v)
            found=False
            if obstruction(links):
                counts['physical cycle']+=1
            else:
                found=visit(uncovered-feet,allowed-incompatible[i]-{i})
            for u,v in links:
                graph[u].remove(v)
                graph[v].remove(u)
            if found:
                return True
            # If a later sibling succeeds without i it is a separate case.
            allowed=allowed-{i}
        return False
    return visit(set(range(1,a+b+1)),set(range(len(ms)))),dict(counts)


if __name__=='__main__':
    w=6
    # The last bucket is an open prefix; true length exactly w is tested
    # separately from longer arms.
    lengths=[(i,False) for i in range(1,w+1)]+[(w,True)]
    totals=Counter()
    survivors=[]
    for (a,A),(b,B) in itertools.combinations_with_replacement(lengths,2):
        ok,counts=classify(a,b,A,B)
        totals.update(counts)
        print((a,b,A,B),ok,counts,flush=True)
        if ok:
            survivors.append((a,b,A,B))
    print('survivors',survivors,'totals',dict(totals))
