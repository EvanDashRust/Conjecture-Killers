"""Exact mod-two determinant and all 511 bilinear templates of the coherence base."""
from collections import Counter,defaultdict
from itertools import combinations
from math import isqrt
from pathlib import Path
import json


HERE=Path(__file__).resolve().parent


def gf2rank(columns):
    pivot={}
    for x in columns:
        while x:
            j=x.bit_length()-1
            if j not in pivot:
                pivot[j]=x;break
            x^=pivot[j]
    return len(pivot)


def determinant(rows,q):
    spectrum=0; matchings=0
    masks=[sum(1<<n for n,_ in row) for row in rows]
    def enumerate_matchings(to_go,free,residue):
        nonlocal matchings,spectrum
        if not to_go:
            spectrum^=1<<residue;matchings+=1;return
        row=min(to_go,key=lambda p:(masks[p]&free).bit_count())
        remaining=to_go-{row}
        for n,power in rows[row]:
            if free>>n&1:
                enumerate_matchings(remaining,free^(1<<n),(residue+power)%q)
    enumerate_matchings(set(range(len(rows))),(1<<len(rows))-1,0)
    return spectrum,matchings


def gcdpoly(x,y):
    while y:
        while x.bit_length()>=y.bit_length():x^=y<<(x.bit_length()-y.bit_length())
        x,y=y,x
    return x


def reordered(q,order,E,removed,circuits):
    assert sorted(order)==list(range(len(E)))
    volts=[pow(2,i,q) for i in order]
    rows=[[] for _ in range(28)]
    n=28*q
    cols=[0]*n;rr=[0]*n;cutrow=set();cutcol=set()
    adj=[[] for _ in range(2*n)]
    for i,(p,c) in enumerate(E):
        rows[p].append((c,volts[i]))
        for x in range(q):
            u=p*q+x; v=c*q+(x+volts[i])%q
            cols[v]|=1<<u;rr[u]|=1<<v
            if (p,c) in removed and x==0:
                cutrow.add(u);cutcol.add(v)
            else:
                adj[u].append(n+v);adj[n+v].append(u)
    assert len(cutrow)==len(cutcol)==3
    rfull=gf2rank(cols)
    assert rfull==gf2rank(rr)==gf2rank(a for j,a in enumerate(cols) if j not in cutcol)==gf2rank(a for j,a in enumerate(rr) if j not in cutrow)==n-3
    assert gf2rank(sum(1<<u for u in adj[n+v]) for v in range(n))==n
    seen={0};todo=[0]
    for v in todo:
        for w in adj[v]:
            if w not in seen: seen.add(w);todo.append(w)
    assert len(seen)==2*n and Counter(map(len,adj))=={2:6,3:2*n-6}
    det,tot=determinant(rows,q);gcd=gcdpoly(det,(1<<q)|1)
    assert gcd==3
    zero=0;lengths=Counter()
    for mask,(k,total) in circuits.items():
        # Recover a consistent orientation of this undirected base circuit.
        pos=(mask+total)//2
        assert pos&mask==pos and 2*pos-mask==total
        g=sum(volts[j]*(1 if pos>>j&1 else -1) for j in range(84) if mask>>j&1)%q
        lengths[k*(q if g else 1)]+=1;zero+=g==0
    assert not any(k&(k-1)==0 for k in lengths)
    if q==29:assert not zero
    def path(vs,wanted):
        if len(vs)==wanted:
            return vs if vs[0] in adj[vs[-1]] else None
        for w in adj[vs[-1]]:
            if w>vs[0] and w not in vs:
                found=path(vs+[w],wanted)
                if found:return found
    actual=None
    for length in (8,16):
        actual=next((out for v in range(2*n) if (out:=path([v],length)) is not None),None)
        if actual:break
    assert actual is not None
    return dict(rank=rfull,rank_after_omitting_three_columns_or_rows=rfull,rank_of_full_punctured_matrix=n,determinant_residue=hex(det),
                polynomial_gcd=hex(gcd),matchings=tot,template_zero_circuits=zero,
                possible_template_lengths=sorted(lengths),actual_punctured_graph_dyadic=actual)


def main():
    data=json.loads((HERE/'coherence_test.json').read_text())
    kept=set(map(tuple,data['edges'])); removed=set(map(tuple,data['removed']));E=sorted(kept|removed)
    n=28
    assert len(E)==84 and kept.isdisjoint(removed) and len(removed)==3
    seen={0}
    for _ in range(2*n):
        for p,c in kept:
            if p in seen or n+c in seen:seen.update((p,n+c))
    assert len(seen)==2*n and len(kept)>=2*n
    ls=[v//4+1 for v in range(n)]
    prows=[{c for p,c in E if p==i} for i in range(n)]
    pcols=[{p for p,c in E if c==i} for i in range(n)]
    for family in (prows,pcols):
        assert gf2rank(sum(1<<a for a in r) for r in family)==25
        for row in family:
            a,b,c=row
            assert a!=b!=c and ls[a]^ls[b]^ls[c]==0
        assert all(len(a&b)<2 for a,b in combinations(family,2))
    cuts1,cuts2=zip(*removed)
    assert gf2rank(ls[p] for p in cuts1)==gf2rank(ls[c] for c in cuts2)==3
    flags={e:sum(1<<(3*i+j) for i in range(3) for j in range(3)
                 if ls[e[0]]>>i&1 and ls[e[1]]>>j&1) for e in E}
    assert gf2rank(flags[e] for e in kept)==9
    circuits={};template_hist=Counter()
    for J in range(1,512):
        incident=defaultdict(list)
        for i,(p,c) in enumerate(E):
            if (J&flags[p,c]).bit_count()%2:
                incident[p].append((n+c,i));incident[n+c].append((p,i))
        assert incident and all(len(options)==2 for options in incident.values())
        count=0
        while incident:
            start=next(iter(incident));v=start;prev=None;sites=[];net=0;used=0
            while not sites or v!=start:
                sites.append(v);u,i=next((w,j) for w,j in incident[v] if w!=prev)
                assert not used>>i&1
                used|=1<<i;net+=(1 if v<n else -1)*(1<<i);prev,v=v,u
            for v in sites:del incident[v]
            assert net and used.bit_count()==len(sites)
            circuits[used]=(len(sites),abs(net));count+=1
        template_hist[count]+=1
    spectra=Counter(k for k,v in circuits.values())
    primes=[p for p in range(3,374,2) if all(p%k for k in range(2,isqrt(p)+1))]
    results={}
    for criterion in ('all','base_dyadics'):
        selected=[v for k,v in circuits.values() if criterion=='all' or k&(k-1)==0]
        for q in primes:
            if any(v%q==0 for v in selected):continue
            rows=[[] for _ in range(n)]
            for i,(p,c) in enumerate(E):rows[p].append((c,pow(2,i,q)))
            det,total=determinant(rows,q)
            gcd=gcdpoly(det,(1<<q)|1)
            if gcd!=3:continue
            lengths=Counter(k*(q if v%q else 1) for k,v in circuits.values())
            assert not any(x&(x-1)==0 for x in lengths)
            results[criterion]=dict(prime=q,perfect_matchings=total,det_residue_hex=hex(det),
                polynomial_gcd_hex=hex(gcd),incidence_order=n*q,incidence_rank=n*q-3,
                checked_base_circuits=len(selected),min_lifted_length=min(lengths),max_lifted_length=max(lengths),
                distinct_base_circuits_with_zero_voltage=sum(v%q==0 for _,v in circuits.values()))
            break
    out=dict(distinct_circuits=len(circuits), selected_components_per_template=dict(template_hist),
             base_length_histogram=dict(sorted(spectra.items())),concrete=results)
    orders=json.loads((HERE/'coherence_edge_orders.json').read_text())
    out['small_reordered']={q:reordered(int(q),w,E,removed,circuits) for q,w in orders.items()}
    print(json.dumps(out,indent=1),flush=True)
    (HERE/'verify_palette_cyclic.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':main()
