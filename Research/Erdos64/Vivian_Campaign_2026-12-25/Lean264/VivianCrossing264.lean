import VivianMovableMidpoint264
namespace Vivian264
open SimpleGraph
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000
variable {V : Type*} {G : SimpleGraph V}
variable {u v x y z a b : V}

def Intern {u v : V} (P : G.Walk u v) (x : V) : Prop :=
  x∈P.support ∧ x≠u ∧ x≠v

def EndsOnly {u v x y : V} (P : G.Walk u v) (Q : G.Walk x y) (a b : V) : Prop :=
  ∀i∈P.support,i∈Q.support→i=a∨i=b

def Avoids {u v : V} (P : G.Walk u v) (x y : V) : Prop :=
  ∀i∈P.support,i≠x∧i≠y

def TwoDeletionRoutes (G : SimpleGraph V) : Prop :=
  ∀x y a b : V,x≠y→a≠x→a≠y→b≠x→b≠y→
    ∃p : G.Walk a b,p.IsPath∧Avoids p x y

lemma prefix_suffix_apart (P : G.Walk u v) (hp : P.IsPath) {i j : Nat}
    (hij : i<j) (hj : j≤P.length) :
    Apart (P.take i) (P.drop j) := by
  intro a ha hb
  rw [Walk.support_take] at ha
  rw [Walk.drop_support_eq_support_drop_min,min_eq_left hj] at hb
  exact (List.disjoint_take_drop hp.support_nodup (by omega)) ha hb

lemma take_support_subset (P : G.Walk u v) (i : Nat) {a : V}
    (ha : a∈(P.take i).support) : a∈P.support := by
  rw [Walk.support_take] at ha
  exact List.mem_of_mem_take ha

lemma drop_support_subset (P : G.Walk u v) (i : Nat) {a : V}
    (ha : a∈(P.drop i).support) : a∈P.support := by
  rw [Walk.drop_support_eq_support_drop_min] at ha
  exact List.drop_subset _ _ ha

/-- Replace a subpath by a physically disjoint detour. The resulting
route contains every detour vertex and no other off-path vertex. -/
theorem reroute_ordered (P : G.Walk u v) (hP : P.IsPath)
    {i j : Nat} (hij : i<j) (hj : j≤P.length)
    (D : G.Walk (P.getVert i) (P.getVert j)) (hD : D.IsPath)
    (hMeet : EndsOnly P D (P.getVert i) (P.getVert j)) :
    ∃P' : G.Walk u v,P'.IsPath∧
      (∀a∈D.support,a∈P'.support)∧
      (∀a∈P'.support,a∈P.support∨a∈D.support) := by
  let A := P.take i
  let B := P.drop j
  have hAB := prefix_suffix_apart P hP hij hj
  have hAD : MeetAt A D (P.getVert i) := by
    intro a ha hd
    rcases hMeet a (take_support_subset P i ha) hd with he|he
    · exact he
    · exact False.elim (hAB a ha (he.symm ▸ B.start_mem_support))
  have hDB : MeetAt D B (P.getVert j) := by
    intro a hd hb
    rcases hMeet a (drop_support_subset P j hb) hd with he|he
    · exact False.elim (hAB a (he.symm ▸ A.end_mem_support) hb)
    · exact he
  refine ⟨(A.append D).append B,path3 A D B (hP.take i) hD (hP.drop j) hAD hDB hAB,?_,?_⟩
  · intro a ha
    exact Walk.support_subset_support_append_left _ _ (Walk.support_subset_support_append_right _ _ ha)
  · intro a ha
    rcases append_support_cases _ _ ha with ha|hb
    · rcases append_support_cases _ _ ha with ha|ha
      · exact Or.inl (take_support_subset P i ha)
      · exact Or.inr ha
    · exact Or.inl (drop_support_subset P j hb)

/-- The detour endpoints may lie in either order along the old path. -/
theorem reroute_either (P : G.Walk u v) (hP : P.IsPath)
    {x y : V} (hx : x∈P.support) (hy : y∈P.support) (hne : x≠y)
    (D : G.Walk x y) (hD : D.IsPath) (hMeet : EndsOnly P D x y) :
    ∃P' : G.Walk u v,P'.IsPath∧
      (∀a∈D.support,a∈P'.support)∧
      (∀a∈P'.support,a∈P.support∨a∈D.support) := by
  obtain ⟨i,hi,hil⟩ := Walk.mem_support_iff_exists_getVert.mp hx
  obtain ⟨j,hj,hjl⟩ := Walk.mem_support_iff_exists_getVert.mp hy
  have hne' : i≠j := by intro he;apply hne;rw [←hi,←hj,he]
  rcases lt_or_gt_of_ne hne' with hlt|hlt
  · let D' := D.copy hi.symm hj.symm
    have hD' : D'.IsPath := by simpa [D'] using hD
    have hm : EndsOnly P D' (P.getVert i) (P.getVert j) := by
      intro a ha hb
      rw [hi,hj]
      exact hMeet a ha (by simpa [D'] using hb)
    obtain ⟨P',hp',hmem,hsub⟩ := reroute_ordered P hP hlt hjl D' hD' hm
    exact ⟨P',hp',fun a ha=>hmem a (by simpa [D'] using ha),
      fun a ha=>(hsub a ha).imp id (by simp [D'])⟩
  · let D' := D.reverse.copy hj.symm hi.symm
    have hD' : D'.IsPath := by simpa [D'] using hD.reverse
    have hm : EndsOnly P D' (P.getVert j) (P.getVert i) := by
      intro a ha hb
      rw [hi,hj]
      exact (hMeet a ha (by simpa [D'] using hb)).symm
    obtain ⟨P',hp',hmem,hsub⟩ := reroute_ordered P hP hlt hil D' hD' hm
    exact ⟨P',hp',fun a ha=>hmem a (by simpa [D'] using ha),
      fun a ha=>(hsub a ha).imp id (by simp [D'])⟩

/-- If there is a path between disjoint vertex sets avoiding x,y,
choose one of minimum length. It meets the source set only at its
actual start and the target set only at its actual end. -/
theorem shortest_between_sets (A B : Set V) (hDisj : Disjoint A B) (x y : V)
    (hExist : ∃a∈A,∃b∈B,∃p : G.Walk a b,p.IsPath∧Avoids p x y) :
    ∃a∈A,∃b∈B,∃p : G.Walk a b,p.IsPath∧Avoids p x y∧
      (∀i∈p.support,i∈A→i=a)∧(∀i∈p.support,i∈B→i=b) := by
  classical
  let Good := fun n:Nat=>∃a∈A,∃b∈B,∃p:G.Walk a b,p.IsPath∧Avoids p x y∧p.length=n
  have ex : ∃n,Good n := by
    obtain ⟨a,ha,b,hb,p,hp,hav⟩ := hExist
    exact ⟨p.length,a,ha,b,hb,p,hp,hav,rfl⟩
  obtain ⟨a,ha,b,hb,p,hp,hav,hlen⟩ := Nat.find_spec ex
  refine ⟨a,ha,b,hb,p,hp,hav,?_,?_⟩
  · intro i hi hA
    by_contra hn
    let q := p.dropUntil i hi
    have hq : q.IsPath := hp.dropUntil hi
    have hqav : Avoids q x y := fun j hj=>hav j (p.support_dropUntil_subset_support hi hj)
    have hl : q.length<p.length := Walk.length_dropUntil_lt_length hi hn
    exact (not_le.mpr (show q.length<Nat.find ex by omega))
      (Nat.find_min' ex (show Good q.length from ⟨i,hA,b,hb,q,hq,hqav,rfl⟩))
  · intro i hi hB
    by_contra hn
    let q := p.takeUntil i hi
    have hq : q.IsPath := hp.takeUntil hi
    have hqav : Avoids q x y := fun j hj=>hav j (p.support_takeUntil_subset_support hi hj)
    have hl : q.length<p.length := Walk.length_takeUntil_lt_length hi hn
    exact (not_le.mpr (show q.length<Nat.find ex by omega))
      (Nat.find_min' ex (show Good q.length from ⟨a,ha,i,hB,q,hq,hqav,rfl⟩))

#print axioms reroute_either
#print axioms shortest_between_sets
end Vivian264

namespace Vivian264
open SimpleGraph
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000
variable {V : Type*} {G : SimpleGraph V}
variable {u v x y z a : V}

structure CrossCandidate (G : SimpleGraph V) (u v : V) where
  P : G.Walk u v
  Q : G.Walk u v
  hp : P.IsPath
  hq : Q.IsPath
  hPQ : EndsOnly P Q u v
  x : V
  y : V
  hx : Intern P x
  hy : Intern Q y
  D : G.Walk x y
  hd : D.IsPath
  ha : Avoids D u v

noncomputable def CrossCandidate.swap (F : CrossCandidate G u v) : CrossCandidate G u v where
  P := F.Q
  Q := F.P
  hp := F.hq
  hq := F.hp
  hPQ := fun i hi hj=>F.hPQ i hj hi
  x := F.y
  y := F.x
  hx := F.hy
  hy := F.hx
  D := F.D.reverse
  hd := F.hd.reverse
  ha := fun i hi=>F.ha i (by simpa using hi)

lemma candidate_x_ne_y (F : CrossCandidate G u v) : F.x≠F.y := by
  intro h
  rcases F.hPQ F.x F.hx.1 (h.symm ▸ F.hy.1) with he|he
  · exact F.hx.2.1 he
  · exact F.hx.2.2 he

lemma avoid_takeUntil {p : G.Walk u v} (hav : Avoids p x y) (hz : z∈p.support) :
    Avoids (p.takeUntil z hz) x y := fun i hi=>hav i (p.support_takeUntil_subset_support hz hi)

lemma avoid_dropUntil {p : G.Walk u v} (hav : Avoids p x y) (hz : z∈p.support) :
    Avoids (p.dropUntil z hz) x y := fun i hi=>hav i (p.support_dropUntil_subset_support hz hi)

noncomputable def CrossCandidate.dropLeft (F : CrossCandidate G u v)
    {z : V} (hz : z∈F.D.support) (hP : z∈F.P.support) :
    CrossCandidate G u v where
  P := F.P
  Q := F.Q
  hp := F.hp
  hq := F.hq
  hPQ := F.hPQ
  x := z
  y := F.y
  hx := ⟨hP,(F.ha z hz).1,(F.ha z hz).2⟩
  hy := F.hy
  D := F.D.dropUntil z hz
  hd := F.hd.dropUntil hz
  ha := avoid_dropUntil F.ha hz

noncomputable def CrossCandidate.takeRight (F : CrossCandidate G u v)
    {z : V} (hz : z∈F.D.support) (hQ : z∈F.Q.support) :
    CrossCandidate G u v where
  P := F.P
  Q := F.Q
  hp := F.hp
  hq := F.hq
  hPQ := F.hPQ
  x := F.x
  y := z
  hx := F.hx
  hy := ⟨hQ,(F.ha z hz).1,(F.ha z hz).2⟩
  D := F.D.takeUntil z hz
  hd := F.hd.takeUntil hz
  ha := avoid_takeUntil F.ha hz

lemma improve_connector_left (F : CrossCandidate G u v)
    (hPD : MeetAt F.P F.D F.x) (hQD : MeetAt F.Q F.D F.y)
    {z a : V} (hz : Intern F.D z) (ha : a∈F.P.support) (hax : a≠F.x)
    (E : G.Walk z a) (hE : E.IsPath)
    (hED : MeetAt E F.D z)
    (hEP : MeetAt E F.P a) (hEQ : MeetAt E F.Q a) :
    ∃F' : CrossCandidate G u v,F'.D.length<F.D.length := by
  classical
  let L := F.D.takeUntil z hz.1
  let R := F.D.dropUntil z hz.1
  let K := L.append E
  have hLs : ∀i∈L.support,i∈F.D.support := fun i hi=>F.D.support_takeUntil_subset_support hz.1 hi
  have hLy : F.y∉L.support := Walk.endpoint_notMem_support_takeUntil F.hd hz.1 hz.2.2.symm
  have hK : K.IsPath := append_path L E (F.hd.takeUntil hz.1) hE
    (fun i hl he=>hED i he (hLs i hl))
  have hPK : EndsOnly F.P K F.x a := by
    intro i hp hk
    rcases append_support_cases L E hk with hl|he
    · exact Or.inl (hPD i hp (hLs i hl))
    · exact Or.inr (hEP i he hp)
  obtain ⟨P',hP',hMem,hSub⟩ := reroute_either F.P F.hp F.hx.1 ha hax.symm K hK hPK
  have hzP' : z∈P'.support := hMem z (Walk.support_subset_support_append_right L E E.start_mem_support)
  have hzUv := F.ha z hz.1
  have hP'Q : EndsOnly P' F.Q u v := by
    intro i hp hq
    rcases hSub i hp with hP|hK'
    · exact F.hPQ i hP hq
    · rcases append_support_cases L E hK' with hl|he
      · exact False.elim (hLy ((hQD i hq (hLs i hl)) ▸ hl))
      · have heq := hEQ i he hq
        subst i
        exact F.hPQ a ha hq
  let F' : CrossCandidate G u v :=
    ⟨P',F.Q,hP',F.hq,hP'Q,z,F.y,⟨hzP',hzUv.1,hzUv.2⟩,F.hy,R,
      F.hd.dropUntil hz.1,avoid_dropUntil F.ha hz.1⟩
  exact ⟨F',Walk.length_dropUntil_lt_length hz.1 hz.2.1⟩

/-- The crossing-edge step of the principal argument, with the
physical two-deletion path condition and an initial two-route
candidate supplied explicitly. Minimizing the connector, any
length >1 permits a detour to one of the two old routes, a
shortened connector, and a contradiction. -/
theorem crossing_edge_from_candidate (hConn : TwoDeletionRoutes G)
    (hStart : Nonempty (CrossCandidate G u v)) :
    ∃F:CrossCandidate G u v,F.D.length=1 := by
  classical
  have ex : ∃n:Nat,∃F:CrossCandidate G u v,F.D.length=n := by
    obtain ⟨F⟩ := hStart
    exact ⟨F.D.length,F,rfl⟩
  obtain ⟨F,hLen⟩ := Nat.find_spec ex
  have hmin : ∀F':CrossCandidate G u v,F.D.length≤F'.D.length := by
    intro F'
    rw [hLen]
    exact Nat.find_min' ex ⟨F',rfl⟩
  have hPD : MeetAt F.P F.D F.x := by
    intro i hp hd
    by_contra hn
    have h := hmin (F.dropLeft hd hp)
    change F.D.length<=(F.D.dropUntil i hd).length at h
    have := Walk.length_dropUntil_lt_length hd hn
    omega
  have hQD : MeetAt F.Q F.D F.y := by
    intro i hq hd
    by_contra hn
    have h := hmin (F.takeRight hd hq)
    change F.D.length<=(F.D.takeUntil i hd).length at h
    have := Walk.length_takeUntil_lt_length hd hn
    omega
  have hxy := candidate_x_ne_y F
  have hpos : 0<F.D.length := Walk.not_nil_iff_lt_length.mp (Walk.not_nil_of_ne hxy)
  by_cases hOne:F.D.length=1
  · exact ⟨F,hOne⟩
  have hLong : 1<F.D.length := by omega
  let z := F.D.getVert 1
  have hz : Intern F.D z := ⟨F.D.getVert_mem_support 1,
    fun he=>by have := (F.hd.getVert_eq_start_iff hLong.le).mp he; omega,
    fun he=>by have := (F.hd.getVert_eq_end_iff hLong.le).mp he; omega⟩
  let A : Set V := {i | Intern F.D i}
  let B : Set V := {i | (i∈F.P.support∨i∈F.Q.support)∧i≠F.x∧i≠F.y}
  have hDis : Disjoint A B := by
    rw [Set.disjoint_left]
    intro i ha hb
    change Intern F.D i at ha
    rcases hb.1 with hp|hq
    · exact ha.2.1 (hPD i hp ha.1)
    · exact ha.2.2 (hQD i hq ha.1)
  have exE : ∃a∈A,∃b∈B,∃E:G.Walk a b,E.IsPath∧Avoids E F.x F.y := by
    obtain ⟨E,hE,hAv⟩ := hConn F.x F.y z u hxy hz.2.1 hz.2.2 F.hx.2.1.symm F.hy.2.1.symm
    exact ⟨z,hz,u,⟨Or.inl F.P.start_mem_support,F.hx.2.1.symm,F.hy.2.1.symm⟩,E,hE,hAv⟩
  obtain ⟨z',hz',a,ha,E,hE,hAv,hEA,hEB⟩ := shortest_between_sets A B hDis F.x F.y exE
  have hzD : Intern F.D z' := hz'
  have hED : MeetAt E F.D z' := by
    intro i he hd
    exact hEA i he ⟨hd,(hAv i he).1,(hAv i he).2⟩
  have hEP : MeetAt E F.P a := by
    intro i he hp
    exact hEB i he ⟨Or.inl hp,(hAv i he).1,(hAv i he).2⟩
  have hEQ : MeetAt E F.Q a := by
    intro i he hq
    exact hEB i he ⟨Or.inr hq,(hAv i he).1,(hAv i he).2⟩
  rcases ha.1 with hap|haq
  · obtain ⟨F',hF'⟩ := improve_connector_left F hPD hQD hzD hap ha.2.1 E hE hED hEP hEQ
    exact False.elim ((not_le.mpr hF') (hmin F'))
  · let S := F.swap
    have hzS : Intern S.D z' := ⟨by simpa [S,CrossCandidate.swap] using hzD.1,hzD.2.2,hzD.2.1⟩
    have hED' : MeetAt E S.D z' := hED.rev_right
    obtain ⟨F',hF'⟩ := improve_connector_left S hQD.rev_right hPD.rev_right hzS haq ha.2.2 E hE hED' hEQ hEP
    have he : S.D.length=F.D.length := by simp [S,CrossCandidate.swap]
    rw [he] at hF'
    exact False.elim ((not_le.mpr hF') (hmin F'))

/-- The one-edge connector is now an actual edge, not simply an
unweighted statement that two route supports are close. -/
theorem crossing_physical_edge (hConn : TwoDeletionRoutes G)
    (hStart : Nonempty (CrossCandidate G u v)) :
    ∃P Q : G.Walk u v,P.IsPath∧Q.IsPath∧EndsOnly P Q u v∧
      ∃x y,Intern P x∧Intern Q y∧G.Adj x y := by
  obtain ⟨F,hF⟩ := crossing_edge_from_candidate hConn hStart
  have ha : G.Adj F.x F.y := F.D.adj_of_length_eq_one hF
  exact ⟨F.P,F.Q,F.hp,F.hq,F.hPQ,F.x,F.y,F.hx,F.hy,ha⟩

#print axioms improve_connector_left
#print axioms crossing_edge_from_candidate
#print axioms crossing_physical_edge
end Vivian264

namespace Vivian264
open SimpleGraph
open scoped Classical
variable {V : Type*} {G : SimpleGraph V} {u v : V}

/-- Supply the initial connector directly from two-deletion
connectivity and any two nontrivial internally disjoint routes.
The sole external structural input is the initial route pair,
provided by Menger in the principal written proof. -/
theorem initial_cross_candidate (hConn : TwoDeletionRoutes G) (huv : u≠v)
    (P Q : G.Walk u v) (hp : P.IsPath) (hq : Q.IsPath)
    (hPQ : EndsOnly P Q u v) (hpLen : 2≤P.length) (hqLen : 2≤Q.length) :
    Nonempty (CrossCandidate G u v) := by
  let x := P.getVert 1
  let y := Q.getVert 1
  have hx : Intern P x := ⟨P.getVert_mem_support 1,
    fun h=>by have := (hp.getVert_eq_start_iff (by omega : 1≤P.length)).mp h;omega,
    fun h=>by have := (hp.getVert_eq_end_iff (by omega : 1≤P.length)).mp h;omega⟩
  have hy : Intern Q y := ⟨Q.getVert_mem_support 1,
    fun h=>by have := (hq.getVert_eq_start_iff (by omega : 1≤Q.length)).mp h;omega,
    fun h=>by have := (hq.getVert_eq_end_iff (by omega : 1≤Q.length)).mp h;omega⟩
  obtain ⟨D,hd,hav⟩ := hConn u v x y huv hx.2.1 hx.2.2 hy.2.1 hy.2.2
  exact ⟨⟨P,Q,hp,hq,hPQ,x,y,hx,hy,D,hd,hav⟩⟩

theorem crossing_physical_edge_from_two_paths (hConn : TwoDeletionRoutes G) (huv : u≠v)
    (P Q : G.Walk u v) (hp : P.IsPath) (hq : Q.IsPath)
    (hPQ : EndsOnly P Q u v) (hpLen : 2≤P.length) (hqLen : 2≤Q.length) :
    ∃P Q : G.Walk u v,P.IsPath∧Q.IsPath∧EndsOnly P Q u v∧
      ∃x y,Intern P x∧Intern Q y∧G.Adj x y :=
  crossing_physical_edge hConn (initial_cross_candidate hConn huv P Q hp hq hPQ hpLen hqLen)

#print axioms crossing_physical_edge_from_two_paths
end Vivian264
