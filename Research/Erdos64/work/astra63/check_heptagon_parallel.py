"""Terminal return tests on heptagons with parallel seams."""
from check_chorded_heptagons import (lru_cache, delta, dist, menu, six, spectrum,
                                      hit, between, turn, bonus, arrivals)
from itertools import combinations

K=8
BASE=('A','B','C')
def d(i):
    return between[delta(i,0)]


@lru_cache(None)
def good(word):
    prices = spectrum(word)
    if len(prices) == max(prices)-min(prices)+1:
        return True
    return any(set(range(v,2*v+6))<=prices for v in prices if 2*v+5<=max(prices))


def transition(state, letter):
    a,w=state
    b=max(0,a+dist[letter]-2)
    if b>1:
        return None
    z=w+letter
    if len(z)>=K and not good(''.join(sorted(z[-K:]))):
        return None
    return b,z[-K+1:]


@lru_cache(None)
def candidates(w, x):
    ret=[]
    for r in range(1,min(len(w)+1,K-1)+1):
        for p in range(1,7):
            if r<=len(w) and p==dist[w[-r]]:
                continue
            word=d(p)+(w+x)[-r:]
            if not hit(word):
                ret.append((r,p))
    return tuple(ret)


@lru_cache(None)
def compatible(w,a,b,gap):
    if a[0] < b[0]:
        return compatible(w,b,a,gap)
    r,p=a
    s,q=b
    if r==s:
        return p!=q and not hit(between[delta(p,q)]+between[gap])
    g=delta(q,dist[w[-s]])
    assert g
    word = d(p)+w[-r+1:-s]+between[g]+between[gap]
    assert len(word)==r-s+2
    return not hit(word)


@lru_cache(None)
def patterns(w,required,allowed):
    # Select one return per required socket and zero or one per other socket.
    exits=sorted(allowed,key=lambda x:(x not in required,len(candidates(w,d(x)))))
    def rec(i, used):
        if i==len(exits):
            yield tuple(used)
            return
        t=exits[i]
        if t not in required:
            yield from rec(i+1,used)
        for mark in candidates(w,d(t)):
            if all(compatible(w,mark,v,delta(t,j)) for j,v in used):
                yield from rec(i+1,used+[(t,mark)])
    return tuple(rec(0,[]))


def far_possible(state, required):
    if not required:
        return True
    return len(required)==2 and delta(*required)==3 and state[0]==1


def coexists(w, prior, move, later):
    # Normalize the old endpoint to be a pivot in the extended path.
    sign = -1 if move<=3 else 1
    taken={(r+1,b) for z,(r,b) in prior}
    taken.update((1,sign*(z-move)%7) for z,_ in prior)
    for y,(r,p) in later:
        if (r,p) in taken:
            return False
        if r==1:
            continue
        for z,(s,q) in prior:
            # The two old pivots are r-1 and s steps behind the old terminal.
            i=r-1
            word=between[delta(z,move)]+d(y)
            if i==s:
                word+=between[delta(p,q)]
            elif i>s:
                word+=d(p)+w[-i+1:-s]+between[delta(q,dist[w[-s]])]
            else:
                word+=d(q)+w[-s+1:-i]+between[delta(p,dist[w[-i]])]
            assert len(word)==3+abs(i-s)
            if hit(word):
                return False
    return True


def fails(u,row,required):
    if far_possible(u,required[u]):
        return True
    for prior in patterns(u[1],required[u],tuple(row)):
        used={x for x,_ in prior}
        for x,v in row.items():
            if x in used or far_possible(v,required[v]):
                continue
            later=patterns(v[1],required[v],required[v])
            if not any(coexists(u[1],prior,x,b) for b in later):
                break
        else:
            return True
    return False


def enumerate_states():
    start=(0,'')
    todo=[start]
    states={start}
    graph={}
    for u in todo:
        row=graph[u]={}
        for x in range(1,7):
            v=transition(u,d(x))
            if v is not None:
                row[x]=v
                if v not in states:
                    states.add(v)
                    todo.append(v)
    return states,graph


def main():
    assert __debug__
    active,graph=enumerate_states()
    print('States',len(active))
    while True:
        required={u:tuple(x for x,v in row.items() if v in active)
                  for u,row in graph.items()}
        kill={u for u in active if fails(u,graph[u],required)}
        print('Discard',len(kill))
        if not kill:
            break
        active-=kill
    print('Surviving',len(active),'initial survives',(0,'')in active)
    assert (0,'') in active and len(active)==687


if __name__=='__main__':
    main()
