import VivianCrossing264
namespace Vivian264
open SimpleGraph
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000
variable {V : Type*} {G : SimpleGraph V}
variable {u v w x y z s t : V}
variable [DecidableEq V]

lemma split_meetAt (P : G.Walk u v) (hp : P.IsPath) (hx : x∈P.support) :
    MeetAt (P.takeUntil x hx) (P.dropUntil x hx) x := by
  have hPath : ((P.takeUntil x hx).append (P.dropUntil x hx)).IsPath := by simpa only [Walk.take_spec] using hp
  have hDis := ((Walk.isPath_append _ _).mp hPath).2.2
  intro i hi hj
  by_contra hn
  have hh := (P.dropUntil x hx).cons_tail_support
  rw [←hh,List.mem_cons] at hj
  exact hDis hi (hj.resolve_left hn)

lemma start_notMem_dropUntil (P : G.Walk u v) (hp : P.IsPath) (hx : x∈P.support) (hne : u≠x) :
    u∉(P.dropUntil x hx).support := fun hu=>hne (split_meetAt P hp hx u (P.takeUntil x hx).start_mem_support hu)

/-- Physical theta frame. The two u-v routes have only the
common poles, the cross strand meets each only at its internal
contact, and the fixed approaches lie outside the frame. -/
structure ThetaFrame (G : SimpleGraph V) (s t u v x y : V) where
  P : G.Walk u v
  Q : G.Walk u v
  D : G.Walk x y
  T : G.Walk s u
  U : G.Walk v t
  hp : P.IsPath
  hq : Q.IsPath
  hd : D.IsPath
  ht : T.IsPath
  hu : U.IsPath
  hx : Intern P x
  hy : Intern Q y
  hpq : EndsOnly P Q u v
  hpd : MeetAt P D x
  hqd : MeetAt Q D y
  htp : MeetAt T P u
  htq : MeetAt T Q u
  htd : Apart T D
  hpu : MeetAt P U v
  hqu : MeetAt Q U v
  hdu : Apart D U
  htu : Apart T U

/-- All actual splits of the two theta routes. -/
theorem theta_short (F : ThetaFrame G s t u v x y) (hLen : F.D.length=1∨F.D.length=2) :
    ∀m:Nat,1<m→Nat.Coprime m 2→¬RigidAt G s t m := by
  let A := F.P.takeUntil x F.hx.1
  let B := F.P.dropUntil x F.hx.1
  let C := F.Q.takeUntil y F.hy.1
  let D := F.Q.dropUntil y F.hy.1
  have hAs : ∀i∈A.support,i∈F.P.support := fun i hi=>F.P.support_takeUntil_subset_support F.hx.1 hi
  have hBs : ∀i∈B.support,i∈F.P.support := fun i hi=>F.P.support_dropUntil_subset_support F.hx.1 hi
  have hCs : ∀i∈C.support,i∈F.Q.support := fun i hi=>F.Q.support_takeUntil_subset_support F.hy.1 hi
  have hDs : ∀i∈D.support,i∈F.Q.support := fun i hi=>F.Q.support_dropUntil_subset_support F.hy.1 hi
  have hAv : v∉A.support := Walk.endpoint_notMem_support_takeUntil F.hp F.hx.1 F.hx.2.2.symm
  have hBu : u∉B.support := start_notMem_dropUntil F.P F.hp F.hx.1 F.hx.2.1.symm
  have hCv : v∉C.support := Walk.endpoint_notMem_support_takeUntil F.hq F.hy.1 F.hy.2.2.symm
  have hDu : u∉D.support := start_notMem_dropUntil F.Q F.hq F.hy.1 F.hy.2.1.symm
  have hAD : Apart A D := by
    intro i ha hd
    rcases F.hpq i (hAs i ha) (hDs i hd) with he|he
    · exact hDu (he ▸ hd)
    · exact hAv (he ▸ ha)
  have hCB : Apart C B := by
    intro i hc hb
    rcases F.hpq i (hBs i hb) (hCs i hc) with he|he
    · exact hBu (he ▸ hb)
    · exact hCv (he ▸ hc)
  exact short_cross_nonrigid F.T F.U A B C D F.D F.ht F.hu
    (F.hp.takeUntil F.hx.1) (F.hp.dropUntil F.hx.1)
    (F.hq.takeUntil F.hy.1) (F.hq.dropUntil F.hy.1) F.hd hLen
    (split_meetAt F.P F.hp F.hx.1) (split_meetAt F.Q F.hq F.hy.1)
    (fun i ha hd=>F.hpd i (hAs i ha) hd)
    (fun i hf hd=>F.hqd i (hDs i hd) hf)
    (fun i hc hf=>F.hqd i (hCs i hc) hf)
    (fun i hf hb=>F.hpd i (hBs i hb) hf)
    hAD hCB
    (fun i ht ha=>F.htp i ht (hAs i ha))
    (fun i ht hc=>F.htq i ht (hCs i hc))
    (fun i ht hb=>hBu ((F.htp i ht (hBs i hb)) ▸ hb))
    (fun i ht hd=>hDu ((F.htq i ht (hDs i hd)) ▸ hd)) F.htd
    (fun i hb hu=>F.hpu i (hBs i hb) hu)
    (fun i hd hu=>F.hqu i (hDs i hd) hu)
    (fun i ha hu=>hAv ((F.hpu i (hAs i ha) hu) ▸ ha))
    (fun i hc hu=>hCv ((F.hqu i (hCs i hc) hu) ▸ hc))
    F.hdu F.htu

/-- Long cross strand gives a genuine internal movable target avoiding
one forbidden target. No routing disjointness is inferred merely
from numerical arc lengths. -/
theorem theta_long (F : ThetaFrame G s t u v x y) (hLen : 3≤F.D.length) (forbidden : V) :
    ∃i : Nat, 0 < i ∧ i < F.D.length ∧ F.D.getVert i ≠ forbidden ∧ F.D.getVert i ≠ s ∧
      (∀m : Nat,1<m→Nat.Coprime m 2→¬RigidAt G s (F.D.getVert i) m) := by
  let A := F.P.takeUntil x F.hx.1
  let B := F.P.dropUntil x F.hx.1
  let C := F.Q.takeUntil y F.hy.1
  let D := F.Q.dropUntil y F.hy.1
  let M := B.append D.reverse
  have hAs : ∀i∈A.support,i∈F.P.support := fun i hi=>F.P.support_takeUntil_subset_support F.hx.1 hi
  have hBs : ∀i∈B.support,i∈F.P.support := fun i hi=>F.P.support_dropUntil_subset_support F.hx.1 hi
  have hCs : ∀i∈C.support,i∈F.Q.support := fun i hi=>F.Q.support_takeUntil_subset_support F.hy.1 hi
  have hDs : ∀i∈D.support,i∈F.Q.support := fun i hi=>F.Q.support_dropUntil_subset_support F.hy.1 hi
  have hAv : v∉A.support := Walk.endpoint_notMem_support_takeUntil F.hp F.hx.1 F.hx.2.2.symm
  have hBu : u∉B.support := start_notMem_dropUntil F.P F.hp F.hx.1 F.hx.2.1.symm
  have hCv : v∉C.support := Walk.endpoint_notMem_support_takeUntil F.hq F.hy.1 F.hy.2.2.symm
  have hDu : u∉D.support := start_notMem_dropUntil F.Q F.hq F.hy.1 F.hy.2.1.symm
  have hBD : MeetAt B D v := by
    intro i hb hd
    exact (F.hpq i (hBs i hb) (hDs i hd)).resolve_left (fun he=>hBu (he ▸ hb))
  have hM : M.IsPath := append_path B D.reverse (F.hp.dropUntil F.hx.1)
    (F.hq.dropUntil F.hy.1).reverse hBD.rev_right
  have hMs : ∀i∈M.support,i∈B.support∨i∈D.support := by
    intro i hi
    exact (append_support_cases B D.reverse hi).imp id (by simp)
  have hTM : Apart F.T M := by
    intro i ht hm
    rcases hMs i hm with hb|hd
    · exact hBu ((F.htp i ht (hBs i hb)) ▸ hb)
    · exact hDu ((F.htq i ht (hDs i hd)) ▸ hd)
  have hAM : MeetAt A M x := by
    intro i ha hm
    rcases hMs i hm with hb|hd
    · exact split_meetAt F.P F.hp F.hx.1 i ha hb
    · rcases F.hpq i (hAs i ha) (hDs i hd) with he|he
      · exact False.elim (hDu (he ▸ hd))
      · exact False.elim (hAv (he ▸ ha))
  have hCM : MeetAt C M y := by
    intro i hc hm
    rcases hMs i hm with hb|hd
    · rcases F.hpq i (hBs i hb) (hCs i hc) with he|he
      · exact False.elim (hBu (he ▸ hb))
      · exact False.elim (hCv (he ▸ hc))
    · exact split_meetAt F.Q F.hq F.hy.1 i hc hd
  have hMD : ∀i∈M.support,i∈F.D.support→i=x∨i=y := by
    intro i hm hd
    rcases hMs i hm with hb|hq
    · exact Or.inl (F.hpd i (hBs i hb) hd)
    · exact Or.inr (F.hqd i (hDs i hq) hd)
  exact long_strand_nonrigid_forbidden F.T A M C.reverse F.D F.ht (F.hp.takeUntil F.hx.1)
    hM (F.hq.takeUntil F.hy.1).reverse F.hd hLen
    (fun i ht ha=>F.htp i ht (hAs i ha))
    (MeetAt.rev_right (fun i ht hc=>F.htq i ht (hCs i hc)))
    hTM F.htd hAM hCM.rev_left
    (fun i ha hd=>F.hpd i (hAs i ha) hd)
    (MeetAt.rev_left (fun i hc hd=>F.hqd i (hCs i hc) hd))
    hMD forbidden

#print axioms theta_short
#print axioms theta_long
end Vivian264
