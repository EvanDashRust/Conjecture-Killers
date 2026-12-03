"""Check exact attainable step-two path intervals in surviving strip words.

For a tile the two starts stay on their own rail at the far cut. For each
start, maximize (upper - 2*lower) over genuine step-two path intervals.
Two nonnegative charges in sum suffice after concatenating tiles around
a cyclic word, since one of the two global rails has nonnegative total.
"""
import json
from collections import defaultdict
import sys
from prisms import HERE, winding


def advance(state, letter):
    r,a,b=letter
    u,v,x,y=state
    return ((u | v<<r)<<a,(v | u<<r)<<b,(x | y<<r)<<a,(y | x<<r)<<b)


def interval(bits):
    best=(-10**9,0,0)
    low=None
    for i in range((bits & -bits).bit_length()-1,bits.bit_length()+2,2):
        if (bits>>i)&1:
            if low is None:
                low=i
        elif low is not None:
            best=max(best,(i-2-2*low,low,i-2))
            low=None
    return best


def read():
    return [tuple(map(tuple,w)) for w in json.loads((HERE/'strip_language.json').read_text())['recurrent']]


def test(max_length, goal=0):
    words=read()
    transitions=defaultdict(list)
    previous={}
    for w in words:
        transitions[w[:-1]].append((w[1:],w[-1]))
        previous[w[:-1],(1,0,0,1)]=()
    report=[]
    for t in range(1,max_length+1):
        after={}
        for (s,st),example in previous.items():
            for s1,l in transitions[s]:
                key=(s1,advance(st,l))
                if key not in after:
                    after[key]=example+(l,)
        costs={z:interval(z)[0] for s,st in after for z in st}
        scores=[(costs[st[0]]+costs[st[3]],w) for (s,st),w in after.items()]
        worst,w=min(scores)
        swap=min(costs[st[1]]+costs[st[2]] for s,st in after)
        print(t,len(after),'straight',worst,'swapped',swap,flush=True)
        report.append(dict(length=t,states=len(after),worst=worst,min_swap=swap,word=w))
        previous=after
        (HERE/'tile_scores.json').write_text(json.dumps(report,indent=1)+'\n')
        if len(after)>250000:
            break


if __name__=='__main__':
    test(int(sys.argv[1]))
