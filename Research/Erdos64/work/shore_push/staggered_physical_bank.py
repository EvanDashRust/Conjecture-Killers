"""Check exact switches with staggered middle sockets and nonunit physical arms."""
from itertools import accumulate
import json

class Graph:
    def __init__(self):
        self.adj=[]
    def vertex(self):
        self.adj.append(set())
        return len(self.adj)-1
    def route(self,a,b,length):
        route=[a]+[self.vertex() for _ in range(length-1)]+[b]
        for u,v in zip(route,route[1:]):
            assert u!=v and v not in self.adj[u]
            self.adj[u].add(v)
            self.adj[v].add(u)
        return route
    def line(self,sites,pitches):
        result=[sites[0]]
        offsets=[0]
        for i,pitch in enumerate(pitches):
            result+=self.route(sites[i],sites[i+1],pitch)[1:]
            offsets.append(len(result)-1)
        return result,offsets

def verify(r,R,n=1200):
    graph=Graph()
    mid=[graph.vertex() for _ in range(2*n)]
    upper=[graph.vertex() for _ in range(n)]
    lower=[graph.vertex() for _ in range(n)]
    center,co=graph.line(mid,[1+(i%5==1) for i in range(2*n-1)])
    up,uo=graph.line(upper,[1+(i%7==6) for i in range(n-1)])
    down,lo=graph.line(lower,[1+(i%5==0) for i in range(n-1)])
    # A 30-column shift matches both lower and central local shapes.
    # Upper pitches do not affect the two bank gains.
    up_arm=[graph.route(mid[2*i],upper[i],R) for i in range(n)]
    low_arm=[graph.route(mid[2*i+1],lower[i],r) for i in range(n)]
    marks=list(range(2,n-63,90))
    def cycle(i,j,bits):
        start,end=marks[i],marks[j]
        route=[mid[2*start]]
        pos=co[2*start]
        excursions=[]
        for k,b in enumerate(bits,i):
            a=marks[k]+30
            if b:
                excursions += [(a-1,a),(a+30,a+31)]
            else:
                excursions.append((a-1,a+1))
        for left,right in excursions:
            x,y=co[2*left+1],co[2*right+1]
            route+=center[pos+1:x+1]+low_arm[left][1:]
            route+=down[lo[left]+1:lo[right]+1]+low_arm[right][-2::-1]
            pos=y
        route+=center[pos+1:co[2*end]+1]+up_arm[end][1:]
        route+=list(reversed(up[uo[start]:uo[end]]))+up_arm[start][-2:0:-1]
        assert len(set(route))==len(route)
        assert all(y in graph.adj[x] for x,y in zip(route,route[1:]+route[:1]))
        return route
    prefix=[0]+list(accumulate(len(cycle(i,i+1,[0]))-2*R for i in range(len(marks)-1)))
    checked=0
    dyadic=[]
    for i in range(len(marks)):
        for j in range(i+1,len(marks)):
            base=prefix[j]-prefix[i]+2*R
            for k in (0,(j-i)//2,j-i):
                route=cycle(i,j,[1]*k+[0]*(j-i-k))
                assert len(route)==base+2*r*k
                checked+=1
            D=1<<(base-1).bit_length()
            if (D-base)%(2*r)==0 and (D-base)//(2*r)<=j-i:
                k=(D-base)//(2*r)
                assert len(cycle(i,j,[1]*k+[0]*(j-i-k)))==D
                dyadic.append([D,i,j,k])
    return dict(r=r,R=R,vertices=len(graph.adj),marks=len(marks),checked=checked,dyadic=dyadic[:3])

if __name__=='__main__':
    for r,R in ((3,4),(4,12),(6,8)):
        print(json.dumps(verify(r,R)),flush=True)

