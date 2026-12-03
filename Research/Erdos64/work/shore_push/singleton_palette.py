"""Integer accounting for a single occurrence of a Fano point; explicit donor audit."""
from itertools import combinations, product
from collections import Counter,defaultdict
from pathlib import Path
import json

PAIRS=((0,1),(0,2),(1,2))
def triples(n):
    return [(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)]

def stats(r,s,k,b,a,filter_=True):
    c=[k[i]+b[i] for i in range(3)]
    A={e:v for e,v in zip(PAIRS,a)}
    degA=[sum(A[p] for p in PAIRS if i in p) for i in range(3)]
    D=[r[i]+s[i]+2*c[i]+degA[i] for i in range(3)]
    if len({x%3 for x in D})!=1:return None
    readings=[]
    for i,j in PAIRS:
        joined=A[i,j]
        u,v=D[i]-joined,D[j]-joined
        # Initial projection uses every possible crossing link. All internal links are free.
        raw=u+v-2*(c[i]+c[j])
        if filter_ and (raw<=1 or raw+3-2*(s[i]+s[j])<=1):
            return None
        readings.append((i,j,"absent",u,v,c[i],c[j],raw))
        def test(l,r,ml,mr):
            return l+r>=6 and (l+r!=6 or (l==r==3 and not (ml and mr)))
        if filter_ and not test(u,v,c[i],c[j]):return None
        # Place the singleton in the column-part opposing group h. The crossing gain is
        # s[h] incidences from old deficient columns plus k[h] from old ordinary triples.
        for h,t,dh,dt in ((i,j,u,v),(j,i,v,u)):
            gain=s[h]+k[h]
            left=dh-gain
            right=dt+3-gain
            # Every b[h] still gives a free internal mate; consumed k[h] triples do not.
            # In the singleton's own part use the known old c[t] internal links only.
            readings.append((h,t,"present",left,right,b[h],c[t],raw+3-2*(s[i]+s[j])))
            if filter_ and not test(left,right,b[h],c[t]):return None
    return D,readings

def feasible():
    counts=Counter();examples={}
    for d in (0,1):
        for single in range(4-d):
            regular=3-d-single
            for n_cross in range(4-single):
                for r,s,k,b,a in product(triples(3-d),triples(single),triples(regular),
                                        triples(3-single-n_cross),triples(n_cross)):
                    if stats(r,s,k,b,a):
                        key=(d,single,n_cross)
                        counts[key]+=1
                        examples.setdefault(key,(r,s,k,b,a))
    print("surviving abstract patterns by (row deficiency, incident deficient columns, other cross columns)")
    for key,v in sorted(counts.items()):print(key,v,examples[key])

def donor():
    data=json.loads((Path(__file__).parent/"prism_donor_17.json").read_text())
    rows=[[u for u,nb in enumerate(data["columns"]) if v in nb] for v in range(17)]
    for side,columns,labels,mate,exposed in (
        ("X",rows,data["xlabels"],data["xmate"],data["x_exposed"]),
        ("Y",data["columns"],data["ylabels"],data["ymate"],data["y_exposed"])):
      for p,qty in Counter(labels).items():
        if qty!=1:continue
        v=labels.index(p);groups={}
        for z in range(1,8):
            if z!=p and z not in groups:
                g=len(groups)//2;groups[z]=groups[z^p]=g
        category=lambda i:groups[labels[i]]
        degrees=Counter(i for nb in columns for i in nb)
        r=[0]*3;s=r[:];k=r[:];b=r[:];a=r[:]
        for i in range(17):
            if i!=v and degrees[i]==2:r[category(i)]+=1
        for nb in columns:
            left=[category(i) for i in nb if i!=v]
            if v in nb:
                if len(nb)==2:s[left[0]]+=1
                else:assert left[0]==left[1];k[left[0]]+=1
            elif len(nb)==2:
                if left[0]==left[1]:b[left[0]]+=1
                else:a[PAIRS.index(tuple(sorted(left)))]+=1
        D,R=stats(r,s,k,b,a,False)
        print(side,v,"mate" if v in mate else "exposed" if v==exposed else "ordinary",
              "p",p,"r,s,k,b,a",r,s,k,b,a,"D",D,
              "all palettes",[(i,j,mode,l,rr) for i,j,mode,l,rr,*_ in R],
              "formal counts feasible",bool(stats(r,s,k,b,a)))
if __name__=="__main__":
    feasible()
    donor()
