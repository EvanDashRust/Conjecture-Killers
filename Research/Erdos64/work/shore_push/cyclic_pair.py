"""One non-bilinear syndrome on the archived degree-29 obstruction to 511 templates."""
from pathlib import Path
import json
from syndrome_poles import connected, dyadic_cycle, reduce_vector

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parent/'terminal_spectra'


def main():
    q = 29
    base = json.loads((ARCHIVE/'coherence_test.json').read_text())
    exponents = json.loads((ARCHIVE/'coherence_edge_orders.json').read_text())[str(q)]
    removed = set(map(tuple, base['removed']))
    base_edges = sorted(set(map(tuple,base['edges'])) | removed)
    columns = [[] for _ in range(28*q)]
    for (p,c), exponent in zip(base_edges,exponents,strict=True):
        voltage = pow(2,exponent,q)
        for i in range(q):
            if i==0 and (p,c) in removed:
                continue
            columns[c*q+(i+voltage)%q].append(p*q+i)
    basis = {}
    for j,col in enumerate(columns):
        if len(col)<3:
            continue
        v,u = reduce_vector(sum(1<<a for a in col),basis)
        assert v
        basis[v.bit_length()-1]=(v,u^(1<<j))
    assert len(basis)==len(columns)-3
    exceptions = (0,1)
    remainder,support = reduce_vector(sum(1<<a for a in exceptions),basis)
    assert not remainder
    selected=[j for j in range(len(columns)) if support>>j&1]
    rows=[[] for _ in columns]
    for i,j in enumerate(selected):
        for a in columns[j]:
            rows[a].append(i)
    adj=[0]*len(selected)
    middle={}
    omissions=[]
    for j,row in enumerate(rows):
        if j in exceptions:
            assert len(row)%2==1
            omissions.append(selected[row[0]])
            row=row[1:]
        if row:
            u,v=row
            assert u!=v and not adj[u]>>v&1
            adj[u]|=1<<v
            adj[v]|=1<<u
            middle[tuple(sorted((u,v)))]=j
    degrees=sorted(v.bit_count() for v in adj)
    true_pole= connected(adj) and degrees==[2,2]+[3]*(len(adj)-2)
    c=dyadic_cycle(adj)
    assert c is not None
    lifted=[]
    for u,v in zip(c,c[1:]+c[:1]):
        lifted.extend((len(rows)+selected[u],middle[tuple(sorted((u,v)))]))
    assert len(set(lifted))==len(lifted)
    for a,b in zip(lifted,lifted[1:]+lifted[:1]):
        p=max(a,b)-len(rows)
        assert min(a,b) in columns[p]
    out=dict(q=q,exceptions=exceptions,omitted_column_at_each_exception=omissions,
             selected_branch_count=len(selected),connected_two_pole=true_pole,
             dyadic_in_pole=[selected[u] for u in c],physical_cycle=lifted)
    print(out)
    (HERE/'cyclic_pair.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':
    main()
