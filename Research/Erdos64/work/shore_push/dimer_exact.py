"""Enumerate lexicographically first representatives of partially commutative gate words."""
from dimer_walk import seed,edges,choices,flip,step,edge_id
from collections import Counter
import argparse

def enumerate_words(cap, mates):
    root = seed(((1,2),(4,5)) if mates else ())
    counts = Counter()
    longest = ()
    # Every nonempty schedule has a color-preserving relabeling of its first gate to these cases.
    first = [(0,3),(0,4),(1,3),(1,4)] if mates else [(0,3)]
    overlap = [sum(1<<i for i,f in enumerate(edges) if set(e)&set(f)) for e in edges]
    def walk(word, state, colors, taboo):
        nonlocal longest
        counts[len(word)]+=1
        if len(word)>len(longest):
            longest=word
        for e in choices(colors):
            if taboo & (1<<e):
                continue
            nxt=step(state,e,cap)
            if nxt is None:
                continue
            # e blocks every disjoint smaller letter until that smaller letter encounters a dependency.
            next_taboo = (taboo|((1<<e)-1)) & ~overlap[e]
            walk(word+(e,),nxt,flip(colors,e),next_taboo)
    for f in first:
        e=edge_id[f]
        s=step(root,e,cap)
        if s is not None:
            walk((e,),s,flip(7,e),((1<<e)-1)&~overlap[e])
    print("cap",cap,"mates",mates,"count by length",sorted(counts.items()),flush=True)
    print("longest",len(longest),[edges[e] for e in longest],flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--cap",type=int,default=16)
    ap.add_argument("--mates",action="store_true")
    args=ap.parse_args()
    enumerate_words(args.cap,args.mates)
