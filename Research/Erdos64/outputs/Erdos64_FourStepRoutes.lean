import SharedParity

open SimpleGraph

namespace ParityDescent.Routing

variable {V R S W : Type*} {Q : SimpleGraph V}
  {H : SimpleGraph (V ⊕ R)} {G : SimpleGraph ((V ⊕ R) ⊕ S)}
  {host : SimpleGraph W}

/-- Two private-midpoint routings followed by an injective graph map realize
the original simple cycle at exactly four times its length in the host. -/
theorem four_step_cycle (first : Routing Q H) (second : Routing H G)
    (embed : G →g host) (hinj : Function.Injective embed)
    {v : V} {p : Q.Walk v v} (hp : p.IsCycle) :
    ((second.lift (first.lift p)).map embed).IsCycle ∧
    ((second.lift (first.lift p)).map embed).length = 4 * p.length := by
  refine ⟨(second.cycle_lift (first.cycle_lift hp)).map hinj, ?_⟩
  rw [SimpleGraph.Walk.length_map, second.length_lift, first.length_lift]
  omega

#print axioms four_step_cycle

end ParityDescent.Routing
