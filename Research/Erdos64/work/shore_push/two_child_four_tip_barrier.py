"""All edge-parity states for the concentrated four-tip sibling request."""

from itertools import product


def edge(u,v):
    return tuple(sorted((u,v)))


def ring(rim, length, active, initial):
    take=initial
    result=set()
    for i in range(length):
        if i in active:
            take=not take
        if take:
            result.add(edge((rim,i),(rim,(i+1)%length)))
    assert take==initial
    return result


def connected_cycle(edges):
    adj={}
    for u,v in edges:
        adj.setdefault(u,set()).add(v)
        adj.setdefault(v,set()).add(u)
    assert all(len(n)==2 for n in adj.values())
    first=next(iter(adj)); seen={first}; queue=[first]
    while queue:
        for v in adj[queue.pop()]:
            if v not in seen:
                queue.append(v)
                seen.add(v)
    return len(seen)==len(adj),seen


def check(ab,ac,bc):
    assert ac==4
    n_a,n_b,n_c=ab+ac,ab+bc,ac+bc
    # A contacts C at 0,1,2,3. In C the same four labels occur in order.
    # Fix C's physical exterior paths 0..3 (around the far arc) and 1--2.
    base={edge(('A',i),('C',i)) for i in range(4)}
    base.add(edge(('C',1),('C',2)))
    for i in range(3,n_c):
        base.add(edge(('C',i),('C',(i+1)%n_c)))
    tests=with_b=without_b=0
    for mask in range(1<<ab):
        chosen={j for j in range(ab) if mask & (1<<j)}
        if len(chosen)%2:
            continue
        joins={edge(('A',4+j),('B',j)) for j in chosen}
        for left,right in product((False,True),repeat=2):
            es=base|joins|ring('A',n_a,set(range(4))|{4+j for j in chosen},left)
            es.update(ring('B',n_b,chosen,right))
            tests+=1
            ok,seen=connected_cycle(es)
            if ok:
                if any(x[0]=='B' for x in seen):
                    with_b+=1
                else:
                    without_b+=1
    assert with_b==0 and without_b==1
    print('AB AC BC',ab,ac,bc,'parity states',tests,'one cycle visiting B',with_b,
          'one cycle omitting B',without_b)


if __name__=='__main__':
    check(4,4,4)
    check(5,4,5)
