"""Exact joint fold / shortcut / retain test on a physical star of branches.

Core labels are 0..n-1.  Branch-local vertices 0,1 mean hub and gate.
Other local vertices are private to that branch.  Unit edges only.
--control permits declared degree losses in synthetic examples.
"""
from dataclasses import dataclass
from itertools import combinations
import argparse
import json
from pathlib import Path

import networkx as nx


def power(n):
    return n>=4 and not n&(n-1)


def graph(n,edges):
    g=nx.Graph()
    g.add_nodes_from(range(n))
    for u,v in edges:
        if u==v or not (0<=u<n and 0<=v<n) or g.has_edge(u,v):
            raise ValueError("invalid simple graph")
        g.add_edge(u,v)
    return g


def check_old(g):
    if any(power(len(p)) for p in nx.simple_cycles(g)):
        raise ValueError("original graph contains a dyadic cycle")


@dataclass
class Rules:
    parent: object
    folded: frozenset
    initial: dict
    forces: dict
    bans: dict
    arcs: dict
    conflicts: dict
    fail: object = None

    def close(self,seed=()):
        if self.fail:
            return dict(safe=False,reason=self.fail)
        why={}
        for s in sorted(seed):
            if s not in self.parent.gates-self.folded:
                raise ValueError("invalid seed")
            why[s]=["seed"]
        for s in sorted(self.forces):
            why.setdefault(s,self.forces[s])
        work=list(why)
        for i in work:
            for j,witness in self.arcs.get(i,{}).items():
                if j not in why:
                    why[j]=["from",i,witness]
                    work.append(j)
        closure=set(work)
        ans=dict(safe=False,shortcuts=sorted(closure),steps=why)
        for v in work:
            if v in self.bans:
                ans["reason"]=["forbidden",v,self.bans[v]]
                return ans
        for (v,u),record in self.conflicts.items():
            if v in closure and u in closure:
                ans["reason"]=["collision",v,u,record]
                return ans
        h=self.initial["hub"]-sum(self.parent.inward[v][0]-1 for v in closure)
        if h<3:
            ans["reason"]=["hub degree",h]
            return ans
        ans["safe"]=True
        return ans

    def permits(self,S):
        s=set(S)
        assert s<=self.parent.gates-self.folded
        return (not self.fail and not (s & self.bans.keys())
                and self.forces.keys()<=s
                and all(self.arcs.get(i,{}).keys()<=s for i in s)
                and not any(i in s and j in s for i,j in self.conflicts)
                and self.initial["hub"]-sum(self.parent.inward[i][0]-1 for i in s)>=3)


class Hub:
    def __init__(self,data,control=False):
        self.n=data["n"]
        self.core=graph(self.n,data["edges"])
        self.q=data["q"]
        self.direct=set(data["direct"])
        self.control=control
        assert nx.is_biconnected(self.core)
        assert self.direct<=set(self.core) and self.q in self.core
        assert self.q not in self.direct and self.core.degree(self.q)==2
        self.gates=set()
        self.bodies={}
        self.inward={}
        self.menus={}
        for arm in data["arms"]:
            v=arm["gate"]
            assert v in self.core and self.core.degree(v)==2
            assert v!=self.q and v not in self.direct and v not in self.gates
            b=graph(arm["n"],arm["edges"])
            assert len(b)>=3 and not b.has_edge(0,1)
            assert nx.is_connected(b) and nx.is_connected(b.subgraph(set(b)-{0,1}))
            assert all(1<=b.degree(i)<=2 for i in (0,1))
            if not control:
                assert all(b.degree(i)>=3 for i in range(2,len(b)))
            self.gates.add(v)
            self.inward[v]=(b.degree(0),b.degree(1))
            b=nx.relabel_nodes(b,{i:(-1 if i==0 else (v if i==1 else (v,i))) for i in b})
            self.bodies[v]=b
            self.menus[v]={}
            used=set()
            for p in nx.all_simple_paths(b,-1,v):
                self.menus[v].setdefault(len(p)-1,p)
                used.update(p)
            assert used==set(b)
        assert self.gates
        self.old=self.build(set(),set())
        assert self.old.degree(-1)>=3
        if not control:
            assert self.old.degree(-1)>=7
            assert all(self.old.degree(v)>=3 for v in self.old if v!=self.q)
        self.need={v:min(self.old.degree(v),3) for v in self.old}
        check_old(self.old)

    def build(self,F,S):
        F,S=set(F),set(S)
        assert not F&S and F|S<=self.gates
        g=nx.Graph()
        g.add_nodes_from(set(self.core)-F)
        g.add_node(-1)
        for a,b in self.core.edges():
            u,v=(-1 if a in F else a),(-1 if b in F else b)
            if u!=v:
                g.add_edge(u,v)
        g.add_edges_from((-1,v) for v in S|self.direct)
        for v in self.gates-F-S:
            g.add_edges_from(self.bodies[v].edges)
        return g

    def rules(self,F):
        F=frozenset(F)
        assert F<=self.gates
        V=self.gates-F
        g=self.core.subgraph(set(self.core)-F)
        T=self.direct | set(nx.node_boundary(self.core,F))
        h=len(T)+sum(self.inward[v][0] for v in V)
        rule=Rules(self,F,{"hub":h,"direct":sorted(T)},{},{},{},{})
        for v in sorted(g):
            n=g.degree(v)+int(v in T)+(self.inward[v][1] if v in V else 0)
            if n<self.need[v]:
                rule.fail=["low",v,n]
                return rule
        for v in sorted(V&T):
            rule.bans[v]=["duplicate shortcut",v]

        # Each record gives actual lengths of the two hub approaches
        # and a simple path in the punctured core. No internal folded site.
        options=[(u,1,None) for u in sorted(T)]
        for u in sorted(V):
            if u not in T:
                options.append((u,1,1))
            options.extend((u,a,0) for a in sorted(self.menus[u]))
        bypair={}
        for (u,a,i),(v,b,j) in combinations(options,2):
            if u==v and i is not None and j is not None:
                continue
            if i==j==0:
                continue  # already in the original
            if (u,v) not in bypair:
                bypair[u,v]={}
                if u==v:
                    bypair[u,v][0]=[u]
                else:
                    for p in nx.all_simple_paths(g,u,v):
                        bypair[u,v].setdefault(len(p)-1,p)
            for d,path in bypair[u,v].items():
                if not power(a+b+d):
                    continue
                rec=[u,a,i,v,b,j,path]
                if i is None and j is None:
                    rule.fail=["fixed collision",rec]
                    return rule
                if i is None:
                    (rule.forces if j==0 else rule.bans).setdefault(v,rec)
                elif i==j==1:
                    rule.conflicts.setdefault((u,v),rec)
                elif i==1 and j==0:
                    rule.arcs.setdefault(u,{}).setdefault(v,rec)
                elif j==1 and i==0:
                    rule.arcs.setdefault(v,{}).setdefault(u,rec)
                else:
                    raise AssertionError(rec)
                break
        return rule

    def search(self,all_cases=False):
        keys=sorted(self.gates)
        for j in range(len(keys)+1):
            for F in combinations(keys,j):
                rules=self.rules(F)
                for seed in ([()] if F else [(v,) for v in keys]):
                    ans=rules.close(seed)
                    yield {"folded":list(F),"seed":list(seed),**ans}
                    if ans["safe"] and not all_cases:
                        return


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file",type=Path)
    ap.add_argument("--control",action="store_true")
    ap.add_argument("--all",action="store_true")
    ap.add_argument("--certificate",type=Path)
    a=ap.parse_args()
    h=Hub(json.loads(a.file.read_text()),a.control)
    cert=list(h.search(a.all))
    ok=[i for i in cert if i["safe"]]
    print(json.dumps({"control":a.control,"cases":len(cert),"safe_cases":len(ok),
                      "first":ok[0] if ok else None},sort_keys=True))
    if a.certificate:
        a.certificate.write_text(json.dumps(cert,indent=2)+"\n",encoding="utf8",newline="\n")
