from itertools import combinations,permutations,product
def p2(v):return v>1 and (v&(v-1))==0
V=range(4);E=list(combinations(V,2));ix={e:i for i,e in enumerate(E)}
def path(v):return tuple(ix[tuple(sorted((a,b)))] for a,b in zip(v,v[1:]))
ps=sorted({tuple(sorted(path(p)))for i in range(2,5)for p in permutations(V,i)})
cs=sorted({tuple(sorted(path(p+p[:1])))for i in [3,4]for p in permutations(V,i)})
mat=[(0,5),(1,4),(2,3)]
for w in product([2,4,5,6,8,9,10,11,12,13,14],repeat=6):
 if sum(p2(w[i]+w[j]+2)for i,j in mat)<2:continue
 if any(p2(sum(w[i]for i in p)+1)for p in ps):continue
 if any(p2(sum(w[i]for i in p))for p in cs):continue
 print(w,[w[i]+w[j]+2 for i,j in mat]);break
else:print('none')
