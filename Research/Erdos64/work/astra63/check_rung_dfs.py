"""Check priority DFS separator bounds on all small permutations."""
from itertools import permutations
def check(q):
    n=len(q)
    G=[[] for _ in range(2*n)]
    for i in range(n):
        G[i].append(i+n)
        G[i+n].append(i)
    for rail in (list(range(n)),[n+i for i in q]):
        for a,b in zip(rail,rail[1:]):
            G[a].append(b);G[b].append(a)
    stack=[];seen=set();order=[];m=0;max_depth=0;max_cut=0
    def dfs(v,marks):
        nonlocal m,max_depth,max_cut
        seen.add(v);stack.append(v);order.append(v)
        m=max(m,marks);max_depth=max(max_depth,len(stack))
        cut=sum(w not in seen for x in seen for w in G[x])
        assert cut<=2*(marks+1)+1
        max_cut=max(max_cut,cut)
        assert len(stack)<=3*marks+4
        for j,w in enumerate(G[v]):
            if w not in seen:dfs(w,marks+(j==0))
        stack.pop()
    dfs(0,0)
    assert len(order)==2*n
    for i in range(n):
        assert abs(order[2*i]-order[2*i+1])==n
    for i in range(0,len(order),2):
        S={x%n for x in order[:i]}
        t=sum((a in S)!=(b in S) for w in (q,range(n)) for a,b in zip(w,w[1:]))
        assert t<=2*m+2
    return m,max_cut,max_depth
if __name__=='__main__':
    for n in range(1,9):
        c=[check(q) for q in permutations(range(n))]
        print(n,len(c),'minimum seen marks, highest edge cut, highest stack',min(j[0] for j in c),max(j[1] for j in c),max(j[2] for j in c))
    print('PASS DFS controls only')
