"""Check pricing and simultaneous substitutions, using artificial blocks.

The graphs here test physical layout logic, without the dyadic-free
assumption.  They do not check the cited asymptotic results. Python 3.
"""
from itertools import combinations,product
from random import Random
rng = Random(631828)

class Drawing:
    def __init__(self):
        self.order=0; self.nei={};self.marks=set()
    def point(self,tag=False):
        p=self.order;self.order+=1
        if tag: self.marks.add(p)
        self.nei[p]=set()
        return p
    def edge(self,a,b):
        assert a!=b and a not in self.nei[b]
        self.nei[a].add(b);self.nei[b].add(a)
    def line(self,steps):
        for a,b in zip(steps,steps[1:]):
            self.edge(a,b)
    def body(self,start):
        # Two adjacent bivalent poles, each with its own second
        # neighbor in an internal clique of order at least five.
        end=self.point()
        interior=[self.point() for _ in range(rng.randint(5,7))]
        self.edge(start,end)
        self.line([start,interior[0]])
        self.line([interior[-1],end])
        for a,b in combinations(interior,2):self.edge(a,b)
        choices={1:[start,end]}
        for i in range(len(interior)-1):
            path=[start]+interior[:i+1]+[interior[-1],end]
            choices[len(path)-1]=path
        assert sorted(choices)==[1]+list(range(3,len(interior)+2))
        return end,choices
    def check(self,path):
        assert len(set(path))==len(path)
        assert all(v in self.nei[u] for u,v in zip(path,path[1:]))
        return tuple((u,v) for u,v in zip(path,path[1:]) if u in self.marks or v in self.marks)

def join(segments):
    result=[]
    for a in segments:
        if not result:result.extend(a)
        else:
            assert result[-1]==a[0]
            result.extend(a[1:])
    return result

def menu(draw,start):
    options={0:[start]}
    high=1
    for j in range(rng.randint(1,16)):
        if j and rng.randrange(2):
            v=draw.point();draw.edge(start,v)
            options={k+1:path+[v] for k,path in options.items()};start=v
        start,new=draw.body(start)
        options={k+h:join([p,q]) for k,p in options.items() for h,q in new.items()}
        high=max(high,max(new))
    lo,hi=min(options),max(options)
    # In these synthetic chambers only the first offset is absent.
    assert set(options)=={lo}|set(range(lo+2,hi+1))
    assert hi-2*lo>=hi/5-1 and hi>=lo+high-1
    return start,options,lo+2,hi

def trial():
    f=Drawing()
    # A branching block with alternate pairings between consecutive
    # sites, and a private clean chain leading to each terminal leaf.
    count=rng.randrange(4,20,2)
    names=[f.point() for _ in range(count)]
    f.line(names+names[:1])
    ends=[]; lists=[]
    for start in names:
        endpoint,choices,a,b=menu(f,start)
        y=f.point(True)
        f.edge(endpoint,y)
        choices={k:w+[y] for k,w in choices.items()}
        ends.append(y)
        lists.append((choices,a,b))
    ns=0
    for offset in range(2):
        pairs=[(i,(i+1)%count) for i in range(offset,count,2)]
        boxes=[];ref=[];weights=[]
        active=set()
        for i,j in pairs:
            pi,a,b=lists[i];pj,c,d=lists[j]
            paths={u+v+3:p[::-1]+q for u,p in pi.items() for v,q in pj.items()}
            for price,q in paths.items():
                assert len(q)==price+1
            mid=paths[min(paths)];ref.append(f.check(mid))
            boxes.append((paths,a+c+3,b+d+3))
            weights.append((min(pi)+min(pj),max(pi)+max(pj)))
            assert min(paths)==weights[-1][0]+3
            assert max(paths)==weights[-1][1]+3
            assert all(v in paths for v in range(a+c+3,b+d+4))
            assert not active.intersection((i,j))
            active.update((i,j))
        assert active==set(range(count))
        for index in range(9):
            selected=set();layout=0; error=0
            for (paths,l,r),trace,(d,p) in zip(boxes,ref,weights):
                target=(l if index==0 else r if index==1 else rng.randint(l,r))
                route=paths[target]
                assert f.check(route)==trace
                assert not selected.intersection(route)
                selected.update(route);layout+=len(route)-1
                error+=abs(l-d)+abs(p-r)
                ns+=1
            assert layout==len(selected)-len(pairs)
            assert error==10*len(pairs)
            assert f.marks<=selected
    return ns

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    count=sum(trial() for _ in range(90))
    print("synthetic terminal forests",90)
    print("disjoint layouts and both local pairings",90*2*9)
    print("explicit individual routes checked",count)
    print("all assertions passed")
