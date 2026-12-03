"""Generate concrete finite Lean witnesses for repairs on K4,4.

Every additional neighbor of either chosen middle vertex is examined;
valid labels run through all 40 vertices, including higher-degree ones.
"""
from pathlib import Path
from grid_edges import grid
from grid_completion import path


def build():
    g,labels=grid(4,4)
    x,y=8,9
    lines=['''import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Tactic.FinCases

namespace GridRepair

abbrev Id := Fin 40

/-- Rows 0..3, columns 4..7 and the two interiors of each length-three
path, numbered consecutively from 8 in row-major order. -/
def step (u v : Nat) : Bool :=
  (u < 4 && 8 ≤ v && (v-8)%2 == 0 && (v-8)/8 == u) ||
  (4 ≤ u && u < 8 && 8 ≤ v && (v-8)%2 == 1 && (v-8)/2%4+4 == u) ||
  (8 ≤ u && (u-8)%2 == 0 && v == u+1)

def base (u v : Id) : Bool := step u.val v.val || step v.val u.val
def repair (z t a b : Id) : Bool := base a b ||
  ((a==8 && b==z) || (b==8 && a==z)) || ((a==9 && b==t) || (b==9 && a==t))
def fresh (z t : Id) : Bool := (z != 8) && !(base 8 z) && (t != 9) && !(base 9 t)

def Valid (z t : Id) (xs : List Id) : Prop := xs.Nodup ∧
  (xs.length=4 ∨ xs.length=8 ∨ xs.length=16) ∧
  xs.IsChain (fun a b => repair z t a b=true) ∧
  repair z t (xs.getLastD 0) (xs.headD 0)=true

instance (z t : Id) (xs : List Id) : Decidable (Valid z t xs) := by
  unfold Valid
  infer_instance

set_option maxRecDepth 20000
set_option maxHeartbeats 0
''']
    stats={}
    for z in range(40):
        table=[]
        for t in range(40):
            witness=[]
            if z!=x and t!=y and not (g[x]>>z&1 or g[y]>>t&1):
                h=g[:]
                for a,b in [(x,z),(y,t)]:
                    for p in (4,8,16):
                        f=path(h,a,b,p-1)
                        if f:
                            witness=list(f);break
                    if witness:break
                    h[a]|=1<<b;h[b]|=1<<a
                assert witness
                stats[len(witness)]=stats.get(len(witness),0)+1
            table.append('['+','.join(map(str,witness))+']')
        lines.append('private def row'+str(z)+' : Array (List Id) := #[\n  '+',\n  '.join(table)+']\n')
        lines.append(f'private theorem checked{z} : ∀ t : Id, fresh {z} t = true → Valid {z} t (row{z}[t.val]!) := by decide +kernel\n')
    lines.append('theorem local_witness (z t : Id) (h : fresh z t=true) : ∃ xs : List Id, Valid z t xs := by\n  fin_cases z\n')
    for z in range(40):lines.append(f'  · exact ⟨_,checked{z} t h⟩\n')
    lines.append('''
/-- Any host graph on the local labels that contains the represented
edges has a simple Mathlib cycle. Additional host edges are unrestricted. -/
theorem dyadic_cycle (G : SimpleGraph Id) (z t : Id) (hz : fresh z t=true)
    (edges : ∀ a b, repair z t a b=true → G.Adj a b) :
    ∃ (v : Id) (c : G.Walk v v), c.IsCycle ∧ (c.length=4 ∨ c.length=8 ∨ c.length=16) := by
  obtain ⟨xs, nd, len, ch, endEdge⟩ := local_witness z t hz
  have hn : xs ≠ [] := by rintro rfl; simp at len
  have hl : 3 ≤ xs.length := by omega
  have hch : xs.IsChain G.Adj := ch.imp (fun _ _ h => edges _ _ h)
  have close : G.Adj (xs.getLast hn) (xs.head hn) := by
    simpa [List.getLast?_eq_some_getLast hn,List.head?_eq_some_head hn] using edges _ _ endEdge
  let w := SimpleGraph.Walk.ofSupport xs hn hch
  have hp : w.IsPath := by
    simpa [SimpleGraph.Walk.isPath_def,w,SimpleGraph.Walk.support_ofSupport] using nd
  have plen : w.length = xs.length-1 := SimpleGraph.Walk.length_ofSupport hn hch
  have clen : (w.cons close).length=xs.length := by rw [SimpleGraph.Walk.length_cons,plen]; omega
  refine ⟨_, w.cons close, SimpleGraph.Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_,? _⟩,clen ▸ len⟩
  · rw [SimpleGraph.Walk.tail_cons]; exact (SimpleGraph.Walk.isPath_copy w _ _).mpr hp
  · rwa [clen]

/-- The 40 local vertices may lie in a host of any order. -/
theorem host_cycle {V : Type*} (G : SimpleGraph V) (f : Id ↪ V)
    (z t : Id) (hz : fresh z t=true)
    (edges : ∀ a b, repair z t a b=true → G.Adj (f a) (f b)) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ (c.length=4 ∨ c.length=8 ∨ c.length=16) := by
  obtain ⟨v,c,hc,hl⟩ := dyadic_cycle (G.comap f) z t hz edges
  let e := SimpleGraph.Hom.comap f G
  refine ⟨_,c.map e,(SimpleGraph.Walk.isCycle_map_iff_of_injective (f := e) f.injective).mpr hc,?_⟩
  simpa only [SimpleGraph.Walk.length_map] using hl

#print axioms dyadic_cycle
#print axioms host_cycle
end GridRepair
'''.replace('? _','?_'))
    out=Path(__file__).with_name('GridRepair.lean');out.write_text(''.join(lines),encoding='utf8')
    print(out.name,stats)


if __name__=='__main__':build()
