import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The directed closure argument of ProjectionGap.md. The two external graph
inputs are a bound for graphs with at least three outside neighbors off a
marked set, and the bound on vertices with two distinct successors in a set.
The rank and defect hypotheses apply to a degeneracy ordering. No assertion
about the value of the external constant is made in this file.
-/
namespace Eastern.ProjectionGap
open Finset
open scoped Classical
noncomputable section

variable {V : Type} {U : Finset V}

structure OrderedArcs (U : Finset V) where
  edge : V → V → Prop
  rank : V → ℕ
  increasing : ∀ {x y}, edge x y → rank x < rank y
  inside : ∀ {x y}, edge x y → x ∈ U ∧ y ∈ U

namespace OrderedArcs
variable (G : OrderedArcs U)

def two (x : V) (S : Finset V) : Prop :=
  ∃ a ∈ S, ∃ b ∈ S, a ≠ b ∧ G.edge x a ∧ G.edge x b

def front (S W : Finset V) : Finset V :=
  S.filter fun y => y ∉ W ∧ ∃ x ∈ W, G.edge x y ∨ G.edge y x

def closed (S : Finset V) : Prop :=
  ∀ ⦃x y⦄, x ∈ S → G.edge x y → y ∈ S

def roots (S R : Finset V) : Prop :=
  ∀ x ∈ S, x ∉ R → ∃ y ∈ S, G.edge y x

def cone (x : V) : Finset V :=
  U.filter (Relation.ReflTransGen G.edge x)

theorem cone_sub (x : V) : G.cone x ⊆ U := filter_subset _ _

theorem self {x} (hx : x ∈ U) : x ∈ G.cone x :=
  mem_filter.mpr ⟨hx, Relation.ReflTransGen.refl⟩

theorem cone_closed (x : V) : G.closed (G.cone x) := by
  intro y z hy e
  exact mem_filter.mpr ⟨(G.inside e).2, (mem_filter.mp hy).2.tail e⟩

theorem cone_roots (x : V) : G.roots (G.cone x) {x} := by
  intro y hy ne
  have h := (mem_filter.mp hy).2
  cases h with
  | refl => exact False.elim (ne (mem_singleton_self _))
  | @tail z _ ez e => exact ⟨z, mem_filter.mpr ⟨(G.inside e).1, ez⟩, e⟩

theorem cone_rank {x y} (h : y ∈ G.cone x) : G.rank x ≤ G.rank y := by
  have p := (mem_filter.mp h).2
  clear h
  induction p with
  | refl => exact le_rfl
  | tail _ e ih => exact le_trans ih (G.increasing e).le

theorem three {S R D W : Finset V}
    (sub : S ⊆ U) (keep : G.closed S) (src : G.roots S R)
    (out : ∀ x ∈ U, x ∉ D → G.two x U)
    (ws : W ⊆ S) (hne : W.Nonempty) (skip : Disjoint W (D ∩ S ∪ R)) :
    3 ≤ (G.front S W).card := by
  obtain ⟨x, hx, hi⟩ := exists_max_image W G.rank hne
  obtain ⟨y, hy, lo⟩ := exists_min_image W G.rank hne
  have xd : x ∉ D := fun h => disjoint_left.mp skip hx (mem_union_left _ (mem_inter.mpr ⟨h,ws hx⟩))
  have yr : y ∉ R := fun h => disjoint_left.mp skip hy (mem_union_right _ h)
  obtain ⟨a,_,b,_,ab,ea,eb⟩ := out x (sub (ws hx)) xd
  obtain ⟨c,hc,ec⟩ := src y (ws hy) yr
  have ha' := G.increasing ea
  have hb' := G.increasing eb
  have hc' := G.increasing ec
  have yx := hi y hy
  have ha : a ∈ G.front S W := mem_filter.mpr
    ⟨keep (ws hx) ea, fun h => (not_le.mpr ha') (hi a h), x,hx, Or.inl ea⟩
  have hb : b ∈ G.front S W := mem_filter.mpr
    ⟨keep (ws hx) eb, fun h => (not_le.mpr hb') (hi b h), x,hx, Or.inl eb⟩
  have he : c ∈ G.front S W := mem_filter.mpr
    ⟨hc, fun h => (not_le.mpr hc') (lo c h), y,hy, Or.inr ec⟩
  have ac : a ≠ c := fun h => by rw [h] at ha'; omega
  have bc : b ≠ c := fun h => by rw [h] at hb'; omega
  have hs : ({a,b,c} : Finset V) ⊆ G.front S W := by
    intro u hu
    simp only [mem_insert,mem_singleton] at hu
    rcases hu with rfl|rfl|rfl <;> assumption
  convert card_le_card hs using 1
  simp [ab,ac,bc]

/-- A closed set can be supported by one root per K vertices. -/
def cheap (K : ℕ) (S : Finset V) : Prop :=
  G.closed S ∧ ∃ R ⊆ S, G.roots S R ∧ K * R.card ≤ S.card

theorem choose (K : ℕ) : ∃ S ⊆ U, G.cheap K S ∧
    ∀ x ∈ U, x ∉ S → (G.cone x \ S).card < K := by
  let family := U.powerset.filter (G.cheap K)
  have ok : (∅ : Finset V) ∈ family := by
    refine mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _), ?_, ∅, empty_subset _, ?_, ?_⟩
    · intro _ _ h
      exact False.elim (notMem_empty _ h)
    · intro _ h
      exact False.elim (notMem_empty _ h)
    · simp
  obtain ⟨S, hs, best⟩ := exists_max_image family Finset.card ⟨∅,ok⟩
  have sub := mem_powerset.mp (mem_filter.mp hs).1
  have h := (mem_filter.mp hs).2
  refine ⟨S,sub,h,?_⟩
  rcases h with ⟨keep,R,rs,src,price⟩
  intro x hx xs
  by_contra! large
  have hnew : G.cheap K (S ∪ G.cone x) := by
    refine ⟨?_,R ∪ {x},?_,?_,?_⟩
    · intro a b ha e
      rcases mem_union.mp ha with h|h
      · exact mem_union_left _ (keep h e)
      · exact mem_union_right _ (G.cone_closed x h e)
    · exact union_subset_union rs (singleton_subset_iff.mpr (G.self hx))
    · intro a ha miss
      rcases mem_union.mp ha with h|h
      · obtain ⟨b,hb,e⟩ := src a h (fun hr => miss (mem_union_left _ hr))
        exact ⟨b,mem_union_left _ hb,e⟩
      · obtain ⟨b,hb,e⟩ := G.cone_roots x a h (fun hr => miss (mem_union_right _ hr))
        exact ⟨b,mem_union_right _ hb,e⟩
    · have hsize := Nat.mul_le_mul_left K (card_union_le R {x})
      rw [card_singleton,mul_add,mul_one] at hsize
      have hsizes := card_union_add_card_inter S (G.cone x)
      have hd := card_sdiff_add_card_inter (G.cone x) S
      rw [inter_comm] at hd
      omega
  have hh := best (S ∪ G.cone x)
    (mem_filter.mpr ⟨mem_powerset.mpr (union_subset sub (G.cone_sub x)),hnew⟩)
  have strict : S ⊂ S ∪ G.cone x :=
    ⟨subset_union_left,fun hsub => xs (hsub (mem_union_right _ (G.self hx)))⟩
  exact (not_le.mpr (card_lt_card strict)) hh

theorem succ_lt {x y} (e : G.edge x y) {S : Finset V} (hx : x ∉ S) :
    (G.cone y \ S).card < (G.cone x \ S).card := by
  apply card_lt_card
  constructor
  · intro z hz
    rcases mem_sdiff.mp hz with ⟨hy,hs⟩
    rcases mem_filter.mp hy with ⟨hu,p⟩
    exact mem_sdiff.mpr ⟨mem_filter.mpr ⟨hu, p.head e⟩,hs⟩
  · intro sub
    have back := (mem_sdiff.mp (sub (mem_sdiff.mpr ⟨G.self (G.inside e).1,hx⟩))).1
    exact (not_le.mpr (G.increasing e)) (G.cone_rank back)

/-- One reverse layer uses vertices with two different successors in the old set. -/
def enlarge (S : Finset V) : Finset V :=
  S ∪ U.filter (fun x => G.two x S)

def layer (S D : Finset V) (i : ℕ) : Finset V :=
  S ∪ D ∪ U.filter (fun x => (G.cone x \ S).card ≤ i)

theorem layerBound {S D : Finset V} (ss : S ⊆ U) (ds : D ⊆ U)
    (out : ∀ x ∈ U, x ∉ D → G.two x U)
    (lift : ∀ B ⊆ U, (G.enlarge B).card ≤ 3 * B.card) (i : ℕ) :
    (G.layer S D i).card ≤ 3^i * (S.card+D.card) := by
  induction i with
  | zero =>
    have sub : G.layer S D 0 ⊆ S ∪ D := by
      intro x hx
      rcases mem_union.mp hx with hd|h
      · exact hd
      · rcases mem_filter.mp h with ⟨hu,hc⟩
        by_contra missing
        have hp := card_pos.mpr (show (G.cone x \ S).Nonempty from
          ⟨x,mem_sdiff.mpr ⟨G.self hu,fun s => missing (mem_union_left _ s)⟩⟩)
        omega
    simpa using le_trans (card_le_card sub) (card_union_le S D)
  | succ i ih =>
    have stay : G.layer S D i ⊆ U :=
      union_subset (union_subset ss ds) (filter_subset _ _)
    have sub : G.layer S D (i+1) ⊆ G.enlarge (G.layer S D i) := by
      intro x hx
      rcases mem_union.mp hx with hd|h
      · exact mem_union_left _ (mem_union_left _ hd)
      · rcases mem_filter.mp h with ⟨hu,hc⟩
        by_cases old : x ∈ S ∪ D
        · exact mem_union_left _ (mem_union_left _ old)
        have xs : x ∉ S := fun h => old (mem_union_left _ h)
        obtain ⟨a,ha,b,hb,ab,ea,eb⟩ := out x hu (fun h => old (mem_union_right _ h))
        have ca := G.succ_lt ea xs
        have cb := G.succ_lt eb xs
        exact mem_union_right _ (mem_filter.mpr ⟨hu,a,mem_union_right _ (mem_filter.mpr ⟨ha, by omega⟩),
          b,mem_union_right _ (mem_filter.mpr ⟨hb,by omega⟩),ab,ea,eb⟩)
    calc
      _ ≤ (G.enlarge (G.layer S D i)).card := card_le_card sub
      _ ≤ 3 * (G.layer S D i).card := lift _ stay
      _ ≤ 3 * (3^i * (S.card+D.card)) := Nat.mul_le_mul_left _ ih
      _ = _ := by rw [pow_succ]; ring

def factor (A : ℕ) : ℕ := 3^A * (2*A*(A+1)+1)

/-- Conditional only on the marked three-neighbor estimate, the two-successor
growth estimate and the presence of two successors away from the damage. -/
theorem gap {A : ℕ} {D : Finset V}
    (ds : D ⊆ U) (damage : D.Nonempty)
    (out : ∀ x ∈ U, x ∉ D → G.two x U)
    (lift : ∀ B ⊆ U, (G.enlarge B).card ≤ 3 * B.card)
    (area : ∀ B ⊆ U, ∀ Z ⊆ B,
      (∀ W ⊆ B, W.Nonempty → Disjoint W Z → 3 ≤ (G.front B W).card) →
      B.card ≤ A * (1+Z.card)) :
    U.card ≤ factor A * D.card := by
  obtain ⟨S,ss,⟨keep,R,rs,src,price⟩,small⟩ := G.choose (A+1)
  have covered : U ⊆ G.layer S D A := by
    intro x hx
    by_cases h : x ∈ S
    · exact mem_union_left _ (mem_union_left _ h)
    · exact mem_union_right _ (mem_filter.mpr ⟨hx, Nat.le_of_lt_succ (small x hx h)⟩)
  have ar := area S ss (D ∩ S ∪ R)
    (union_subset inter_subset_right rs) (fun _ ws we wd => G.three ss keep src out ws we wd)
  have marks : (D ∩ S ∪ R).card ≤ 2 * D.card + R.card - 1 := by
    have := card_pos.mpr damage
    have := card_union_le (D ∩ S) R
    have : (D ∩ S).card ≤ D.card := card_le_card inter_subset_left
    omega
  have hsmall : S.card ≤ A * (2 * D.card + R.card) :=
    le_trans ar (Nat.mul_le_mul_left _ (by have := card_pos.mpr damage; omega))
  have sub : R.card ≤ 2*A*D.card := by nlinarith
  have limited : S.card+D.card ≤ (2*A*(A+1)+1)*D.card := by
    have hs := Nat.mul_le_mul_left A sub
    nlinarith
  calc
    _ ≤ (G.layer S D A).card := card_le_card covered
    _ ≤ 3^A * (S.card+D.card) := G.layerBound ss ds out lift A
    _ ≤ 3^A * ((2*A*(A+1)+1)*D.card) := Nat.mul_le_mul_left _ limited
    _ = _ := by unfold factor; ring

end OrderedArcs

/-- Numerical conversion for the unrestricted owner count. -/
theorem owner {h t w r x a q k : ℤ}
    (degree : 2*q=2*h+a+x)
    (rank : 2*t=a+x+2*w-2*r)
    (owners : t+w ≤ h) (deletions : k ≤ w) :
    q ≤ 2*(h-k)+r := by omega

theorem conversionBlend {n e q h k r x m : ℤ} (pos : 1 ≤ m) (rank : 0 ≤ r)
    (owner : q ≤ 2*(h-k)+r) (gap : h-k ≤ m*x) (count : q=2*n-e)
    (band : 106*r+87*x ≤ 8*(114*n-61*e)) :
    (976*m-87)*e ≤ (1824*m-174)*n := by
  have hcost := Int.mul_le_mul_of_nonneg_left band (show 0 ≤ 2*m by omega)
  have hstrong : 0 ≤ (212*m-87)*r := mul_nonneg (by omega) rank
  nlinarith

theorem conversion {n e q h k r x m : ℤ} (pos : 1 ≤ m) (rank : 0 ≤ r)
    (owner : q ≤ 2*(h-k)+r) (gap : h-k ≤ m*x) (count : q=2*n-e)
    (band : 58*r+55*x ≤ 2*(299*n-160*e)) :
    (640*m-55)*e ≤ (1196*m-110)*n := by
  have hcost := Int.mul_le_mul_of_nonneg_left band (show 0 ≤ 2*m by omega)
  have hstrong : 0 ≤ (116*m-55)*r := mul_nonneg (by omega) rank
  nlinarith

theorem conversionColors {n e q h k r x m : ℤ} (pos : 1 ≤ m) (rank : 0 ≤ r)
    (owner : q ≤ 2*(h-k)+r) (gap : h-k ≤ m*x) (count : q=2*n-e)
    (band : 70*r+63*x ≤ 2*(327*n-175*e)) :
    (700*m-63)*e ≤ (1308*m-126)*n := by
  have hcost := Int.mul_le_mul_of_nonneg_left band (show 0 ≤ 2*m by omega)
  have hstrong : 0 ≤ (140*m-63)*r := mul_nonneg (by omega) rank
  nlinarith

end
end Eastern.ProjectionGap

#print axioms Eastern.ProjectionGap.OrderedArcs.gap
#print axioms Eastern.ProjectionGap.owner
#print axioms Eastern.ProjectionGap.conversionBlend
#print axioms Eastern.ProjectionGap.conversion
#print axioms Eastern.ProjectionGap.conversionColors
