"""Check parity repair for interlaced four-port lists."""
from itertools import product
from random import Random


def components(n, visits, parity):
    adj = {}
    def join(i,j):
        adj.setdefault(i,[]).append(j)
        adj.setdefault(j,[]).append(i)
    for i in range(n):
        for side in range(2):
            join(4*i+2*side,4*i+2*(side^parity[i])+1)
    for (i,x,d),(j,y,e) in zip(visits,visits[1:]+visits[:1]):
        join(4*i+2*x+(1^d),4*j+2*y+e)
    assert all(len(xs)==2 for xs in adj.values())
    unseen = set(adj)
    total = 0
    while unseen:
        total += 1
        todo = [unseen.pop()]
        while todo:
            for x in adj[todo.pop()]:
                if x in unseen:
                    unseen.remove(x)
                    todo.append(x)
    return total


def all_words(used,free):
    if not free:
        yield used
    else:
        seen = set()
        for i,x in enumerate(free):
            if x not in seen:
                seen.add(x)
                yield from all_words(used+[x],free[:i]+free[i+1:])


def main():
    samples = lost = failed = 0
    g = Random(425)
    for n in range(1,5):
        for word in all_words([],2*list(range(n))):
            for dirs in product(range(2), repeat=n):
                visits = [(v,int(v in word[:i]),0 if v not in word[:i] else dirs[v])
                          for i,v in enumerate(word)]
                choices = [[g.randrange(2) for j in range(g.randrange(1,20))] for x in dirs]
                parity = [sum(row)%2 for row in choices]
                samples += 1
                failed += components(n,visits,parity)>1
                for row in choices:
                    if sum(row)%2:
                        row.remove(1)
                        lost += 1
                assert components(n,visits,[sum(row)%2 for row in choices])==1
    print("words with relative orientations:",samples)
    print("samples disconnected before repair:",failed)
    print("reverted sections:",lost)
    print("samples disconnected after repair: 0")


if __name__=="__main__":
    assert __debug__
    main()
