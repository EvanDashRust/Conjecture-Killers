import Std

/-!
The finite integer step of two_spectrum_parity.md. No graph structure or
asymptotic input is assumed or verified here. A spectrum can be given by
any membership predicate, with a forward step of bounded size at each
member other than the maximum.
-/

namespace Erdos64.TwoSpectrumParity

structure Spectrum where
  has : Int → Prop
  lo : Int
  hi : Int
  gap : Int
  positive : 1 ≤ gap
  first : has lo
  last : has hi
  bounds : ∀ x, has x → lo ≤ x ∧ x ≤ hi
  step : ∀ x, has x → x < hi → ∃ z, has z ∧ x < z ∧ z ≤ x + gap

/-- Every gap-sized window with left end in the hull contains a member. -/
theorem window (A : Spectrum) (t : Int) (ha : A.lo ≤ t) (hb : t ≤ A.hi) :
    ∃ y, A.has y ∧ t ≤ y ∧ y < t + A.gap := by
  have go (k : Nat) (hk : A.lo + (k : Int) ≤ A.hi) :
      ∃ y, A.has y ∧ A.lo + (k : Int) ≤ y ∧ y < A.lo + (k : Int) + A.gap := by
    induction k with
    | zero =>
      have := A.positive
      exact ⟨A.lo, A.first, by omega, by omega⟩
    | succ k ih =>
      obtain ⟨x,hx,lower,upper⟩ := ih (by omega)
      by_cases h : A.lo + (k.succ : Int) ≤ x
      · exact ⟨x,hx,h,by omega⟩
      obtain ⟨z,hz,hxz,hgap⟩ := A.step x hx (by omega)
      exact ⟨z,hz,by omega,by omega⟩
  obtain ⟨y,hy,h1,h2⟩ := go (t - A.lo).toNat (by omega)
  exact ⟨y,hy,by omega,by omega⟩

/-- In an interior sum interval, the parity of the sum of the minima occurs.
The upper endpoint is allowed to extend beyond either individual range. -/
theorem hit (A B : Spectrum) (l u : Int)
    (bottom : A.lo + B.lo ≤ l)
    (left : l ≤ A.hi + B.lo) (right : l ≤ A.lo + B.hi)
    (width : A.gap + B.gap - 1 ≤ u - l) :
    ∃ x y, A.has x ∧ B.has y ∧ l ≤ x+y ∧ x+y ≤ u ∧
      (x+y) % 2 = (A.lo+B.lo) % 2 := by
  apply Classical.byContradiction
  intro miss
  have wrong (x y : Int) (hx : A.has x) (hy : B.has y)
      (h1 : l ≤ x+y) (h2 : x+y ≤ u) :
      (x+y) % 2 ≠ (A.lo+B.lo) % 2 :=
    fun h => miss ⟨x,y,hx,hy,h1,h2,h⟩
  have ga := A.positive
  have gb := B.positive
  -- A miss would let us advance indefinitely below the lower edge.
  have go (k : Nat) :
      ∃ x, A.has x ∧ A.lo + (k : Int) ≤ x ∧
        x + B.lo < l ∧ x % 2 = A.lo % 2 := by
    induction k with
    | zero =>
      refine ⟨A.lo,A.first,by omega,?_,rfl⟩
      by_cases h : A.lo + B.lo < l
      · exact h
      exact False.elim (wrong _ _ A.first B.first (by omega) (by omega) rfl)
    | succ k ih =>
      obtain ⟨x,hx,lower,below,par⟩ := ih
      obtain ⟨z,hz,hxz,hgap⟩ := A.step x hx (by omega)
      obtain ⟨y,hy,h1,h2⟩ := window B (l-x) (by omega) (by omega)
      have bad₁ := wrong x y hx hy (by omega) (by omega)
      have bad₂ := wrong z y hz hy (by omega) (by omega)
      have same : z % 2 = A.lo % 2 := by omega
      refine ⟨z,hz,by omega,?_,same⟩
      by_cases h : z + B.lo < l
      · exact h
      have bad₃ := wrong z B.lo hz B.first (by omega) (by omega)
      omega
  obtain ⟨x,hx,h1,_,_⟩ := go ((A.hi - A.lo).toNat + 1)
  have := (A.bounds x hx).2
  omega

/-- A full step-two adjustment interval suffices when both spectra are
independent and the sum of their minima gives the compatible parity. -/
theorem exact_total (A B : Spectrum) (d t₀ t₁ : Int)
    (par : d % 2 = (A.lo + B.lo + t₀) % 2)
    (bottom : A.lo + B.lo + t₁ ≤ d)
    (left : d ≤ A.hi + B.lo + t₁) (right : d ≤ A.lo + B.hi + t₁)
    (width : A.gap + B.gap - 1 ≤ t₁ - t₀) :
    ∃ x y t, A.has x ∧ B.has y ∧ t₀ ≤ t ∧ t ≤ t₁ ∧
      t % 2 = t₀ % 2 ∧ x + y + t = d := by
  obtain ⟨x,y,hx,hy,h1,h2,h3⟩ :=
    hit A B (d-t₁) (d-t₀) (by omega) (by omega) (by omega) (by omega)
  exact ⟨x,y,d-x-y,hx,hy,by omega,by omega,by omega,by omega⟩

end Erdos64.TwoSpectrumParity

#print axioms Erdos64.TwoSpectrumParity.window
#print axioms Erdos64.TwoSpectrumParity.hit
#print axioms Erdos64.TwoSpectrumParity.exact_total
