"""Generate checked witness terms for the four-face immersion theorem."""
from collections import deque
from itertools import combinations
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'shore_push'))
from rotating_hex import patch

chart=patch({(0,0),(0,1),(1,0),(0,2)})
names=sorted(chart)
g=[sorted(names.index(v) for v in chart[u].values()) for u in names]
edges=[(u,v) for u,nb in enumerate(g) for v in nb if u<v]
dist=[]; paths=[]
for u in range(17):
    p={u:[u]}
    todo=[u]
    for v in todo:
        for w in g[v]:
            if w not in p:p[w]=p[v]+[w];todo.append(w)
    paths.append(p)
    dist.append({v:len(w)-1 for v,w in p.items()})

def chart_cycle(part):
    ng=[set() for _ in g]
    for u,v in edges:
        ng[part[u]].add(part[v]);ng[part[v]].add(part[u])
    def walk(p,n):
        if len(p)==n:return p if p[0] in ng[p[-1]] else None
        for w in sorted(ng[p[-1]]):
            if w<=p[0] or w in p:continue
            got=walk(p+[w],n)
            if got:return got
    for n in (4,8,16):
        for s in range(17):
            got=walk([s],n)
            if got:return got
    raise AssertionError(part)

def conj(xs):
    return xs[0] if len(xs)==1 else '⟨'+', '.join(xs)+'⟩'

def cycle_family(n):
    vs=[f'v{i}' for i in range(n)]
    args=' '.join(f'(e{i} : G.Adj {v} {vs[(i+1)%n]})' for i,v in enumerate(vs))
    tail=vs[1:]+vs[:1]
    seq='['+', '.join(tail)+']'
    wrap='(.cons '+' (.cons '.join(f'e{i}' for i in range(n))+' .nil'+')'*n
    disj={4:'Or.inl rfl',8:'Or.inr (Or.inl rfl)',16:'Or.inr (Or.inr rfl)'}[n]
    return f'''private theorem poly{n} {{{' '.join(vs)} : V}} {args}
    (distinct : {seq}.Nodup) : Short G := by
  let w : G.Walk v0 v0 := {wrap}
  refine ⟨_, w, Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨(Walk.isPath_def _).mpr ?_, ?_⟩, {disj}⟩
  · exact distinct
  · change 3 ≤ {n}
    decide
'''

out=['''import Mathlib.Combinatorics.SimpleGraph.Bipartite
import Mathlib.Combinatorics.SimpleGraph.Paths

/-! An arbitrary locally injective map from the four indicated hexagons into a
simple bipartite graph forces a simple 4-, 8-, or 16-cycle. No finiteness or
degree hypothesis on the target is required. -/
namespace Erdos64.FourHex
open SimpleGraph

/-- The four hexagons of the honeycomb at coordinates (0,0),(0,1),(1,0),(0,2).
Their cyclic walks are 0-11-4-12-1-8, 1-12-5-13-2-9, 4-15-7-16-5-12,
and 2-13-6-14-3-10. The second is the central hexagon. -/
abbrev chart : SimpleGraph (Fin 17) := SimpleGraph.fromRel (fun i j =>
    (i,j) ∈ (['''+', '.join(f'({u},{v})' for u,v in edges)+'''] : List (Fin 17 × Fin 17)))

variable {V : Type*} {G : SimpleGraph V}

def Short (G : SimpleGraph V) : Prop :=
  ∃ (u : V) (w : G.Walk u u), w.IsCycle ∧ (w.length = 4 ∨ w.length = 8 ∨ w.length = 16)
''']
for n in (4,8,16):out.append(cycle_family(n))
out+=['''private theorem fourth {a b c d : V} (ab : G.Adj a b) (bc : G.Adj b c)
    (cd : G.Adj c d) (da : G.Adj d a) (ac : a ≠ c) (bd : b ≠ d) : Short G :=
  poly4 ab bc cd da (by simp [List.nodup_cons, ab.ne.symm, bc.ne, cd.ne,
                               da.ne, ac.symm, bd])

private theorem fin2eq {a b c : Fin 2} (a1 : a ≠ b) (a2 : b ≠ c) : a = c := by omega

set_option maxHeartbeats 1200000 in
/-- Every locally injective graph homomorphism of the four-face chart into a
bipartite simple graph supplies a physical simple cycle of length 4, 8 or 16. -/
theorem immersion_has_cycle (bip : G.IsBipartite) (f : chart →g G)
    (localInj : ∀ u, Set.InjOn f (chart.neighborSet u)) : Short G := by
  classical
  by_contra no
  obtain ⟨colour⟩ := bip
  have d2 {a b c : Fin 17} (ab : chart.Adj a b) (bc : chart.Adj b c)
      (ac : a ≠ c) : f a ≠ f c :=
    fun eq => ac (localInj b ab.symm bc eq)
  have d4 {a b c d e : Fin 17} (ab : chart.Adj a b) (bc : chart.Adj b c)
      (cd : chart.Adj c d) (de : chart.Adj d e) (ac : a ≠ c) (bd : b ≠ d) :
      f a ≠ f e := by
    intro h
    exact no (fourth (f.map_adj ab) (f.map_adj bc) (f.map_adj cd)
      (h ▸ f.map_adj de : G.Adj (f d) (f a)) (d2 ab bc ac) (d2 bc cd bd))
''']
def emit(s,k=2):out.append(' '*k+s)
def ce(a,b):
    return (f'e{a}_{b}' if a<b else f'e{b}_{a}.symm')
for a,b in edges:emit(f'have e{a}_{b} : chart.Adj {a} {b} := by decide')
for a in range(17):
    root=0 if a<8 else 8
    if a==root:continue
    path=paths[root][a]
    facts=[f'(fin2eq (colour.valid (f.map_adj {ce(x,y)})) (colour.valid (f.map_adj {ce(y,z)})))' for x,y,z in zip(path[::2],path[1::2],path[2::2])]
    emit(f'have col{a} : colour (f {root}) = colour (f {a}) := '+'.trans '.join(facts) if len(facts)<3 else f'have col{a} : colour (f {root}) = colour (f {a}) := '+''.join('(' for _ in facts[1:])+facts[0]+''.join(f'.trans {q})' for q in facts[1:]))
emit('have opp {a b : Fin 17} (ea : colour (f 0) = colour (f a))')
emit('    (eb : colour (f 8) = colour (f b)) : f a ≠ f b := fun h =>')
emit('  (colour.valid (f.map_adj e0_8)) (ea.trans ((congrArg colour h).trans eb.symm))')
def opp(a,b):
    assert a<8<=b
    return f'(opp {"rfl" if a==0 else "col"+str(a)} {"rfl" if b==8 else "col"+str(b)})'
for u,v in combinations(range(17),2):
    if (u<8)!=(v<8) or dist[u][v]>4:continue
    p=paths[u][v];lv=dist[u][v]
    proof=f'd{lv} '+' '.join(ce(a,b) for a,b in zip(p,p[1:]))+' (by decide)'+(' (by decide)' if lv==4 else '')
    emit(f'have n{u}_{v} : f {u} ≠ f {v} := {proof}')

def search(part,eq,ne,indent):
    circ=chart_cycle(part)
    def transport(term):
        return term if not eq else '(by simpa only ['+', '.join(eq)+'] using '+term+')'
    def different(x,y):
        for u in range(17):
            if part[u]!=x:continue
            for v in range(17):
                if part[v]!=y:continue
                a,b=sorted((u,v))
                if (a<8)!=(b<8):src=opp(a,b)
                elif dist[a][b]<=4 or (a,b) in ne:src=f'n{a}_{b}'
                else:continue
                src=src if u==a else f'(Ne.symm {src})'
                return transport(src) if (x,y)!=(u,v) else src
    for x,y in combinations(circ,2):
        if different(x,y):continue
        x,y=sorted((x,y));nm=f'h{y}_{x}'
        emit(f'by_cases {nm} : f {y} = f {x}',indent)
        emit('·',indent)
        search([x if z==y else z for z in part],eq+[nm],ne,indent+2)
        emit('·',indent)
        emit(f'have n{x}_{y} := Ne.symm {nm}',indent+2)
        search(part,eq,ne|{(x,y)},indent+2)
        return
    def physical(x,y):
        for u,neighbors in enumerate(g):
            for v in neighbors:
                if part[u]==x and part[v]==y:
                    term=f'(f.map_adj {ce(u,v)})'
                    return term if (x,y)==(u,v) else transport(term)
    emit('apply no',indent)
    emit(f'apply poly{len(circ)} '+' '.join(physical(x,y) for x,y in zip(circ,circ[1:]+circ[:1])),indent)
    tail=circ[1:]+circ[:1]
    emit('simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]',indent)
    emit('exact '+conj([conj([different(x,y) for y in tail[i+1:]]) for i,x in enumerate(tail[:-1])]),indent)
search(list(range(17)),[],set(),2)
out.extend(['','#print axioms immersion_has_cycle','end Erdos64.FourHex'])
(here/'FourHexImmersion.lean').write_text('\n'.join(out)+'\n',encoding='utf-8')
