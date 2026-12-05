"""Finite-memory maximum-density test, with a certificate if a quarter is an upper bound."""
from argparse import ArgumentParser
from collections import deque


def run(last):
    distances=[1]+[(1<<k)-2 for k in range(2,(last+2).bit_length()) if (1<<k)-2<=last]
    assert max(distances)==last
    conflict=sum(1<<(d-1) for d in distances)
    cut=(1<<last)-1
    states=[0]
    index={0:0}
    edges=[]
    for mask in states:
        links=[]
        for bit in range(1+int(not mask&conflict)):
            nxt=((mask<<1)|bit)&cut
            if nxt not in index:
                index[nxt]=len(states)
                states.append(nxt)
            links.append((index[nxt],4*bit-1))
        edges.append(links)
    n=len(states)
    print('last',last,'masks',n,flush=True)
    # Every state is reachable from zero. A weight-improving predecessor cycle
    # gives an explicit periodic word; a fixed potential certifies the upper bound.
    potential=[0]*n
    depth=[0]*n
    pred=[None]*n
    q=deque(range(n))
    queued=set(range(n))
    rounds=0
    while q:
        u=q.popleft()
        queued.remove(u)
        for v,w in edges[u]:
            if potential[v]>=potential[u]+w:
                continue
            potential[v]=potential[u]+w
            pred[v]=(u,w)
            depth[v]=depth[u]+1
            if rounds%1000==0 or depth[v]>=n:
                trail={}
                t=v
                while t not in trail and pred[t] is not None:
                    trail[t]=len(trail)
                    t=pred[t][0]
                if t in trail:
                    cyc=list(trail)[trail[t]:]
                    weights=[pred[j][1] for j in reversed(cyc)]
                    assert sum(weights)>0
                    print('positive periodic word',len(cyc),''.join('1' if w==3 else '0' for w in weights))
                    return
            if v not in queued:
                queued.add(v)
                q.append(v)
            rounds+=1
    assert all(potential[v]>=potential[u]+w for u,links in enumerate(edges) for v,w in links)
    print('all potentials checked; max excess per finite interval',max(potential)-min(potential))


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('last',type=int,nargs='+')
    for d in p.parse_args().last:
        run(d)
