"""Construct one exact three-rail route with a fully shuffled return rail."""
from itertools import product
from random import Random

N, U, V, R, S = 8192, 16, 14, 3, 5
B, D = U+V, 32768
g = list(range(N))
Random(64).shuffle(g)


def pair(start, stop, blocked, min_gap):
    choices = []
    for p in range(start, stop):
        for q in range(p+B, stop, B):
            lo, hi = sorted((g[p], g[q]))
            if (q-p < min_gap or (hi-lo) % B or
                    any(not (hi<a or lo>b) for a,b in blocked)):
                continue
            choices.append((hi-lo, p, q))
    _, p, q = min(choices)
    blocked.append(tuple(sorted((g[p], g[q]))))
    return p,q


def sockets(i, kind):
    if kind == 'o':
        return [('c', U*i+1)] + [('o-arm',i,k) for k in range(1,R)] + [('o',V*i)]
    return [('c', U*i+3)] + [('r-arm',i,k) for k in range(1,S)] + [('r',g[i])]


def arc(rail, x, y):
    step = 1 if y>=x else -1
    return [(rail,j) for j in range(x,y+step,step)]


def splice(*parts):
    result = list(parts[0])
    for part in parts[1:]:
        assert result[-1] == part[0]
        result.extend(part[1:])
    return result


def route():
    intervals = []
    i,j = pair(4150,4380,intervals,1)
    banks = [pair(4000-165*k,4165-165*k,intervals,B+2) for k in range(4)]
    assert all(q<i for p,q in banks)
    for opts in product(range(3),repeat=len(banks)):
        base = V*(j-i) + abs(g[j]-g[i]) + 2*(R+S)
        for (p,q),mode in zip(banks,opts):
            if mode:
                base += 2*S+abs(g[p]-g[q])-U*(q-p)
            if mode==2:
                base += 2*R+(U-V)*B
        if (D-base)%B:
            continue
        a = i-min(p for p,q in banks)+1
        b = (D-base)//B-a
        if b<1 or j+b>=N:
            continue
        left = [('c',U*i+3)]
        for (p,q),mode in zip(banks,opts):
            if mode:
                left = splice(left,arc('c',left[-1][1],U*q+3),sockets(q,'r'),
                              arc('r',g[q],g[p]),sockets(p,'r')[::-1])
        left = splice(left,arc('c',left[-1][1],U*(i-a)+1),sockets(i-a,'o'))
        middle = [left[-1]]
        for (p,q),mode in reversed(list(zip(banks,opts))):
            if mode==2:
                x,y=p+1,p+1+B
                assert p<x<y<q
                middle = splice(middle,arc('o',middle[-1][1],V*x),sockets(x,'o')[::-1],
                                arc('c',U*x+1,U*y+1),sockets(y,'o'))
        walk = splice(left,middle,arc('o',middle[-1][1],V*(j+b)),sockets(j+b,'o')[::-1],
                      arc('c',U*(j+b)+1,U*j+3),sockets(j,'r'),
                      arc('r',g[j],g[i]),sockets(i,'r')[::-1])
        assert walk[0]==walk[-1] and len(walk)-1==len(set(walk))==D
        # Verify against the graph edge relation, independently of splicing decisions.
        arm_edges=set()
        for k in range(N):
            for kind in ('o','r'):
                arm=sockets(k,kind)
                arm_edges.update(frozenset(e) for e in zip(arm,arm[1:]))
        limits={'c': U*(N-1)+3,'o':V*(N-1),'r':N-1}
        for x,y in zip(walk,walk[1:]):
            if x[0]==y[0] and x[0] in limits:
                assert 0<=min(x[1],y[1])<=max(x[1],y[1])<=limits[x[0]]
                assert abs(x[1]-y[1])==1
            else:
                assert frozenset((x,y)) in arm_edges
        return (i,j),banks,opts,(a,b),len(walk)-1
    raise AssertionError('No requested switch combination')


if __name__ == '__main__':
    print('closing pair, local pairs, switches, extensions, cycle length')
    print(route())
