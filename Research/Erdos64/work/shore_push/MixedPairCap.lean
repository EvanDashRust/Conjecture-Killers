import Detour
import Mathlib.Data.List.Chain
import Mathlib.Data.List.Nodup

open SimpleGraph SimpleGraph.Walk
open scoped Sym2

namespace TerminalCycles.MixedPairCap
universe u

/-- The actual two simple paths in a pair of blocks joined by a unit bridge. -/
theorem splitSeries {l h n l' h' n' : ℕ}
    (X : PathBlock.{u} l h n) (Y : PathBlock.{u} l' h' n')
    (p : (X.series Y).graph.Walk (X.series Y).start (X.series Y).finish) (hp : p.IsPath) :
    ∃ (r : X.graph.Walk X.start X.finish) (s : Y.graph.Walk Y.start Y.finish),
      r.IsPath ∧ s.IsPath ∧ r.length+s.length+1=p.length := by
  letI : Finite X.Vertex := X.finite
  letI : Finite Y.Vertex := Y.finite
  let y : ExceptRoot Y.start := ⟨Y.finish,Y.side.distinct⟩
  let L := LeafGraph Y.graph Y.start
  let leaf := leafVertex (b:=Y.start)
  let yt : ExceptRoot leaf := ⟨leafEnd y,Sum.inr_ne_inl⟩
  obtain ⟨r,q,hr,hq,split⟩ := wedge_terminal_split X.graph L X.finish leaf X.start yt p hp
  obtain ⟨s,hs,add⟩ := leaf_path Y.graph y q hq
  exact ⟨r.reverse,s,hr.reverse,hs,by rw [length_reverse]; omega⟩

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


private abbrev Tri : Type u := ULift.{u} (Fin 3)
private abbrev tri : SimpleGraph Tri.{u} := ⊤
private abbrev a : Tri.{u} := ⟨0⟩
private abbrev b : Tri.{u} := ⟨1⟩
private abbrev c : Tri.{u} := ⟨2⟩

private theorem triDegree (v : Tri.{u}) : valence tri v = 2 := by
  rw [valence_eq_degree]; simp [Tri,Fintype.card_ulift]

private theorem triFree : ¬ hasPowerCycle tri.{u} := by
  rintro ⟨k,v,p,hk,hp,len⟩
  cases p with
  | nil => exact hp.ne_nil rfl
  | cons _ q =>
    have short := ((cons_isCycle_iff _ _).mp hp).1.length_lt
    have card : Fintype.card Tri.{u} = 3 := by simp [Tri]
    have bound := Nat.pow_le_pow_right (by decide : 0<2) hk
    simp only [length_cons] at len
    omega

/-- Local one-defect principle at a given order, separated from its source. -/
def oneDefectAt (size : ℕ) : Prop :=
  ∀ (V : Type u) [Finite V] (G : SimpleGraph V) (x : V), Nat.card V = size →
    2 ≤ valence G x → (∀ v, v ≠ x → 3 ≤ valence G v) → hasPowerCycle G

theorem oneDefectAt_of_erdos (ok : erdos64Statement.{u}) (n : ℕ) : oneDefectAt.{u} n := by
  intro V _ G x _ root rest
  exact conjecture_forces_one_defect ok G x root rest

/-- Join the two free ends of a genuine block to distinct vertices of a
triangle by two external unit edges. A dyadic crossing gives a simple block
path whose raw length plus three or four is an exact power of two. -/
theorem triangleCap {l h n : ℕ} (T : PathBlock.{u} l h n)
    (force : oneDefectAt.{u} (n+3)) :
    ∃ k ≥ 2, ∃ p : T.graph.Walk T.start T.finish,
      p.IsPath ∧ (p.length+3=2^k ∨ p.length+4=2^k) := by
  classical
  letI : Finite T.Vertex := T.finite
  let y : ExceptRoot T.finish := ⟨T.start,T.side.distinct.symm⟩
  have reverseSide : TerminalSide T.graph T.finish T.start :=
    ⟨T.side.distinct.symm,T.rootDegree,fun v hf hs => T.side.others v hs hf,T.side.noCycle⟩
  let L := LeafGraph T.graph T.finish
  let leaf := leafVertex (b:=T.finish)
  let term := leafEnd y
  let yt : ExceptRoot leaf := ⟨term,Sum.inr_ne_inl⟩
  have side : TerminalSide L leaf term := (leaf_side T.graph reverseSide T.side.target).1
  have dl : 1 ≤ valence L leaf := (leaf_side T.graph reverseSide T.side.target).2
  let K := wedge tri L a leaf
  let s : WedgeVertex Tri leaf := Sum.inl b
  let t : WedgeVertex Tri leaf := Sum.inr yt
  let x : WedgeVertex Tri leaf := Sum.inl c
  have ne : s ≠ t := Sum.inl_ne_inr
  have missing : ¬K.Adj s t := wedge_terminals_nonadj tri L a leaf b yt (by decide)
  let G := completeEdge K s t
  have dx : 2 ≤ valence K x :=
    (triDegree c).ge.trans (wedge_left_degree tri L a leaf c)
  have ds : 2 ≤ valence K s :=
    (triDegree b).ge.trans (wedge_left_degree tri L a leaf b)
  have dt : 2 ≤ valence K t := side.target.trans (wedge_right_degree tri L a leaf yt)
  have root : 2 ≤ valence G x := by
    change 2 ≤ valence (completeEdge K s t) x
    rw [added_degree K s t x ne missing]
    omega
  have rest (v) (vx : v ≠ x) : 3 ≤ valence G v := by
    change 3 ≤ valence (completeEdge K s t) v
    rw [added_degree K s t v ne missing]
    by_cases hs : v=s
    · subst v
      simp
      omega
    by_cases ht : v=t
    · subst v
      simp
      omega
    simp only [hs,ht,or_self,if_false,Nat.add_zero]
    cases v with
    | inl z =>
      have z0 : z=a := by
        rcases z with ⟨i⟩
        have nb : i ≠ (1:Fin 3) := fun eq => hs (congrArg Sum.inl (congrArg ULift.up eq))
        have nc : i ≠ (2:Fin 3) := fun eq => vx (congrArg Sum.inl (congrArg ULift.up eq))
        exact congrArg ULift.up (show i=0 by omega)
      subst z
      have dd := triDegree a.{u}
      exact (show 3 ≤ valence tri a + valence L leaf by omega).trans
        (wedge_root_degree tri L a leaf)
    | inr z =>
      have nz : z.val ≠ term := fun eq => ht (congrArg Sum.inr (Subtype.ext eq))
      exact (side.others z.val z.property nz).trans (wedge_right_degree tri L a leaf z)
  have cardW := wedge_order (V:=Tri.{u}) leaf
  have cardL := leaf_order T.finish
  have cardT := T.order
  have card3 : Nat.card Tri.{u} = 3 := by simp [Tri,Nat.card_eq_fintype_card]
  have size : Nat.card (WedgeVertex Tri leaf) = n+3 := by omega
  have yes := force _ G x size root rest
  have no : ¬hasPowerCycle K := fun e => (wedge_cycle_from_side tri L a leaf e).elim triFree side.noCycle
  obtain ⟨k,hk,p,hp,num⟩ := path_after_completion K s t missing yes no
  obtain ⟨r,q,hr,hq,total⟩ := wedge_terminal_split tri L a leaf b yt p hp
  obtain ⟨w,hw,len⟩ := leaf_path T.graph y q hq
  have small := hr.length_lt
  have ntri : Fintype.card Tri.{u}=3 := by simp [Tri]
  have pos : r.length ≠ 0 := fun e => (by decide : a.{u} ≠ b) (eq_of_length_eq_zero e)
  exact ⟨k,hk,w.reverse,hw.reverse,by rw [length_reverse]; omega⟩

/-- The two private raw paths are separately simple. The shifts account
for the series bridge, two external edges, and either triangle arc. -/
theorem mixedTriangle {l h n l' h' n' : ℕ}
    (X : PathBlock.{u} l h n) (Y : PathBlock.{u} l' h' n')
    (force : oneDefectAt.{u} (n+n'+3)) :
    ∃ k ≥ 2, ∃ (p : X.graph.Walk X.start X.finish) (q : Y.graph.Walk Y.start Y.finish),
      p.IsPath ∧ q.IsPath ∧ (p.length+q.length+4=2^k ∨ p.length+q.length+5=2^k) := by
  obtain ⟨k,hk,r,hr,alt⟩ := triangleCap (X.series Y) force
  obtain ⟨p,q,hp,hq,size⟩ := splitSeries X Y r hr
  exact ⟨k,hk,p,q,hp,hq,by omega⟩

/-- Order-local form of the journal's exact two-defect detour. -/
def detourBelow (limit : ℕ) : Prop :=
  ∀ (V : Type u) [Finite V] (G : SimpleGraph V) (s t : V), Nat.card V < limit →
    s ≠ t → valence G s = 2 → valence G t = 2 →
    (∀ v, v ≠ s → v ≠ t → 3 ≤ valence G v) → ¬hasPowerCycle G → G.Reachable s t →
    ∃ p : G.Walk s t, p.IsPath ∧ 2*G.dist s t < p.length

/-- Attaching a fresh triangle at the only possible defect makes an exact
two-defect graph of distance one with no simple terminal path longer than two. -/
theorem oneDefectAt_of_detourBelow {n limit : ℕ} (room : n+2 < limit)
    (prior : detourBelow.{u} limit) : oneDefectAt.{u} n := by
  classical
  intro V _ G x order root rest
  by_contra no
  let K := wedge tri G a x
  let s : WedgeVertex Tri x := Sum.inl b
  let t : WedgeVertex Tri x := Sum.inl c
  have ds : valence K s = 2 := (wedge_left_exact tri G a x b (by decide)).trans (triDegree _)
  have dt : valence K t = 2 := (wedge_left_exact tri G a x c (by decide)).trans (triDegree _)
  have ne : s ≠ t := fun eq => (by decide : b.{u} ≠ c) (Sum.inl.inj eq)
  have others (v : WedgeVertex Tri x) (vs : v ≠ s) (vt : v ≠ t) : 3 ≤ valence K v := by
    cases v with
    | inl z =>
      have zo : z=a := by
        rcases z with ⟨i⟩
        have nb : i ≠ (1:Fin 3) := fun eq => vs (congrArg Sum.inl (congrArg ULift.up eq))
        have nc : i ≠ (2:Fin 3) := fun eq => vt (congrArg Sum.inl (congrArg ULift.up eq))
        exact congrArg ULift.up (show i=0 by omega)
      subst z
      have bound := wedge_root_degree tri G a x
      have da := triDegree a.{u}
      exact (show 3 ≤ valence tri a + valence G x by omega).trans bound
    | inr z => exact (rest z.val z.property).trans (wedge_right_degree tri G a x z)
  have missing : ¬hasPowerCycle K := fun e => (wedge_cycle_from_side tri G a x e).elim triFree no
  have adj : K.Adj s t := (by decide : b.{u} ≠ c)
  have dist : K.dist s t = 1 := dist_eq_one_iff_adj.mpr adj
  have wcard := wedge_order (V:=Tri.{u}) x
  have card3 : Nat.card Tri.{u}=3 := by simp [Tri,Nat.card_eq_fintype_card]
  have small : Nat.card (WedgeVertex Tri x) < limit := by omega
  obtain ⟨p,hp,long⟩ := prior _ K s t small ne ds dt others missing adj.reachable
  obtain ⟨q,hq,len⟩ := wedge_left_path tri G a x p hp
  have ub := hq.length_lt
  have tcard : Fintype.card Tri.{u}=3 := by simp [Tri]
  omega

/-- Complete the block with a two-edge return. Its new midpoint is the
single possible exceptional vertex and removing that midpoint leaves the block. -/
theorem midpointCap {l h n : ℕ} (X : PathBlock.{u} l h n)
    (force : oneDefectAt.{u} (n+1)) :
    ∃ k ≥ 2, ∃ p : X.graph.Walk X.start X.finish, p.IsPath ∧ p.length+2=2^k := by
  classical
  letI : Finite X.Vertex := X.finite
  let y : ExceptRoot X.start := ⟨X.finish,X.side.distinct⟩
  let L := LeafGraph X.graph X.start
  let s := leafVertex (b:=X.start)
  let t := leafEnd y
  have side := (leaf_side X.graph X.side X.rootDegree).1
  have ds := (leaf_side X.graph X.side X.rootDegree).2
  have ne : s≠t := Sum.inl_ne_inr
  have missing : ¬L.Adj s t := by
    intro adj
    exact (by decide : (true : Bool) ≠ false) (congrArg ULift.down adj.1)
  let G := completeEdge L s t
  have root : 2 ≤ valence G s := by
    have e := added_degree L s t s ne missing
    simp at e
    change 1 ≤ valence L s at ds
    change 2 ≤ valence (completeEdge L s t) s
    omega
  have rest (v) (vs : v≠s) : 3 ≤ valence G v := by
    change 3 ≤ valence (completeEdge L s t) v
    rw [added_degree L s t v ne missing]
    by_cases vt : v=t
    · subst v
      have dt : 2≤valence L t := side.target
      simp
      omega
    · simpa [vs,vt] using side.others v vs vt
  have size := (leaf_order X.start).trans (congrArg (·+1) X.order)
  obtain ⟨k,hk,p,hp,sz⟩ := path_after_completion L s t missing (force _ G s size root rest) side.noCycle
  obtain ⟨q,hq,nq⟩ := leaf_path X.graph y p hp
  exact ⟨k,hk,q,hq,by omega⟩

theorem mixedMidpoint {l h n l' h' n' : ℕ}
    (X : PathBlock.{u} l h n) (Y : PathBlock.{u} l' h' n')
    (force : oneDefectAt.{u} (n+n'+1)) :
    ∃ k ≥ 2, ∃ (p : X.graph.Walk X.start X.finish) (q : Y.graph.Walk Y.start Y.finish),
      p.IsPath ∧ q.IsPath ∧ p.length+q.length+3=2^k := by
  obtain ⟨k,hk,r,hr,sz⟩ := midpointCap (X.series Y) force
  obtain ⟨p,q,hp,hq,len⟩ := splitSeries X Y r hr
  exact ⟨k,hk,p,q,hp,hq,by omega⟩

/-- Both comparisons for disjoint raw donors in a least narrow host of
order limit. Five fresh vertices suffice including the deficiency triangle. -/
theorem mixedCalibration {l h n l' h' n' limit : ℕ}
    (X : PathBlock.{u} l h n) (Y : PathBlock.{u} l' h' n')
    (prior : detourBelow.{u} limit) (room : n+n'+5<limit) :
    (∃ k ≥ 2, ∃ (p : X.graph.Walk X.start X.finish) (q : Y.graph.Walk Y.start Y.finish),
      p.IsPath ∧ q.IsPath ∧ p.length+q.length+3=2^k) ∧
    (∃ k ≥ 2, ∃ (p : X.graph.Walk X.start X.finish) (q : Y.graph.Walk Y.start Y.finish),
      p.IsPath ∧ q.IsPath ∧ (p.length+q.length+4=2^k ∨ p.length+q.length+5=2^k)) :=
  ⟨mixedMidpoint X Y (oneDefectAt_of_detourBelow (by omega) prior),
   mixedTriangle X Y (oneDefectAt_of_detourBelow (by omega) prior)⟩

/-- A physically calibrated pair costs two compulsory exterior unit joins per
raw block. The paths themselves are witnessed in the two separate graphs. -/
def physicalPair {l h n l' h' n' : ℕ}
    (X : PathBlock.{u} l h n) (Y : PathBlock.{u} l' h' n') (total : ℕ) : Prop :=
  ∃ (p : X.graph.Walk X.start X.finish) (q : Y.graph.Walk Y.start Y.finish),
    p.IsPath ∧ q.IsPath ∧ p.length+q.length+4=total

/-- The two comparison graphs force physical sums just above and at or below
the unique dyadic in the mixed window. The inequalities follow from the two
blocks' certified path windows, even when a bound is not attained. -/
theorem mixedPhysicalOptions {l h n l' h' n' limit e : ℕ}
    (X : PathBlock.{u} l h n) (Y : PathBlock.{u} l' h' n')
    (prior : detourBelow.{u} limit) (room : n+n'+5<limit)
    (lo : 2^e < l+l'+1) (hi : h+h'+3 < 4*2^e) :
    physicalPair X Y (2*2^e+1) ∧
    (physicalPair X Y (2*2^e) ∨ physicalPair X Y (2*2^e-1)) := by
  have unique (j : ℕ) (lb : 2^e < 2^j) (ub : 2^j < 4*2^e) : 2^j=2*2^e := by
    have above : e<j := by
      by_contra! bad
      have := Nat.pow_le_pow_right (by decide : 0<2) bad
      omega
    have below : j≤e+1 := by
      by_contra! bad
      have bound := Nat.pow_le_pow_right (by decide : 0<2) (show e+2≤j by omega)
      rw [pow_succ,pow_succ] at bound
      omega
    rw [show j=e+1 by omega,pow_succ]
    omega
  obtain ⟨middle,triangle⟩ := mixedCalibration X Y prior room
  constructor
  · obtain ⟨k,_,p,q,hp,hq,len⟩ := middle
    have wx := X.window p hp
    have wy := Y.window q hq
    have target := unique k (by omega) (by omega)
    exact ⟨p,q,hp,hq,by omega⟩
  · obtain ⟨k,_,p,q,hp,hq,len⟩ := triangle
    have wx := X.window p hp
    have wy := Y.window q hq
    have target := unique k (by omega) (by omega)
    rcases len with len|len
    · exact Or.inl ⟨p,q,hp,hq,by omega⟩
    · exact Or.inr ⟨p,q,hp,hq,by omega⟩

/-- Independently choose the four actual simple paths for the two complementary
pairs. Converting them into one cycle requires the separate private-arm
embedding in the host graph. -/
theorem complementaryPairChoice {a b c d e f g h i j k l m : ℕ}
    (A : PathBlock.{u} a b c) (B : PathBlock.{u} d e f)
    (C : PathBlock.{u} g h i) (D : PathBlock.{u} j k l)
    (mpos : 0<m)
    (ab : physicalPair A B (m+1) ∧ (physicalPair A B m ∨ physicalPair A B (m-1)))
    (cd : physicalPair C D (m+1) ∧ (physicalPair C D m ∨ physicalPair C D (m-1))) :
    ∃ (p : A.graph.Walk A.start A.finish) (q : B.graph.Walk B.start B.finish)
      (r : C.graph.Walk C.start C.finish) (s : D.graph.Walk D.start D.finish),
      p.IsPath ∧ q.IsPath ∧ r.IsPath ∧ s.IsPath ∧
      p.length+q.length+r.length+s.length+8=2*m := by
  have combine (x y : ℕ) (px : physicalPair A B x) (py : physicalPair C D y) (sum : x+y=2*m) :
      ∃ (p : A.graph.Walk A.start A.finish) (q : B.graph.Walk B.start B.finish)
        (r : C.graph.Walk C.start C.finish) (s : D.graph.Walk D.start D.finish),
        p.IsPath ∧ q.IsPath ∧ r.IsPath ∧ s.IsPath ∧
        p.length+q.length+r.length+s.length+8=2*m := by
    obtain ⟨p,q,hp,hq,xv⟩ := px
    obtain ⟨r,s,hr,hs,yv⟩ := py
    exact ⟨p,q,r,s,hp,hq,hr,hs,by omega⟩
  rcases ab.2 with x|x
  · rcases cd.2 with y|y
    · exact combine _ _ x y (by omega)
    · exact combine _ _ ab.1 y (by omega)
  · exact combine _ _ x cd.1 (by omega)

namespace Ring
variable {V : Type*} {G : SimpleGraph V}

private theorem endsOffLongPath {a b : V} (p : G.Walk a b) (hp : p.IsPath) (len : 2 ≤ p.length) :
    s(a,b) ∉ p.edges := by
  intro mem
  have snd := hp.eq_snd_of_mem_edges mem
  cases p with
  | nil => simp at len
  | cons h q =>
    change _ = _ at snd
    simp only [Walk.snd_cons] at snd
    subst_vars
    have tail := (Walk.cons_isPath_iff _ _).mp hp |>.1
    have z := (Walk.isPath_iff_eq_nil _).mp tail
    subst_vars
    simp at len

/-- The chosen simple passage inside one vertex block. A zero-edge walk is allowed. -/
structure Passage (G : SimpleGraph V) where
  block : Set V
  entry : V
  exit : V
  path : G.Walk entry exit
  simple : path.IsPath
  inside : ∀ v ∈ path.support, v ∈ block

/-- Every junction in the ordered list is an actual edge of the ambient graph. -/
def Linked (p q : Passage G) : Prop := G.Adj p.exit q.entry

/-- The exit of the last passage in the nonempty sequence `p :: rest`. -/
def lastExit (p : Passage G) : List (Passage G) → V
  | [] => p.exit
  | q :: rest => lastExit q rest

private theorem open_walk (p : Passage G) (rest : List (Passage G))
    (links : (p :: rest).IsChain Linked) :
    ∃ w : G.Walk p.entry (lastExit p rest),
      w.support = (p :: rest).flatMap (fun a => a.path.support) ∧
      w.length = rest.length + ((p :: rest).map (fun a => a.path.length)).sum := by
  induction rest generalizing p with
  | nil =>
    simp only [lastExit]
    exact ⟨p.path, by simp, by simp⟩
  | cons q rest ih =>
    simp only [lastExit] at ⊢
    obtain ⟨join, tailLinks⟩ := List.isChain_cons_cons.mp links
    change G.Adj p.exit q.entry at join
    obtain ⟨w, hw, hlen⟩ := ih q tailLinks
    refine ⟨p.path.append (.cons join w), ?_, ?_⟩
    · rw [Walk.support_append, Walk.support_cons join w, List.tail_cons, hw]
      rfl
    · rw [Walk.length_append, Walk.length_cons join w, hlen]
      simp [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

/-- Concatenate the chosen internal paths and all junction edges, including the
last-to-first edge. The cycle's support after its initial vertex records the
chosen paths in order, even when a block contributes only a single vertex. -/
theorem cycle_of_disjoint_blocks (p : Passage G) (rest : List (Passage G))
    (separate : (p :: rest).Pairwise (fun a b => Disjoint a.block b.block))
    (links : (p :: rest).IsChain Linked)
    (close : G.Adj (lastExit p rest) p.entry)
    (enough : 3 ≤ (p :: rest).length + ((p :: rest).map (fun a => a.path.length)).sum) :
    ∃ c : G.Walk (lastExit p rest) (lastExit p rest),
      c.IsCycle ∧ c.length = (p :: rest).length + ((p :: rest).map (fun a => a.path.length)).sum ∧
      c.support.tail = (p :: rest).flatMap (fun a => a.path.support) := by
  obtain ⟨w, hw, hlen⟩ := open_walk p rest links
  have path : w.IsPath := by
    rw [Walk.isPath_def, hw, List.nodup_flatMap]
    refine ⟨fun a _ => a.simple.support_nodup, separate.imp ?_⟩
    intro a b hab
    apply List.disjoint_left.mpr
    intro v ha hb
    exact Set.disjoint_left.mp hab (a.inside v ha) (b.inside v hb)
  have length : (Walk.cons close w).length =
      (p :: rest).length + ((p :: rest).map (fun a => a.path.length)).sum := by
    simp [hlen, Nat.add_assoc, Nat.add_comm]
  have omitted : s(lastExit p rest,p.entry) ∉ w.edges := by
    intro mem
    have revmem : s(p.entry,lastExit p rest) ∈ w.edges := by simpa only [Sym2.eq_swap] using mem

    have len : 2 ≤ w.length := by simp only [Walk.length_cons] at length; omega
    exact endsOffLongPath w path len revmem
  exact ⟨.cons close w,(Walk.cons_isCycle_iff _ _).mpr ⟨path,omitted⟩,length,
    by simpa only [Walk.support_cons,List.tail_cons] using hw⟩

private def pin (v : V) : Passage G :=
  ⟨{v},v,v,.nil,Walk.IsPath.nil,by simp⟩

private def mapped {W : Type*} {F : SimpleGraph W} {x y : W}
    (f : F →g G) (inj : Function.Injective f) (p : F.Walk x y) (hp : p.IsPath) : Passage G where
  block := Set.range f
  entry := f x
  exit := f y
  path := p.map f
  simple := (Walk.map_isPath_iff_of_injective inj).mpr hp
  inside := by
    intro v hv
    rw [Walk.support_map,List.mem_map] at hv
    obtain ⟨w,_,rfl⟩ := hv
    exact ⟨w,rfl⟩

/-- Images of the four donors and the four single-vertex junctions occur
in cyclic order. The same record works for any choices of simple donor paths.
The maps need only be injective homomorphisms; surplus host edges cause no issue. -/
structure FourArmHost {l₁ h₁ n₁ l₂ h₂ n₂ l₃ h₃ n₃ l₄ h₄ n₄ : ℕ}
    (A : PathBlock.{u} l₁ h₁ n₁) (B : PathBlock.{u} l₂ h₂ n₂)
    (C : PathBlock.{u} l₃ h₃ n₃) (D : PathBlock.{u} l₄ h₄ n₄)
    (G : SimpleGraph V) where
  f : A.graph →g G
  g : B.graph →g G
  i : C.graph →g G
  j : D.graph →g G
  injections : Function.Injective f ∧ Function.Injective g ∧ Function.Injective i ∧ Function.Injective j
  ab : V
  bc : V
  cd : V
  da : V
  privateSites : [Set.range f, {ab}, Set.range g, {bc}, Set.range i, {cd}, Set.range j, {da}].Pairwise Disjoint
  edges : G.Adj (f A.finish) ab ∧ G.Adj ab (g B.start) ∧ G.Adj (g B.finish) bc ∧
    G.Adj bc (i C.start) ∧ G.Adj (i C.finish) cd ∧ G.Adj cd (j D.start) ∧
    G.Adj (j D.finish) da ∧ G.Adj da (f A.start)

theorem FourArmHost.assemble
    {l₁ h₁ n₁ l₂ h₂ n₂ l₃ h₃ n₃ l₄ h₄ n₄ : ℕ}
    {A : PathBlock.{u} l₁ h₁ n₁} {B : PathBlock.{u} l₂ h₂ n₂}
    {C : PathBlock.{u} l₃ h₃ n₃} {D : PathBlock.{u} l₄ h₄ n₄}
    (H : FourArmHost A B C D G)
    (p : A.graph.Walk A.start A.finish) (q : B.graph.Walk B.start B.finish)
    (r : C.graph.Walk C.start C.finish) (s : D.graph.Walk D.start D.finish)
    (hp : p.IsPath) (hq : q.IsPath) (hr : r.IsPath) (hs : s.IsPath) :
    ∃ w : G.Walk H.da H.da, w.IsCycle ∧ w.length = p.length+q.length+r.length+s.length+8 := by
  obtain ⟨if',ig,ii,ij⟩ := H.injections
  let x₁ := mapped H.f if' p hp
  let x₂ := mapped H.g ig q hq
  let x₃ := mapped H.i ii r hr
  let x₄ := mapped H.j ij s hs
  let rest : List (Passage G) := [pin H.ab,x₂,pin H.bc,x₃,pin H.cd,x₄,pin H.da]
  have apart : (x₁::rest).Pairwise (fun a b => Disjoint a.block b.block) := by
    apply (List.pairwise_map (R:=Disjoint) (f:=Passage.block)).mp
    exact H.privateSites
  obtain ⟨ab,ab',bc,bc',cd,cd',da,da'⟩ := H.edges
  have links : (x₁::rest).IsChain Linked := by
    simp only [rest,List.isChain_cons_cons,List.isChain_singleton,and_true]
    exact ⟨ab,ab',bc,bc',cd,cd',da⟩
  have close : G.Adj (lastExit x₁ rest) x₁.entry := da'
  have size : (x₁::rest).length + ((x₁::rest).map (fun z => z.path.length)).sum =
      p.length+q.length+r.length+s.length+8 := by
    simp [rest,x₁,x₂,x₃,x₄,mapped,pin,Nat.add_comm,Nat.add_assoc]
  obtain ⟨w,cy,len,_⟩ := cycle_of_disjoint_blocks x₁ rest apart links close (by omega)
  exact ⟨w,cy,len.trans size⟩

/-- Complete conditional mixed-cap theorem: the order and dyadic window are
required only for each of the two disjoint mixed pairs. The cyclic order of
the pairs is A,B,C,D, and each raw graph has two actual unit joins. -/
theorem FourArmHost.forcesDyadic
    {l₁ h₁ n₁ l₂ h₂ n₂ l₃ h₃ n₃ l₄ h₄ n₄ limit e : ℕ}
    {A : PathBlock.{u} l₁ h₁ n₁} {B : PathBlock.{u} l₂ h₂ n₂}
    {C : PathBlock.{u} l₃ h₃ n₃} {D : PathBlock.{u} l₄ h₄ n₄}
    (H : FourArmHost A B C D G) (prior : detourBelow.{u} limit)
    (abroom : n₁+n₂+5<limit) (cdroom : n₃+n₄+5<limit)
    (abLow : 2^e<l₁+l₂+1) (abHigh : h₁+h₂+3<4*2^e)
    (cdLow : 2^e<l₃+l₄+1) (cdHigh : h₃+h₄+3<4*2^e) :
    ∃ w : G.Walk H.da H.da, w.IsCycle ∧ w.length=2^(e+2) := by
  have ab := mixedPhysicalOptions A B prior abroom abLow abHigh
  have cd := mixedPhysicalOptions C D prior cdroom cdLow cdHigh
  have pos : 0 < (2:ℕ)^e := Nat.pow_pos (by decide)
  obtain ⟨p,q,r,s,hp,hq,hr,hs,len⟩ := complementaryPairChoice A B C D (by omega) ab cd
  obtain ⟨w,hw,wl⟩ := H.assemble p q r s hp hq hr hs
  exact ⟨w,hw,by rw [pow_succ,pow_succ]; omega⟩

#print axioms FourArmHost.assemble
#print axioms FourArmHost.forcesDyadic
end Ring

#print axioms mixedPhysicalOptions
#print axioms complementaryPairChoice
#print axioms oneDefectAt_of_detourBelow
#print axioms mixedMidpoint
#print axioms mixedCalibration
#print axioms oneDefectAt_of_erdos
#print axioms splitSeries
#print axioms triangleCap
#print axioms mixedTriangle
end TerminalCycles.MixedPairCap





