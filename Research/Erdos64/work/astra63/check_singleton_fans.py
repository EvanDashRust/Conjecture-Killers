"""Local fan audit of the singleton implication, independent of the suffix proof.

Test every path type sequence up to the selected length. Allow unseen exits
outside the required extension rules. Reject only hits on cycles in the fan,
forbidden parallel seams, and improving legal rotations preserving the first seam.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from check_pentagon_singleton import blocks, dyadic

menu=blocks()
sockets={'P':(0,1,2,3,4),'X':(1,3,4,5,6)}
pairs={'G':((0,1),),'T':((0,2),),'A':((3,4),),'B':((1,3),(3,1))}

@lru_cache(None)
def turn(piece,i,j):
    assert i!=j
    if piece=='P':
        return 'G' if (i-j)%5 in (1,4) else 'T'
    if 1 in (i,j):return 'B'
    return {(3,4):'A',(3,5):'D',(3,6):'C',
            (4,5):'C',(4,6):'D',(5,6):'A'}[tuple(sorted((i,j)))]

@lru_cache(None)
def hits(word):
    possible={len(word)}
    for letter in word:
        possible={a+b for a in possible for b in menu[letter]}
    return any(dyadic(v) for v in possible)

def legal(word):
    return not set(word).intersection('CD') and all(
        j-i>=4 for i,j in zip([i for i,v in enumerate(word) if v=='T'],
                              [i for i,v in enumerate(word) if v=='T'][1:]))

@lru_cache(None)
def configs(t):
    kind='P' if t in 'GT' else 'X'
    return tuple((kind,i,j,q,turn(kind,i,q),turn(kind,j,q))
                 for i,j in pairs[t] for q in sockets[kind] if q not in (i,j))

def run(m):
    count=Counter()
    for path in map(''.join,product('GABT',repeat=m-1)):
        if not legal(path):continue
        count['histories']+=1
        for end,s in [('P',0),('X',1),('X',3)]:
            exits=sockets[end]
            must=[a for a in exits if a!=s and legal(path+turn(end,s,a))]
            for r in exits:
                if r==s or end=='X' and r not in must:continue
                if hits(''.join(sorted('U'+path+turn(end,s,r)))):continue
                count['initial']+=1
                cand={}
                for a in must:
                    if a==r:continue
                    V=turn(end,s,a)
                    choices=set()
                    for p in range(1,m):
                        for pivot,i,j,z,back,fwd in configs(path[p-1]):
                            if p==m-1:
                                if hits(''.join(sorted(fwd+V))):continue
                            else:
                                if hits(''.join(sorted(fwd+path[p:]+V))):continue
                                new=path[:p-1]+back+V+path[p+1:][::-1]
                                if legal(new) and new.count('T')<path.count('T'):continue
                            w='U'+path[:p-1]+back+turn(end,r,a)
                            if hits(''.join(sorted(w))):continue
                            choices.add((p,pivot,i,j,z,back,fwd))
                    cand[a]=choices
                    if not choices:break
                if not all(cand.values()):continue
                selected=list(cand)
                for options in product(*(cand[a] for a in selected)):
                    uses=dict(zip(selected,options))
                    ok=True
                    for a in selected:
                        p,K,i,j,z,back,fwd=uses[a]
                        for b in selected:
                            q,J,i2,j2,z2,back2,fwd2=uses[b]
                            if a==b or p>q:continue
                            if p==q:
                                if (i,j)!=(i2,j2) or z==z2:
                                    ok=False
                                    break
                                w=turn(K,z,z2)+turn(end,a,b)
                            else:
                                w=fwd+path[p:q-1]+back2+turn(end,a,b)
                            if hits(''.join(sorted(w))):
                                ok=False
                                break
                        if not ok:break
                    if not ok:continue
                    assert end=='P' and path[0]!='T' and m>=4 and any(
                          val[0]==2 and val[5]=='T' and turn(end,r,a)=='T'
                          for a,val in uses.items()),(path,end,s,r,uses)
                    count['arrows']+=1
    return count

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions')
    for m in range(2,10):
        print(m,dict(run(m)),flush=True)
