"""Find and replay an exact dyadic lifting certificate in a chain of cubic diamonds."""

import argparse
from pathlib import Path
import json

from mixed_ring_automaton import subset_digits


def after(rel, following):
    def compose(sites):
        out = 0
        while sites:
            bit = sites & -sites
            out |= following[bit.bit_length()-1]
            sites ^= bit
        return out
    return tuple(compose(bits) for bits in rel)


def zero_relations(menu):
    # States are (carry for total number, carry for charged length).
    states=[(n,w) for n in range(len(menu)+1) for w in range(sum(menu)+2)]
    idx={s:i for i,s in enumerate(states)}
    rel=[]
    for multiplicity_bit in (0,1):
        rows=[]
        for n,w in states:
            dest={( (n+k)//2, (w+z)//2 ) for k,z in subset_digits(menu)
                  if (n+k)%2 == multiplicity_bit and (w+z)%2==0}
            rows.append(sum(1<<idx[s] for s in dest))
        rel.append(tuple(rows))
    return tuple(1<<i for i in range(len(states))),rel


def deletion(menu, count, start_bit):
    identity, transitions = zero_relations(menu)
    bits = [(count>>j)&1 for j in range(count.bit_length())]
    # Keep the top bit in the unchanged high suffix.
    end=len(bits)-1
    if start_bit>=end:
        return None
    prefixes = {start_bit:identity}
    for j in range(start_bit,end):
        prefixes[j+1]=after(prefixes[j],transitions[bits[j]])
    suffixes={end:identity}
    for j in reversed(range(start_bit,end)):
        suffixes[j]=after(transitions[bits[j]],suffixes[j+1])
    seen={}
    for j in range(start_bit,end+1):
        key=(prefixes[j],suffixes[j])
        if key in seen:
            i=seen[key]
            return i,j,count%(1<<i)+((count>>j)<<i)
        seen[key]=j
    return None


def graph_ring(copies):
    # Oriented K4 minus its terminal edge, with four fresh sites per block.
    edges=[]
    for i in range(copies):
        s=4*i
        edges.extend((s+a,s+b) for a,b in ((0,1),(0,2),(1,2),(1,3),(2,3)))
        edges.append((s+3,4*((i+1)%copies)))
    normalized={tuple(sorted(e)) for e in edges}
    assert len(normalized)==len(edges) and all(u<v for u,v in normalized)
    degrees=[0]*(4*copies)
    for u,v in edges:
        degrees[u]+=1
        degrees[v]+=1
    assert set(degrees)=={3}
    return normalized


def cycle(copies, long_routes):
    return [4*i+v for i in range(copies) for v in
            ((0,1,2,3) if i<long_routes else (0,1,3))]


def check_one(original, opposite):
    # The opposite is one specified chain of diamonds; every physical path
    # there is held fixed during lifting. Its charge is 3*k through 4*k.
    charge_min=3*opposite
    charge_max=4*opposite
    found=deletion((3,4),original,charge_max.bit_length())
    if not found:
        return None
    i,j,smaller=found
    assert 0<smaller<original
    old=graph_ring(original+opposite)
    new=graph_ring(smaller+opposite)
    outcomes=[]
    for q in range(charge_min,charge_max+1):
        for k in range(2,(4*smaller+q).bit_length()):
            power=1<<k
            if not 3*smaller<=power-q<=4*smaller:
                continue
            lifted=power if k<i else power<<(j-i)
            assert 3*original<=lifted-q<=4*original
            # Retain exactly the same path in the opposite chain, including
            # its number of long choices, separately in both graphs.
            for count, length, edges in ((smaller,power,new),(original,lifted,old)):
                w=cycle(count,length-q-3*count)
                w+= [4*count+x for x in cycle(opposite,q-charge_min)]
                assert len(w)==len(set(w))==length
                assert all(tuple(sorted(e)) in edges for e in zip(w,w[1:]+w[:1]))
            outcomes.append([q,power,lifted])
    actual_original=sorted(1<<k for k in range(2,(4*(original+opposite)).bit_length())
                           if 3*(original+opposite)<=1<<k<=4*(original+opposite))
    return dict(original=original, kept=smaller, opposite=opposite, deleted_bits=[i,j],
                dyadic_lifts=outcomes, original_winding_dyadics=actual_original)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check',type=Path)
    args=ap.parse_args()
    # Deterministic search for the first nontrivial lifting example and the
    # first winding-free example among powers-of-two multiples of 1..31.
    records={}
    options=sorted({m*(1<<r) for m in range(1,32) for r in range(3,10)})
    for count in options:
        if not deletion((3,4),count,3):
            continue
        result=check_one(count,1)
        if result is None:
            continue
        kind=('lifting' if result['dyadic_lifts'] else
              'missing' if not result['original_winding_dyadics'] else 'other')
        if kind!='other':
            records.setdefault(kind,result)
        if len(records)==2:
            break
    assert len(records)==2 and any(a!=b for _,a,b in records['lifting']['dyadic_lifts'])
    if args.check:
        assert records==json.loads(args.check.read_text())
        print(json.dumps(records,sort_keys=True))
    else:
        print(json.dumps(records,indent=2))


if __name__=='__main__':
    main()
