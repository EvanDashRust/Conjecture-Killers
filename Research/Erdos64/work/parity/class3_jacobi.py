from itertools import combinations,permutations
from class2_local import catalogue,pivots
import json
from pathlib import Path
def reduce(A,p):
    a=[list(w)for w in A];k=0
    where=[]
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a))if a[i][j]%p),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k]
        f=pow(a[k][j]%p,-1,p);a[k]=[v*f%p for v in a[k]]
        for i in range(len(a)):
            if i!=k:
                f=a[i][j]%p;a[i]=[(v-f*t)%p for v,t in zip(a[i],a[k])]
        where.append(j);k+=1
    return [[(1 if j==i else 0) if j not in where else -a[where.index(j)][i]%p for j in range(len(a[0]))] for i in range(len(a[0]))if i not in where]
def get(k,mode,p):
    D=catalogue(k)[1]
    W=json.loads(Path(__file__).with_name('class3_theta_words'+mode+'.json').read_text())
    Ls=[L for L in D if any((h:=sum(L[v] for v in map(s.__getitem__,w)))&(h-1)==0 for w in W for s in permutations(range(3)))]
    rows=[w for L in Ls for w in D[L]]
    if not rows:return
    ker=reduce(rows,p);n=len(catalogue(k)[0]);print('mod',p,k,'dim',len(ker),flush=True)
    for x in ker:
        m=[[0]*n for _ in range(n)]
        for (a,b),t in zip(combinations(range(n),2),x):m[a][b]=t;m[b][a]=-t
        print('  form rank',pivots(m,p),'coords',x)
if __name__=='__main__':
    for p in [3,5,7]:
        get('H15','',p);get('H15','_qbig',p)
