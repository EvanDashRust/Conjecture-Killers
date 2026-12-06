"""Finite plus parametric certificate for every length of a chordless completed-cell word."""
from collections import Counter
import json
from short_word_coverage import (advance, alphabet, bounds, certificate, potentials, shifts)


def interval(lo,hi):
    return ((1<<(hi-lo+1))-1)<<lo


def centered(bits,c):
    assert bits & (1<<c)
    lower=c
    upper=c
    while lower and bits & (1<<(lower-1)):
        lower-=1
    while bits & (1<<(upper+1)):
        upper+=1
    return lower,upper


def stretched(bits,c,t):
    return ((bits & ((1<<(c+1))-1))<<(2*t) |
            interval(c+2*t,c+4*t) |
            ((bits>>c)<<(c+4*t)))


def centered_certificate(a,rich,c,distance,width):
    for p in (0,1):
        seg=[centered(a[2*p+i],c) for i in (0,1)]
        lo=[max(seg[i][0],seg[1-i][0]-1) for i in (0,1)]
        hi=[min(seg[i][1],seg[1-i][1]+1) for i in (0,1)]
        if min(hi[i]-lo[i] for i in (0,1))>=width:
            s=(lo[1]-lo[0],hi[1]-hi[0],rich)
            if hi[0]-2*lo[0]+distance[s,p]>=-2:
                return True
    return False


def run():
    labels={r:set() for r in (False,True)}
    layer=set()
    for (rich,raw),name in alphabet().items():
        t=shifts(raw)
        labels[rich].add(t)
        if rich:
            layer.add((True,advance((1,0,0,1),t)))
    potentials_by_state=potentials()
    width=max(max(d for row in t for d in row)-min(d for row in t for d in row)+2
              for ts in labels.values() for t in ts)
    max_cost=max(d for ts in labels.values() for t in ts for row in t for d in row)
    base=55
    counts=Counter()
    for n in range(1,base+1):
        exceptions=set()
        for rich,a in layer:
            counts['finite_states']+=1
            if n>=3 and not rich:
                diag=a[0]|a[3]
                assert any(diag & (1<<(1<<t)) for t in range(2,diag.bit_length().bit_length()))
            if not certificate(a,rich,potentials_by_state,width):
                exceptions.add((rich,a))
        if n<base:
            layer={(r,advance(a,t)) for was,a in exceptions
                   for r in (False,True) if not (r and was) for t in labels[r]}
    split=3*base
    homologues={(r,tuple(stretched(s,split,1) for s in a)) for r,a in exceptions}
    for was,a in exceptions:
        for s in a:
            fill=interval(split-max_cost-3,split+max_cost+3)
            assert s&fill==fill
        if not was:
            low,high=centered(a[0]|a[3],split)
            assert high>=2*low-2
        for rich in (False,True):
            if was and rich:
                continue
            for t in labels[rich]:
                b=advance(a,t)
                if centered_certificate(b,rich,split+3,potentials_by_state,width):
                    counts['parametric_absorptions']+=1
                else:
                    assert (rich,b) in homologues
                    counts['parametric_recurrences']+=1
    print(json.dumps(dict(base=base,width=width,max_local_cost=max_cost,
                          exceptional_matrices=len(exceptions),counts=dict(counts)),sort_keys=True))


if __name__=='__main__':
    run()
