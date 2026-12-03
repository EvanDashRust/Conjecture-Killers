from pathlib import Path
import json,itertools
P=Path("work/constructions")
res=[]
for row in json.loads((P/'seven_apex_six_eight_unions.json').read_text()):
 E=list(map(tuple,row["E"])); orig={e:i for i,e in enumerate(E)}; A=row["A"];k=7
 aut=[]
 for perm in itertools.permutations(range(k)):
  im=[tuple(sorted((perm[a],perm[b])))for a,b in E]
  if set(im)==set(E):aut.append(perm+tuple(k+orig[e]for e in im))
 key=min(tuple(sorted(tuple(sorted((perm[a],perm[b])))for a,b,*_ in A))for perm in aut)
 if any(row["g6"]==r["g6"] and key==r["key"] for r in res):continue
 res.append(dict(row,key=key))
print(len(res),[r["g6"] for r in res]);(P/'seven_apex_six_eight_orbits.json').write_text(json.dumps(res))
