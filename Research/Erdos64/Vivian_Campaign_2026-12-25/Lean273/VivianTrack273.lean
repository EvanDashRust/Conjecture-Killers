import Std.Tactic

namespace Vivian273

def HasInterval (S : Nat → Prop) (l u : Nat) : Prop :=
  ∀ z, l ≤ z → z ≤ u → S z

def sumSet (S T : Nat → Prop) (z : Nat) : Prop :=
  ∃ a b, S a ∧ T b ∧ a+b=z

abbrev posMenu (z : Nat) : Prop := z=2 ∨ z=5 ∨ z=6

abbrev sMenu (z : Nat) : Prop := z=4 ∨ z=5

/-- Adding the sparse positive menu to any interval of width at
least two fills the exact whole new interval, with no rounding. -/
theorem add_positive_interval {S : Nat → Prop} {l u : Nat}
    (hi : HasInterval S l u) (hw : l+2≤u) :
    HasInterval (sumSet S posMenu) (l+2) (u+6) := by
  intro z hlo hhi
  by_cases h2 : z≤u+2
  · exact ⟨z-2,2,hi (z-2) (by omega) (by omega),Or.inl rfl,by omega⟩
  by_cases h5 : z≤u+5
  · exact ⟨z-5,5,hi (z-5) (by omega) (by omega),Or.inr (Or.inl rfl),by omega⟩
  · exact ⟨z-6,6,hi (z-6) (by omega) (by omega),Or.inr (Or.inr rfl),by omega⟩

theorem add_intervals {S T : Nat → Prop} {l u x y : Nat}
    (hS : HasInterval S l u) (hT : HasInterval T x y)
    (h1 : l≤u) (h2 : x≤y) :
    HasInterval (sumSet S T) (l+x) (u+y) := by
  intro z hl hu
  by_cases h : z≤l+y
  · exact ⟨l,z-l,hS l (by omega) h1,hT (z-l) (by omega) (by omega),by omega⟩
  · exact ⟨z-y,y,hS (z-y) (by omega) (by omega),hT y h2 (by omega),by omega⟩

/-- The next dyadic at or above L is at most 2L-2 for integer L>=2. -/
theorem power_window (n : Nat) :
    ∃ k, n+2≤2^k ∧ 2^k≤2*(n+2)-2 := by
  induction n with
  | zero => exact ⟨1,by decide,by decide⟩
  | succ n ih =>
    obtain ⟨k,hl,hu⟩ := ih
    by_cases h : n+3≤2^k
    · exact ⟨k,by omega,by omega⟩
    · refine ⟨k+1,?_,?_⟩ <;> rw [Nat.pow_succ] <;> omega

theorem interval_hits_power {S : Nat → Prop} {l u : Nat}
    (hi : HasInterval S l u) (hl : 4≤l) (hu : 2*l-2≤u) :
    ∃ k, 4≤2^k ∧ S (2^k) := by
  obtain ⟨k,h1,h2⟩ := power_window (l-2)
  exact ⟨k,by omega,hi _ (by omega) (by omega)⟩

def iterPos : Nat → Nat → Prop
  | 0 => fun z => z=0
  | n+1 => sumSet (iterPos n) posMenu

theorem one_pos (a : Nat) (h : posMenu a) : iterPos 1 a := by
  exact ⟨0,a,rfl,h,by omega⟩

theorem two_pos (a b : Nat) (ha : posMenu a) (hb : posMenu b) :
    iterPos 2 (a+b) := by
  exact ⟨a,b,one_pos a ha,hb,rfl⟩

theorem three_pos (a b c : Nat) (ha : posMenu a) (hb : posMenu b) (hc : posMenu c) :
    iterPos 3 (a+b+c) := by
  exact ⟨a+b,c,two_pos a b ha hb,hc,rfl⟩

theorem three_pos_interval : HasInterval (iterPos 3) 12 18 := by
  intro z hl hu
  have hz : z=12∨z=13∨z=14∨z=15∨z=16∨z=17∨z=18 := by omega
  rcases hz with rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact three_pos 5 5 2 (by decide) (by decide) (by decide)
  · exact three_pos 5 6 2 (by decide) (by decide) (by decide)
  · exact three_pos 6 6 2 (by decide) (by decide) (by decide)
  · exact three_pos 5 5 5 (by decide) (by decide) (by decide)
  · exact three_pos 5 5 6 (by decide) (by decide) (by decide)
  · exact three_pos 5 6 6 (by decide) (by decide) (by decide)
  · exact three_pos 6 6 6 (by decide) (by decide) (by decide)

theorem sparse_positive_interval (n : Nat) :
    HasInterval (iterPos (n+3)) (2*(n+3)+6) (6*(n+3)) := by
  induction n with
  | zero => exact three_pos_interval
  | succ n ih =>
    have h := add_positive_interval ih (by omega)
    rw [show n+1+3=n+3+1 by omega]
    change HasInterval (sumSet (iterPos (n+3)) posMenu) _ _
    have hl : 2*(n+3)+6+2=2*(n+3+1)+6 := by omega
    have hu : 6*(n+3)+6=6*(n+3+1) := by omega
    rwa [hl,hu] at h

theorem all_positive_hit (a : Nat) (ha : 2≤a) :
    ∃ k, 4≤2^k ∧ iterPos a (2^k) := by
  by_cases h2 : a=2
  · subst a; exact ⟨2,by decide,two_pos 2 2 (by decide) (by decide)⟩
  by_cases h3 : a=3
  · subst a; exact ⟨4,by decide,three_pos_interval 16 (by decide) (by decide)⟩
  by_cases h4 : a=4
  · subst a
    have h := sparse_positive_interval 1
    exact ⟨4,by decide,h 16 (by decide) (by decide)⟩
  have ha5 : 5≤a := by omega
  have h := sparse_positive_interval (a-3)
  have he : a-3+3=a := by omega
  rw [he] at h
  exact interval_hits_power h (by omega) (by omega)

/-- A single marked s turn and a positive turn can miss; two or
more positive turns together with one s turn cannot. -/
def posWithS : Nat → Nat → Prop
  | 0 => sMenu
  | n+1 => sumSet (posWithS n) posMenu

theorem posWithS_mem2 (s a b : Nat) (hs : sMenu s)
    (ha : posMenu a) (hb : posMenu b) :
    posWithS 2 (s+a+b) :=
  ⟨s+a,b,⟨s,a,hs,ha,rfl⟩,hb,rfl⟩

theorem two_pos_s_interval : HasInterval (posWithS 2) 11 17 := by
  intro z hl hu
  have hz : z=11∨z=12∨z=13∨z=14∨z=15∨z=16∨z=17 := by omega
  rcases hz with rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact posWithS_mem2 4 2 5 (by decide) (by decide) (by decide)
  · exact posWithS_mem2 5 2 5 (by decide) (by decide) (by decide)
  · exact posWithS_mem2 5 2 6 (by decide) (by decide) (by decide)
  · exact posWithS_mem2 4 5 5 (by decide) (by decide) (by decide)
  · exact posWithS_mem2 5 5 5 (by decide) (by decide) (by decide)
  · exact posWithS_mem2 5 5 6 (by decide) (by decide) (by decide)
  · exact posWithS_mem2 5 6 6 (by decide) (by decide) (by decide)

theorem single_s_sparse_interval (n : Nat) :
    HasInterval (posWithS (n+2)) (2*(n+2)+7) (6*(n+2)+5) := by
  induction n with
  | zero => exact two_pos_s_interval
  | succ n ih =>
    have h := add_positive_interval ih (by omega)
    rw [show n+1+2=n+2+1 by omega]
    change HasInterval (sumSet (posWithS (n+2)) posMenu) _ _
    have hl : 2*(n+2)+7+2=2*(n+2+1)+7 := by omega
    have hu : 6*(n+2)+5+6=6*(n+2+1)+5 := by omega
    rwa [hl,hu] at h

theorem single_s_hit (a : Nat) (ha : 2≤a) :
    ∃ k, 4≤2^k ∧ posWithS a (2^k) := by
  by_cases h2 : a=2
  · subst a; exact ⟨4,by decide,two_pos_s_interval 16 (by decide) (by decide)⟩
  by_cases h3 : a=3
  · subst a
    have h := single_s_sparse_interval 1
    exact ⟨4,by decide,h 16 (by decide) (by decide)⟩
  have h := single_s_sparse_interval (a-2)
  have he : a-2+2=a := by omega
  rw [he] at h
  exact interval_hits_power h (by omega) (by omega)

/-- Exact slack once the whole interval is filled: the total is
L=2a+3r+4s+3w and U=6a+6r+5s+5w. No dyadic implies the
positive cost is paid only by the two nonnormal turn types. -/
theorem full_interval_price_bound (a r s w : Nat)
    (hmiss : 6*a+6*r+5*s+5*w < 2*(2*a+3*r+4*s+3*w)-2) :
    2*a≤3*s+w := by omega

/-- Mark penalties are charged to disjoint socket pairs. If an even
subgraph is sampled uniformly, at most half its samples contain
each relevant pair. Scale by the exact number of samples. -/
theorem mark_expected_penalty (m samples sHits wHits : Nat)
    (hs : 2*sHits≤m*samples) (hw : 2*wHits≤m*samples) :
    3*sHits+wHits≤2*(m*samples) := by omega

theorem bridge_count (nodes bridges tracks : Nat)
    (hforest : bridges≤nodes) (htokens : 4*nodes≤2*bridges+2*tracks) :
    bridges≤tracks := by omega

/-- A deep position and eight predecessors and successors gives
17 distinct sites on one track. Other tracks can each appear at
most twice, hence there are nine or more unsampled other tracks. -/
theorem deep_distinct (sites tracks : Nat) (hsite : 17≤sites)
    (hpair : sites≤2*tracks) : 9≤tracks := by omega

/-- Integer-scaled expectation at rho=1/8 and depth=8.
E[Z] = rho*(1-rho)*n; E[nonbridge] <=2*rho^2*n;
trimmed bridge/end segments <=48*rho*p; E[deep]<=rho*(7/8)^9*n.
After dividing rho and clearing 8^9:
(5*8^8-7^9)*n <= 48*8^9*p. -/
theorem sampled_linear_74 (n p B : Nat) (hB : B=2*p)
    (h : 43532473*n≤6442450944*p) : n≤74*B := by omega

theorem cubic_packing_fraction (n B u b total : Nat)
    (hn : n≤74*B) (hB : B≤b+3*u) (htotal : total=6*n+u) :
    total≤444*b+1333*u := by omega

/- Exact finite Bernoulli(1/8) sampling. Work with numerator
weights instead of division or real arithmetic. -/
def weightedSum : (n : Nat) → (List Bool → Nat) → Nat
  | 0, f => f []
  | n+1, f =>
      weightedSum n (fun xs => f (true::xs)) +
       7 * weightedSum n (fun xs => f (false::xs))

theorem weighted_zero (n : Nat) : weightedSum n (fun _=>0)=0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [weightedSum,ih]

theorem weighted_const (n c : Nat) :
    weightedSum n (fun _=>c)=8^n*c := by
  induction n with
  | zero => simp [weightedSum]
  | succ n ih => rw [weightedSum,ih,Nat.pow_succ,Nat.mul_comm (8^n) 8,Nat.mul_assoc]; omega

theorem weighted_mono (n : Nat) (f g : List Bool→Nat)
    (h : ∀xs,f xs≤g xs) : weightedSum n f≤weightedSum n g := by
  induction n generalizing f g with
  | zero => exact h []
  | succ n ih =>
    have h1 := ih (fun xs=>f (true::xs)) (fun xs=>g (true::xs)) (fun xs=>h (true::xs))
    have h2 := ih (fun xs=>f (false::xs)) (fun xs=>g (false::xs)) (fun xs=>h (false::xs))
    simp only [weightedSum]
    omega

theorem weighted_add (n : Nat) (f g : List Bool→Nat) :
    weightedSum n (fun xs=>f xs+g xs)=weightedSum n f+weightedSum n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    simp only [weightedSum]
    rw [ih (fun xs=>f (true::xs)) (fun xs=>g (true::xs)),
        ih (fun xs=>f (false::xs)) (fun xs=>g (false::xs))]
    omega

/-- A constraint is unspecified, forced selected, or forced
unselected. This predicate is only applied to equal-length lists. -/
def accepts : List (Option Bool) → List Bool → Bool
  | [], [] => true
  | none::rs, _::xs => accepts rs xs
  | some b::rs, x::xs => (b==x) && accepts rs xs
  | _, _ => false

def eventWeight (rs : List (Option Bool)) : Nat :=
    weightedSum rs.length (fun xs=>if accepts rs xs then 1 else 0)

def freeCount : List (Option Bool)→Nat
  | []=>0
  | none::rs=>1+freeCount rs
  | some _::rs=>freeCount rs

def selectedCount : List (Option Bool)→Nat
  | []=>0
  | some true::rs=>1+selectedCount rs
  | _::rs=>selectedCount rs

def rejectedCount : List (Option Bool)→Nat
  | []=>0
  | some false::rs=>1+rejectedCount rs
  | _::rs=>rejectedCount rs

theorem constraint_length (rs : List (Option Bool)) :
    rs.length=freeCount rs+selectedCount rs+rejectedCount rs := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    cases r with
    | none => simp [freeCount,selectedCount,rejectedCount,ih]; omega
    | some b => cases b <;> simp [freeCount,selectedCount,rejectedCount,ih] <;> omega

/-- Every fixed-list event has its exact independent-sample weight. -/
theorem event_weight_exact (rs : List (Option Bool)) :
    eventWeight rs=8^(freeCount rs)*7^(rejectedCount rs) := by
  induction rs with
  | nil => decide
  | cons r rs ih =>
    have hh : weightedSum rs.length (fun xs=>if accepts rs xs then 1 else 0)
        =8^freeCount rs*7^rejectedCount rs := ih
    cases r with
    | none =>
      change weightedSum rs.length (fun xs=>if accepts rs xs then 1 else 0)+
        7*weightedSum rs.length (fun xs=>if accepts rs xs then 1 else 0)=
          8^(1+freeCount rs)*7^rejectedCount rs
      rw [hh, Nat.add_comm 1, Nat.pow_succ,Nat.mul_comm (8^freeCount rs) 8,Nat.mul_assoc]
      omega
    | some b =>
      cases b
      · change weightedSum rs.length (fun _=>0)+
           7*weightedSum rs.length (fun xs=>if accepts rs xs then 1 else 0)=
             8^freeCount rs*7^(1+rejectedCount rs)
        rw [weighted_zero,hh,Nat.add_comm 1,Nat.pow_succ]
        simp [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
      · change weightedSum rs.length (fun xs=>if accepts rs xs then 1 else 0)+
           7*weightedSum rs.length (fun _=>0)=8^freeCount rs*7^rejectedCount rs
        rw [weighted_zero,hh]
        simp

/-- An event contained in the indicated cylinder has at most the
weight of that cylinder; unconditional independence is exact. -/
theorem cylinder_bound (rs : List (Option Bool)) (f : List Bool→Nat)
    (h : ∀xs,f xs≤(if accepts rs xs then 1 else 0)) :
    weightedSum rs.length f≤8^freeCount rs*7^rejectedCount rs := by
  have h1 := weighted_mono rs.length f (fun xs=>if accepts rs xs then 1 else 0) h
  change weightedSum rs.length f≤eventWeight rs at h1
  rwa [event_weight_exact] at h1

/-- Normalized cylinder identity: fixed selected bits have factor
one, fixed rejected bits factor seven, and every free bit factor
eight. This exactly checks the pair and deep-event probabilities. -/
theorem normalized_cylinder (rs : List (Option Bool)) :
    8^(selectedCount rs+rejectedCount rs)*eventWeight rs=
      7^rejectedCount rs*8^rs.length := by
  rw [event_weight_exact,constraint_length]
  rw [show freeCount rs+selectedCount rs+rejectedCount rs =
    freeCount rs+(selectedCount rs+rejectedCount rs) by omega,Nat.pow_add]
  simp [Nat.pow_add,Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]

theorem mark_cylinder (rs : List (Option Bool))
    (hs : selectedCount rs=2) (hr : rejectedCount rs=0) :
    64*eventWeight rs=8^rs.length := by
  have h := normalized_cylinder rs
  rw [hs,hr] at h
  simpa using h

theorem positive_cylinder (rs : List (Option Bool))
    (hs : selectedCount rs=1) (hr : rejectedCount rs=1) :
    64*eventWeight rs=7*8^rs.length := by
  have h := normalized_cylinder rs
  rw [hs,hr] at h
  exact h

theorem deep_cylinder (rs : List (Option Bool)) (f : List Bool→Nat)
    (hs : selectedCount rs=1) (hr : rejectedCount rs=9)
    (h : ∀xs,f xs≤(if accepts rs xs then 1 else 0)) :
    8^10*weightedSum rs.length f≤7^9*8^rs.length := by
  have h1 := weighted_mono rs.length f (fun xs=>if accepts rs xs then 1 else 0) h
  change weightedSum rs.length f≤eventWeight rs at h1
  have hh := normalized_cylinder rs
  rw [hs,hr] at hh
  have h2 := Nat.mul_le_mul_left (8^10) h1
  exact Nat.le_trans h2 (Nat.le_of_eq hh)

/-- Derive the final constant from scaled exact sample sums rather than
assuming the already-simplified inequality. D is the total sample weight. -/
theorem aggregate_sampled_linear_74 (n p B D zSum mSum qSum deepSum : Nat)
    (hD : 0<D) (hB : B=2*p)
    (hZ : 64*zSum=7*(n*D)) (hM : 64*mSum=n*D)
    (hQ : 8*qSum=p*D)
    (hdeep : 1073741824*deepSum≤40353607*(n*D))
    (hdom : zSum≤2*mSum+48*qSum+deepSum) : n≤74*B := by
  have h : 43532473*(n*D)≤6442450944*(p*D) := by omega
  have hh : (43532473*n)*D≤(6442450944*p)*D := by
    simpa only [Nat.mul_assoc] using h
  exact sampled_linear_74 n p B hB (Nat.le_of_mul_le_mul_right hh hD)

end Vivian273

#print axioms Vivian273.add_positive_interval
#print axioms Vivian273.power_window
#print axioms Vivian273.all_positive_hit
#print axioms Vivian273.single_s_hit
#print axioms Vivian273.full_interval_price_bound
#print axioms Vivian273.mark_expected_penalty
#print axioms Vivian273.sampled_linear_74
#print axioms Vivian273.cubic_packing_fraction

#print axioms Vivian273.event_weight_exact
#print axioms Vivian273.cylinder_bound

#print axioms Vivian273.normalized_cylinder
#print axioms Vivian273.deep_cylinder
#print axioms Vivian273.aggregate_sampled_linear_74
