import WidthConclusion

namespace WidthThree

/-- An earlier vertex is exposed at cut k if it has a neighbor numbered at
least k in the n-vertex graph. -/
def exposed (n : Nat) (adj : Nat → Nat → Bool) (k v : Nat) : Bool :=
  (List.range n).any fun w => decide (k ≤ w) && adj v w

def cutBoundary (n : Nat) (adj : Nat → Nat → Bool) (k : Nat) : List Nat :=
  (List.range k).filter (exposed n adj k)

private theorem exposed_iff {n k v : Nat} {adj : Nat → Nat → Bool} :
    exposed n adj k v = true ↔ ∃ w, w < n ∧ k ≤ w ∧ adj v w = true := by
  simp [exposed, List.any_eq_true]

private theorem boundary_mem {n k v : Nat} {adj : Nat → Nat → Bool} :
    v ∈ cutBoundary n adj k ↔ v < k ∧ exposed n adj k v = true := by
  simp [cutBoundary]

private theorem boundary_step (n k : Nat) (adj : Nat → Nat → Bool) :
    cutBoundary n adj (k+1) = (cutBoundary n adj k ++ [k]).filter (exposed n adj (k+1)) := by
  simp only [cutBoundary, List.range_succ, List.filter_append, List.filter_filter]
  congr 1
  apply List.filter_congr
  intro v _
  cases h : exposed n adj (k+1) v with
  | false => rfl
  | true =>
    obtain ⟨w, hw, hk, ha⟩ := exposed_iff.mp h
    have h' : exposed n adj k v = true := exposed_iff.mpr ⟨w, hw, by omega, ha⟩
    simp [h']

private def attached (n : Nat) (adj : Nat → Nat → Bool) (k : Nat) : List Nat :=
  (cutBoundary n adj k).filter (adj k)

private theorem attached_mem {n k v : Nat} {adj : Nat → Nat → Bool}
    (symm : ∀ a b, adj a b = adj b a) (hk : k < n) :
    v ∈ attached n adj k ↔ v < k ∧ adj k v = true := by
  simp only [attached, List.mem_filter, boundary_mem]
  constructor
  · rintro ⟨⟨h, _⟩, e⟩
    exact ⟨h,e⟩
  · rintro ⟨h,e⟩
    exact ⟨⟨h,exposed_iff.mpr ⟨k,hk,by omega,(symm v k).trans e⟩⟩,e⟩

private def rowsAt (n : Nat) (adj : Nat → Nat → Bool) : Nat → List (List Nat)
  | 0 => []
  | k+1 => (((rowsAt n adj k).zipIdx.map fun (r,i) =>
      if (attached n adj k).contains i then k :: r else r) ++ [attached n adj k])

private theorem rows_length (n : Nat) (adj : Nat → Nat → Bool) (k : Nat) :
    (rowsAt n adj k).length = k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [rowsAt,ih]

private def row (n : Nat) (adj : Nat → Nat → Bool) (k u : Nat) : List Nat :=
  ((rowsAt n adj k)[u]?).getD []

private theorem row_old {n k u : Nat} {adj : Nat → Nat → Bool} (hu : u < k) :
    row n adj (k+1) u =
      if u ∈ attached n adj k then k :: row n adj k u else row n adj k u := by
  have h : u < (rowsAt n adj k).length := by simpa [rows_length] using hu
  simp only [row, rowsAt]
  rw [List.getElem?_append_left (by simpa [rows_length] using hu)]
  simp [List.getElem?_map, List.getElem?_zipIdx, List.getElem?_eq_getElem h]

private theorem row_new (n k : Nat) (adj : Nat → Nat → Bool) :
    row n adj (k+1) k = attached n adj k := by
  simp only [row, rowsAt]
  rw [List.getElem?_append_right (by simp [rows_length])]
  simp [rows_length]

private theorem row_late {n k u : Nat} {adj : Nat → Nat → Bool} (h : k ≤ u) :
    row n adj k u = [] := by
  simp [row,List.getElem?_eq_none (by simpa [rows_length] using h : (rowsAt n adj k).length ≤ u)]

private theorem row_mem {n : Nat} {adj : Nat → Nat → Bool}
    (symm : ∀ a b, adj a b = adj b a) (loopless : ∀ u, adj u u = false)
    {k : Nat} (hk : k ≤ n) (u v : Nat) :
    v ∈ row n adj k u ↔ u < k ∧ v < k ∧ adj u v = true := by
  induction k with
  | zero => simp [row,rowsAt]
  | succ k ih =>
    have hk' : k < n := by omega
    have prev := ih (by omega)
    by_cases hu : u < k
    · rw [row_old hu]
      by_cases inside : u ∈ attached n adj k
      · rw [if_pos inside, List.mem_cons, prev]
        have e := (attached_mem symm hk').mp inside
        constructor
        · rintro (rfl | ⟨_,hv,e'⟩)
          · exact ⟨by omega,by omega,(symm u _).trans e.2⟩
          · exact ⟨by omega,by omega,e'⟩
        · rintro ⟨_,hv,e'⟩
          by_cases a : v=k
          · exact Or.inl a
          · exact Or.inr ⟨hu,by omega,e'⟩
      · rw [if_neg inside,prev]
        constructor
        · rintro ⟨_,hv,e⟩
          exact ⟨by omega,by omega,e⟩
        · rintro ⟨_,hv,e⟩
          have hne : v ≠ k := by
            intro eq
            subst v
            exact inside ((attached_mem symm hk').mpr ⟨hu,(symm k u).trans e⟩)
          exact ⟨hu,by omega,e⟩
    · by_cases eq : u = k
      · subst u
        rw [row_new, attached_mem symm hk']
        constructor
        · rintro ⟨hv,e⟩
          exact ⟨by omega,by omega,e⟩
        · rintro ⟨_,hv,e⟩
          have neq : v ≠ k := by intro eq; subst v; simp [loopless] at e
          exact ⟨by omega,e⟩
      · rw [row_late (by omega : k+1 ≤ u)]
        simp; omega

private theorem filter_subset {α : Type} (xs : List α) (f : α → Bool) :
    xs.filter f ∈ subsets xs := by
  induction xs with
  | nil => simp [subsets]
  | cons a xs ih =>
    cases h : f a with
    | false => simp [subsets,h,ih]
    | true => simp [subsets,h,ih]

private def state (n : Nat) (adj : Nat → Nat → Bool) (k : Nat) : Prefix :=
  ⟨rowsAt n adj k,cutBoundary n adj k⟩

private theorem history {n : Nat} {adj : Nat → Nat → Bool}
    (symm : ∀ a b, adj a b = adj b a) (loopless : ∀ u, adj u u = false)
    (degree : ∀ u < n, 3 ≤ ((List.range n).filter (adj u)).length)
    (width : ∀ k ≤ n, (cutBoundary n adj k).length ≤ 3)
    {k : Nat} (hk : k ≤ n) {host : Nat → Nat → Bool}
    (inc : ∀ u v, u < k → v < k → adj u v = true → host u v = true) :
    BuildsIn host k (state n adj k) := by
  induction k with
  | zero => exact .empty
  | succ k ih =>
    have hk' : k < n := by omega
    apply BuildsIn.add (ih (by omega) (fun u v hu hv e => inc u v (by omega) (by omega) e))
    · unfold next state
      simp only [rows_length]
      apply List.mem_flatMap.mpr
      refine ⟨attached n adj k,filter_subset _ _,?_⟩
      apply List.mem_map.mpr
      refine ⟨cutBoundary n adj (k+1),?_,rfl⟩
      apply List.mem_filter.mpr
      refine ⟨by rw [boundary_step]; exact filter_subset _ _,?_⟩
      simp only [Bool.and_eq_true, decide_eq_true_eq,List.all_eq_true]
      refine ⟨width _ hk,?_⟩
      intro u hu
      apply List.contains_iff_mem.mpr
      rw [List.mem_filter] at hu
      have before : u < k+1 := by
        rcases List.mem_append.mp hu.1 with h|h
        · have := (boundary_mem.mp h).1; omega
        · have e : u = k := by simpa using h
          omega
      apply boundary_mem.mpr
      refine ⟨before,?_⟩
      apply Classical.byContradiction
      intro away
      have incl : (List.range n).filter (adj u) ⊆ row n adj (k+1) u := by
        intro v hv
        obtain ⟨vIn,e⟩ := List.mem_filter.mp hv
        have vN := List.mem_range.mp vIn
        have vk : v < k+1 := by
          apply Nat.lt_of_not_ge
          intro hge
          have live : exposed n adj (k+1) u = true := exposed_iff.mpr ⟨v,vN,hge,e⟩
          exact away live
        exact (row_mem symm loopless hk u v).mpr ⟨before,vk,e⟩
      have hd := degree u (by omega)
      have length_bound := List.Nodup.length_le_of_subset
        ((List.nodup_range (n:=n)).filter (adj u)) incl
      have small : (row n adj (k+1) u).length < 3 := of_decide_eq_true hu.2
      omega
    · intro u v e
      change (row n adj (k+1) u).contains v = true at e
      obtain ⟨hu,hv,edge⟩ := (row_mem symm loopless hk u v).mp (List.contains_iff_mem.mp e)
      exact inc u v hu hv edge

private theorem lastBoundary (n : Nat) (adj : Nat → Nat → Bool) : cutBoundary n adj n = [] := by
  apply List.filter_eq_nil_iff.mpr
  intro v _
  cases h : exposed n adj n v with
  | false => decide
  | true => obtain ⟨w,a,b,_⟩ := exposed_iff.mp h; omega

/-- Number the vertices of a finite simple graph from 0 through n-1. If
at most three earlier vertices have neighbors later than each cut, minimum
degree three forces a simple cycle on four or eight vertices. -/
theorem graph_four_or_eight {n : Nat} {adj : Nat → Nat → Bool} (nonempty : 0 < n)
    (symm : ∀ a b, adj a b = adj b a) (loopless : ∀ u, adj u u = false)
    (degree : ∀ u < n, 3 ≤ ((List.range n).filter (adj u)).length)
    (width : ∀ k ≤ n, (cutBoundary n adj k).length ≤ 3) :
    ∃ xs, smallCycle adj xs = true := by
  apply four_or_eight (history symm loopless degree width (Nat.le_refl n) (fun _ _ _ _ e => e)) nonempty
  left
  exact lastBoundary n adj

/-- Restrict an adjacency relation to the first m numbered vertices. -/
def prefixAdj (m : Nat) (adj : Nat → Nat → Bool) (u v : Nat) : Bool :=
  decide (u < m) && decide (v < m) && adj u v

/-- The cycle lies entirely among the first eleven vertices, or among all
n vertices when n is smaller. The hypotheses use ordinary adjacency and
the number of earlier vertices with a neighbor on the far side of each cut. -/
theorem graph_first_eleven {n : Nat} {adj : Nat → Nat → Bool} (nonempty : 0 < n)
    (symm : ∀ a b, adj a b = adj b a) (loopless : ∀ u, adj u u = false)
    (degree : ∀ u < n, 3 ≤ ((List.range n).filter (adj u)).length)
    (width : ∀ k ≤ n, (cutBoundary n adj k).length ≤ 3) :
    ∃ xs, smallCycle (prefixAdj (min n 11) adj) xs = true := by
  have h : BuildsIn (prefixAdj (min n 11) adj) (min n 11) (state n adj (min n 11)) :=
    history symm loopless degree width (by omega) (fun u v hu hv e => by simp [prefixAdj,hu,hv,e])
  apply four_or_eight h (by omega)
  by_cases le : n ≤ 11
  · left
    simpa [Nat.min_eq_left le,state] using lastBoundary n adj
  · right; omega

end WidthThree
