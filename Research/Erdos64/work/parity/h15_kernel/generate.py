"""Write explicit kernel-checkable H15 walk, matrix, and DAG proofs from the integer certificate."""
from itertools import combinations
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
datafile=ROOT/'h15_checked_combinations.json'
data=json.loads(datafile.read_text())
states=data['states']
edges=[(0,9),(0,13),(1,10),(1,14),(2,11),(2,12),(3,7),(3,9),(3,11),(4,8),(4,10),
       (4,12),(5,6),(5,7),(5,13),(6,8),(6,14),(7,13),(8,14),(9,11),(10,12)]
chords=edges[14:];tree=edges[:14]
def coedge(e):
    gauge={0:0}
    for _ in range(15):
        for u,v in tree:
            if u in gauge:gauge[v]=gauge[u]+int((u,v)==e)
            elif v in gauge:gauge[u]=gauge[v]-int((u,v)==e)
    return tuple(gauge[u]-gauge[v]+int((u,v)==e) for u,v in chords)
def literal(w):
    pos=[(0,)*7]
    for a,b in zip(w,w[1:]+w[:1]):
        pos.append(tuple(z+int((a,b)==e)-int((b,a)==e) for z,e in zip(pos[-1],chords)))
    gaps=set()
    for i,j in combinations(range(len(w)),2):
        if w[i]==w[j]:
            g=tuple(x-y for x,y in zip(pos[j],pos[i]))
            gaps.add(min(g,tuple(-z for z in g)))
    return pos[-1],sorted(gaps)
def seq(xs):return '['+', '.join(map(str,xs))+']'
def num(x):return str(x)if x>=0 else f'({x})'
def mat(m):return seq(seq(r)for r in m)
def put(name,body,imports):
    text=''.join('import '+s+'\n'for s in imports)+'\nset_option maxHeartbeats 0\nset_option maxRecDepth 20000\nnamespace AbelianVoltage.H15\n\n'
    (ROOT/(name+'.lean')).write_text(text+'\n\n'.join(body)+'\n\nend AbelianVoltage.H15\n',encoding='utf-8')
walklist=sorted({tuple(s['walk'])for s in states if 'walk' in s})
walkid={w:i for i,w in enumerate(walklist)}
wk=[literal(w) for w in walklist]
kinds=sorted({tuple(s['edge'])for s in states if 'edge'in s})
kid={e:i for i,e in enumerate(kinds)}
rows={tuple(r)for s in states for r in s['basis']}
rows.update(r for t,gs in wk for r in [t,*gs]);rows.update(map(coedge,kinds))
rn={r:f'row{i:03d}'for i,r in enumerate(sorted(rows))}
def rowname(r):return rn[tuple(r)]
defs=[f'def {name} : Row := row '+ ' '.join(map(num,r))for r,name in rn.items()]
for i,s in enumerate(states):
    defs.append(f'def basis{i} : List Row := '+seq(map(rowname,s['basis'])))
for i,(w,(t,gs))in enumerate(zip(walklist,wk)):
    defs.append(f'def gaps{i} : List Row := '+seq(map(rowname,gs)))
for i,e in enumerate(kinds):
    r=coedge(e);p=next(j for j,a in enumerate(r)if abs(a)==1)
    defs.append(f'def kind{i} : Pattern := ⟨({e[0]}, {e[1]}), {rowname(r)}, {p}⟩')
defs.append('def coedges : List Pattern := '+seq(f'kind{i}'for i in range(len(kinds))))
defs.append('theorem all_pivots : coedges.all (fun p => decide (p.weights p.pivot * p.weights p.pivot = 1)) = true := by decide +kernel')
put('H15Data',defs,['H15Methods'])

walkmods=[];buckets=[[]for _ in range(12)]
for i,(w,(t,_))in enumerate(zip(walklist,wk)):
    buckets[i%len(buckets)].append(f'''theorem walk{i} {{A : Type*}} [AddCommGroup A] (φ : Row →+ A)
    (none : ¬HasDyadic φ) (z : φ {rowname(t)} = 0) : ∃ g ∈ gaps{i}, φ g = 0 :=
  literalForces {w[0]} {seq(w[1:])} {rowname(t)} gaps{i}
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) φ none z''')
for i,body in enumerate(buckets):
    name=f'H15Walks{i:02d}';walkmods.append(name);put(name,body,['H15Data'])

matmods=[];buckets=[[]for _ in range(12)]
for i,s in enumerate(states):
    body=buckets[i%len(buckets)]
    if 'edge' in s:
        k=kid[tuple(s['edge'])]
        body.append(f'''theorem leaf{i} : matrixChecks basis{i} (generators kind{k}) {mat(s['coeff'])} = true := by decide +kernel''')
        continue
    w=walkid[tuple(s['walk'])];t=wk[w][0]
    body.append(f'''theorem total{i} : sameRow {rowname(t)} (combination basis{i} {seq(s['total'])}) = true := by decide +kernel''')
    for j,(g,child,coeffs)in enumerate(s['children']):
        body.append(f'''theorem matrix{i}_{j} : matrixChecks (basis{i} ++ [{rowname(g)}]) basis{child} {mat(coeffs)} = true := by decide +kernel''')
for i,body in enumerate(buckets):
    name=f'H15Matrices{i:02d}';matmods.append(name);put(name,body,['H15Data'])

done={};rigid=[]
def state(i):
    if i in done:return
    s=states[i]
    sig=f'theorem state{i} {{A : Type*}} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis{i}) : Coedge φ coedges := by'
    if 'edge' in s:
        k=kid[tuple(s['edge'])]
        source=[sig.replace('(none :','(_none :'),f'  exact ⟨kind{k}, by simp [coedges], killsMatrix φ basis{i} h _ leaf{i}⟩']
    else:
        for _,j,_ in s['children']:state(j)
        w=walkid[tuple(s['walk'])];t,gs=wk[w]
        assert gs==[tuple(g)for g,j,c in s['children']]
        source=[sig,f'  have hzero : φ {rowname(t)} = 0 := by',
                f'    rw [eq_of_same total{i}]',f'    exact killsCombination φ _ h',
                f'  obtain ⟨g,hg,hz⟩ := walk{w} φ none hzero',
                f'  simp only [gaps{w}, List.mem_cons, List.not_mem_nil, or_false] at hg']
        if len(gs)==0:source.append('  exact hg.elim')
        else:
            source.append('  rcases hg with '+' | '.join('rfl'for _ in gs))
            for j,(g,child,coeffs)in enumerate(s['children']):
                source.append(f'  · exact state{child} φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix{i}_{j})')
    done[i]=True;rigid.append('\n'.join(source))
state(data['root'])
assert len(done)==len(states)
rigid+=['''/-- A dyadic simple cycle or a single integral coedge kernel in an arbitrary
abelian voltage cover of the grounded H15 block. -/
theorem rigidity {A : Type*} [AddCommGroup A] (φ : Row →+ A) :
    HasDyadic φ ∨ Coedge φ coedges := by
  by_cases found : HasDyadic φ
  · exact Or.inl found
  · exact Or.inr (stateROOT φ found (by simp [Kills, basisROOT]))'''.replace('ROOT',str(data['root'])),
'''/-- In the second alternative all seven chord voltages are integral multiples
of one group element, with signs prescribed by one of the named coedges. -/
theorem rigidity_on_chords {A : Type*} [AddCommGroup A] (φ : Row →+ A) :
    HasDyadic φ ∨ ∃ p ∈ coedges, ∃ a : A, ∀ i, φ (unitRow i) = p.weights i • a := by
  rcases rigidity φ with yes|⟨p,hm,h⟩
  · exact Or.inl yes
  · exact Or.inr ⟨p, hm, factors_chords φ p h (of_decide_eq_true (List.all_eq_true.mp all_pivots p hm))⟩''',
'#print axioms rigidity_on_chords']
put('H15Rigidity',rigid,walkmods+matmods)
print('generated',len(states),'states',len(walklist),'walks',len(rn),'named integral rows and',len(kinds),'coedges')
