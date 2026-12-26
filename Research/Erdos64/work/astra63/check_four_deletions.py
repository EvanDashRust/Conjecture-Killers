"""Generate the starting line sets for four_deletions.cpp.

Validate the mixed odd-row exclusion, and cross-check all normalized
label assignments by a second enumeration of possible linear kernels.
Run check_extended_terminals.py before this file.
"""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from sys import version_info
from check_extended_terminals import paths, ports, shapes, status


def mixed(g):
    # The omitted incidence at u was on the same row as the pair xy.
    # A path of length D-1 from u to x or y off xy would close to 2D.
    tests=0
    for u in ports(g):
        for x,y in combinations(range(len(g)),2):
            if u not in (x,y) and y in g[x]:
                g[x].remove(y)
                g[y].remove(x)
                assert any(len(p) in (2,4,8,16)
                           for v in (x,y) for p in paths(g,u,v))
                g[x].add(y)
                g[y].add(x)
                tests+=1
    return tests


def quotient(cols,n):
    pivots={}
    for vector in cols:
        for i,p in sorted(pivots.items(),reverse=True):
            if vector>>i&1:
                vector^=p
        assert vector
        pivots[vector.bit_length()-1]=vector

    def reduce(z):
        for i,p in sorted(pivots.items(),reverse=True):
            if z>>i&1:
                z^=p
        return sum((z>>i&1)<<j for j,i in
                   enumerate(k for k in range(n) if k not in pivots))

    raw=[reduce(1<<i) for i in range(n)]
    # Put the first independent row classes on successive binary axes.
    basis={}
    coords=[]
    for v in raw:
        w=0
        for i,(p,image) in sorted(basis.items(),reverse=True):
            if v>>i&1:
                v^=p
                w^=image
        if v:
            new=1<<len(basis)
            basis[v.bit_length()-1]=(v,w^new)
            w=new
        coords.append(w)
    assert len(basis)==n-len(cols)
    assert len(set(coords)-{0})==n
    for c in cols:
        a,b,d=[coords[i] for i in range(n) if c>>i&1]
        assert a^b^d==0
    return coords


def maps(coords):
    dim=max(coords).bit_length()
    groups=[[x^(1<<i) for x in coords if x.bit_length()==i+1] for i in range(dim)]

    def visit(table,k,used):
        if len(table)==1<<dim:
            kernel=tuple(i for i,z in enumerate(table) if z==0)
            yield kernel,[table[x] for x in coords]
            return
        lower=groups[len(table).bit_length()-1]
        for z in range(1,min(32,(1<<k)+1)):
            fresh={z^table[y] for y in lower}
            if len(fresh)!=len(lower) or fresh&used:
                continue
            yield from visit(table+[z^x for x in table],
                             max(k,z.bit_length()),used|fresh)

    yield from visit([0],0,{0})


def kernels(coords):
    dim=max(coords).bit_length()
    bad=set(coords)|{a^b for a,b in combinations(coords,2)}
    # Distinct nonzero labels require >=ceil(log2(number of labels + 1)) axes.
    lowest=len(coords).bit_length()
    candidates=[z for z in range(1,1<<dim) if z not in bad]

    def visit(space,pivots,rank):
        if rank<=5:
            yield tuple(sorted(space))
        if rank==lowest:
            return
        for z in candidates:
            top=1<<(z.bit_length()-1)
            if top<=pivots or z&pivots:
                continue
            if rank>5 and (top<<(rank-6)) >= (1<<dim):
                continue
            if any((z^x) in bad for x in space):
                continue
            yield from visit(space+[z^x for x in space],pivots|top,rank-1)

    return set(visit([0],0,dim))


def build():
    output=[]
    for g in shapes():
        if max(map(len,g))>3:
            continue
        n=len(g)
        print('order',n,'port distances',status(g)[0],'mixed tests',mixed(g))
        if n==3:
            continue
        row=[{i,j} for i,j in combinations(range(n),2) if j in g[i]]+[{v} for v in ports(g)]
        cols=[sum(1<<i for i,s in enumerate(row) if x in s) for x in range(n)]
        coords=quotient(cols,len(row))
        assignments=list(maps(coords))
        dual=kernels(coords)
        assert len(dual)==len(assignments) and dual=={z for z,_ in assignments}
        print('rows',len(row),'local dimension',len(row)-n,
              'maps and kernels',len(assignments))
        for _,sol in assignments:
            assert len(set(sol))==len(sol) and all(0<t<32 for t in sol)
            labels=[sum(1<<z for i,z in enumerate(sol) if c>>i&1) for c in cols]
            for q in sol[-3:]:
                output.append(' '.join(map(str,[n,q]+labels)))
    assert len(output)==576
    return ('\n'.join(output)+'\n').encode('ascii')


if __name__=='__main__':
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument('target',type=Path,help='temporary seed file to write')
    filename=p.parse_args().target
    print('Python','.'.join(map(str,version_info[:3])))
    data=build()
    h=sha256(data).hexdigest()
    assert h=='80d2dc6630e5c17795afd2c4ff91328f3e3584be8fc1ee66dc13fdf2864e68bf'
    filename.write_bytes(data)
    print('576 seeds, SHA256',h)
    print('PASS. Starting configurations only.')
