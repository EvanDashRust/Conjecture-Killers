"""Check targeted double-occurrence residue conditions, retaining either mate end in optional palettes."""
from itertools import product, combinations
from collections import Counter
from singleton_palette import PAIRS,triples

def acceptable(lo,hi,lo_mate,hi_mate):
    return lo+hi>6 or lo==hi==3 and not (lo_mate and hi_mate)

def test(actual,reg,y0,m,quiet=True):
    # actual[i] is a physical deficient column, its two row marks being either
    # (g,h) quotient labels 0..2, or exceptional occurrences 3 and 4.
    # reg[j] counts the regular triples through exceptional site 3+j by group.
    r=tuple(int(i==y0) for i in range(3))
    allcross=Counter(tuple(sorted(c)) for c in actual)
    ordinary=m-3-sum(map(sum,reg))
    D=[r[i]+2*sum(z[i] for z in reg)+sum(c.count(i) for c in actual) for i in range(3)]
    if any((D[i]+ordinary)%3 for i in range(3)):return 'residue'
    for i,j in PAIRS:
      h=3-i-j
      for modes in product((-1,0,1),repeat=2): # absent, +i or -j
        sides={i:0,j:1}
        sides.update({3+u:a for u,a in enumerate(modes) if a>=0})
        # Each absent regular column through an exceptional row can route its two
        # same-group slots unless we need it to cross to the selected exceptional.
        lo=(D[i]+ordinary)//3+sum(v==0 for v in modes)
        hi=(D[j]+ordinary)//3+sum(v==1 for v in modes)
        cross=ordinary
        mate=[0,0]
        full=ordinary
        for cols in list(actual)+[tuple([3+q,g,g]) for q in (0,1) for g in range(3) for _ in range(reg[q][g])]:
            selected=[sides[z] for z in cols if z in sides]
            if len(selected)>=2:
                full+=1
                if len(set(selected))>1:cross+=1
                else:mate[selected[0]]+=1
        u=3*lo-cross;v=3*hi-cross
        if not acceptable(u,v,*mate):return 'bipartite'
        if 3*(lo+hi)-2*full<=1:return 'unrestricted'
    return 'survives'

def run():
    totals=Counter();survivals=[]
    subsets={(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)}
    # Fixed projected group 0 for the actual X-mate residues; xor with the
    # exceptional label at 3 or 4 demands its other row in group zero.
    options=[(1,2),(3,0),(4,0)]
    for x1,x2 in product(options,repeat=2):
      if x2<x1:continue
      for x0 in sorted(subsets|{(3,i) for i in range(3)}|{(4,i) for i in range(3)}):
        act=(x1,x2,x0)
        counts=[sum(z.count(v) for z in act) for v in (3,4)]
        if sum(counts)>2 or max(counts)>1:continue
        if x1!=(1,2) and x2!=(1,2):continue # two matched port-to-port links give a square
        if counts[0]<counts[1]:continue
        for y0 in range(3):
          for reg in product(triples(2-counts[0]),triples(2-counts[1])):
            for mod in range(3):
              outcome=test(act,reg,y0,60+mod)
              totals[outcome]+=1
              if outcome=='survives':
                survivals.append((act,reg,y0,mod))
    print(totals)
    keys=Counter((x,y,z) for x,y,z in (t[0] for t in survivals))
    print("boundary choices",keys)
    for s in survivals[:12]:print(s)

if __name__=='__main__':
    run()
