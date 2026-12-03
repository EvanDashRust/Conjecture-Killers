import H7AWalks00
import H7AMatrices00

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H7A

theorem state2 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis2) : Coedge φ coedges := by
  exact ⟨kind3, by simp [coedges], killsMatrix φ basis2 h _ leaf2⟩

theorem state0 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis0) : Coedge φ coedges := by
  exact ⟨kind0, by simp [coedges], killsMatrix φ basis0 h _ leaf0⟩

theorem state8 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis8) : Coedge φ coedges := by
  have hzero : φ row012 = 0 := by
    rw [eq_of_same total8]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk4 φ none hzero
  simp only [gaps4, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix8_0)

theorem state1 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis1) : Coedge φ coedges := by
  exact ⟨kind2, by simp [coedges], killsMatrix φ basis1 h _ leaf1⟩

theorem state7 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis7) : Coedge φ coedges := by
  have hzero : φ row008 = 0 := by
    rw [eq_of_same total7]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk1 φ none hzero
  simp only [gaps1, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix7_0)
  · exact state8 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix7_1)
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix7_2)

theorem state10 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis10) : Coedge φ coedges := by
  have hzero : φ row012 = 0 := by
    rw [eq_of_same total10]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk4 φ none hzero
  simp only [gaps4, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix10_0)

theorem state3 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis3) : Coedge φ coedges := by
  exact ⟨kind4, by simp [coedges], killsMatrix φ basis3 h _ leaf3⟩

theorem state11 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis11) : Coedge φ coedges := by
  have hzero : φ row010 = 0 := by
    rw [eq_of_same total11]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk3 φ none hzero
  simp only [gaps3, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix11_0)

theorem state9 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis9) : Coedge φ coedges := by
  have hzero : φ row008 = 0 := by
    rw [eq_of_same total9]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk2 φ none hzero
  simp only [gaps2, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state10 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix9_0)
  · exact state3 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix9_1)
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix9_2)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix9_3)

theorem state4 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis4) : Coedge φ coedges := by
  exact ⟨kind1, by simp [coedges], killsMatrix φ basis4 h _ leaf4⟩

theorem state5 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis5) : Coedge φ coedges := by
  exact ⟨kind0, by simp [coedges], killsMatrix φ basis5 h _ leaf5⟩

theorem state12 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis12) : Coedge φ coedges := by
  have hzero : φ row008 = 0 := by
    rw [eq_of_same total12]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk1 φ none hzero
  simp only [gaps1, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix12_0)
  · exact state4 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix12_1)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix12_2)

theorem state6 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis6) : Coedge φ coedges := by
  have hzero : φ row008 = 0 := by
    rw [eq_of_same total6]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk0 φ none hzero
  simp only [gaps0, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state7 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix6_0)
  · exact state9 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix6_1)
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix6_2)

/-- A dyadic simple cycle or a single integral coedge kernel in an arbitrary
abelian voltage cover of the grounded H7A block. -/
theorem rigidity {A : Type*} [AddCommGroup A] (φ : Row →+ A) :
    HasDyadic φ ∨ Coedge φ coedges := by
  by_cases found : HasDyadic φ
  · exact Or.inl found
  · exact Or.inr (state6 φ found (by simp [Kills, basis6]))

/-- In the second alternative all three chord voltages are integral multiples
of one group element, with signs prescribed by one of the named coedges. -/
theorem rigidity_on_chords {A : Type*} [AddCommGroup A] (φ : Row →+ A) :
    HasDyadic φ ∨ ∃ p ∈ coedges, ∃ a : A, ∀ i, φ (unitRow i) = p.weights i • a := by
  rcases rigidity φ with yes|⟨p,hm,h⟩
  · exact Or.inl yes
  · exact Or.inr ⟨p, hm, factors_chords φ p h (of_decide_eq_true (List.all_eq_true.mp all_pivots p hm))⟩

#print axioms rigidity_on_chords

end AbelianVoltage.H7A
