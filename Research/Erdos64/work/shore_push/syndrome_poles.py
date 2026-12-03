"""Decode every weight-two syndrome on two archived six-port calibration graphs."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def reduce_vector(v, basis):
    support = 0
    for p in sorted(basis, reverse=True):
        if v >> p & 1:
            c, representative = basis[p]
            v ^= c
            support ^= representative
    return v, support


def dyadic_cycle(adj):
    full = (1 << len(adj)) - 1
    def walk(first, v, seen, path, remaining):
        if remaining == 0:
            return path if adj[v] >> first & 1 else None
        choices = adj[v] & ~seen & (full << (first+1))
        while choices:
            bit = choices & -choices
            choices ^= bit
            u = bit.bit_length()-1
            if remaining == 1 and not adj[u] >> first & 1:
                continue
            found = walk(first, u, seen | bit, path + [u], remaining-1)
            if found is not None:
                return found
    size = 4
    while size <= len(adj):
        for start in range(len(adj)-size+1):
            found = walk(start,start,1<<start,[start],size-1)
            if found is not None:
                return found
        size *= 2
    return None


def connected(adj):
    seen = frontier = 1
    while frontier:
        bit = frontier & -frontier
        frontier ^= bit
        new = adj[bit.bit_length()-1] & ~seen
        seen |= new
        frontier |= new
    return seen.bit_count() == len(adj)


def probe(cols):
    regular = [col for col in cols if len(col)==3]
    count = len(cols)
    basis = {}
    for i,col in enumerate(regular):
        v, u = reduce_vector(sum(1<<a for a in col), basis)
        assert v
        basis[v.bit_length()-1] = (v, (1<<i)^u)
    data = Counter()
    sizes, hits, signature_sizes = Counter(), Counter(), {}
    examples = {}
    for a,b in combinations(range(count),2):
        residue, support = reduce_vector((1<<a)|(1<<b), basis)
        if residue:
            continue
        selected = [regular[i] for i in range(len(regular)) if support>>i & 1]
        incident = [[i for i,col in enumerate(selected) if j in col] for j in range(count)]
        assert all((len(row)%2 == (j in (a,b))) for j,row in enumerate(incident))
        sizes[len(selected)] += 1
        data['decodable_pairs'] += 1
        for omit_a, omit_b in product(incident[a],incident[b]):
            data['routings'] += 1
            adj = [0]*len(selected)
            middle = {}
            for j,row in enumerate(incident):
                ends = row if j not in (a,b) else [i for i in row if i != (omit_a if j==a else omit_b)]
                if not ends:
                    continue
                u,v = ends
                assert u!=v and not adj[u]>>v & 1
                adj[u] |= 1<<v
                adj[v] |= 1<<u
                middle[tuple(sorted((u,v)))] = j
            if omit_a==omit_b or not connected(adj):
                data['not_a_connected_two_pole'] += 1
                continue
            data['two_poles'] += 1
            assert sorted(x.bit_count() for x in adj)==[2,2]+[3]*(len(adj)-2)
            c = dyadic_cycle(adj)
            if c is None:
                data['genuine_dyadic_free_two_poles'] += 1
                examples[f'free_{a}_{b}_{omit_a}_{omit_b}'] = dict(adjacency=adj)
                continue
            rows = [middle[tuple(sorted(pair))] for pair in zip(c,c[1:]+c[:1])]
            assert len(set(c))==len(c)==len(set(rows))
            assert all(j in selected[u] and j in selected[v] for u,v,j in zip(c,c[1:]+c[:1],rows))
            hits[len(c)] += 1
            signature_sizes.setdefault(len(c),Counter())[len(selected)] += 1
            examples.setdefault(f'cycle_{len(c)}',dict(a=a,b=b,selected_columns=selected,
                                omissions=[omit_a,omit_b],cycle=c,distinct_middle_rows=rows))
    return dict(counts=data, support_orders=sizes, first_dyadic=hits,
                first_dyadic_by_order=signature_sizes,examples=examples)


def main():
    archive = HERE.parent/'terminal_spectra'
    graph = json.loads((archive/'coherence_test.json').read_text())
    n = 7*graph['sheets']
    cal = {'incoherent_X':[[p for p,q in graph['edges'] if q==i] for i in range(n)],
           'incoherent_Y':[[q for p,q in graph['edges'] if p==i] for i in range(n)]}
    fano = json.loads((archive/'fano_palette_barrier.json').read_text())
    cal['fano_9_sheet_X'] = fano['actual_column_neighbors']
    result = {}
    for name,cols in cal.items():
        result[name] = probe(cols)
        print(name, dict(result[name]['counts']), dict(result[name]['first_dyadic']), flush=True)
    (HERE/'syndrome_poles.json').write_text(json.dumps(result,indent=1)+'\n')


if __name__=='__main__':
    main()
