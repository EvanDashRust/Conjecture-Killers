import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Algebra.Group.End

namespace ClassTwoGraph

variable {G : Type*} [Group G]

private def coord (a z : G) (p q : ℤ) := a^p * z^q

private theorem coord_comm (a z : G) (az : Commute a z) (p q : ℤ) :
    Commute (coord a z p q) a :=
  (Commute.zpow_self a p).mul_left (az.symm.zpow_left q)

private theorem small_power (z : G) (size : 4 ≤ orderOf z) {p q : ℤ}
    (h : z^p=z^q) (width : (p-q).natAbs < 4) : p=q := by
  have hd := (orderOf_dvd_sub_iff_zpow_eq_zpow.mpr h)
  have hh : p-q=0 := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hd (by simpa using width.trans_le size)
  omega

private theorem coord_conj (a b z : G) (az : Commute a z)
    (ba : MulAut.conj b a = a*z) (bz : MulAut.conj b z = z) (p q : ℤ) :
    MulAut.conj b (coord a z p q) = coord a z p q * z^p := by
  simp only [coord,map_mul,map_zpow,ba,bz,az.mul_zpow]
  exact (Commute.zpow_zpow_self z p q).right_comm _

private theorem coords_separate (a b z : G) (az : Commute a z)
    (ba : MulAut.conj b a = a*z) (bz : MulAut.conj b z = z) (size : 4≤orderOf z)
    {p q s t : ℤ} (h : coord a z p q = coord a z s t)
    (wp : (p-s).natAbs<4) (wq : (q-t).natAbs<4) : p=s ∧ q=t := by
  have ch := congrArg (MulAut.conj b) h
  rw [coord_conj a b z az ba bz,coord_conj a b z az ba bz,h] at ch
  have hp := small_power z size (mul_left_cancel ch) wp
  subst s
  exact ⟨rfl, small_power z size (mul_left_cancel h) wq⟩

private theorem rows_separate (a b z : G) (az : Commute a z)
    (ba : MulAut.conj b a = a*z) (size : 1<orderOf z) (p q s t : ℤ) :
    coord a z p q ≠ coord a z s t*b := by
  intro h
  have hba : b = (coord a z s t)⁻¹ * coord a z p q := by rw [h]; simp
  have comm : Commute b a := hba ▸
    (coord_comm a z az s t).inv_left.mul_left (coord_comm a z az p q)
  have zz : z = 1 := by
    have eq : a=a*z := by simpa [MulAut.conj_apply, comm.eq, mul_assoc] using ba
    exact (mul_left_cancel (show a*z=a*1 by simpa using eq.symm))
  simp [zz] at size

structure Index where
  p : ℤ
  q : ℤ
  row : Bool
  odd : Bool
  deriving DecidableEq, Repr

private def decode (a b z : G) (i : Index) : G × Bool :=
  (if i.row then coord a z i.p i.q*b else coord a z i.p i.q,i.odd)

private def apart (i j : Index) : Bool := i.odd != j.odd || i.row != j.row ||
  ((i.p-j.p).natAbs<4 && (i.q-j.q).natAbs<4 && (i.p != j.p || i.q != j.q))

private theorem decode_apart (a b z : G) (az : Commute a z)
    (ba : MulAut.conj b a = a*z) (bz : MulAut.conj b z = z) (size : 4≤orderOf z)
    {i j : Index} (apartness : apart i j = true) : decode a b z i ≠ decode a b z j := by
  rintro h
  have color := congrArg Prod.snd h
  have val := congrArg Prod.fst h
  change i.odd = j.odd at color
  cases ri : i.row <;> cases rj : j.row
  all_goals simp only [decode,ri,rj,Bool.false_eq_true,if_false,if_true] at val
  · have d := coords_separate a b z az ba bz size val
    simp [apart,color,ri,rj] at apartness
    exact apartness.2.elim (fun h => h (d apartness.1.1 apartness.1.2).1)
      (fun h => h (d apartness.1.1 apartness.1.2).2)
  · exact rows_separate a b z az ba (by omega) _ _ _ _ val
  · exact rows_separate a b z az ba (by omega) _ _ _ _ val.symm
  · have d := coords_separate a b z az ba bz size (mul_right_cancel val)
    simp [apart,color,ri,rj] at apartness
    exact apartness.2.elim (fun h => h (d apartness.1.1 apartness.1.2).1)
      (fun h => h (d apartness.1.1 apartness.1.2).2)

private def forward (i j : Index) : Prop := i.odd=false ∧ j.odd=true ∧
  ((i.p=j.p ∧ i.q=j.q ∧ i.row=j.row) ∨
   (i.row=false ∧ j.row=false ∧ j.p=i.p+1 ∧ j.q=i.q) ∨
   (i.row=true ∧ j.row=true ∧ j.p=i.p+1 ∧ j.q=i.q+1) ∨
   (i.row=false ∧ j.row=true ∧ i.p=j.p ∧ i.q=j.q))

private def neighboring (i j : Index) := forward i j ∨ forward j i

private instance (i j : Index) : Decidable (forward i j) := by unfold forward; infer_instance
private instance (i j : Index) : Decidable (neighboring i j) := by unfold neighboring; infer_instance

private theorem forward_edges (a b z : G) (az : Commute a z) (ba : MulAut.conj b a=a*z)
    (H : SimpleGraph (G × Bool))
    (idEdge : ∀ g, H.Adj (g,false) (g,true)) (aEdge : ∀ g, H.Adj (g,false) (g*a,true))
    (bEdge : ∀ g, H.Adj (g,false) (g*b,true)) {i j : Index} (h : forward i j) :
    H.Adj (decode a b z i) (decode a b z j) := by
  obtain ⟨hi,hj,h|h|h|h⟩ := h
  · obtain ⟨hp,hq,hr⟩ := h
    simpa only [decode,hi,hj,hp,hq,hr] using idEdge
      (if j.row then coord a z j.p j.q*b else coord a z j.p j.q)
  · obtain ⟨ri,rj,hp,hq⟩ := h
    have step : coord a z (i.p+1) i.q = coord a z i.p i.q*a := by
      simp only [coord,zpow_add_one]
      exact (az.zpow_right i.q).right_comm _
    simpa only [decode,hi,hj,ri,rj,hp,hq,Bool.false_eq_true,if_false,step] using
      aEdge (coord a z i.p i.q)
  · obtain ⟨ri,rj,hp,hq⟩ := h
    have hab : b*a = (a*z)*b := mul_inv_eq_iff_eq_mul.mp ba
    have step : coord a z (i.p+1) (i.q+1)*b = (coord a z i.p i.q*b)*a := by
      rw [mul_assoc _ b a,hab,←mul_assoc _ (a*z) b]
      simp only [coord,zpow_add_one]
      rw [((az.zpow_right i.q).symm).mul_mul_mul_comm]
    simpa only [decode,hi,hj,ri,rj,hp,hq,if_true,step] using aEdge (coord a z i.p i.q*b)
  · obtain ⟨ri,rj,hp,hq⟩ := h
    simpa only [decode,hi,hj,ri,rj,hp,hq,if_true,Bool.false_eq_true,if_false] using
      bEdge (coord a z j.p j.q)

private def shape : List Index := [⟨0,0,false,false⟩,⟨0,0,false,true⟩,
  ⟨-1,0,false,false⟩,⟨-1,0,false,true⟩,⟨-2,0,false,false⟩,⟨-2,0,true,true⟩,
  ⟨-2,0,true,false⟩,⟨-1,1,true,true⟩,⟨-1,1,false,false⟩,⟨0,1,false,true⟩,
  ⟨0,1,false,false⟩,⟨1,1,false,true⟩,⟨1,1,false,false⟩,⟨1,1,true,true⟩,
  ⟨0,0,true,false⟩,⟨0,0,true,true⟩]

private theorem shape_distinct : shape.Pairwise (fun i j => apart i j=true) := by decide +kernel
private theorem shape_chain : shape.IsChain neighboring := by decide +kernel
private theorem shape_close : neighboring (shape.getLast (by decide)) (shape.head (by decide)) :=
  by decide +kernel

private theorem list_cycle {V : Type*} (H : SimpleGraph V) (vs : List V) (ne : vs≠[])
    (n : 3≤vs.length) (nd : vs.Nodup) (chain : vs.IsChain H.Adj)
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

/-- In a three-shift Haar graph, a central commutator of order at least four
forces a simple cycle of length exactly sixteen. Additional host edges are allowed. -/
theorem cycle_sixteen (a b z : G) (az : Commute a z) (ba : MulAut.conj b a=a*z)
    (bz : MulAut.conj b z=z) (size : 4≤orderOf z) (H : SimpleGraph (G × Bool))
    (idEdge : ∀ g, H.Adj (g,false) (g,true)) (aEdge : ∀ g, H.Adj (g,false) (g*a,true))
    (bEdge : ∀ g, H.Adj (g,false) (g*b,true)) :
    ∃ (v : G × Bool) (w : H.Walk v v), w.IsCycle ∧ w.length=16 := by
  let f := decode a b z
  have edges (i j : Index) (h : neighboring i j) : H.Adj (f i) (f j) := by
    rcases h with h|h
    · exact forward_edges a b z az ba H idEdge aEdge bEdge h
    · exact (forward_edges a b z az ba H idEdge aEdge bEdge h).symm
  have distinct : (shape.map f).Nodup := List.Pairwise.map f
    (fun _ _ h => decode_apart a b z az ba bz size h) shape_distinct
  have chain : (shape.map f).IsChain H.Adj := List.isChain_map_of_isChain f edges shape_chain
  have ne : shape.map f ≠ [] := by simp [shape]
  have close : H.Adj ((shape.map f).getLast ne) ((shape.map f).head ne) := by
    simpa using edges _ _ shape_close
  exact list_cycle H (shape.map f) ne (by rw [List.length_map]; decide) distinct chain close

#print axioms cycle_sixteen

private def modApart (m : ℤ) (extra : Bool) (i j : Index) : Bool :=
  i.odd != j.odd || i.row != j.row || (i.p-j.p)%m != 0 ||
  (i.p == j.p && (i.q-j.q)%m != 0) || (extra && (i.p-j.p).natAbs == 2)

private theorem coord_gap_two (a z : G) {p q s t : ℤ}
    (h : coord a z p q=coord a z s t) (gap : p=s+2) : a^(2:ℤ)=z^(t-q) := by
  have hc : a^(2:ℤ)*z^q=z^t := by
    apply mul_left_cancel (a:=a^s)
    simpa only [coord,gap,zpow_add,mul_assoc] using h
  rw [zpow_sub]
  exact eq_mul_inv_iff_mul_eq.mpr hc

private theorem decode_apart_mod (a b z : G) (az : Commute a z)
    (ba : MulAut.conj b a=a*z) (bz : MulAut.conj b z=z) {m : ℤ}
    (ord : (orderOf z : ℤ)=m) (nontrivial : 1<m) (extra : Bool)
    (noTwo : extra=true → ∀ h : ℤ, a^(2:ℤ) ≠ z^h)
    {i j : Index} (h : modApart m extra i j=true) : decode a b z i ≠ decode a b z j := by
  intro he
  have color := congrArg Prod.snd he
  change i.odd=j.odd at color
  have val := congrArg Prod.fst he
  have base : coord a z i.p i.q = coord a z j.p j.q := by
    cases ri : i.row <;> cases rj : j.row
    all_goals simp only [decode,ri,rj,Bool.false_eq_true,if_false,if_true] at val
    · exact val
    · exact False.elim (rows_separate a b z az ba (by omega) _ _ _ _ val)
    · exact False.elim (rows_separate a b z az ba (by omega) _ _ _ _ val.symm)
    · exact mul_right_cancel val
  have row : i.row=j.row := by
    cases ri : i.row <;> cases rj : j.row <;> try rfl
    all_goals simp only [decode,ri,rj,Bool.false_eq_true,if_false,if_true] at val
    · exact False.elim (rows_separate a b z az ba (by omega) _ _ _ _ val)
    · exact False.elim (rows_separate a b z az ba (by omega) _ _ _ _ val.symm)
  have ch := congrArg (MulAut.conj b) base
  rw [coord_conj a b z az ba bz,coord_conj a b z az ba bz,base] at ch
  have hd : m ∣ i.p-j.p := ord ▸ orderOf_dvd_sub_iff_zpow_eq_zpow.mpr (mul_left_cancel ch)
  have hzero := Int.emod_eq_zero_of_dvd hd
  simp [modApart,row,color,hzero] at h
  rcases h with ⟨hp,hq⟩ | ⟨ex,gap⟩
  · have hc : z^i.q=z^j.q := by
      apply mul_left_cancel (a:=a^j.p)
      simpa [coord,hp] using base
    have hdq : m ∣ i.q-j.q := ord ▸ orderOf_dvd_sub_iff_zpow_eq_zpow.mpr hc
    exact hq (Int.emod_eq_zero_of_dvd hdq)
  · have signs : i.p=j.p+2 ∨ j.p=i.p+2 := by omega
    rcases signs with hl|hr
    · exact noTwo ex _ (coord_gap_two a z base hl)
    · exact noTwo ex _ (coord_gap_two a z base.symm hr)

private def shape3 : List Index := [⟨0,0,false,false⟩,⟨0,0,false,true⟩,
  ⟨-1,0,false,false⟩,⟨-1,0,false,true⟩,⟨-2,0,false,false⟩,⟨-2,0,true,true⟩,
  ⟨-2,0,true,false⟩,⟨-1,1,true,true⟩,⟨-1,1,true,false⟩,⟨0,2,true,true⟩,
  ⟨0,2,false,false⟩,⟨0,2,false,true⟩,⟨-1,2,false,false⟩,⟨-1,2,true,true⟩,
  ⟨-1,2,true,false⟩,⟨0,3,true,true⟩]

private def shape2 : List Index := [⟨0,0,false,false⟩,⟨0,0,false,true⟩,
  ⟨-1,0,false,false⟩,⟨-1,0,false,true⟩,⟨-2,0,false,false⟩,⟨-2,0,false,true⟩,
  ⟨-3,0,false,false⟩,⟨-3,0,true,true⟩,⟨-3,0,true,false⟩,⟨-2,1,true,true⟩,
  ⟨-2,1,false,false⟩,⟨-1,1,false,true⟩,⟨-1,1,false,false⟩,⟨-1,1,true,true⟩,
  ⟨-1,1,true,false⟩,⟨0,2,true,true⟩]

private theorem small_shape (a b z : G) (az : Commute a z) (ba : MulAut.conj b a=a*z)
    (bz : MulAut.conj b z=z) {m : ℤ} (ord : (orderOf z : ℤ)=m) (nontrivial : 1<m)
    (extra : Bool) (noTwo : extra=true → ∀ h : ℤ, a^(2:ℤ) ≠ z^h)
    (xs : List Index) (len : xs.length=16) (neq : xs≠[])
    (distinct : xs.Pairwise (fun i j => modApart m extra i j = true))
    (ch : xs.IsChain neighboring) (first : xs.head neq=⟨0,0,false,false⟩)
    (last : xs.getLast neq=⟨0,m,true,true⟩) (H : SimpleGraph (G × Bool))
    (idEdge : ∀ g, H.Adj (g,false) (g,true)) (aEdge : ∀ g, H.Adj (g,false) (g*a,true))
    (bEdge : ∀ g, H.Adj (g,false) (g*b,true)) :
    ∃ (v : G × Bool) (w : H.Walk v v), w.IsCycle ∧ w.length=16 := by
  let f := decode a b z
  have edges (i j : Index) (h : neighboring i j) : H.Adj (f i) (f j) := by
    rcases h with h|h
    · exact forward_edges a b z az ba H idEdge aEdge bEdge h
    · exact (forward_edges a b z az ba H idEdge aEdge bEdge h).symm
  have nd : (xs.map f).Nodup := List.Pairwise.map f
    (fun _ _ h => decode_apart_mod a b z az ba bz ord nontrivial extra noTwo h) distinct
  have chain := List.isChain_map_of_isChain f edges ch
  have ne : xs.map f ≠ [] := by simpa using neq
  have finiteOrder : z^m=1 := orderOf_dvd_iff_zpow_eq_one.mp (ord ▸ dvd_rfl)
  have close : H.Adj ((xs.map f).getLast ne) ((xs.map f).head ne) := by
    simp only [List.getLast_map,List.head_map,first,last,f,decode,coord,if_true,
      Bool.false_eq_true,if_false,zpow_zero,finiteOrder,mul_one,one_mul]
    simpa using (bEdge 1).symm
  have count : (xs.map f).length=16 := by simpa using len
  simpa only [count] using list_cycle H (xs.map f) ne (by omega) nd chain close

theorem cycle_sixteen_order_three (a b z : G) (az : Commute a z) (ba : MulAut.conj b a=a*z)
    (bz : MulAut.conj b z=z) (ord : orderOf z=3) (H : SimpleGraph (G × Bool))
    (idEdge : ∀ g, H.Adj (g,false) (g,true)) (aEdge : ∀ g, H.Adj (g,false) (g*a,true))
    (bEdge : ∀ g, H.Adj (g,false) (g*b,true)) :
    ∃ (v : G × Bool) (w : H.Walk v v), w.IsCycle ∧ w.length=16 :=
  small_shape a b z az ba bz (m:=3) (by omega) (by decide) false (by simp)
    shape3 rfl (by decide) (by decide +kernel) (by decide +kernel) rfl rfl H idEdge aEdge bEdge

theorem cycle_sixteen_order_two_wide (a b z : G) (az : Commute a z) (ba : MulAut.conj b a=a*z)
    (bz : MulAut.conj b z=z) (ord : orderOf z=2) (wide : ∀ h : ℤ, a^(2:ℤ) ≠ z^h)
    (H : SimpleGraph (G × Bool))
    (idEdge : ∀ g, H.Adj (g,false) (g,true)) (aEdge : ∀ g, H.Adj (g,false) (g*a,true))
    (bEdge : ∀ g, H.Adj (g,false) (g*b,true)) :
    ∃ (v : G × Bool) (w : H.Walk v v), w.IsCycle ∧ w.length=16 :=
  small_shape a b z az ba bz (m:=2) (by omega) (by decide) true (fun _ => wide)
    shape2 rfl (by decide) (by decide +kernel) (by decide +kernel) rfl rfl H idEdge aEdge bEdge

#print axioms cycle_sixteen_order_three
#print axioms cycle_sixteen_order_two_wide

private structure Tiny where
  p : Bool
  q : Bool
  row : Bool
  odd : Bool
  deriving DecidableEq, Repr

private def bit (v : Bool) : ℤ := if v then 1 else 0
private def Tiny.index (v : Tiny) : Index := ⟨bit v.p,bit v.q,v.row,v.odd⟩
private def Tiny.val (a b z : G) (v : Tiny) := decode a b z v.index

private def hop (pa pb : Bool) (v : Tiny) (l : Nat) : Tiny :=
  if l=1 then ⟨!v.p, v.q ^^ v.row ^^ (pa && (v.p != v.odd)), v.row,!v.odd⟩
  else if l=2 then ⟨v.p,v.q ^^ (pb && (v.row != v.odd)),!v.row,!v.odd⟩
  else ⟨v.p,v.q,v.row,!v.odd⟩

private def tinyWords (pa pb : Bool) : List Nat :=
  if pa=pb then [0,1,0,2,0,1,0,2,0,1,0,2,0,1,0,2]
  else if pa then [0,1,0,1,0,1,0,2,0,1,0,1,0,1,0,2]
  else [0,1,0,2,0,2,0,2,0,1,0,2,0,2,0,2]

private def tinyTrace (pa pb : Bool) (v : Tiny) : List Nat → List Tiny
  | [] => [v]
  | l :: ls => v :: tinyTrace pa pb (hop pa pb v l) ls

private def tinyShape (pa pb : Bool) : List Tiny :=
  (tinyTrace pa pb ⟨false,false,false,false⟩ (tinyWords pa pb)).dropLast

private def tinyForward (pa pb : Bool) (v w : Tiny) : Prop := v.odd=false ∧
  (hop pa pb v 0=w ∨ hop pa pb v 1=w ∨ hop pa pb v 2=w)
private def tinyEdge (pa pb : Bool) (v w : Tiny) : Prop :=
  tinyForward pa pb v w ∨ tinyForward pa pb w v
private instance (pa pb : Bool) (v w : Tiny) : Decidable (tinyEdge pa pb v w) := by
  unfold tinyEdge tinyForward; infer_instance

private def tinyCheck (pa pb : Bool) : Prop :=
  let vs := tinyShape pa pb
  vs.length=16 ∧ vs.Pairwise (fun x y => modApart 2 false x.index y.index=true) ∧
  vs.IsChain (tinyEdge pa pb) ∧ ∃ hn : vs ≠ [], tinyEdge pa pb (vs.getLast hn) (vs.head hn)

private instance (pa pb : Bool) : Decidable (tinyCheck pa pb) := by unfold tinyCheck; infer_instance
private theorem tiny_shapes : ∀ pa pb : Bool, tinyCheck pa pb := by decide +kernel

private theorem toggles (z : G) (two : z*z=1) (u v w : Bool) :
    z^bit (u ^^ v ^^ w) = z^bit u * z^bit v * z^bit w := by
  cases u <;> cases v <;> cases w <;> simp [bit,two]

private theorem carries (a z : G) (pa old : Bool) (square : a*a=z^bit pa) :
    a^bit old*a = a^bit (!old)*z^bit (pa && old) := by
  cases old <;> simp [bit,square]

private theorem tiny_forward_real (a b z : G) (az : Commute a z) (ba : MulAut.conj b a=a*z)
    (pa pb : Bool) (z2 : z*z=1) (a2 : a*a=z^bit pa) (b2 : b*b=z^bit pb)
    (H : SimpleGraph (G × Bool))
    (idEdge : ∀ g, H.Adj (g,false) (g,true)) (aEdge : ∀ g, H.Adj (g,false) (g*a,true))
    (bEdge : ∀ g, H.Adj (g,false) (g*b,true)) {v w : Tiny} (h : tinyForward pa pb v w) :
    H.Adj (v.val a b z) (w.val a b z) := by
  obtain ⟨odd,h|h|h⟩ := h
  · subst w
    simpa [hop,Tiny.val,Tiny.index,decode,odd] using idEdge (v.val a b z).1
  · subst w
    have eq : ((hop pa pb v 1).val a b z).1 = (v.val a b z).1*a := by
      have hb : b*a=(a*z)*b := mul_inv_eq_iff_eq_mul.mp ba
      cases row : v.row
      · simp only [Tiny.val,Tiny.index,decode,coord,hop,odd,row,Bool.false_eq_true,
          if_false,if_true,Bool.xor_false]
        rw [← (az.zpow_right (bit v.q)).right_comm _]
        rw [carries a z pa v.p a2]
        cases pa <;> cases v.p <;> cases v.q <;> simp [bit,z2]
      · simp only [Tiny.val,Tiny.index,decode,coord,hop,odd,row,if_true,Bool.bne_false]
        rw [mul_assoc _ b a,hb,←mul_assoc _ (a*z) b]
        rw [((az.zpow_right (bit v.q)).symm).mul_mul_mul_comm,carries a z pa v.p a2]
        cases pa <;> cases v.p <;> cases v.q <;> simp [bit,z2,mul_assoc]
    have col : ((hop pa pb v 1).val a b z).2=true := by simp [Tiny.val,Tiny.index,decode,hop,odd]
    have p1 : v.val a b z = ((v.val a b z).1,false) := Prod.ext rfl odd
    have p2 : (hop pa pb v 1).val a b z = ((v.val a b z).1*a,true) := Prod.ext eq col
    exact (congrArg₂ H.Adj p1 p2).mpr (aEdge _)
  · subst w
    have eq : ((hop pa pb v 2).val a b z).1 = (v.val a b z).1*b := by
      cases row : v.row
      · simp [Tiny.val,Tiny.index,decode,coord,hop,odd,row]
      · simp only [Tiny.val,Tiny.index,decode,coord,hop,odd,row,if_true]
        rw [mul_assoc _ b b,b2]
        cases pb <;> cases v.q <;> simp [bit,z2,mul_assoc]
    have col : ((hop pa pb v 2).val a b z).2=true := by simp [Tiny.val,Tiny.index,decode,hop,odd]
    have p1 : v.val a b z = ((v.val a b z).1,false) := Prod.ext rfl odd
    have p2 : (hop pa pb v 2).val a b z = ((v.val a b z).1*b,true) := Prod.ext eq col
    exact (congrArg₂ H.Adj p1 p2).mpr (bEdge _)

private theorem narrow_cycle (a b z : G) (az : Commute a z) (ba : MulAut.conj b a=a*z)
    (bz : MulAut.conj b z=z) (ord : orderOf z=2) (pa pb : Bool)
    (a2 : a*a=z^bit pa) (b2 : b*b=z^bit pb) (H : SimpleGraph (G × Bool))
    (idEdge : ∀ g, H.Adj (g,false) (g,true)) (aEdge : ∀ g, H.Adj (g,false) (g*a,true))
    (bEdge : ∀ g, H.Adj (g,false) (g*b,true)) :
    ∃ (v : G × Bool) (w : H.Walk v v), w.IsCycle ∧ w.length=16 := by
  let f (i : Tiny) := i.val a b z
  have zz : z*z=1 := by simpa [ord,pow_two] using pow_orderOf_eq_one z
  obtain ⟨len,nd,ch,ne,cl⟩ := tiny_shapes pa pb
  have sep (v w : Tiny) (h : modApart 2 false v.index w.index=true) : f v ≠ f w :=
    decode_apart_mod a b z az ba bz (m:=2) (by omega) (by decide) false (by simp) h
  have edges (v w : Tiny) (h : tinyEdge pa pb v w) : H.Adj (f v) (f w) := by
    rcases h with h|h
    · exact tiny_forward_real a b z az ba pa pb zz a2 b2 H idEdge aEdge bEdge h
    · exact (tiny_forward_real a b z az ba pa pb zz a2 b2 H idEdge aEdge bEdge h).symm
  have count : ((tinyShape pa pb).map f).length=16 := by simpa using len
  have nm : (tinyShape pa pb).map f ≠ [] := by simpa using ne
  have closing : H.Adj (((tinyShape pa pb).map f).getLast nm) (((tinyShape pa pb).map f).head nm) := by
    simpa using edges _ _ cl
  simpa only [count] using list_cycle H ((tinyShape pa pb).map f) nm (by omega)
    (List.Pairwise.map f sep nd) (List.isChain_map_of_isChain f edges ch) closing

private theorem reduced_square (a z : G) (ord : orderOf z=2)
    (h : ∃ e : ℤ, a^(2:ℤ)=z^e) : ∃ v : Bool, a*a=z^bit v := by
  obtain ⟨e,he⟩ := h
  have small : e%2=0 ∨ e%2=1 := by omega
  have red : z^(e%2) = z^e := by simpa [ord] using zpow_mod_orderOf z e
  rcases small with eq|eq
  · exact ⟨false, by simpa [eq,bit,pow_two] using he.trans red.symm⟩
  · exact ⟨true, by simpa [eq,bit,pow_two] using he.trans red.symm⟩

/-- Universally quantified class-two criterion. Here z records the central
commutator determined by b a b⁻¹ = a z. No finiteness hypothesis on the
ambient group is needed, only that z has finite order greater than one. -/
theorem cycle_sixteen_all_orders (a b z : G) (az : Commute a z) (ba : MulAut.conj b a=a*z)
    (bz : MulAut.conj b z=z) (nontrivial : 1<orderOf z) (H : SimpleGraph (G × Bool))
    (idEdge : ∀ g, H.Adj (g,false) (g,true)) (aEdge : ∀ g, H.Adj (g,false) (g*a,true))
    (bEdge : ∀ g, H.Adj (g,false) (g*b,true)) :
    ∃ (v : G × Bool) (w : H.Walk v v), w.IsCycle ∧ w.length=16 := by
  by_cases large : 4≤orderOf z
  · exact cycle_sixteen a b z az ba bz large H idEdge aEdge bEdge
  by_cases three : orderOf z=3
  · exact cycle_sixteen_order_three a b z az ba bz three H idEdge aEdge bEdge
  have two : orderOf z=2 := by omega
  by_cases aw : ∀ e : ℤ, a^(2:ℤ) ≠ z^e
  · exact cycle_sixteen_order_two_wide a b z az ba bz two aw H idEdge aEdge bEdge
  by_cases bw : ∀ e : ℤ, b^(2:ℤ) ≠ z^e
  · have bcomm : Commute b z := mul_inv_eq_iff_eq_mul.mp bz
    have rel : b*a=a*b*z := (mul_inv_eq_iff_eq_mul.mp ba).trans ((bcomm.symm).right_comm a)
    have ab : MulAut.conj a b=b*z⁻¹ := by
      apply mul_inv_eq_iff_eq_mul.mpr
      exact (eq_mul_inv_iff_mul_eq.mpr rel.symm).trans (az.inv_right.right_comm b)
    have ax : MulAut.conj a z⁻¹=z⁻¹ := mul_inv_eq_iff_eq_mul.mpr az.inv_right.eq
    exact cycle_sixteen_order_two_wide b a z⁻¹ bcomm.inv_right ab ax (by simpa using two)
      (fun e h => bw (-e) (by simpa [zpow_neg] using h)) H idEdge bEdge aEdge
  push Not at aw bw
  obtain ⟨pa,ha⟩ := reduced_square a z two aw
  obtain ⟨pb,hb⟩ := reduced_square b z two bw
  exact narrow_cycle a b z az ba bz two pa pb ha hb H idEdge aEdge bEdge

#print axioms cycle_sixteen_all_orders

/-- The group-labeled bipartite graph on shifts 1,a,b, using right multiplication. -/
def haar (a b : G) : SimpleGraph (G × Bool) := SimpleGraph.fromRel fun x y =>
  x.2=false ∧ y.2=true ∧ (y.1=x.1 ∨ y.1=x.1*a ∨ y.1=x.1*b)

private theorem haar_edge (a b x y : G) (h : y=x ∨ y=x*a ∨ y=x*b) :
    (haar a b).Adj (x,false) (y,true) := by
  exact ⟨by simp, Or.inl ⟨rfl,rfl,h⟩⟩

/-- A closed theorem on the explicit graph. The two assumptions say the
nontrivial commutator `a⁻¹ * b * a * b⁻¹` commutes with both generators.
This covers every nonabelian finite class-two group on the chosen generators. -/
theorem haar_cycle_sixteen [Finite G] (a b : G)
    (noncommuting : ¬ Commute a b)
    (central_a : Commute a (a⁻¹*b*a*b⁻¹))
    (central_b : Commute b (a⁻¹*b*a*b⁻¹)) :
    ∃ (v : G × Bool) (w : (haar a b).Walk v v), w.IsCycle ∧ w.length=16 := by
  let z := a⁻¹*b*a*b⁻¹
  have ba : MulAut.conj b a = a*z := by simp [z,MulAut.conj_apply,mul_assoc]
  have bz : MulAut.conj b z=z := mul_inv_eq_iff_eq_mul.mpr central_b.eq
  have nz : z ≠ 1 := by
    intro eq
    have h : b*a=a*b := mul_inv_eq_iff_eq_mul.mp (by simpa [eq] using ba)
    exact noncommuting h.symm
  have size : 1<orderOf z := by
    have hp := orderOf_pos z
    have hn := mt orderOf_eq_one_iff.mp nz
    omega
  exact cycle_sixteen_all_orders a b z central_a ba bz size (haar a b)
    (fun g => haar_edge a b _ _ (Or.inl rfl))
    (fun g => haar_edge a b _ _ (Or.inr (Or.inl rfl)))
    (fun g => haar_edge a b _ _ (Or.inr (Or.inr rfl)))

#print axioms haar_cycle_sixteen

end ClassTwoGraph
