"""Check both turn menus and simultaneous disjoint passages in cheap pieces."""
from collections import Counter
from itertools import combinations, product
from check_primitive_torso import BASE, find_cycle, sites, unpack


def routes(g, s, t, banned):
    def walk(v, used, length):
        if v==t:
            yield used & ~banned, length
            return
        for w in sites(g[v] & ~used):
            yield from walk(w, used|1<<w, length+1)
    return list(walk(s,banned|1<<s,0))


def test_small_pieces():
    totals=Counter()
    for n in (6,8,10):
        for token in (BASE / f"cub{n:02}.g6").read_bytes().splitlines():
            g=unpack(token)
            for s,t in combinations(range(n),2):
                if not (g[s]>>t)&1:
                    continue
                banned=(1<<s)|(1<<t)
                a=tuple(sites(g[s]&~banned))
                b=tuple(sites(g[t]&~banned))
                if len(set(a+b))<3 or find_cycle(g,banned):
                    continue
                menus=[routes(g,u,v,banned) for u in a for v in b]
                if not all(menus):
                    continue
                lengths=[{length for _,length in menu} for menu in menus]
                d=list(map(min,lengths))
                longest=list(map(max,lengths))
                m,q=sorted((d[0]+d[3],d[1]+d[2]))
                cost=max(longest[0]+longest[3],longest[1]+longest[2])-2*m-2
                if cost not in (2,4) or q>cost+2:
                    continue
                turns=[{h for _,h in routes(g,*side,banned)} for side in (a,b)]
                if cost==4:
                    assert all({3,5}<=menu for menu in turns), (token,s,t,turns)
                    totals["cost4"]+=1
                    continue
                thru=set()
                for i,j in ((0,3),(1,2)):
                    thru.update(h+k for (p,h),(r,k) in product(menus[i],menus[j]) if not p&r)
                if m==3:
                    assert sorted(map(sorted,turns))==[[2,3,4],[3,4]] and thru=={3,4}
                    totals["six_sites"]+=1
                else:
                    assert m==1 and turns==[{2,3},{2,3}] and thru=={1,2}
                    totals["single_overlap"]+=1
    print(dict(totals))


def test_runs():
    # Each low letter has either its hard turn on the left/right or two soft turns.
    menu={"L":({3,4},{2,3,4},{3,4}), "R":({2,3,4},{3,4},{3,4}),
          "Z":({2,3},{2,3},{1,2})}
    allowed=[""]
    for n in range(1,6):
        next_words=[]
        for w in allowed:
            for letter in menu:
                word=w+letter
                if len(word)>=3:
                    a,b,c=word[-3:]
                    if any(8+u+v+h==16 for u,v,h in product(menu[a][1],menu[b][2],menu[c][0])):
                        continue
                next_words.append(word)
        allowed=next_words
        print(n,len(allowed), allowed if n>=4 else "")
    assert not allowed


if __name__=="__main__":
    test_small_pieces()
    test_runs()
