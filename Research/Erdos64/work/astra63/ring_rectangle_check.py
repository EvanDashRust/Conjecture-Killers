"""Check approximate dyadic rectangles and physical price identities on exact small hosts."""
from itertools import combinations, permutations, product
from random import Random

def cycle_menu(turns):
    # Edge count equals the number of visited logical sites on a cubic circuit.
    possible = {0}
    for menu in turns:
        possible = {a+1+b for a in possible for b in menu}
    return possible

def check_rounding():
    count=0
    for h in range(1,9):
        powers=[1<<i for i in range(14) if (1<<i)>8*h]
        # Enumerate every near-equality of the four assigned dyadics in this finite range.
        sums=[(a+b,a,b) for a in powers for b in powers]
        for t,a,b in sums:
            for u,c,d in sums:
                if abs(t-u)<=4*h:
                    assert sorted((a,b))==sorted((c,d))
                    count+=1
    return count

def menu(tile,i,j):
    a,b=sorted((tile[i],tile[j]))
    if len(tile)==4:return tuple(range(1,3))
    return tuple(range(3 if (a,b)==(1,2) else 2,7))

def arc(ring,first,last,direction):
    k=len(ring)
    out=[]
    v=first
    incoming=2
    while v!=last:
        outgoing=1 if direction==1 else 0
        out.append(menu(ring[v],incoming,outgoing))
        incoming=1-outgoing
        v=(v+direction)%k
    return out+[menu(ring[v],incoming,2)]

def w(m):
    return max(m)-2*min(m)-1

def main():
    rng=Random(64141)
    count=0
    for k in range(3,10):
        for repeat in range(4):
            rings=[[tuple(rng.sample(range(3),3))+((3,) if rng.randrange(2) else ()) for _ in range(k)] for _ in range(2)]
            match=rng.sample(range(k),k)
            for i,j in combinations(range(k),2):
                feet=[(i,j),(match[i],match[j])]
                right=0
                for ring,endpoints in zip(rings,feet):
                    right+=sum(w(menu(tile,0,1)) for tile in ring)
                    for v in endpoints:
                        t=ring[v]
                        right+=w(menu(t,0,2))+w(menu(t,1,2))-w(menu(t,0,1))
                gains={}; costs={}
                for x,y in product((-1,1),repeat=2):
                    m=arc(rings[0],*feet[0],x)+arc(rings[1],*feet[1],y)
                    prices=cycle_menu(m)
                    cost=min(prices)
                    gain=max(prices)-2*cost
                    assert gain==sum(map(w,m))
                    gains[x,y]=gain
                    costs[x,y]=cost
                for x,y in gains:
                    assert gains[x,y]+gains[-x,-y]==right
                assert costs[1,1]+costs[-1,-1]==costs[1,-1]+costs[-1,1]
                count+=1
    print("bounded dyadic assignments",check_rounding(),"physical port-menu rectangles",count)
if __name__=="__main__":
    main()
