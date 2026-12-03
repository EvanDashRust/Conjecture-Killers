"""Finite path-profile grammar for a connected, unmarked branch behind three sites."""

from itertools import combinations
from collections import defaultdict
import argparse
import json


PAIRS=((0,1),(0,2),(1,2))


class Grammar:
    def __init__(self, horizon):
        self.horizon=horizon
        self.mask=(1 << (horizon+1))-1
        self.dyadic=sum(1 << (1 << j) for j in range(2,horizon.bit_length()) if 1 << j <= horizon)
        self.joins={}

    def sums(self,a,b):
        key=(min(a,b),max(a,b))
        if key not in self.joins:
            x,y=key
            z=0
            while x:
                bit=x & -x
                z |= y << (bit.bit_length()-1)
                x-=bit
            self.joins[key]=z & self.mask
        return self.joins[key]

    def compose(self, children, direct, terminal_count=3):
        # start, finish, hidden port mask, available lengths, resource bit
        moves=[[] for _ in range(4)]
        def add(p,q,hidden,lengths,rid):
            if lengths:
                moves[p].append((q,hidden,lengths,rid))
                moves[q].append((p,hidden,lengths,rid))
        for i,(labels,state) in enumerate(children):
            for j,(s,t) in enumerate(PAIRS):
                k=3-s-t
                add(labels[s],labels[t],0,state[1][2*j],1<<i)
                add(labels[s],labels[t],1<<labels[k],state[1][2*j+1],1<<i)
        for i,(p,q) in enumerate(direct,len(children)):
            add(p,q,0,2,1<<i)
        profile=[0]*6
        for start in range(4):
            stack=[(start,1<<start,0,1)]
            while stack:
                end,used,resources,lengths=stack.pop()
                for nxt,hidden,length_options,resource in moves[end]:
                    if resources & resource or hidden & used:
                        continue
                    if nxt!=start and used & (1<<nxt):
                        continue
                    totals=self.sums(lengths,length_options)
                    if not totals:
                        continue
                    if nxt==start:
                        if totals & self.dyadic:
                            return None
                        continue
                    sites=used|hidden|(1<<nxt)
                    if start<nxt<terminal_count:
                        index=2*PAIRS.index((start,nxt))+int(bool(sites & (1<<(3-start-nxt))))
                        profile[index] |= totals
                    stack.append((nxt,sites,resources|resource,totals))
        return tuple(profile)

    def children(self,states,limits,maximum):
        # For building a branch the newly internal site is labelled 3.
        options=[((3,a,b),j,state) for a,b in PAIRS for j,state in enumerate(states)]
        def fill(start,deg,chosen):
            yield deg,chosen
            if len(chosen)==maximum:
                return
            for ix in range(start,len(options)):
                labels,_,state=options[ix]
                ds=list(deg)
                for q,r in zip(labels,state[0]):
                    ds[q]+=r
                if all(ds[j]<=limits[j] for j in range(3)):
                    yield from fill(ix,ds,chosen+[(labels,state)])
        yield from fill(0,[0]*4,[])

    def branch(self,states,cap=(2,2,2),maximum=3):
        for deg,chosen in self.children(states,cap,maximum):
            for ports in range(8):
                direct=[(q,3) for q in range(3) if ports & (1<<q)]
                if deg[3]+len(direct)<3:
                    continue
                d=tuple(deg[q]+bool(ports & (1<<q)) for q in range(3))
                if not all(1<=x<=limit for x,limit in zip(d,cap)):
                    continue
                yield d,chosen,direct


def dominates(a,b):
    return all(x & ~y==0 for x,y in zip(a,b))


def audit(horizon,max_rounds,limit):
    grammar=Grammar(horizon)
    frontier={}
    for rnd in range(1,max_rounds+1):
        states=[(d,p) for d,pp in sorted(frontier.items()) for p in sorted(pp)]
        new={d:set(pp) for d,pp in frontier.items()}
        glues=0
        for d,chosen,direct in grammar.branch(states):
            glues+=1
            if glues>limit:
                print(json.dumps(dict(round=rnd,partial=True,glues=glues-1,
                                      current_size=sum(map(len,new.values())))),flush=True)
                return
            p=grammar.compose(chosen,direct)
            if p is None:
                continue
            group=new.setdefault(d,set())
            if not any(dominates(old,p) for old in group):
                group.difference_update([old for old in group if dominates(p,old)])
                group.add(p)
        print(json.dumps(dict(round=rnd,glues=glues,profiles=sum(map(len,new.values())),
                              classes={str(d):len(v) for d,v in sorted(new.items())})),flush=True)
        if new==frontier:
            return new,grammar
        frontier=new


def root_test(frontier,grammar):
    states=[(d,p) for d,pp in sorted(frontier.items()) for p in sorted(pp)]
    totals=defaultdict(int)
    for i,one in enumerate(states):
        for two in states[i:]:
            deg=tuple(x+y for x,y in zip(one[0],two[0]))
            if deg[:2]!=(2,2) or deg[2]<3:
                continue
            totals["two_components"]+=1
            if grammar.compose([((0,1,2),one),((0,1,2),two)],[],terminal_count=0) is not None:
                print("root_survivor",one,two)
                return False
    for deg,chosen,direct in grammar.branch(states,cap=(2,2,9),maximum=4):
        joins=direct+[(p,2) for p in (0,1) if deg[p]==1]
        if deg[2]+(2-deg[0])+(2-deg[1])<3:
            continue
        totals["one_component"]+=1
        if grammar.compose(chosen,joins,terminal_count=0) is not None:
            print("root_survivor",deg,chosen,joins)
            return False
    print("root_exclusions",json.dumps(totals,sort_keys=True),flush=True)
    return True


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--horizon",type=int,default=8)
    parser.add_argument("--rounds",type=int,default=6)
    parser.add_argument("--glues",type=int,default=100000)
    parser.add_argument("--root",action="store_true")
    args=parser.parse_args()
    result=audit(args.horizon,args.rounds,args.glues)
    print("fixed_point",result is not None)
    if result and args.root:
        print("all_roots_excluded",root_test(*result))
