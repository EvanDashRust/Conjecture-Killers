import PolynomialRouting
import SharedParity

namespace BipartitePairing
open MvPolynomial
variable {Y V : Type*} [DecidableEq V]

noncomputable def chosenPair (row : Y → Triple V) (z : Y × Bool → F) (y : Y) : Finset V :=
  if z (y,false) = 0 then
    if z (y,true) = 0 then ∅ else {(row y).b, (row y).c}
  else if z (y,true) = 0 then {(row y).a, (row y).c} else {(row y).a, (row y).b}

theorem chosenPair_size (row : Y → Triple V) (z : Y × Bool → F) (y : Y) :
    (chosenPair row z y).card = 0 ∨ (chosenPair row z y).card = 2 := by
  unfold chosenPair
  split_ifs <;> simp [(row y).ab, (row y).ac, (row y).bc]

theorem chosenPair_ports (row : Y → Triple V) (z : Y × Bool → F) {y : Y} {x : V}
    (hx : x ∈ chosenPair row z y) : x = (row y).a ∨ x = (row y).b ∨ x = (row y).c := by
  unfold chosenPair at hx
  split_ifs at hx <;> simp at hx <;> tauto

private theorem one_of_ne_zero (v : F) (h : v ≠ 0) : v = 1 := by
  fin_cases v <;> first | rfl | contradiction

theorem chosenPair_eval (row : Y → Triple V) (z : Y × Bool → F) (y : Y) (x : V) :
    x ∈ chosenPair row z y ↔ eval z (portForm row y x) = 1 := by
  have e : (1+1 : F) = 0 := by decide
  have bits (b : Bool) : z (y,b)=0 ∨ z (y,b)=1 := by
    by_cases h : z (y,b)=0
    · exact Or.inl h
    · exact Or.inr (one_of_ne_zero _ h)
  by_cases xa : x = (row y).a
  · subst x
    rcases bits false with ha|ha <;> rcases bits true with hb|hb <;>
      simp [chosenPair,portForm,ha,hb,(row y).ab,(row y).ac]
  by_cases xb : x = (row y).b
  · subst x
    rcases bits false with ha|ha <;> rcases bits true with hb|hb <;>
      simp [chosenPair,portForm,ha,hb,xa,(row y).bc]
  by_cases xc : x = (row y).c
  · subst x
    rcases bits false with ha|ha <;> rcases bits true with hb|hb <;>
      simp [chosenPair,portForm,ha,hb,xa,xb,e]
  rcases bits false with ha|ha <;> rcases bits true with hb|hb <;>
    simp [chosenPair,portForm,ha,hb,xa,xb,xc]

theorem chosenPair_occupied (row : Y → Triple V) (z : Y × Bool → F) (nz : z ≠ 0) :
    ∃ y, (chosenPair row z y).Nonempty := by
  by_contra! h
  apply nz
  funext t
  obtain ⟨y,b⟩ := t
  have hy := h y
  unfold chosenPair at hy
  split_ifs at hy <;> simp_all
  cases b <;> simp_all

open Classical in
theorem chosenPair_count [Fintype Y] (row : Y → Triple V) (z : Y × Bool → F) (x : V) :
    (Finset.univ.filter (fun y => x ∈ chosenPair row z y)).card =
      weight ((portRows row x).map (eval z)) := by
  classical
  let l := (Finset.univ : Finset Y).toList
  have eq := List.Nodup.card_eq_countP (P := fun y => x ∈ chosenPair row z y)
    (Finset.nodup_toList (Finset.univ : Finset Y))
  rw [Finset.toList_toFinset] at eq
  rw [eq]
  simp only [weight,portRows,List.count_eq_countP,List.countP_map]
  apply List.countP_congr
  intro y hy
  simpa [Function.comp_def] using chosenPair_eval row z y x

end BipartitePairing
