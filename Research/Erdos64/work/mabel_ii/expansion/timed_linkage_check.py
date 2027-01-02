"""Finite interfaces for timed_linkage, timed_completion and timed_width."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from random import Random
import networkx as nx

rng=Random(641119)
C=Counter()


def gates():
    for test in range(160):
        l=rng.randint(3,6)
        G=nx.path_graph(l*4)
        for i in range(3*l):
            G.add_edge(i,i+l)
        for _ in range(l*2):
            a,b=rng.sample(range(l*4),2)
            G.add_edge(a,b)
        a,b=-2,-1
        N=nx.DiGraph()
        for v in G:
            N.add_edge(2*v,2*v+1,weight=1,capacity=1)
        for x,y in G.edges:
            N.add_edge(2*x+1,2*y,weight=0)
            N.add_edge(2*y+1,2*x,weight=0)
        for i in range(l):
            N.add_edge(a,2*i,weight=0)
            N.add_edge(2*(i+3*l)+1,b,weight=0)
        old=0
        for j in range(1,l+1):
            N.nodes[a]['demand']=-j
            N.nodes[b]['demand']=j
            m,flow=nx.network_simplex(N)
            H=m-old
            old=m
            # Recover potentials from the primal solution, forcing the marginal.
            R=nx.DiGraph()
            for u,v,data in N.edges(data=True):
                cost=data['weight']
                if not cost or not flow[u][v]:
                    R.add_edge(u,v,weight=cost)
                if flow[u][v]:
                    R.add_edge(v,u,weight=-cost)
            R.add_edge(a,b,weight=H)
            R.add_edge(b,a,weight=-H)
            for v in N:
                R.add_edge(-3,v,weight=0)
            phi=nx.single_source_bellman_ford_path_length(R,-3)
            y={v:max(0,phi[2*v+1]-phi[2*v]-1) for v in G}
            assert H*j-sum(y.values())==m
            D=N.copy()
            for v,t in y.items():
                assert not t or flow[2*v][2*v+1]==1
                D[2*v][2*v+1]['weight']=1+t
                C['positive delays']+=int(t>0)
            d=nx.single_source_dijkstra_path_length(D,a)
            assert d[b]==H
            assert all(max(d[2*i],d[2*k])<=min(d[2*i+1],d[2*k+1]) for i,k in G.edges)
            for u,v in D.edges:
                if flow[u][v]:
                    assert d[v]==d[u]+D[u][v]['weight']
            C['minimum-cost ranks']+=1


def greedy(x,graph):
    w=lambda i,j,active:max(x[i],x[j]) if active else abs(x[i]-x[j])
    edges=sorted([(w(*e),*e) for e in graph],reverse=True)
    used=set()
    selected=[]
    for cost,i,j,active in edges:
        if i not in used and j not in used:
            used.update([i,j])
            selected.append((i,j,active,cost))
    return selected


def motion():
    for _ in range(3000):
        h=rng.randint(2,15)
        # x is scaled by 16, y by 32. Test thresholds at half-integers.
        x=[rng.randint(0,16) for _ in range(h)]
        graph=[(i,j,rng.randrange(3)==0) for i,j in combinations(range(h),2) if rng.randrange(4)==0]
        graph+=[(i,i,True) for i in range(h) if rng.randrange(4)==1]
        match=greedy(x,graph)
        y=[2*u for u in x]
        E=sum(t*t for i,j,a,t in match)
        for i,j,a,t in match:
            y[i]=y[j]=0 if a else x[i]+x[j]
        assert sum(4*z*z-w*w for z,w in zip(x,y))>=2*E
        total=0
        for level in range(1,32,2):
            covered=set()
            for i,j,a,t in match:
                if level<=2*t or abs(2*x[i]-level)<=2*t or abs(2*x[j]-level)<=2*t:
                    covered.update([i,j])
            for i,j,a in graph:
                must=(2*x[i]>=level)!=(2*x[j]>=level) or (a and 2*min(x[i],x[j])>=level)
                assert not must or i in covered or j in covered
            total+=len(covered)
        assert total<=10*sum(t for i,j,a,t in match)
        assert sum(t for i,j,a,t in match)**2<=h*E
        C['threshold and energy tests']+=1


def physical():
    for _ in range(350):
        G=nx.Graph()
        m=5
        h=60
        seq=[]
        dur={}
        for i in range(m):
            rail=[]
            x=0
            while x<h:
                new=min(x+rng.choice([1,1,1,1,1,2,4,9]),h)
                v=(i,x)
                rail.append(v)
                dur[v]=(x,new)
                C['straddling sites']+=int(x//10!=(new-1)//10)
                x=new
            nx.add_path(G,rail)
            seq.append(rail)
        plans=[]
        current=list(range(m))
        for left in range(0,h,10):
            options=[]
            for i,row in enumerate(seq):
                options.append({a:v for v in row for a,b in [dur[v]] if left<=a and b<=left+10})
            todo=rng.sample(range(m),m)
            updates={}
            while todo:
                a=todo.pop()
                b=todo.pop() if todo and rng.randrange(3) else a
                if a==b:
                    if len(options[a])<2:
                        continue
                    i,j=sorted(rng.sample(list(options[a]),2))
                    x=options[a][i]
                    y=options[a][j]
                    C['loop changes']+=1
                else:
                    meet=sorted(set(options[a])&set(options[b]))
                    if not meet:
                        continue
                    t=rng.choice(meet)
                    x,y=options[a][t],options[b][t]
                    C['two-way swaps']+=1
                z=('off',a,left)
                w=('alt',a,left)
                nx.add_path(G,[x,z,y])
                nx.add_path(G,[x,z,w,y])
                updates[a]=(x,y,b,z,w)
                if a!=b:
                    updates[b]=(y,x,a,z,w)
            plans.append(updates)
        end=[]
        for start in range(m):
            nxt=start
            prefix=0
            path=[]
            alt=[]
            for updates in plans:
                if nxt not in updates:
                    continue
                x,y,b,z,w=updates[nxt]
                i=seq[nxt].index(x)
                assert prefix<=i
                path+=seq[nxt][prefix:i+1]+[z]
                alt.append((z,w))
                nxt=b
                prefix=seq[nxt].index(y)
            path+=seq[nxt][prefix:]
            end.append(nxt)
            for choice in product([False,True],repeat=len(alt)):
                dic={q[0]:q[1] for q,v in zip(alt,choice) if v}
                real=[]
                for v in path:
                    real.append(v)
                    if v in dic:
                        if G.has_edge(dic[v],real[-2]):
                            real[-1:]=[dic[v],v]
                        else:
                            real.append(dic[v])
                assert nx.is_simple_path(G,real)
                assert len(real)==len(path)+sum(choice)
                C['single physical lifts with selected options']+=1
        assert sorted(end)==list(range(m))


def margins():
    for i,l in product(range(1,100),range(1,30)):
        w=F(i,2300)
        d=(w+F(1,23))/2
        e=(8*d+(1-7*d)/2)/2
        assert 1+w-e<1-7*d and 2*e<1-7*d and w<d
        for c in (4,16):
            tau=F(l,30)*w/(3*c)
            t=(tau+w/(3*c))/2
            v=(w/c-3*t)/3
            assert v>0 and c*(3*t+2*v)<w
            assert 2*t<2*t+v and tau<t<t+v
            C['width and fan exponent checks']+=1
    for _ in range(400):
        m=rng.randint(30,200)
        p=rng.sample(range(1,m),rng.randint(2,25))
        q=[0]+p+[m]
        intervals=[set(range(min(x,y),max(x,y))) for x,y in zip(q,q[1:])]
        for e in list(intervals):
            rest=list(intervals)
            rest.remove(e)
            if e<=set().union(*rest):
                intervals=rest
        use=Counter(x for e in intervals for x in e)
        assert len(use)==m and max(use.values())<=2
        C['minimal arc covers']+=1


if __name__=='__main__':
    gates()
    motion()
    physical()
    margins()
    for key in sorted(C):
        print(key,C[key])
