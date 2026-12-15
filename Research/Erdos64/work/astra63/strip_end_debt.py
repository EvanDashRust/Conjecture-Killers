"""Physically reconstruct and independently check a penultimate strip in each relaxation."""
import json
from pathlib import Path
from itertools import combinations
from strip_degree_replay import run


def exact(g, ports, bound, banned):
    masks=[0]*6
    for i,j in combinations(range(3),2):
        s,t=ports[i],ports[j]
        omit=3-i-j
        def path(u,visited,length):
            if u==t:
                masks[2*omit+int(ports[omit] in visited)] |= 1<<length
            elif length<bound:
                for w in g[u]-visited:
                    path(w,visited|{w},length+1)
        path(s,{s},0)
    found=set()
    for s in g:
        def circuit(p):
            if len(p)>=3 and s in g[p[-1]] and p[1]<p[-1]:
                found.add(len(p))
            if len(p)<bound:
                for w in g[p[-1]]:
                    if w>s and w not in p:
                        circuit(p+[w])
        circuit([s])
    assert not found & banned
    return tuple(masks),sorted(found)


def example(cubic):
    initial,chain=run(cubic)
    cap=3 if cubic else 4
    bound=16 if cubic else 8
    banned={3,4,8,16} if cubic else {4,8}
    g={v:set() for v in range(3)}
    credits=dict(enumerate(initial[0]))
    ports=(0,1,2)
    def site():
        n=len(g)
        g[n]=set()
        return n
    def link(a,b):
        assert b not in g[a] and a!=b
        g[a].add(b)
        g[b].add(a)
    for state,p,q,tripod,star in chain:
        four=(site(),)+tuple(ports[i] for i in p)
        for k in star:
            link(four[3],four[k])
        if tripod is not None:
            extra=site()
            for j,v in enumerate(four):
                if j!=tripod:
                    link(extra,v)
        ports=tuple(four[i] for i in q)
        charged=lambda v:len(g[v])+credits.get(v,0)
        assert all((charged(u)==3 if cubic else charged(u)>=4) for u in g if u not in ports)
        actual,evidence=exact(g,ports,bound,banned)
        assert actual==state[1]
        assert tuple(min(cap,charged(u)) for u in ports)==state[0]
    print("physical relaxation","cubic" if cubic else "four-connected",
          "layers",len(chain),"order",len(g),"left credits",initial[0],
          "cycles through bound",evidence)
    return dict(layers=len(chain),n=len(g),edges=sorted([u,w] for u in g for w in g[u] if u<w),
                left_sites=[0,1,2],exterior_incidence_credits_on_left=initial[0],
                right_sites=ports,cutoff=bound,cycle_lengths_through_cutoff=evidence)


if __name__=="__main__":
    out={name:example(flag) for name,flag in (("cubic",True),("four_connected",False))}
    Path(__file__).with_name("strip_end_debt.json").write_text(json.dumps(out,indent=2)+"\n")
