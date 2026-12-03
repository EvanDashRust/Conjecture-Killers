import Std

namespace PhysicalCut

universe u
variable {V : Type u}

def edgeScore (c : V → Bool) (e : V × V) : Int := if c e.1 = c e.2 then 0 else 1
def score (c : V → Bool) (es : List (V × V)) : Int := (es.map (edgeScore c)).sum

def splice (inside c q : V → Bool) (orientation : Bool) (v : V) : Bool :=
  if inside v then xor (q v) orientation else c v

private theorem sumPair (a b : V → Bool) (es : List (V × V)) (f : V × V → Int)
    (h : ∀ e ∈ es, edgeScore a e + edgeScore b e = f e) :
    score a es + score b es = (es.map f).sum := by
  induction es with
  | nil => simp [score]
  | cons e es ih =>
    have h0 := h e (by simp)
    have h1 := ih (fun x hx => h x (by simp [hx]))
    simp only [score,List.map_cons,List.sum_cons] at *
    omega

private theorem twice (c : V → Bool) (es : List (V × V)) :
    (es.map (fun e => edgeScore c e + edgeScore c e)).sum = 2 * score c es := by
  induction es with
  | nil => simp [score]
  | cons e es ih => simp only [score,List.map_cons,List.sum_cons] at *; omega

private theorem ones (es : List (V × V)) :
    (es.map (fun _ => (1 : Int))).sum = (es.length : Int) := by
  induction es with
  | nil => simp
  | cons e es ih => simp [ih]; omega

/-- Replace the cut inside a physical vertex set by either orientation of q.
The total score on the boundary, summed over the two choices, is its size. -/
theorem replacement (inside c q : V → Bool) (I O B : List (V × V))
    (hi : ∀ e ∈ I, inside e.1 = true ∧ inside e.2 = true)
    (ho : ∀ e ∈ O, inside e.1 = false ∧ inside e.2 = false)
    (hb : ∀ e ∈ B, inside e.1 ≠ inside e.2)
    (optimal : ∀ d, score d I + score d O + score d B ≤ score c I + score c O + score c B) :
    2 * score q I + (B.length : Int) ≤ 2 * (score c I + score c B) := by
  let a := splice inside c q false
  let b := splice inside c q true
  have si := sumPair a b I (fun e => edgeScore q e + edgeScore q e) (by
    intro e he
    rcases hi e he with ⟨h1,h2⟩
    simp only [a,b,edgeScore,splice,h1,h2]
    cases q e.1 <;> cases q e.2 <;> rfl)
  have so := sumPair a b O (fun e => edgeScore c e + edgeScore c e) (by
    intro e he
    rcases ho e he with ⟨h1,h2⟩
    simp [a,b,edgeScore,splice,h1,h2])
  have sb := sumPair a b B (fun _ => 1) (by
    intro e he
    have h := hb e he
    unfold a b splice edgeScore
    cases h1 : inside e.1 <;> cases h2 : inside e.2 <;>
      simp [h1,h2] at h ⊢ <;>
      cases q e.1 <;> cases q e.2 <;> cases c e.1 <;> cases c e.2 <;> decide)
  rw [twice] at si so
  rw [ones] at sb
  have ha := optimal a
  have hbb := optimal b
  omega

/-- Counts on the actual induced subgraph; b and m count crossing-graph and
omitted-matching boundary edges respectively. The density premise is supplied
by Bondy--Locke for the triangle-free induced graph. -/
theorem local_density (t q matched d s b m : Int)
    (replace : 2*q+(b+m) ≤ 2*(t+b))
    (density : 4*(t+matched) ≤ 5*q)
    (markedCount : 2*matched+m=d)
    (crossCount : 2*t+b=3*s+2*d) :
    2*d+m ≤ 3*s+4*b := by omega

theorem internal_weight_balance (w₁ w₂ w₃ d s b m : Int)
    (localCut : 2*d+m ≤ 3*s+4*b) (weights : d=w₂+2*w₃)
    (links : 2*(w₁+w₂+w₃)+b=3*s) :
    2*(w₃-w₁)+m ≤ 5*b := by omega

/-- The 17/21 density premise is used on 2-connected nonexceptional atoms. -/
theorem local_density_seventeen (t q matched d s b m : Int)
    (replace : 2*q+(b+m) ≤ 2*(t+b))
    (density : 17*(t+matched) ≤ 21*q)
    (markedCount : 2*matched+m=d)
    (crossCount : 2*t+b=3*s+2*d) :
    9*d+4*m ≤ 12*s+17*b := by omega

theorem short_arm_density (w₁ w₂ w₃ d s b m : Int)
    (localCut : 9*d+4*m ≤ 12*s+17*b) (weights : d=w₂+2*w₃)
    (links : 2*(w₁+w₂+w₃)+b=3*s) :
    3*s+8*m-43*b ≤ 18*(w₁-w₃) := by omega

theorem doubled_atom_order (s h m : Int) (smallBoundary : h ≤ 2)
    (nonnegative : 0 ≤ m) (capacity : 3*s+8*m ≤ 43*h) : s ≤ 28 := by omega

theorem theta_difference (w a b : Int) : (a+w)+(b+w)-(a+b)=2*w := by omega

#print axioms replacement
#print axioms local_density
#print axioms internal_weight_balance
#print axioms local_density_seventeen
#print axioms short_arm_density
#print axioms doubled_atom_order
#print axioms theta_difference
end PhysicalCut
