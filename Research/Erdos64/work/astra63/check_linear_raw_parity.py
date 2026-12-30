"""Finite synthetic checks of linear_raw_parity.md. Menus here are not bodies."""
from random import Random
from collections import Counter
rng=Random(640589)
counts=Counter()

def power(t):
    return t>=4 and t&(t-1)==0

def add(A,B):
    return {x+y for x in A for y in B}

def assemble(nodes,terminal):
    suffix=set(terminal)
    steps=[]
    for u,cap in reversed(nodes):
        selected=add(u,suffix)
        assert not any(power(x+y) for x in selected for y in cap)
        assert not cap or max(cap)<=max(selected)
        steps.append((u,cap,selected))
        suffix=selected|cap
    steps.reverse()
    p=max(suffix)
    for r in (0,1):
        k=sum(x%2==r for x in suffix)
        V={0}
        pos=0
        images=[]
        U=E=nonplain=0
        for advance,cap,selected in steps:
            assert max(selected)==p-pos
            if cap:
                assert advance=={2}
                if cap=={1}:
                    U+=1
                elif pos%2!=r:
                    images.append((pos,next(x for x in cap if power(x)),cap,selected))
                else:
                    E+=1
            else:
                nonplain+=1
            V=add(V,advance)
            pos+=max(advance)
        assert len(V)<=2*k and 1+sum(len(u)-1 for u,_ in nodes)<=len(V)
        assert U+E<=3*k+nonplain+1
        if not images:
            continue
        M=max(b for _,b,_,_ in images)
        S=1<<(2*M).bit_length()
        Z=set()
        for i,(x,q,A,selected) in enumerate(images):
            for t in (x+q,x-q+S):
                assert t not in Z and t%2!=r and 1<=t<=p+S
                Z.add(t)
            assert all(u+v-x in selected for u,v,_,_ in images[i+1:])
            miss=set(range(2,p-x+1,2))-selected
            assert len(miss) <= p//2-len(images)+1
            assert sum(t%2 for t in A)<=k
            for a in A:
                if a%2==0:
                    D=1<<a.bit_length()
                    assert D-a in miss
                    counts['reflected even choices']+=1
            counts['saturation tests']+=1
        assert len(Z)==2*len(images) and 2*len(Z)<=p+S+1
        counts['nonempty double images']+=1
    counts['chains']+=1

for case in range(2400):
    l=rng.randrange(2,96)
    bottom={l,l+1}
    s=set(bottom)
    chain=[]
    for j in range(rng.randrange(3,22)):
        cont=add(s,{2})
        opts=[a for a in range(1,max(cont)+1) if not any(power(a+b) for b in cont)]
        roots=[a for a in opts if power(a)]
        if roots and rng.randrange(5):
            cap=set(rng.sample(opts,k=rng.randint(1,min(5,len(opts)))))|{rng.choice(roots)}
            u={2}
        elif 1 in opts and rng.randrange(2):
            cap={1}
            u={2}
        else:
            cap=set()
            i=rng.randrange(1,8)
            u={i,i+rng.choice([1,2,3])}
        s=add(s,u)|cap
        chain.append((u,cap))
    assemble(list(reversed(chain)),bottom)

# A fixed unit pair makes either parity count at least half the number
# of shifts, including when signs of large shifts leave holes.
for mask in range(1,1<<12):
    V={i for i in range(12) if mask>>i&1}
    for j in (1,2):
        A=add(V,{j,j+1})
        assert min(sum(t%2==r for t in A) for r in (0,1))*2>=len(V)
        counts["unit and translation sets"]+=1

for key,n in sorted(counts.items()):
    print(key,n)
