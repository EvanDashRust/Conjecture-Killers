import Detour

open SimpleGraph SimpleGraph.Walk
open scoped Sym2
namespace TerminalCycles.PathBlock
universe u

/-- The charged length just below the advertised upper endpoint is absent. -/
def MissesPenultimate {l h n : ℕ} (X : PathBlock.{u} l h n) : Prop :=
  ∀ p : X.graph.Walk X.start X.finish, p.IsPath → p.length+2 ≠ h

theorem series_misses_penultimate {l h n l' h' n' : ℕ}
    (X : PathBlock.{u} l h n) (Y : PathBlock.{u} l' h' n')
    (hx : MissesPenultimate X) (hy : MissesPenultimate Y) :
    MissesPenultimate (series X Y) := by
  letI : Finite X.Vertex := X.finite
  letI : Finite Y.Vertex := Y.finite
  let y : ExceptRoot Y.start := ⟨Y.finish,Y.side.distinct⟩
  let L := LeafGraph Y.graph Y.start
  let leaf := leafVertex (b:=Y.start)
  let term := leafEnd y
  let yt : ExceptRoot leaf := ⟨term,Sum.inr_ne_inl⟩
  intro p hp bad
  obtain ⟨r,q,hr,hq,split⟩ := wedge_terminal_split X.graph L X.finish leaf X.start yt p hp
  obtain ⟨s,hs,add⟩ := leaf_path Y.graph y q hq
  have wx := (X.window r.reverse hr.reverse).2
  have wy := (Y.window s hs).2
  have nx := hx r.reverse hr.reverse
  have ny := hy s hs
  simp only [length_reverse] at wx nx
  omega

private theorem reindexWitness {l h n L H N : ℕ} (a : l=L) (b : h=H) (c : n=N)
    (X : PathBlock.{u} l h n) (good : MissesPenultimate X) :
    ∃ Z : PathBlock.{u} L H N, MissesPenultimate Z := by
  subst L H N
  exact ⟨X,good⟩

theorem chain_misses_penultimate {l h n : ℕ} (X : PathBlock.{u} l h n)
    (hx : MissesPenultimate X) (r : ℕ) :
    ∃ Z : PathBlock.{u} ((r+1)*l) ((r+1)*h) ((r+1)*n), MissesPenultimate Z := by
  induction r with
  | zero => exact reindexWitness (by simp) (by simp) (by simp) X hx
  | succ r ih =>
    obtain ⟨Y,hY⟩ := ih
    exact reindexWitness (Nat.succ_mul (r+1) l).symm (Nat.succ_mul (r+1) h).symm
      (Nat.succ_mul (r+1) n).symm (series Y X)
      (series_misses_penultimate Y X hY hx)

private theorem conjecture_forces_one_defect {V : Type u} [Finite V]
    (ok : erdos64Statement.{u}) (G : SimpleGraph V) (s : V) (ds : 2≤valence G s)
    (rest : ∀ v, v≠s → 3≤valence G v) : hasPowerCycle G := by
  classical
  let J := wedge G G s s
  letI : Fintype (WedgeVertex V s) := Fintype.ofFinite _
  letI : Nonempty (WedgeVertex V s) := ⟨Sum.inl s⟩
  have degrees (v : WedgeVertex V s) : 3 ≤ valence J v := by
    cases v with
    | inl x =>
      by_cases eq : x=s
      · subst x
        have g := wedge_root_degree G G s s
        change 3 ≤ valence (wedge G G s s) (.inl s)
        omega
      · exact (rest x eq).trans (wedge_left_degree G G s s x)
    | inr x => exact (rest x.val x.property).trans (wedge_right_degree G G s s x)
  have yes := ok _ J (J.le_minDegree_of_forall_le_degree 3 (fun v => by
    simpa only [← valence_eq_degree] using degrees v))
  exact (wedge_cycle_from_side G G s s yes).elim id id

private theorem added_degree {V : Type u} [Finite V] [DecidableEq V] (G : SimpleGraph V)
    (a b x : V) (ne : a≠b) (no : ¬G.Adj a b) :
    valence (completeEdge G a b) x = valence G x + (if x=a ∨ x=b then 1 else 0) := by
  classical
  have atFirst (a b : V) (ne : a≠b) (no : ¬G.Adj a b) :
      valence (completeEdge G a b) a = valence G a + 1 := by
    have neighbors : (completeEdge G a b).neighborSet a = insert b (G.neighborSet a) := by
      ext v
      by_cases vb : v=b
      · subst v
        simp [mem_neighborSet,completeEdge,SimpleGraph.fromEdgeSet_adj,ne]
      · simp [mem_neighborSet,completeEdge,SimpleGraph.fromEdgeSet_adj,vb,ne]
    change ((completeEdge G a b).neighborSet a).ncard = (G.neighborSet a).ncard + 1
    rw [neighbors,Set.ncard_insert_of_notMem (show b ∉ G.neighborSet a from no)]
  by_cases ha : x=a
  · subst x
    simpa using atFirst a b ne no
  by_cases hb : x=b
  · subst x
    have eq : completeEdge G a b = completeEdge G b a := by simp [completeEdge,Sym2.eq_swap]
    simpa [eq] using atFirst b a ne.symm (fun h => no h.symm)
  have neighbors : (completeEdge G a b).neighborSet x = G.neighborSet x := by
    ext v
    simp [mem_neighborSet,completeEdge,SimpleGraph.fromEdgeSet_adj,ha,hb]
  simp [valence,neighbors,ha,hb]

/-- A checked graph-level upper-end comparison. The extra midpoint is the
sole possible degree defect of the closure; a wedge repairs it. -/
theorem critical_upper_refutes {l h n j : ℕ} (X : PathBlock.{u} l h n)
    (low : l=2^j) (high : h=2*l)
    (miss : MissesPenultimate X) : ¬ erdos64Statement.{u} := by
  classical
  intro ok
  letI : Finite X.Vertex := X.finite
  let y : ExceptRoot X.start := ⟨X.finish,X.side.distinct⟩
  let L := LeafGraph X.graph X.start
  let a := leafVertex (b:=X.start)
  let b := leafEnd y
  have sa := (leaf_side X.graph X.side X.rootDegree).1
  have da := (leaf_side X.graph X.side X.rootDegree).2
  have ne : a≠b := Sum.inl_ne_inr
  have missing : ¬L.Adj a b := by
    intro adj
    exact (by decide : (true : Bool) ≠ false) (congrArg ULift.down adj.1)
  let G := completeEdge L a b
  have root : 2 ≤ valence G a := by
    have e := added_degree L a b a ne missing
    simp at e
    change 1 ≤ valence L a at da
    change 2 ≤ valence (completeEdge L a b) a
    omega
  have rest (v) (va : v≠a) : 3 ≤ valence G v := by
    change 3 ≤ valence (completeEdge L a b) v
    rw [added_degree L a b v ne missing]
    by_cases vb : v=b
    · subst v
      have db : 2≤valence L b := sa.target
      simp
      omega
    · simpa [va,vb] using sa.others v va vb
  have yes := conjecture_forces_one_defect ok G a root rest
  obtain ⟨k,hk,p,hp,size⟩ := path_after_completion L a b missing yes sa.noCycle
  obtain ⟨q,hq,split⟩ := leaf_path X.graph y p hp
  have win := X.window q hq
  have omitted := miss q hq
  have below : j<k := by
    by_contra! notlt
    have := Nat.pow_le_pow_right (by decide : 0<2) notlt
    omega
  have above : k≤j+1 := by
    by_contra! notle
    have bound := Nat.pow_le_pow_right (by decide : 0<2) (show j+2≤k by omega)
    have pos : 0 < (2:ℕ)^j := Nat.pow_pos (by decide)
    rw [pow_succ,pow_succ] at bound
    omega
  have exp : k=j+1 := by omega
  rw [exp,pow_succ] at size
  omega

theorem mixed_critical_upper_refutes {a b n m : ℕ}
    (X : PathBlock.{u} a (2*a) n) (Y : PathBlock.{u} b (2*b) m)
    (hx : MissesPenultimate X) (hy : MissesPenultimate Y) (r s j : ℕ)
    (target : (r+1)*a + (s+1)*b = 2^j) : ¬erdos64Statement.{u} := by
  obtain ⟨A,ha⟩ := chain_misses_penultimate X hx r
  obtain ⟨B,hb⟩ := chain_misses_penultimate Y hy s
  exact critical_upper_refutes (series A B) target (by
    rw [Nat.mul_left_comm (r+1) 2 a,Nat.mul_left_comm (s+1) 2 b,Nat.mul_add])
    (series_misses_penultimate A B ha hb)

theorem charged_15_and_127_refute {n m : ℕ}
    (X : PathBlock.{u} 15 30 n) (Y : PathBlock.{u} 127 254 m)
    (hx : MissesPenultimate X) (hy : MissesPenultimate Y) :
    ¬erdos64Statement.{u} :=
  mixed_critical_upper_refutes X Y hx hy 8 6 10 (by decide)

end TerminalCycles.PathBlock
#print axioms TerminalCycles.PathBlock.series_misses_penultimate
#print axioms TerminalCycles.PathBlock.chain_misses_penultimate
#print axioms TerminalCycles.PathBlock.critical_upper_refutes
#print axioms TerminalCycles.PathBlock.mixed_critical_upper_refutes
#print axioms TerminalCycles.PathBlock.charged_15_and_127_refute
