import Std
namespace Vivian262

def congr (m a b : Nat) : Prop := a%m=b%m

theorem congr_add {m a b c d : Nat} (h₁ : congr m a b) (h₂ : congr m c d) :
    congr m (a+c) (b+d) := by
  unfold congr at *
  rw [Nat.add_mod a c, Nat.add_mod b d, h₁, h₂]

theorem congr_sum (m : Nat) (xs : List (Nat × Nat))
    (h : ∀x∈xs,congr m x.1 x.2) :
    congr m (xs.map Prod.fst).sum (xs.map Prod.snd).sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons,List.sum_cons]
    exact congr_add (h x (by simp)) (ih (fun y hy=>h y (by simp [hy])))

theorem connector_budget (m : Nat) (xs : List (Nat × Nat))
    (h : ∀x∈xs,congr m (x.1+x.2) 0) :
    congr m ((xs.map Prod.fst).sum+(xs.map Prod.snd).sum) 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons,List.sum_cons]
    have he := congr_add (h x (by simp)) (ih (fun y hy=>h y (by simp [hy])))
    have hh : x.1+(xs.map Prod.fst).sum+(x.2+(xs.map Prod.snd).sum)=
        (x.1+x.2)+((xs.map Prod.fst).sum+(xs.map Prod.snd).sum) := by omega
    rw [hh]
    exact he

/-- An actual crossing cycle has a list of simple original path runs
and a list of switch/connector events. Once physical lifts guarantee
the common endpoint-potential sum, the actual total is divisible by m. -/
theorem crossing_length_divisible (m : Nat) (runs joins : List (Nat × Nat))
    (hr : ∀x∈runs,congr m x.1 x.2)
    (hj : ∀x∈joins,congr m (x.1+x.2) 0)
    (hbalance : (runs.map Prod.snd).sum=(joins.map Prod.fst).sum) :
    m ∣ (runs.map Prod.fst).sum+(joins.map Prod.snd).sum := by
  have hRun := congr_sum m runs hr
  have hJoin := connector_budget m joins hj
  have h := congr_add hRun (show congr m (joins.map Prod.snd).sum (joins.map Prod.snd).sum from rfl)
  unfold congr at *
  rw [hbalance] at h
  apply Nat.dvd_of_mod_eq_zero
  rw [h,hJoin,Nat.zero_mod]

/-- Two disjoint 0-cost pairs cannot produce duplicated original
edges between their merged endpoints. Both original unit prices
would give residue 1, yet the two zero connectors give residue 0. -/
theorem no_parallel_zero_pairs {m a b c d : Nat} (hm : 2<m)
    (hz₁ : congr m (a+b) 0) (hz₂ : congr m (c+d) 0)
    (he₁ : congr m (a+c) 1) (he₂ : congr m (b+d) 1) : False := by
  have h0 := congr_add hz₁ hz₂
  have h2 := congr_add he₁ he₂
  unfold congr at *
  have he : a+b+(c+d)=a+c+(b+d) := by omega
  rw [he,h2] at h0
  change 2 % m = 0 % m at h0
  rw [Nat.zero_mod] at h0
  rw [Nat.mod_eq_of_lt hm] at h0
  omega

theorem no_zero_pair_loop {m a b : Nat} (hm : 2<m)
    (hz : congr m (a+b) 0) (hEdge : congr m (a+b) 1) : False := by
  unfold congr at *
  rw [hEdge,Nat.zero_mod,Nat.mod_eq_of_lt (by omega : 1<m)] at hz
  omega

theorem no_shared_neighbor_zero_pair {m a b : Nat} (hm : 2<m)
    (hz : congr m (a+b) 0) (hPath : congr m (a+b) 2) : False := by
  unfold congr at *
  rw [hPath,Nat.zero_mod,Nat.mod_eq_of_lt hm] at hz
  omega

theorem no_duplicate_unit_connector {m a b : Nat} (hm : 2<m)
    (hJoin : congr m (a+b+1) 0) (hEdge : congr m (a+b) 1) : False := by
  have h := congr_add hEdge (show congr m 1 1 from rfl)
  unfold congr at *
  rw [h,Nat.zero_mod,show 1+1=2 by decide,Nat.mod_eq_of_lt hm] at hJoin
  omega

theorem coprime_two_no_dyadic (m k : Nat) (hm : 1<m) (hc : Nat.Coprime m 2) : ¬m∣2^k := by
  induction k with
  | zero => simp; omega
  | succ k ih =>
    rw [Nat.pow_succ]
    intro h
    exact ih (hc.dvd_of_dvd_mul_right h)

theorem crossing_not_dyadic (m k : Nat) (hm : 1<m) (hc : Nat.Coprime m 2)
    (runs joins : List (Nat × Nat))
    (hr : ∀x∈runs,congr m x.1 x.2)
    (hj : ∀x∈joins,congr m (x.1+x.2) 0)
    (hbalance : (runs.map Prod.snd).sum=(joins.map Prod.fst).sum) :
    (runs.map Prod.fst).sum+(joins.map Prod.snd).sum≠2^k := by
  intro h
  exact coprime_two_no_dyadic m k hm hc (h ▸ crossing_length_divisible m runs joins hr hj hbalance)

/-- Each exterior site costs one truncated unit if it touches the
retained set once or twice, and zero if it touches ≥3 times. -/
theorem optimized_site_cost (k : Nat) :
    (if 2≤k then 3-k else k)=(if 1≤k∧k≤2 then 1 else 0) := by
  split <;> split <;> omega

theorem optimized_site_cost_min (k : Nat) :
    min k (3-k)=(if 1≤k∧k≤2 then 1 else 0) := by
  simp only [Nat.min_def]
  split <;> split <;> omega

theorem truncated_loss_le (d lost : Nat) : 3-(d-lost)≤3-d+lost := by omega

#print axioms crossing_not_dyadic
#print axioms no_parallel_zero_pairs
#print axioms no_zero_pair_loop
#print axioms no_shared_neighbor_zero_pair
#print axioms no_duplicate_unit_connector
#print axioms optimized_site_cost
#print axioms optimized_site_cost_min
#print axioms truncated_loss_le
end Vivian262
