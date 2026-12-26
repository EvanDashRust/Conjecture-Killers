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

/-- A consecutive run starting at an arbitrary position fills all the
spaces between a connector's prices, with step bounded by the run size. -/
theorem tile (A T : Spectrum) (p q : Int) (step : T.gap ≤ q)
    (run : ∀ x, p ≤ x → x < p+q → A.has x)
    (n : Int) (h1 : p + T.lo ≤ n) (h2 : n ≤ p+q-1 + T.hi) :
    ∃ x t, A.has x ∧ T.has t ∧ x+t = n := by
  have hq := T.positive
  by_cases h : n-(p+q-1) ≤ T.lo
  · exact ⟨n-T.lo,T.lo,run _ (by omega) (by omega),T.first,by omega⟩
  obtain ⟨t,ht,ht1,ht2⟩ := window T (n-(p+q-1)) (by omega) (by omega)
  exact ⟨n-t,t,run _ (by omega) (by omega),ht,by omega⟩

/-- Add a second, independently chosen, bounded-gap spectrum. -/
theorem run_total (A B T : Spectrum) (p q : Int) (step : T.gap ≤ q)
    (run : ∀ x, p ≤ x → x < p+q → A.has x)
    (wide : B.gap ≤ T.hi - T.lo + q)
    (d : Int) (h1 : p + T.lo + B.lo ≤ d) (h2 : d ≤ p+q-1 + T.hi + B.hi) :
    ∃ x y t, A.has x ∧ B.has y ∧ T.has t ∧ x+y+t = d := by
  have usePrice (y : Int) (hy : B.has y)
      (l : p + T.lo ≤ d-y) (u : d-y ≤ p+q-1 + T.hi) :
      ∃ x z t, A.has x ∧ B.has z ∧ T.has t ∧ x+z+t = d := by
    obtain ⟨x,t,hx,ht,e⟩ := tile A T p q step run (d-y) l u
    exact ⟨x,y,t,hx,hy,ht,by omega⟩
  by_cases h : d-(p+q-1+T.hi) ≤ B.lo
  · exact usePrice B.lo B.first (by omega) (by omega)
  obtain ⟨y,hy,hy1,hy2⟩ :=
    window B (d-(p+q-1+T.hi)) (by omega) (by omega)
  exact usePrice y hy (by omega) (by omega)

/-- Unlocated-run rule. The connector can have irregular gap sizes.
A target among D, 2D and 4D is hit, so in particular a power of two
is attained whenever D is a power of two at least four. -/
theorem unlocated_run (A B T : Spectrum) (p q D : Int)
    (step : T.gap ≤ q) (run : ∀ x, p ≤ x → x < p+q → A.has x)
    (wide : B.gap ≤ T.hi - T.lo + q) (slack : B.lo ≤ T.hi - T.lo + q - 1)
    (cost : T.lo + B.lo ≤ D) (low : 0 ≤ p + T.hi)
    (amax : A.hi < 2*D) (bmax : D ≤ B.hi)
    (zone : T.lo + B.lo ≤ 2*D-p ∨ T.hi ≥ (2*D-p)+(2*D-B.hi)) :
    ∃ x y t, A.has x ∧ B.has y ∧ T.has t ∧
       (x+y+t = D ∨ x+y+t = 2*D ∨ x+y+t = 4*D) := by
  have pos := T.positive
  have h := (A.bounds p (run p (by omega) (by omega))).2
  have reach := run_total A B T p q step run wide
  by_cases first : p+T.lo+B.lo ≤ D
  · obtain ⟨x,y,t,hx,hy,ht,e⟩ := reach D first (by omega)
    exact ⟨x,y,t,hx,hy,ht,Or.inl e⟩
  by_cases second : p+T.lo+B.lo ≤ 2*D
  · obtain ⟨x,y,t,hx,hy,ht,e⟩ := reach (2*D) second (by omega)
    exact ⟨x,y,t,hx,hy,ht,Or.inr (Or.inl e)⟩
  obtain ⟨x,y,t,hx,hy,ht,e⟩ := reach (4*D) (by omega) (by omega)
  exact ⟨x,y,t,hx,hy,ht,Or.inr (Or.inr e)⟩

/-- An endpoint error on the scale of the grid width is permitted.
The straight span can be much smaller than that width. The second
arm only needs its maximum to lie above the second run start. -/
theorem span_total (A B T : Spectrum) (p q D H W s : Int)
    (step : T.gap ≤ q) (run : ∀ x, p ≤ x → x < p+q → A.has x)
    (amin : 0 ≤ p) (amax : A.hi < 2*D) (bmax : D ≤ B.hi)
    (pa : H ≤ 2*D-p) (pa' : 2*D-p < 2*H) (pb : 2*D-B.hi < 2*H)
    (select : 4*s ≤ H ∨ 16*H ≤ s) (size : 64*s ≤ D)
    (scale : 0 < W) (cap : W ≤ D) (nonneg : 0 ≤ T.lo)
    (place₁ : 64*(T.lo-s) ≤ W) (place₂ : 64*(s-T.hi) ≤ W)
    (width : W ≤ T.hi-T.lo) (gaps : B.gap ≤ W) (init : 64*B.lo ≤ W) :
    ∃ x y t, A.has x ∧ B.has y ∧ T.has t ∧
       (x+y+t = D ∨ x+y+t = 2*D ∨ x+y+t = 4*D) := by
  have hq := T.positive
  have zone : T.lo + B.lo ≤ 2*D-p ∨ T.hi ≥ (2*D-p)+(2*D-B.hi) := by
    by_cases h : 8*H ≤ W
    · right
      omega
    rcases select with l | r
    · left
      omega
    · right
      omega
  exact unlocated_run A B T p q D step run (by omega) (by omega)
    (by omega) (by omega) amax bmax zone

/-- For three routes to the same bin, two consecutive detours or
the outer detour have discrepancy at least two thirds of the price
of the middle route. The turns can have either orientation. -/
theorem three_detours (x y z a b c u v w : Int) (tri : w ≤ u+v) :
    2*b ≤ 3*(a+b+u-(y-x)) ∨
    2*b ≤ 3*(b+c+v-(z-y)) ∨
    2*b ≤ 3*((z-x)-(a+c+w)) := by
  omega

/-- If the connector's upper end dominates its minimum, one can
choose the run on either arm, without matching the two run floors. -/
theorem either_run (A B T : Spectrum) (p r q D : Int)
    (step : T.gap ≤ q)
    (run₁ : ∀ x, p ≤ x → x < p+q → A.has x)
    (run₂ : ∀ y, r ≤ y → y < r+q → B.has y)
    (left : D ≤ A.hi ∧ A.hi < 2*D) (right : D ≤ B.hi ∧ B.hi < 2*D)
    (wide₁ : A.gap ≤ T.hi-T.lo) (wide₂ : B.gap ≤ T.hi-T.lo)
    (bottom : A.lo ≥ 0 ∧ B.lo ≥ 0 ∧ T.lo ≥ 0)
    (small₁ : T.lo + A.lo ≤ D) (small₂ : T.lo + B.lo ≤ D)
    (span : 2*T.lo + A.lo + B.lo ≤ T.hi) :
    ∃ x y t, A.has x ∧ B.has y ∧ T.has t ∧
       (x+y+t = D ∨ x+y+t = 2*D ∨ x+y+t = 4*D) := by
  have hq := T.positive
  have bounds₁ := A.bounds p (run₁ p (by omega) (by omega))
  have bounds₂ := B.bounds r (run₂ r (by omega) (by omega))
  by_cases h : T.lo + A.lo ≤ 2*D-r
  · obtain ⟨y,x,t,hy,hx,ht,hit'⟩ :=
      unlocated_run B A T r q D step run₂ (by omega) (by omega)
        small₁ (by omega) right.2 left.1 (Or.inl h)
    exact ⟨x,y,t,hx,hy,ht,by omega⟩
  exact unlocated_run A B T p q D step run₁ (by omega) (by omega)
    small₂ (by omega) left.2 right.1 (by omega)

end Erdos64.TwoSpectrumParity

#print axioms Erdos64.TwoSpectrumParity.window
#print axioms Erdos64.TwoSpectrumParity.hit
#print axioms Erdos64.TwoSpectrumParity.exact_total
#print axioms Erdos64.TwoSpectrumParity.tile
#print axioms Erdos64.TwoSpectrumParity.run_total
#print axioms Erdos64.TwoSpectrumParity.unlocated_run
#print axioms Erdos64.TwoSpectrumParity.span_total
#print axioms Erdos64.TwoSpectrumParity.three_detours
#print axioms Erdos64.TwoSpectrumParity.either_run
