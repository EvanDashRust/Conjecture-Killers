"""Attempt the unrestricted weighted-prism implication. Allow every physical
route weight in {1,2,3}; reject a substring with a dyadic rectangle immediately.
Local mating tests then use the same crossing-boundary certificates. Each run
records the exact width reached and counts. No order-exhaustion inference.
"""
from itertools import product
from collections import Counter
import json
import sys
from language import components
from prisms import HERE, dyadic
from strip import local

alphabet=list(product(range(1,4),repeat=3))


def follows(x,y):
    return (sum(x)+y[0])%2==0


def bad_rectangle(word):
    last=len(word)-1
    # r_0 belongs to the left OUTSIDE vertex in a local matching window,
    # but its entire rung and both rails exist in the actual cylindrical prism.
    for j in range(last):
        cost=word[j][0]+word[-1][0]+sum(a+b for r,a,b in word[j:last])
        if dyadic(cost):
            return True
    return False


def explore(max_width,output='all_prism_language.json'):
    previous={(l,) for l in alphabet}
    stats=[]
    rejected=[]
    for width in range(1,max_width+1):
        keep=[]
        cache={}
        direct=0
        for w in sorted(previous):
            for l in alphabet:
                v=w+(l,)
                if not follows(w[-1],l) or v[1:] not in previous:continue
                if bad_rectangle(v):
                    direct+=1
                    rejected.append(v)
                    continue
                # Exchange both rails simultaneously before memoizing the local patch.
                data=(v[0][1:],v[1:])
                swapped=((v[0][2],v[0][1]),tuple((r,b,a) for r,a,b in v[1:]))
                key=min(data,swapped)
                if key not in cache:cache[key]=local(v)['feasible']
                if cache[key]:keep.append(v)
                else:rejected.append(v)
        recurrent,ids=components(keep)
        previous=set(recurrent)
        kinds=Counter(ids[w[:-1]] for w in recurrent)
        stats.append(dict(width=width,rectangle=direct,tests=len(cache),local_allowed=len(keep),
                          recurrent=len(previous),component_edge_sizes=sorted(kinds.values(),reverse=True)))
        print(stats[-1],flush=True)
        (HERE/output).write_text(json.dumps(dict(stats=stats,recurrent=sorted(previous),
              minimal_rejected=rejected),separators=(',',':'))+'\n')


if __name__=='__main__':
    sys.setrecursionlimit(100000)
    explore(int(sys.argv[1]),*(sys.argv[2:]))
