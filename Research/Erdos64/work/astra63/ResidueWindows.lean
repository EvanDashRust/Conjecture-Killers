import Std

/-!
The integer residue-window lemma from residue_windows.md, using only Std.
Each occurrence in the list is an independent choice. Bounds on the largest
gap and width sums are expressed by quantifying over sublists, without
sorting the spectra. This file contains no graph-theoretic assertions.
-/

namespace Erdos64.ResidueWindows

private theorem prefixCollision (h : Nat) (hp : 0 < h) (v : Nat → Int) :
    ∃ i j : Nat, i < j ∧ j ≤ h ∧ v i % (h:Int) = v j % (h:Int) := by
  apply Classical.byContradiction
  intro no
  let f : Nat → Nat := fun k => (v k % (h:Int)).toNat
  have nonneg (k : Nat) := Int.emod_nonneg (v k) (show (h:Int) ≠ 0 by omega)
  have below (k : Nat) := Int.emod_lt_of_pos (v k) (show 0 < (h:Int) by omega)
  have nd : ((List.range (h+1)).map f).Nodup := by
    apply List.pairwise_map.mpr
    apply List.Pairwise.imp_of_mem _ (List.pairwise_lt_range (n:=h+1))
    intro i j _ hj hij same
    have := List.mem_range.mp hj
    apply no
    refine ⟨i,j,hij,by omega,?_⟩
    change f i = f j at same
    unfold f at same
    have := nonneg i
    have := nonneg j
    omega
  have incl : (List.range (h+1)).map f ⊆ List.range h := by
    intro z hz
    obtain ⟨i,_,rfl⟩ := List.mem_map.mp hz
    apply List.mem_range.mpr
    unfold f
    have := below i
    omega
  have hc := nd.length_le_of_subset incl
  simp only [List.length_map, List.length_range] at hc
  omega

private theorem lengthBound (ds : List Int) (hp : ∀ d ∈ ds, 0 < d) :
    (ds.length:Int) ≤ ds.sum := by
  induction ds with
  | nil => simp
  | cons d rest ih =>
    have p := hp d (by simp)
    have q := ih (fun k hk => hp k (by simp [hk]))
    simp only [List.length_cons, List.sum_cons]
    omega

/-- A nonempty selection of positive moves with total divisible by h. -/
theorem block (h : Nat) (hp : 0 < h) (ds : List Int)
    (hlen : ds.length = h) (pos : ∀ d ∈ ds, 0 < d) :
    ∃ z : List Int, z.Sublist ds ∧ 0 < z.sum ∧ z.sum ≤ ds.sum ∧
        z.sum % (h:Int) = 0 := by
  obtain ⟨i,j,ij,jh,pq⟩ := prefixCollision h hp (fun t => (ds.take t).sum)
  let z := (ds.drop i).take (j-i)
  have sub : z.Sublist ds :=
    (List.take_sublist _ _).trans (List.drop_sublist _ _)
  have bound := lengthBound z (fun t ht => pos t (sub.subset ht))
  have zl : z.length = j-i := by
    simp only [z, List.length_take, List.length_drop]
    omega
  have part : (ds.take j).sum = (ds.take i).sum + z.sum := by
    have ht : ds.take j = ds.take i ++ z := by
      simpa only [show i+(j-i) = j by omega] using
        (List.take_add (l:=ds) (i:=i) (j:=j-i))
    rw [ht,List.sum_append]
  have full : ds.sum = (ds.take j).sum + (ds.drop j).sum := by
    rw [← List.sum_append, List.take_append_drop]
  have left := lengthBound (ds.take i) (fun t ht => pos t (List.mem_of_mem_take ht))
  have right := lengthBound (ds.drop j)
    (fun t ht => pos t ((List.drop_sublist j ds).subset ht))
  refine ⟨z,sub,by omega,by omega,?_⟩
  have e := Int.emod_eq_emod_iff_emod_sub_eq_zero.mp pq.symm
  rw [show z.sum = (ds.take j).sum - (ds.take i).sum by omega]
  exact e

structure Spectrum where
  member : Int → Prop
  lo : Int
  hi : Int
  gap : Int
  first : member lo
  last : member hi
  bounds : ∀ a, member a → lo ≤ a ∧ a ≤ hi
  step : ∀ a, member a → a < hi → ∃ b, member b ∧ a < b ∧ b ≤ a + gap

def attainable : List Spectrum → Int → Prop
  | [], s => s = 0
  | A::As, s => ∃ a b, A.member a ∧ attainable As b ∧ s = a+b

def bottom (As : List Spectrum) := (As.map Spectrum.lo).sum
def top (As : List Spectrum) := (As.map Spectrum.hi).sum
def gaps (As : List Spectrum) := (As.map Spectrum.gap).sum

theorem start (As : List Spectrum) : attainable As (bottom As) := by
  induction As with
  | nil => rfl
  | cons A As ih =>
    exact ⟨A.lo,bottom As,A.first,ih,by simp [bottom]⟩

/-- List one positive successor increment at every unsaturated coordinate.
Any sublist can be used simultaneously, even when several increments agree. -/
private theorem active (As : List Spectrum) (s : Int) (hs : attainable As s) :
    ∃ (Ys : List Spectrum) (ds : List Int),
      Ys.Sublist As ∧ top As - s ≤ top Ys - bottom Ys ∧
      ds.length = Ys.length ∧ (∀ d ∈ ds, 0 < d) ∧
      (∀ k, (ds.take k).sum ≤ gaps (Ys.take k)) ∧
      (∀ z : List Int, z.Sublist ds → attainable As (s+z.sum)) := by
  induction As generalizing s with
  | nil =>
    change s = 0 at hs
    subst s
    refine ⟨[],[],List.Sublist.refl _,by simp [top,bottom],rfl,by simp,?_,?_⟩
    · simp [gaps]
    · intro z hz
      have h := hz.length_le
      simp at h
      subst z
      rfl
  | cons A As ih =>
    obtain ⟨a,b,ha,hb,rfl⟩ := hs
    obtain ⟨Ys,ds,sub,room,len,pos,bd,ok⟩ := ih b hb
    obtain ⟨low,high⟩ := A.bounds a ha
    have unchanged (z : List Int) (hz : z.Sublist ds) :
        attainable (A::As) (a+b+z.sum) :=
      ⟨a,b+z.sum,ha,ok z hz,by omega⟩
    by_cases full : a = A.hi
    · refine ⟨Ys,ds,sub.cons A,?_,len,pos,bd,unchanged⟩
      simp only [top,List.map_cons,List.sum_cons] at room ⊢
      omega
    obtain ⟨c,hc,inc,cost⟩ := A.step a ha (by omega)
    refine ⟨A::Ys,(c-a)::ds,sub.cons_cons A,?_,by simp [len],?_,?_,?_⟩
    · simp only [top,bottom,List.map_cons,List.sum_cons] at room ⊢
      omega
    · intro t ht
      rcases List.mem_cons.mp ht with rfl | q
      · omega
      · exact pos t q
    · intro k
      cases k with
      | zero => simp [gaps]
      | succ k =>
        have e := bd k
        simp only [gaps,List.take_succ_cons,List.map_cons,List.sum_cons] at e ⊢
        omega
    · intro z hz
      rcases List.sublist_cons_iff.mp hz with h | ⟨r,rfl,p⟩
      · exact unchanged z h
      · exact ⟨c,b+r.sum,hc,ok r p,by rw [List.sum_cons]; omega⟩

/-- Before reaching top minus the width allowance there is always a
positive bounded increase preserving the current residue. -/
theorem advance (As : List Spectrum) (h : Nat) (hp : 0 < h)
    (W G : Int)
    (width : ∀ Y : List Spectrum, Y.Sublist As → Y.length < h →
      top Y - bottom Y ≤ W)
    (budget : ∀ Y : List Spectrum, Y.Sublist As → Y.length = h → gaps Y ≤ G)
    (s : Int) (hs : attainable As s) (room : s < top As - W) :
    ∃ t, attainable As t ∧ s < t ∧ t ≤ s+G ∧ t % (h:Int) = s % (h:Int) := by
  obtain ⟨Ys,ds,sub,rem,len,pos,bd,ok⟩ := active As s hs
  have many : h ≤ Ys.length := by
    apply Nat.le_of_not_lt
    intro few
    have := width Ys sub few
    omega
  have ys : (Ys.take h).length = h := by rw [List.length_take]; omega
  have xs : (ds.take h).length = h := by rw [List.length_take]; omega
  have total := budget _ ((List.take_sublist _ _).trans sub) ys
  have lim := bd h
  obtain ⟨z,small,inc,cost,zero⟩ :=
    block h hp (ds.take h) xs (fun d p => pos d (List.mem_of_mem_take p))
  refine ⟨s+z.sum,ok _ (small.trans (List.take_sublist h ds)),by omega,by omega,?_⟩
  rw [Int.add_emod,zero,Int.add_zero,Int.emod_emod]

/-- Window of width G-1 in the starting residue. -/
theorem window (As : List Spectrum) (h : Nat) (hp : 0 < h)
    (W G : Int) (gpos : 0 < G)
    (width : ∀ Y : List Spectrum, Y.Sublist As → Y.length < h →
      top Y - bottom Y ≤ W)
    (budget : ∀ Y : List Spectrum, Y.Sublist As → Y.length = h → gaps Y ≤ G)
    (l : Int) (low : bottom As ≤ l) (room : l ≤ top As - W) :
    ∃ z, attainable As z ∧ l ≤ z ∧ z ≤ l+G-1 ∧
      z % (h:Int) = bottom As % (h:Int) := by
  have finish (n : Nat) (s : Int) (hs : attainable As s)
      (hl : l-s ≤ (n:Int)) (hu : s ≤ l+G-1)
      (res : s % (h:Int) = bottom As % (h:Int)) :
      ∃ z, attainable As z ∧ l ≤ z ∧ z ≤ l+G-1 ∧
        z % (h:Int) = bottom As % (h:Int) := by
    induction n generalizing s with
    | zero => exact ⟨s,hs,by omega,hu,res⟩
    | succ n ih =>
      by_cases done : l ≤ s
      · exact ⟨s,hs,done,hu,res⟩
      obtain ⟨t,ht,inc,cost,same⟩ :=
        advance As h hp W G width budget s hs (by omega)
      exact ih t ht (by omega) (by omega) (same.trans res)
  exact finish (l-bottom As).toNat (bottom As) (start As)
    (by omega) (by omega) rfl

/-- The missing offset is an actual member of the prescribed progression. -/
theorem exactTotal (As : List Spectrum) (h : Nat) (hp : 0 < h)
    (W G : Int) (gpos : 0 < G)
    (width : ∀ Y : List Spectrum, Y.Sublist As → Y.length < h →
      top Y - bottom Y ≤ W)
    (budget : ∀ Y : List Spectrum, Y.Sublist As → Y.length = h → gaps Y ≤ G)
    (p t₀ t₁ : Int)
    (low : bottom As + t₁ ≤ p) (room : p ≤ top As - W + t₁)
    (length : G - 1 ≤ t₁ - t₀)
    (res : p % (h:Int) = (bottom As + t₁) % (h:Int)) :
    ∃ z t, attainable As z ∧ t₀ ≤ t ∧ t ≤ t₁ ∧
      t % (h:Int) = t₁ % (h:Int) ∧ z+t = p := by
  obtain ⟨z,hz,lo,hi,good⟩ := window As h hp W G gpos width budget
    (p-t₁) (by omega) (by omega)
  refine ⟨z,p-z,hz,by omega,by omega,?_,by omega⟩
  rw [Int.sub_emod,res,good,← Int.sub_emod]
  congr 1
  omega

#print axioms block
#print axioms advance
#print axioms window
#print axioms exactTotal

end Erdos64.ResidueWindows
