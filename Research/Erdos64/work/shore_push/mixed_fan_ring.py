"""Cyclic comparisons on peeled fan modules and exact ordinary simple-path checks.

Each edge of length w stands for w different unit edges in series.
All subdivision vertices are private. Parallel weighted edges have length > 1.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations


def core(scale, index, high):
    return (tuple(range(21*scale//32-index-2, 13*scale//16-1))
            + (scale-2, scale-1, scale, high-3))


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def group_check(scale):
    # These four counts mean common low, middle, small high, large high.
    patterns = {
        1: (1, [(0,1,0,0)]), 2: (2, [(0,2,0,0)]),
        3: (2, [(3,0,0,0)]), 4: (4, [(0,4,0,0)]),
        5: (4, [(3,2,0,0)]),
        6: (8, [(3,0,3,0),(3,2,0,1)]),
        7: (8, [(3,2,2,0),(6,0,0,1)])
    }
    for n in range(8,13):
        patterns[n] = (8, [(3*(n-8),24-2*n,0,0)])
    for n,(target,patterns_n) in patterns.items():
        for large in range(n+1):
            for lows,mids,small,big in patterns_n:
                if big>large or small>n-large: continue
                assert lows+mids+small+big==n
                lower_slope=21*lows+32*mids+64*small+128*big
                upper_slope=26*lows+32*mids+64*small+128*big
                if not lower_slope<=32*target<=upper_slope: continue
                lo=lows*(21*scale//32-2)+mids*(scale-2)+small*(2*scale-3)+big*(4*scale-3)
                hi=lows*(13*scale//16-2)+mids*scale+small*(2*scale-3)+big*(4*scale-3)
                excess=2 if n>=2 else 1
                if lo<=target*scale-n-excess and hi>=target*scale: break
            else: raise AssertionError((n,large))


def assemble(scale):
    assert scale >= 128 and dyadic(scale)
    # Start with all ordinary spine edges, inserting only the needed marked
    # sites, because all other ordinary spine sites are degree-two subdivisions.
    m=scale//8
    b=8*scale
    tips=[1+17*scale//4+j for j in range(m+1)]
    marks=[0,1]+tips+[b]
    rows=defaultdict(list)
    def edge(x,y,length):
        assert x!=y and length>=1
        rows[tuple(sorted((x,y)))].append(length)
    for x,y in zip(marks,marks[1:]): edge(x,y,y-x)
    last=b
    def fresh():
        nonlocal last
        last+=1
        return last
    def module(x,y,first,second):
        a,c=fresh(),fresh()
        edge(x,a,1); edge(y,c,1)
        for widths in (first,second):
            if len(widths)==1: edge(a,c,widths[0])
            else:
                p,q=fresh(),fresh()
                edge(a,p,1); edge(q,c,1)
                for w in widths: edge(p,q,w-2)
    for j,x in enumerate(tips):
        opts=core(scale,j,(2 if j%4<2 else 4)*scale)
        module(1,x,opts[:-1],opts[-1:])
        # Unshifted and fake-return comparison checks on physical lengths.
        actual={k+2 for k in opts}
        assert {k for k in actual if dyadic(k)}=={scale}
        assert {k+1 for k in actual if dyadic(k+1)}=={(2 if j%4<2 else 4)*scale}
        assert not any(dyadic(k+2) for k in actual)
    module(0,b,range(4*scale-2,4*scale+3),range(4*scale+3,8*scale-2))
    return rows,b


def menu_add(bits,widths):
    result=0
    for w in widths: result |= bits << w
    return result


def enumerate_physical(scale):
    rows,t=assemble(scale)
    adj=defaultdict(dict)
    cycle_lengths=terminal_lengths=0
    degree=Counter()
    subdivisions=0
    for (x,y),raw in rows.items():
        assert raw.count(1)<=1
        widths=tuple(raw)
        adj[x][y]=adj[y][x]=widths
        degree[x]+=len(raw); degree[y]+=len(raw)
        subdivisions+=sum(w-1 for w in widths)
        for a,b in combinations(widths,2): cycle_lengths |= 1<<(a+b)
    for root in adj:
        def visit(u,path,seen,values):
            nonlocal cycle_lengths,terminal_lengths
            if root==0 and u==t:
                terminal_lengths |= values
            for v,widths in adj[u].items():
                if v==root and len(path)>=3:
                    # Each cycle has one forward orientation.
                    if path[1]<path[-1]:
                        cycle_lengths |= menu_add(values,widths)
                elif v>root and v not in seen:
                    visit(v,path+[v],seen|{v},menu_add(values,widths))
        visit(root,[root],{root},1)
    order=len(adj)+subdivisions
    assert degree[0]==degree[t]==2
    histogram=Counter(degree.values())
    histogram[2]+=subdivisions
    assert not any((cycle_lengths>>(1<<k))&1 for k in range(2,order.bit_length()))
    assert (terminal_lengths&-terminal_lengths).bit_length()-1==4*scale
    assert terminal_lengths.bit_length()-1==t
    print(dict(scale=scale,order=order,bivalent=histogram[2],
               shortest=4*scale,longest=t,cycle_lengths=cycle_lengths.bit_count(),
               largest_dyadic_checked=1<<(order.bit_length()-1)))


if __name__=='__main__':
    par=argparse.ArgumentParser()
    par.add_argument('scale',type=int,nargs='*',default=[128,256])
    for scale in par.parse_args().scale:
        group_check(scale)
        enumerate_physical(scale)
