import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Dynamics.PeriodicPts.Defs
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.List.Range

namespace OrbitCycle

private theorem list_cycle {V : Type*} (H : SimpleGraph V) (vs : List V) (ne : vs ≠ [])
    (n : 3 ≤ vs.length) (nd : vs.Nodup) (chain : vs.IsChain H.Adj)
    (close : H.Adj (vs.getLast ne) (vs.head ne)) :
    ∃ (v : V) (w : H.Walk v v), w.IsCycle ∧ w.length=vs.length := by
  let path := SimpleGraph.Walk.ofSupport vs ne chain
  have simple : path.IsPath := by
    simpa [SimpleGraph.Walk.isPath_def,path,SimpleGraph.Walk.support_ofSupport] using nd
  have size : path.length=vs.length-1 := SimpleGraph.Walk.length_ofSupport ne chain
  use vs.getLast ne, path.cons close
  have len : (path.cons close).length=vs.length := by rw [SimpleGraph.Walk.length_cons,size]; omega
  refine ⟨SimpleGraph.Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_,?_⟩,len⟩
  · rw [SimpleGraph.Walk.tail_cons]
    exact (SimpleGraph.Walk.isPath_copy path _ _).mpr simple
  · rwa [len]

private theorem segment {V : Type*} (H : SimpleGraph V) (f : ℕ → V) {N : ℕ}
    (enough : 3 ≤ N) (edge : ∀ i, H.Adj (f i) (f (i+1))) (close : f N=f 0)
    (inj : ∀ i < N, ∀ j < N, f i=f j → i=j) :
    ∃ (v : V) (w : H.Walk v v), w.IsCycle ∧ w.length=N := by
  let vs := (List.range N).map f
  have len : vs.length=N := by simp [vs]
  have ne : vs≠[] := by intro eq; rw [eq] at len; simp at len; omega
  have nd : vs.Nodup := (List.nodup_map_iff_inj_on List.nodup_range).mpr fun i hi j hj =>
    inj i (List.mem_range.mp hi) j (List.mem_range.mp hj)
  have chain : vs.IsChain H.Adj := (List.isChain_map _).mpr ((List.isChain_range _ _).mpr
    (fun i _ => edge i))
  have head : vs.head ne = f 0 := by simp [vs, List.head_eq_getElem]
  have last : vs.getLast ne = f (N-1) := by simp [vs, List.getLast_eq_getElem]
  obtain ⟨v,w,cy,sz⟩ := list_cycle H vs ne (by omega) nd chain (by
    rw [head,last,←close]
    simpa [Nat.sub_add_cancel (by omega : 1≤N)] using edge (N-1))
  exact ⟨v,w,cy,sz.trans len⟩

/-- A walk whose phases lie in distinct orbit classes and whose period
shift acts as a permutation of power-of-two order contains a genuine
simple cycle, of length a power-of-two multiple of the phase length.
No equal fiber sizes, freeness or covering assumption is required. -/
theorem twisted_lift {V : Type*} (H : SimpleGraph V) (f : ℕ → V) (g : V → V)
    {ell d : ℕ} (base : 3≤ell) (edge : ∀ i, H.Adj (f i) (f (i+1)))
    (phases : ∀ i j, f i=f j → i%ell=j%ell)
    (twist : ∀ i k, f (i+ell*k)=g^[k] (f i))
    (finite : ∀ v, Function.IsPeriodicPt g (2^d) v) :
    ∃ (v : V) (w : H.Walk v v) (k : ℕ), k≤d ∧ w.IsCycle ∧ w.length=ell*2^k := by
  classical
  let size (i : ℕ) := Function.minimalPeriod g (f i)
  have nonempty : ∃ m, ∃ i, size i=m := ⟨size 0,0,rfl⟩
  let m := Nat.find nonempty
  obtain ⟨start, hs⟩ := Nat.find_spec nonempty
  have hs' : size start=m := hs
  have least (i : ℕ) : m ≤ size i := Nat.find_min' nonempty ⟨i,rfl⟩
  obtain ⟨k,hk,hm'⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp (finite (f start)).minimalPeriod_dvd
  have hm : m=2^k := hs'.symm.trans hm'
  have positive : 0<m := by rw [hm]; exact Nat.pow_pos (by decide)
  let N := ell*m
  have enough : 3≤N := le_trans base (Nat.le_mul_of_pos_right _ positive)
  have close : f (start+N)=f start := by
    dsimp [N]; rw [twist,←hs']; exact Function.iterate_minimalPeriod
  have different (i j : ℕ) (ij : i<j) (jn : j<N) (eq : f (start+i)=f (start+j)) : False := by
    have congruence : start+i ≡ start+j [MOD ell] := phases _ _ eq
    have divides := (Nat.modEq_iff_dvd' (by omega : start+i≤start+j)).mp congruence
    obtain ⟨l,hl⟩ := divides
    have diff : j-i=ell*l := by omega
    have lpos : 0<l := by by_contra! h; simp [show l=0 by omega] at diff; omega
    have lt : l<m := by
      by_contra! h
      have prod := Nat.mul_le_mul_left ell h
      dsimp [N] at jn
      omega
    have periodic : Function.IsPeriodicPt g l (f (start+i)) := by
      change g^[l] (f (start+i))=f (start+i)
      rw [←twist]
      have rhs : start+i+ell*l=start+j := by omega
      rw [rhs,eq]
    have lower := Nat.le_of_dvd lpos periodic.minimalPeriod_dvd
    have bound := least (start+i)
    change size (start+i) ≤ l at lower
    omega
  have inj (i : ℕ) (hi : i<N) (j : ℕ) (hj : j<N) (eq : f (start+i)=f (start+j)) : i=j := by
    rcases lt_trichotomy i j with lt|equal|gt
    · exact (different i j lt hj eq).elim
    · exact equal
    · exact (different j i gt hi eq.symm).elim
  obtain ⟨v,w,cy,len⟩ := segment H (fun i => f (start+i)) enough
    (fun i => by simpa [Nat.add_assoc] using edge (start+i)) (by simpa using close) inj
  exact ⟨v,w,k,hk,cy,by simpa [N,hm] using len⟩

#print axioms twisted_lift
end OrbitCycle
