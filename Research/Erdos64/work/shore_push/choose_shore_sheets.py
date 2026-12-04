"""Reproduce the five sheet offsets using balanced short words on the 34-label base."""
from random import Random
from spanning_shore_examples import BASE34, SHEET_SHIFTS


def necklaces(total):
    reps=set()
    def make(word,count,budget):
        left=count-len(word)
        if left==0:
            if budget or sum(word[::2]) or sum(word[1::2]):
                return
            reverse=(-word[0],)+tuple(-s for s in word[:0:-1])
            reps.add(min(v[i:]+v[:i] for v in (word,reverse) for i in range(0,count,2)))
            return
        for h in range(1,budget-left+2):
            for signed in (h,-h):
                make(word+(signed,),count,budget-h)
    for count in range(2,total//2+1,2):
        make((),count,total-count)
    return sorted(reps)


def constraints(base,prime):
    length=len(base); inverse=[base.index(i) for i in range(length)]
    equations=set()
    for d in (4,8,16):
        for word in necklaces(d):
            for start in range(length):
                x=start; carry=0; coeff=[0]*length
                for top,bottom in zip(word[::2],word[1::2]):
                    carry,x=carry+(x+top)//length,(x+top)%length
                    coeff[x]+=1
                    y=base[x]+bottom
                    carry+=y//length; x=inverse[y%length];coeff[x]-=1
                if x==start:
                    equations.add((carry%prime,tuple(c%prime for c in coeff)))
    return equations


def choose():
    prime=5; rng=Random(6406)
    eqs=constraints(BASE34,prime)
    def score(f):
        return sum((offset+sum(a*b for a,b in zip(row,f)))%prime==0 for offset,row in eqs)
    for restart in range(100):
        f=[rng.randrange(prime) for _ in BASE34]
        for sweep in range(20):
            for j in rng.sample(range(len(f)),len(f)):
                values=[]
                for a in range(prime):
                    f[j]=a;values.append(score(f))
                f[j]=rng.choice([i for i,v in enumerate(values) if v==min(values)])
            if score(f)==0:
                assert f==SHEET_SHIFTS
                print('constraints',len(eqs),'restart',restart,'completed sweeps',sweep+1)
                return
    raise ValueError('No offsets within the stated search budget')


if __name__=='__main__':
    choose()
