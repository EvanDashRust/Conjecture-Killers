import NestedPhysicalEars

namespace Erdos64.IntervalSeam

open SimpleGraph Erdos64.NestedPhysicalEars

variable {V : Type*} {G : SimpleGraph V} {s t u v : V}

def Realizes (side : V → Prop) (s t : V) (n : ℕ) : Prop :=
  ∃ p : G.Walk s t, p.IsPath ∧ p.length = n ∧ ∀ x ∈ p.support, side x

private theorem start_absent {p : G.Walk s t} (hp : p.IsPath) :
    s ∉ p.support.tail := by
  have hh := hp.support_nodup
  rw [← p.cons_tail_support, List.nodup_cons] at hh
  exact hh.1

/-- Mate two actual paths on opposite shores using the two given physical edges. -/
theorem close {side : V → Prop} {i j : ℕ}
    (p : Realizes (G := G) side s t i)
    (q : Realizes (G := G) (fun x => ¬side x) u v j)
    (tu : G.Adj t u) (vs : G.Adj v s) (hlen : 3 ≤ i+j+2) :
    ∃ c : G.Walk s s, c.IsCycle ∧ c.length = i+j+2 := by
  obtain ⟨p,hp,lp,sp⟩ := p
  obtain ⟨q,hq,lq,sq⟩ := q
  have hs : side s := sp s p.start_mem_support
  have hu : ¬side u := sq u q.start_mem_support
  have htu : tu.toWalk.support.tail = [u] := rfl
  have hvs : vs.toWalk.support.tail = [s] := rfl
  let F : FourPaths G s t u v := {
    firstEar := p, firstRail := tu.toWalk, secondEar := q, secondRail := vs.toWalk
    path₁ := hp, path₂ := tu.isPath_toWalk, path₃ := hq, path₄ := vs.isPath_toWalk
    disj₁₂ := by
      rw [htu]
      intro x hx hy
      obtain rfl : x = u := by simpa using hy
      exact hu (sp _ (List.mem_of_mem_tail hx))
    disj₁₃ := by
      intro x hx hy
      exact sq _ (List.mem_of_mem_tail hy) (sp _ (List.mem_of_mem_tail hx))
    disj₁₄ := by
      rw [hvs]
      intro x hx hy
      obtain rfl : x = s := by simpa using hy
      exact start_absent hp hx
    disj₂₃ := by
      rw [htu]
      intro x hx hy
      obtain rfl : x = u := by simpa using hx
      exact start_absent hq hy
    disj₂₄ := by
      rw [htu,hvs]
      intro x hx hy
      have xu : x = u := by simpa using hx
      have xs : x = s := by simpa using hy
      apply hu
      rwa [xu.symm.trans xs]
    disj₃₄ := by
      rw [hvs]
      intro x hx hy
      obtain rfl : x = s := by simpa using hy
      exact sq _ (List.mem_of_mem_tail hx) hs }
  have len : F.circuit.length = i+j+2 := by
    change ((p.append (tu.toWalk.append (q.append vs.toWalk))).length) = _
    simp only [Walk.length_append, lp, lq]
    change i + (1 + (j + 1)) = i+j+2
    omega
  exact ⟨F.circuit, F.circuit_simple (len ▸ hlen), len⟩

private theorem power_between (n : ℕ) (hn : 0 < n) :
    ∃ k : ℕ, n ≤ 2^k ∧ 2^k < 2*n := by
  induction n with
  | zero => omega
  | succ n ih =>
    cases n with
    | zero => exact ⟨0,by decide,by decide⟩
    | succ n =>
      obtain ⟨k,h₁,h₂⟩ := ih (by omega)
      by_cases h : n+2 ≤ 2^k
      · exact ⟨k,h,by omega⟩
      · refine ⟨k+1,?_,?_⟩ <;> rw [pow_succ] <;> omega

/-- A contiguous physical spectrum and a cap witness on the opposite shore
force a physical dyadic. An actual terminal edge is the case l=1, j=1. -/
theorem interval_and_cap {side : V → Prop} {a b l j : ℕ}
    (ha : 0 < a) (hl : 0 < l) (wide : 3*a+1 ≤ b) (fits : l ≤ b)
    (interval : ∀ n, a ≤ n → n ≤ b → Realizes (G := G) side s t n)
    (other : Realizes (G := G) (fun x => ¬side x) u v l)
    (cap : l+1 = 2^j) (tu : G.Adj t u) (vs : G.Adj v s) :
    ∃ k : ℕ, 2 ≤ k ∧ ∃ c : G.Walk s s, c.IsCycle ∧ c.length = 2^k := by
  by_cases h : a ≤ l
  · obtain ⟨c,hc,lc⟩ := close (interval l h fits) other tu vs (by omega)
    have hj : 0 < j := by
      by_contra! hz
      have : j = 0 := by omega
      simp [this] at cap
      omega
    refine ⟨j+1,by omega,c,hc,?_⟩
    rw [lc,pow_succ,← cap]
    omega
  · obtain ⟨k,low,high⟩ := power_between (a+l+2) (by omega)
    let n := 2^k-l-2
    have la : a ≤ n := by dsimp [n]; omega
    have lb : n ≤ b := by dsimp [n]; omega
    have eqn : n+l+2 = 2^k := by dsimp [n]; omega
    have hk : 2 ≤ k := by
      by_contra! hsmall
      have : k = 0 ∨ k = 1 := by omega
      rcases this with hz | ho
      · simp [hz] at low
      · simp [ho] at low
        omega
    obtain ⟨c,hc,lc⟩ := close (interval n la lb) other tu vs (by omega)
    exact ⟨k,hk,c,hc,lc.trans eqn⟩

#print axioms close
#print axioms interval_and_cap

end Erdos64.IntervalSeam

