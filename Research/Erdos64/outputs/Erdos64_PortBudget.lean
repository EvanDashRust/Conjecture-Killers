import Std

namespace Erdos64.PortBudget

/-- Connector costs are paid once at each end. -/
theorem close_interval (l h a b q r c : Nat)
    (hseed : q + 4*l ≤ 2*h + 8)
    (hturns : r + 4*a ≤ 2*b)
    (hlinks : 2*c ≤ q+r) :
    2*(l+a+c) ≤ h+b+c+4 := by omega

/-- An even lower endpoint is either a power or is at least two above
the preceding power. This reaches the sharp threshold 2L−4. -/
theorem dyadic_in_interval (L H : Nat) (hL : 4 ≤ L)
    (heven : L % 2 = 0) (horder : L ≤ H) (hwidth : 2*L ≤ H+4) :
    ∃ k : Nat, 2 ≤ k ∧ L ≤ 2^k ∧ 2^k ≤ H := by
  have bracket (n : Nat) (hn : 4 ≤ n) :
      ∃ j : Nat, 2 ≤ j ∧ 2^j ≤ n ∧ n < 2*2^j := by
    induction n with
    | zero => omega
    | succ n ih =>
      by_cases small : n < 4
      · exact ⟨2, by decide, by change 4 ≤ n+1; omega,
                 by change n+1 < 8; omega⟩
      · obtain ⟨j,hj,lo,hi⟩ := ih (by omega)
        by_cases atTop : n+1 < 2*2^j
        · exact ⟨j,hj,by omega,atTop⟩
        · refine ⟨j+1,by omega,?_,?_⟩ <;> rw [Nat.pow_succ] <;> omega
  obtain ⟨j,hj,lo,hi⟩ := bracket L hL
  by_cases hit : 2^j = L
  · exact ⟨j,hj,by omega,by omega⟩
  · have peven : 2^j % 2 = 0 := by
      cases j with
      | zero => omega
      | succ j => rw [Nat.pow_succ]; omega
    refine ⟨j+1,by omega,?_,?_⟩ <;> rw [Nat.pow_succ] <;> omega

/-- The safe incidences leave a cycle when all six sockets are accounted for,
including crossings handled by external hubs of degree at least two. -/
theorem retained_edge_count (p hubs direct spokes removed kept : Nat)
    (hports : 2*direct+spokes=6*p) (hubs_ok : 2*hubs≤spokes)
    (hremove : removed≤2*p) (hcount : kept+removed=direct+spokes) :
    p+hubs≤kept := by omega

/-- Size threshold for independent detours through nonidentical rooted caps. -/
theorem packed_cap_budget (n m N t c B D : Nat) (ht : t=2*n+2)
    (hc : 4≤c) (hdisjoint : 2*m≤N) (hbudget : N+14*n+16≤4*m)
    (hbase : B≤t*c) (hboost : (m-t-1)*c≤D) :
    N+B≤2*n+D+4 := by
  have hmt : 2*t+1≤m := by omega
  have hmul : (m-2*t-1)*4≤(m-2*t-1)*c :=
    Nat.mul_le_mul_left _ hc
  have hs : m-t-1 = (m-2*t-1)+t := by omega
  have he : (m-t-1)*c = (m-2*t-1)*c + t*c := by
    calc
      (m-t-1)*c = ((m-2*t-1)+t)*c := congrArg (fun z => z*c) hs
      _ = _ := Nat.add_mul _ _ _
  omega

#print axioms close_interval
#print axioms dyadic_in_interval
#print axioms retained_edge_count
#print axioms packed_cap_budget

end Erdos64.PortBudget
