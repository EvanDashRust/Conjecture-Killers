"""Greedily reduce block sizes, checking every affected external cycle by Dijkstra."""
from pathlib import Path
import heapq,json,random,sys
from f6_mark import HERE,read_g6

def optimize(adj,initial,seed,rounds):
    rng=random.Random(seed);n=len(adj)
    states=[(15,k) for k in initial]
    def arm(s,j):
        kind,k=s
        return 1 if kind==3 or j==k else 2 if kind==7 else 3
    lookup=[{u:j for j,u in enumerate(row)} for row in adj]
    weight=[[0,0,0] for row in adj]
    def install(v,s):
        states[v]=s
        for j,u in enumerate(adj[v]):
            k=lookup[u][v];w=arm(s,j)+arm(states[u],k)
            weight[v][j]=weight[u][k]=w
    for v,s in enumerate(states):install(v,s)
    def local(v):
        res=[]
        for j,u in enumerate(adj[v][:2]):
            q=[(0,u)];d={u:0};targets=set(adj[v][j+1:])
            while q and targets:
                dist,x=heapq.heappop(q)
                if dist!=d[x]:continue
                targets.discard(x)
                for y,w in zip(adj[x],weight[x]):
                    if y==v:continue
                    dd=dist+w
                    if dd<d.get(y,10000):d[y]=dd;heapq.heappush(q,(dd,y))
            for k in range(j+1,3):
                y=adj[v][k]
                res.append((j,k,d.get(y,10000)+arm(states[u],lookup[u][v])+arm(states[y],lookup[y][v])))
        return res
    def fit(v,cap,dist):
        options=[]
        for kind in [3,7,15]:
            if kind>cap:continue
            for k in range(3):
                s=kind,k
                ds=[d+arm(s,i)+arm(s,j) for i,j,d in dist]
                if min(ds)>64:
                    options.append((-kind,min(ds),sum(ds),rng.random(),s))
            if options:return max(options)[-1]
        raise AssertionError('existing state disappeared')
    best=15*n;beststates=states.copy()
    for r in range(rounds):
        if r:
            for v,s in enumerate(beststates):install(v,s)
            # Reverting modules to H15 with the same distinguished port only increases weights.
            weak=[v for v,s in enumerate(states) if s[0]<15]
            for v in rng.sample(weak,min(len(weak),2+rng.randrange(1+len(weak)//3))):
                install(v,(15,states[v][1]))
        order=list(range(n));rng.shuffle(order)
        for v in order:install(v,fit(v,states[v][0],local(v)))
        value=sum(s[0] for s in states)
        if value<best:
            best=value;beststates=states.copy()
            z=dict(base=f'n{n}_k3_g15.g6',order=best,indices=[k for t,k in states],
                sevens=[v for v,(t,k) in enumerate(states) if t==7],triangles=[v for v,(t,k) in enumerate(states) if t==3])
            (HERE/f'f6_{n}_greedy_{seed}.json').write_text(json.dumps(z,indent=2)+'\n')
            print(r,best,len(z['sevens']),len(z['triangles']),flush=True)

if __name__=='__main__':
    a=read_g6(HERE/'n620_k3_g15.g6');start=[row.index((v-1)%620) for v,row in enumerate(a)]
    optimize(a,start,int(sys.argv[1]),int(sys.argv[2]))
