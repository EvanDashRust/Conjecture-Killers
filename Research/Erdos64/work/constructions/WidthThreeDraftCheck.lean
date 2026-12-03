import Std

namespace WidthThree

/-- The vertices are numbered in introduction order. Each row is a list of
neighbors in the current prefix. The boundary lists the vertices allowed
to receive edges when later vertices are introduced. -/
structure Prefix where
  rows : List (List Nat)
  boundary : List Nat
  deriving DecidableEq, Repr

def subsets {α : Type} : List α → List (List α)
  | [] => [[]]
  | a :: rest =>
    let s := subsets rest
    s ++ s.map (a :: ·)

def next (p : Prefix) : List Prefix :=
  let x := p.rows.length
  (subsets p.boundary).flatMap fun attach =>
    let rows := (p.rows.zipIdx.map fun (row,i) =>
      if attach.contains i then x :: row else row) ++ [attach]
    let available := p.boundary ++ [x]
    let required := available.filter fun i => (rows[i]?.getD []).length < 3
    ((subsets available).filter (fun kept => kept.length ≤ 3 &&
      required.all kept.contains)).map fun kept => ⟨rows,kept⟩

def smallCycle (adj : Nat → Nat → Bool) (xs : List Nat) : Bool :=
  (xs.length == 4 || xs.length == 8) && decide xs.Nodup &&
    (xs.zip (xs.drop 1 ++ xs.take 1)).all (fun (a,b) => adj a b)

def edge (rows : List (List Nat)) (a b : Nat) : Bool :=
  (rows[a]?.getD []).contains b

/-- Enumerate simple paths starting at the newest vertex. The final edge and
all other cycle conditions are independently checked by smallCycle. -/
private def candidates (rows : List (List Nat)) (p : List Nat) : Nat → List (List Nat)
  | 0 => [p]
  | k+1 => p :: (((rows[p.headD 0]?.getD []).filter (fun v => !p.contains v)).flatMap
      (fun v => candidates rows (v :: p) k))

def clean (p : Prefix) : Bool :=
  let rows := p.rows
  let start := rows.length-1
  !(candidates rows [start] 7).any (smallCycle (edge rows))

def layer : Nat → List Prefix
  | 0 => [⟨[],[]⟩]
  | n+1 => ((layer n).flatMap next).filter clean

/-- An ordering in which at most three previously seen vertices are allowed
to have later neighbors. The degree test in next enforces minimum degree
three on forgetting. Every edge introduced by the ordering is an edge of
the host relation. -/
inductive BuildsIn (host : Nat → Nat → Bool) : Nat → Prefix → Prop
  | empty : BuildsIn host 0 ⟨[],[]⟩
  | add {n : Nat} {p q : Prefix} : BuildsIn host n p → q ∈ next p →
      (∀ a b, edge q.rows a b = true → host a b = true) → BuildsIn host (n+1) q

private theorem monotoneCycle {a b : Nat → Nat → Bool} {xs : List Nat}
    (inc : ∀ x y, a x y = true → b x y = true)
    (h : smallCycle a xs = true) : smallCycle b xs = true := by
  unfold smallCycle at *
  simp only [Bool.and_eq_true] at *
  refine ⟨h.1, List.all_eq_true.mpr ?_⟩
  intro e he
  exact inc e.1 e.2 (List.all_eq_true.mp h.2 e he)

private theorem inLayer {host : Nat → Nat → Bool}
    (noCycle : ∀ xs, smallCycle host xs ≠ true) {n p}
    (history : BuildsIn host n p) : p ∈ layer n := by
  induction history with
  | empty => simp [layer]
  | @add n p q prior legal inc ih =>
    apply List.mem_filter.mpr
    refine ⟨List.mem_flatMap.mpr ⟨p,ih,legal⟩, ?_⟩
    unfold clean
    apply Bool.not_eq_true'.mpr
    intro found
    obtain ⟨xs, _, valid⟩ := List.any_eq_true.mp found
    exact noCycle xs (monotoneCycle inc valid)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 8000000 in
private theorem stops : layer 11 = [] := by sorry

set_option maxRecDepth 100000 in
set_option maxHeartbeats 8000000 in
private theorem unfinished : ∀ i : Fin 11, 0 < i.val →
    (layer i.val).all (fun p => !p.boundary.isEmpty) = true := by sorry

private theorem stopsAfter (r : Nat) : layer (11+r) = [] := by
  induction r with
  | zero => exact stops
  | succ r ih => simp [Nat.add_succ,layer,ih]

/-- A nonempty finished width-three construction, or even its first eleven
vertices, already witnesses a cycle of length four or eight in the host. -/
theorem four_or_eight {host : Nat → Nat → Bool} {n : Nat} {p : Prefix}
    (history : BuildsIn host n p) (nonempty : 0 < n)
    (doneOrLong : p.boundary = [] ∨ 11 ≤ n) :
    ∃ xs : List Nat, smallCycle host xs = true := by
  apply Classical.byContradiction
  intro hn
  have hmem := inLayer (fun xs h => hn ⟨xs,h⟩) history
  by_cases long : 11 ≤ n
  · have hn' : n = 11+(n-11) := by omega
    rw [hn',stopsAfter] at hmem
    exact List.not_mem_nil hmem
  · have e : p.boundary = [] := doneOrLong.resolve_right long
    have h := List.all_eq_true.mp (unfinished ⟨n,by omega⟩ nonempty) p hmem
    simp [e] at h

end WidthThree
