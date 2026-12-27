import Mathlib.Combinatorics.SimpleGraph.Finite
import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected
import VivianCrossing264
namespace Vivian265
open SimpleGraph
open scoped Classical
set_option maxHeartbeats 3000000
variable {V : Type*} {G : SimpleGraph V}

def Kept (C : Set V) (x y a : V) : Prop := a∈C ∨ a=x ∨ a=y

def Boundary (G : SimpleGraph V) (C : Set V) (x y : V) : Prop :=
  ∀a∈C,∀b,G.Adj a b→Kept C x y b

def cap (G : SimpleGraph V) (C : Set V) (x y : V) : SimpleGraph V where
  Adj a b := a≠b ∧ ((G.Adj a b ∧ Kept C x y a ∧ Kept C x y b) ∨
    (a=x ∧ b=y) ∨ (a=y ∧ b=x))
  symm := ⟨by
    intro a b h
    rcases h with ⟨hne,⟨hab,ha,hb⟩|⟨ha,hb⟩|⟨ha,hb⟩⟩
    · exact ⟨hne.symm,Or.inl ⟨hab.symm,hb,ha⟩⟩
    · exact ⟨hne.symm,Or.inr (Or.inr ⟨hb,ha⟩)⟩
    · exact ⟨hne.symm,Or.inr (Or.inl ⟨hb,ha⟩)⟩⟩
  loopless := ⟨by intro a h;exact h.1 rfl⟩

def avoid (G : SimpleGraph V) (z : V) : SimpleGraph V where
  Adj a b := G.Adj a b ∧ a≠z ∧ b≠z
  symm := ⟨fun _ _ h => ⟨h.1.symm,h.2.2,h.2.1⟩⟩
  loopless := ⟨fun _ h => G.ne_of_adj h.1 rfl⟩

def OneDeletionRoutes (G : SimpleGraph V) : Prop :=
  ∀z a b : V,a≠z→b≠z→(avoid G z).Reachable a b

lemma cap_old {C : Set V} {x y a b : V} (h : G.Adj a b)
    (ha : Kept C x y a) (hb : Kept C x y b) : (cap G C x y).Adj a b :=
  ⟨h.ne,Or.inl ⟨h,ha,hb⟩⟩

lemma cap_poles {C : Set V} {x y : V} (h : x≠y) : (cap G C x y).Adj x y :=
  ⟨h,Or.inr (Or.inl ⟨rfl,rfl⟩)⟩

/-- A physical walk from the shore to a surviving pole can be truncated
at its first pole; it does not need any assumption about the rest of the graph. -/
theorem first_pole {C : Set V} {x y z a b : V}
    (hbnd : Boundary G C x y) (p : (avoid G z).Walk a b)
    (ha : Kept C x y a) (haz : a≠z) (hb : b=x∨b=y) :
    ∃q : V, (q=x∨q=y) ∧ q≠z ∧ (avoid (cap G C x y) z).Reachable a q := by
  induction p with
  | nil => exact ⟨_,hb,haz,SimpleGraph.Reachable.refl _⟩
  | @cons a c b e p ih =>
    rcases ha with hC | hax | hay
    · have hc := hbnd a hC c e.1
      obtain ⟨q,hq,hqz,hr⟩ := ih hc e.2.2 hb
      have hac : (avoid (cap G C x y) z).Adj a c :=
        ⟨cap_old e.1 (Or.inl hC) hc,haz,e.2.2⟩
      exact ⟨q,hq,hqz,hac.reachable.trans hr⟩
    · exact ⟨a,Or.inl hax,haz,SimpleGraph.Reachable.refl _⟩
    · exact ⟨a,Or.inr hay,haz,SimpleGraph.Reachable.refl _⟩

/-- Actual one-vertex deletion connectivity of the cap, on retained vertices.
The virtual edge is used only when both poles survive. -/
theorem cap_connected_after_delete {C : Set V} {x y z a b : V}
    (hG : OneDeletionRoutes G) (hxy : x≠y) (hbd : Boundary G C x y)
    (ha : Kept C x y a) (hb : Kept C x y b) (haz : a≠z) (hbz : b≠z) :
    (avoid (cap G C x y) z).Reachable a b := by
  have hex : ∃t : V,(t=x∨t=y)∧t≠z := by
    by_cases hx : x=z
    · exact ⟨y,Or.inr rfl,fun hy=>hxy (hx.trans hy.symm)⟩
    · exact ⟨x,Or.inl rfl,hx⟩
  obtain ⟨t,ht,htz⟩ := hex
  obtain ⟨p⟩ := hG z a t haz htz
  obtain ⟨r⟩ := hG z b t hbz htz
  obtain ⟨q,hq,hqz,haq⟩ := first_pole hbd p ha haz ht
  obtain ⟨s,hs,hsz,hbs⟩ := first_pole hbd r hb hbz ht
  have hrs : (avoid (cap G C x y) z).Reachable q s := by
    rcases hq with hq|hq <;> rcases hs with hs|hs <;> subst q <;> subst s
    · exact SimpleGraph.Reachable.refl _
    · exact (show (avoid (cap G C x y) z).Adj x y from ⟨cap_poles hxy,hqz,hsz⟩).reachable
    · exact (show (avoid (cap G C x y) z).Adj x y from ⟨cap_poles hxy,hsz,hqz⟩).reachable.symm
    · exact SimpleGraph.Reachable.refl _
  exact haq.trans (hrs.trans hbs.symm)

/-- Interior adjacency is unchanged, not merely bounded from below. -/
theorem cap_interior_adj {C : Set V} {x y a b : V}
    (hbd : Boundary G C x y) (ha : a∈C) (hax : a≠x) (hay : a≠y) :
    (cap G C x y).Adj a b ↔ G.Adj a b := by
  constructor
  · rintro ⟨_,⟨h,_,_⟩|⟨h,_⟩|⟨h,_⟩⟩
    · exact h
    · exact (hax h).elim
    · exact (hay h).elim
  · intro h
    exact cap_old h (Or.inl ha) (hbd a ha b h)


open scoped Sym2

lemma cap_adj_kept {C : Set V} {x y a b : V} (h : (cap G C x y).Adj a b) :
    Kept C x y a ∧ Kept C x y b := by
  rcases h with ⟨_,⟨_,ha,hb⟩|⟨ha,hb⟩|⟨ha,hb⟩⟩
  · exact ⟨ha,hb⟩
  · exact ⟨Or.inr (Or.inl ha),Or.inr (Or.inr hb)⟩
  · exact ⟨Or.inr (Or.inr ha),Or.inr (Or.inl hb)⟩

lemma cap_support {C : Set V} {x y a b : V} (p : (cap G C x y).Walk a b)
    (ha : Kept C x y a) : ∀w∈p.support,Kept C x y w := by
  induction p with
  | nil => simpa
  | @cons a c b e p ih =>
    intro w hw
    simp only [Walk.support_cons,List.mem_cons] at hw
    rcases hw with rfl|hw
    · exact ha
    · exact ih (cap_adj_kept e).2 w hw

lemma avoid_le (z : V) : avoid G z ≤ G := fun _ _ h => h.1

lemma avoid_support {z a b : V} (p : (avoid G z).Walk a b) (ha : a≠z) :
    ∀w∈p.support,w≠z := by
  induction p with
  | nil => simpa
  | @cons a c b e p ih =>
    intro w hw
    simp only [Walk.support_cons,List.mem_cons] at hw
    rcases hw with rfl|hw
    · exact ha
    · exact ih e.2.2 w hw

/-- Deletion connectivity is witnessed by actual simple cap paths. -/
theorem cap_physical_paths {C : Set V} {x y z a b : V}
    (hG : OneDeletionRoutes G) (hxy : x≠y) (hbd : Boundary G C x y)
    (ha : Kept C x y a) (hb : Kept C x y b) (haz : a≠z) (hbz : b≠z) :
    ∃p : (cap G C x y).Walk a b,p.IsPath∧
      (∀w∈p.support,Kept C x y w∧w≠z) := by
  obtain ⟨p,hp⟩ := (cap_connected_after_delete hG hxy hbd ha hb haz hbz).exists_isPath
  let P := p.mapLe (avoid_le z)
  have hP : P.IsPath := (Walk.isPath_mapLe (avoid_le z)).mpr hp
  refine ⟨P,hP,?_⟩
  intro w hw
  have hw' : w∈p.support := by simpa only [P,Walk.support_mapLe_eq_support] using hw
  exact ⟨cap_support P ha w hw,avoid_support p haz w hw'⟩

/-- A simple root path of length at least two cannot traverse the root edge. -/
theorem root_edge_absent {x y : V} (hxy : x≠y) (p : G.Walk x y)
    (hp : p.IsPath) (hl : 2≤p.length) : s(x,y)∉p.edges := by
  cases p with
  | nil => simp at hl
  | @cons x c y e p =>
    have h := (Walk.cons_isPath_iff e p).mp hp
    intro he
    simp only [Walk.edges_cons,List.mem_cons] at he
    rcases he with he|he
    · rcases Sym2.eq_iff.mp he with ⟨_,hc⟩|⟨_,hyx⟩
      · subst c
        have hn := Walk.isPath_iff_nil.mp h.1
        have hlen : p.length=0 := by cases p <;> simp_all
        simp [Walk.length_cons,hlen] at hl
      · exact hxy hyx.symm
    · exact h.2 (Walk.mem_support_of_mem_edges he (by simp))

/-- A cap root path other than the direct virtual edge lifts unchanged
to a physical path in the preceding graph. -/
theorem cap_path_transfer {C : Set V} {x y : V} (hxy : x≠y)
    (p : (cap G C x y).Walk x y) (hp : p.IsPath) (hl : 2≤p.length) :
    ∃q : G.Walk x y,q.IsPath∧q.support=p.support∧q.length=p.length := by
  have h : ∀e∈p.edges,e∈G.edgeSet := by
    intro e he
    induction e using Sym2.ind with
    | mk a b =>
      have hab := p.adj_of_mem_edges he
      rcases hab with ⟨_,⟨hab,_,_⟩|⟨ha,hb⟩|⟨ha,hb⟩⟩
      · exact hab
      · subst a;subst b;exact (root_edge_absent hxy p hp hl he).elim
      · subst a;subst b
        have he' : s(x,y)∈p.edges := by simpa [Sym2.eq_swap] using he
        exact (root_edge_absent hxy p hp hl he').elim
  let q := p.transfer G h
  have hq : q.support=p.support := p.support_transfer h
  exact ⟨q,by rw [Walk.isPath_def,hq];exact hp.support_nodup,hq,p.length_transfer h⟩

/-- No approach can enter a closed shore before its final pole if its
other pole is avoided and its final pole occurs only at the end. -/
theorem approach_misses_shore {C : Set V} {x y a b : V} (hbd : Boundary G C x y)
    (_hx : x∉C) (_hy : y∉C) (p : G.Walk a b) (hp : p.IsPath)
    (ha : a∉C) (hb : b=x∨b=y)
    (hNo : ∀w∈p.support,w≠b→w≠x∧w≠y) : ∀w∈p.support,w∉C := by
  induction p with
  | nil => simpa
  | @cons a c b e p ih =>
    have h := (Walk.cons_isPath_iff e p).mp hp
    have hab : a≠b := fun he=>h.2 (he.symm ▸ p.end_mem_support)
    have haPole := hNo a (by simp) hab
    have hc : c∉C := by
      intro hc
      rcases hbd c hc a e.symm with ha'|ha'|ha'
      · exact ha ha'
      · exact haPole.1 ha'
      · exact haPole.2 ha'
    intro w hw
    simp only [Walk.support_cons,List.mem_cons] at hw
    rcases hw with rfl|hw
    · exact ha
    · exact ih h.1 hc hb (fun w hw hwne=>hNo w (by simp [hw]) hwne) w hw


open Vivian264

/-- The external approach witnesses supplied by the disjoint-link lemma
are automatically private to the new cap, by the boundary condition. -/
theorem cap_private_approaches {C : Set V} {x y s t : V}
    (hbd : Boundary G C x y) (hx : x∉C) (hy : y∉C)
    (hs : s∉C) (ht : t∉C)
    (L : G.Walk s x) (R : G.Walk t y)
    (hL : L.IsPath) (hR : R.IsPath) (hLR : Apart L R) :
    (∀w∈L.support,w∉C)∧(∀w∈R.support,w∉C) := by
  constructor
  · apply approach_misses_shore hbd hx hy L hL hs (Or.inl rfl)
    intro w hw hne
    exact ⟨hne,fun he=>hLR w hw (he.symm ▸ R.end_mem_support)⟩
  · apply approach_misses_shore hbd hx hy R hR ht (Or.inr rfl)
    intro w hw hne
    exact ⟨fun he=>hLR w (he.symm ▸ L.end_mem_support) hw,hne⟩

def weightLength {u v : V} {H : SimpleGraph V} (W : Sym2 V→Nat) (p : H.Walk u v) : Nat :=
  (p.edges.map W).sum

lemma weightLength_append {u v w : V} (W : Sym2 V→Nat) (p : G.Walk u v) (q : G.Walk v w) :
    weightLength W (p.append q)=weightLength W p+weightLength W q := by
  simp [weightLength,Walk.edges_append]

lemma weightLength_reverse {u v : V} (W : Sym2 V→Nat) (p : G.Walk u v) :
    weightLength W p.reverse=weightLength W p := by
  simp [weightLength,Walk.edges_reverse]

/-- Cap replacement preserves weighted path lengths up to one fixed additive
cost. The weights are physical strand lengths and the virtual edge is excluded. -/
theorem cap_extend_weighted {C : Set V} {x y s t : V}
    (hxy : x≠y) (hbd : Boundary G C x y) (hx : x∉C) (hy : y∉C)
    (hs : s∉C) (ht : t∉C)
    (L : G.Walk s x) (R : G.Walk t y)
    (hL : L.IsPath) (hR : R.IsPath) (hLR : Apart L R)
    (W : Sym2 V→Nat)
    (p : (cap G C x y).Walk x y) (hp : p.IsPath) (hl : 2≤p.length) :
    ∃q : G.Walk s t,q.IsPath∧2≤q.length∧
      weightLength W q=weightLength W p+(weightLength W L+weightLength W R) := by
  obtain ⟨hLC,hRC⟩ := cap_private_approaches hbd hx hy hs ht L R hL hR hLR
  obtain ⟨P,hP,hPs,hPl⟩ := cap_path_transfer hxy p hp hl
  have hPe : P.edges=p.edges := by rw [Walk.edges_eq_zipWith_support,Walk.edges_eq_zipWith_support,hPs]
  have hLP : MeetAt L P x := by
    intro w hw hwp
    rw [hPs] at hwp
    rcases cap_support p (Or.inr (Or.inl rfl)) w hwp with hc|he|he
    · exact (hLC w hw hc).elim
    · exact he
    · exact (hLR w hw (he.symm ▸ R.end_mem_support)).elim
  have hPR : MeetAt P R y := by
    intro w hwp hw
    rw [hPs] at hwp
    rcases cap_support p (Or.inr (Or.inl rfl)) w hwp with hc|he|he
    · exact (hRC w hw hc).elim
    · exact (hLR w (he.symm ▸ L.end_mem_support) hw).elim
    · exact he
  refine ⟨(L.append P).append R.reverse,path3 L P R.reverse hL hP hR.reverse hLP hPR.rev_right hLR.rev_right,?_,?_⟩
  · simp only [Walk.length_append,Walk.length_reverse,hPl];omega
  · rw [weightLength_append,weightLength_append,weightLength_reverse]
    have hw : weightLength W P=weightLength W p := by simp [weightLength,hPe]
    rw [hw]
    omega

def WeightedRigid (G : SimpleGraph V) (s t : V) (W : Sym2 V→Nat) (m : Nat) : Prop :=
  ∀p q : G.Walk s t,p.IsPath→q.IsPath→2≤p.length→2≤q.length→weightLength W p≡weightLength W q [MOD m]

/-- The cap's nonvirtual root paths inherit the original pair's residue class. -/
theorem cap_inherits_rigidity {C : Set V} {x y s t : V}
    (hxy : x≠y) (hbd : Boundary G C x y) (hx : x∉C) (hy : y∉C)
    (hs : s∉C) (ht : t∉C)
    (L : G.Walk s x) (R : G.Walk t y)
    (hL : L.IsPath) (hR : R.IsPath) (hLR : Apart L R)
    (W : Sym2 V→Nat) (m : Nat) (hRigid : WeightedRigid G s t W m)
    (p q : (cap G C x y).Walk x y) (hp : p.IsPath) (hq : q.IsPath)
    (hlp : 2≤p.length) (hlq : 2≤q.length) :
    weightLength W p≡weightLength W q [MOD m] := by
  obtain ⟨P,hP,hPl,hlenP⟩ := cap_extend_weighted hxy hbd hx hy hs ht L R hL hR hLR W p hp hlp
  obtain ⟨Q,hQ,hQl,hlenQ⟩ := cap_extend_weighted hxy hbd hx hy hs ht L R hL hR hLR W q hq hlq
  have hm := hRigid P Q hP hQ hPl hQl
  rw [hlenP,hlenQ] at hm
  exact (Nat.ModEq.add_right_cancel' _ hm)


abbrev Carrier (C : Set V) (x y : V) : Set V := {a | Kept C x y a}

abbrev capCore (G : SimpleGraph V) (C : Set V) (x y : V) : SimpleGraph (Carrier C x y) :=
  (cap G C x y).induce (Carrier C x y)

/-- Connectivity after deleting a vertex in the genuine smaller vertex type. -/
theorem capCore_paths {C : Set V} {x y : V}
    (hG : OneDeletionRoutes G) (hxy : x≠y) (hbd : Boundary G C x y)
    (z a b : Carrier C x y) (haz : a≠z) (hbz : b≠z) :
    ∃p : (capCore G C x y).Walk a b,p.IsPath∧∀w∈p.support,w≠z := by
  have haz' : a.val≠z.val := fun he=>haz (Subtype.ext he)
  have hbz' : b.val≠z.val := fun he=>hbz (Subtype.ext he)
  obtain ⟨P,hP,hPs⟩ := cap_physical_paths hG hxy hbd a.property b.property haz' hbz'
  let P' := P.induce (Carrier C x y) (fun w hw=>(hPs w hw).1)
  have hP' : P'.IsPath := Walk.isPath_induce.mpr hP
  refine ⟨P',hP',?_⟩
  intro w hw he
  subst w
  have hm : z.val∈P.support := by
    change z∈(P.induce (Carrier C x y) (fun w hw=>(hPs w hw).1)).support at hw
    rw [Walk.support_induce] at hw
    exact (List.mem_attachWith _ _).mp hw
  exact (hPs z.val hm).2 rfl

/-- A cap shore with any unretained site strictly decreases finite order. -/
theorem cap_order_decreases [Fintype V] {C : Set V} {x y : V}
    [Fintype (Carrier C x y)] (v : V) (hv : ¬Kept C x y v) :
    Fintype.card (Carrier C x y)<Fintype.card V :=
  Fintype.card_subtype_lt hv

/-- A retained nonroot keeps its full physical neighbor count on the
smaller carrier; the cap has no effect on its degree. -/
theorem capCore_interior_degree [Fintype V] [DecidableRel G.Adj] {C : Set V} {x y : V}
    [Fintype (Carrier C x y)] [DecidableRel (cap G C x y).Adj]

    (hbd : Boundary G C x y) (a : Carrier C x y) (ha : a.val∈C)
    (hax : a.val≠x) (hay : a.val≠y) :
    ((cap G C x y).induce (Carrier C x y)).degree a=G.degree a.val := by
  rw [←card_neighborSet_eq_degree,←card_neighborSet_eq_degree]
  apply Fintype.card_congr
  refine {
    toFun := fun b => ⟨b.val.val,(cap_interior_adj hbd ha hax hay).mp b.property⟩
    invFun := fun b => ⟨⟨b.val,hbd a.val ha b.val b.property⟩,(cap_interior_adj hbd ha hax hay).mpr b.property⟩
    left_inv := fun b => by apply Subtype.ext;apply Subtype.ext;rfl
    right_inv := fun b => by apply Subtype.ext;rfl
  }


def Survives (x y a : V) : Prop := a≠x∧a≠y

def doubleDelete (G : SimpleGraph V) (x y : V) : SimpleGraph V := avoid (avoid G x) y

lemma doubleDelete_adj {x y a b : V} (h : G.Adj a b) (ha : Survives x y a)
    (hb : Survives x y b) : (doubleDelete G x y).Adj a b :=
  ⟨⟨h,ha.1,hb.1⟩,ha.2,hb.2⟩

/-- If a deletion pair disconnects the graph, some whole component misses
both old roots, because the old virtual edge joins the surviving roots. -/
theorem root_free_shore {x y s t a b : V} (he : G.Adj s t)
    (ha : Survives x y a) (hb : Survives x y b)
    (hab : ¬(doubleDelete G x y).Reachable a b) :
    ∃C : Set V,(∃c,c∈C)∧x∉C∧y∉C∧s∉C∧t∉C∧Boundary G C x y∧
      (∃v,¬Kept C x y v) := by
  classical
  let D := doubleDelete G x y
  have hroots : ∀r r' : V,(r=s∨r=t)→(r'=s∨r'=t)→Survives x y r→Survives x y r'→D.Reachable r r' := by
    intro r r' hr hr' hsr hsr'
    rcases hr with rfl|rfl <;> rcases hr' with rfl|rfl
    · exact SimpleGraph.Reachable.refl _
    · exact (doubleDelete_adj he hsr hsr').reachable
    · exact (doubleDelete_adj he.symm hsr hsr').reachable
    · exact SimpleGraph.Reachable.refl _
  have hchoose : ∃u v : V,Survives x y u∧Survives x y v∧¬D.Reachable u v∧
      (∀r,(r=s∨r=t)→Survives x y r→¬D.Reachable u r) := by
    by_cases hh : ∃r,(r=s∨r=t)∧Survives x y r∧D.Reachable a r
    · obtain ⟨r,hr,hsr,har⟩ := hh
      refine ⟨b,a,hb,ha,fun h=>hab h.symm,?_⟩
      intro r' hr' hsr' hbr'
      exact hab (har.trans ((hroots r r' hr hr' hsr hsr').trans hbr'.symm))
    · exact ⟨a,b,ha,hb,hab,fun r hr hsr h=>hh ⟨r,hr,hsr,h⟩⟩
  obtain ⟨u,v,hu,hv,huv,hroot⟩ := hchoose
  let C : Set V := {w | Survives x y w ∧ D.Reachable u w}
  refine ⟨C,⟨u,hu,SimpleGraph.Reachable.refl _⟩,?_,?_,?_,?_,?_,?_⟩
  · intro h;exact h.1.1 rfl
  · intro h;exact h.1.2 rfl
  · intro h;exact hroot s (Or.inl rfl) h.1 h.2
  · intro h;exact hroot t (Or.inr rfl) h.1 h.2
  · intro w hw j hwj
    by_cases hjx : j=x
    · exact Or.inr (Or.inl hjx)
    by_cases hjy : j=y
    · exact Or.inr (Or.inr hjy)
    have hj : Survives x y j := ⟨hjx,hjy⟩
    exact Or.inl ⟨hj,hw.2.trans (doubleDelete_adj hwj hw.1 hj).reachable⟩
  · refine ⟨v,?_⟩
    rintro (h|h|h)
    · exact huv h.2
    · exact hv.1 h
    · exact hv.2 h


/-- Transfer an actual walk into the vertex-deletion graph. -/
theorem walkAvoid {z a b : V} (p : G.Walk a b) (h : ∀w∈p.support,w≠z) : (avoid G z).Reachable a b := by
  induction p with
  | nil => exact ⟨Walk.nil⟩
  | @cons a c b e p ih =>
    have ha := h a (by simp)
    have hp : ∀w∈p.support,w≠z := fun w hw => h w (by simp [hw])
    obtain ⟨q⟩ := ih hp
    exact ⟨Walk.cons ⟨e,ha,hp c p.start_mem_support⟩ q⟩

theorem capCore_oneDeletion {C : Set V} {x y : V}
    (hG : OneDeletionRoutes G) (hxy : x≠y) (hbd : Boundary G C x y) :
    OneDeletionRoutes (capCore G C x y) := by
  intro z a b haz hbz
  obtain ⟨p,_,hp⟩ := capCore_paths hG hxy hbd z a b haz hbz
  exact walkAvoid p hp

/-- Cap size is at least four whenever a genuine interior site has degree at least three. -/
theorem cap_order_lower [Fintype V] [DecidableRel G.Adj] {C : Set V} {x y : V}
    [Fintype (Carrier C x y)] [DecidableRel (cap G C x y).Adj]
    (hbd : Boundary G C x y) (a : Carrier C x y) (ha : a.val∈C)
    (hax : a.val≠x) (hay : a.val≠y) (hdeg : 3≤G.degree a.val) :
    4≤Fintype.card (Carrier C x y) := by
  have he := capCore_interior_degree hbd a ha hax hay
  have hlt := ((cap G C x y).induce (Carrier C x y)).degree_lt_card_verts a
  omega


/-- If the old and new roots share a site, the two disjoint links exist
without an appeal to Menger: keep that site and route after its deletion. -/
theorem common_root_links {s t y : V}
    (hG : OneDeletionRoutes G) (hst : s≠t) (hsy : s≠y) :
    ∃L : G.Walk s s,∃R : G.Walk t y,L.IsPath∧R.IsPath∧Apart L R := by
  obtain ⟨p,hp⟩ := (hG s t y hst.symm hsy.symm).exists_isPath
  let R := p.mapLe (avoid_le s)
  have hR : R.IsPath := (Walk.isPath_mapLe (avoid_le s)).mpr hp
  refine ⟨Walk.nil,R,Walk.IsPath.nil,hR,?_⟩
  intro w hw hwr
  have he : w=s := by simpa using hw
  subst w
  have hwp : s∈p.support := by simpa only [R,Walk.support_mapLe_eq_support] using hwr
  exact avoid_support p hst.symm s hwp rfl

/-- Disjoint links cannot traverse the old artificial edge between their
starting roots. This applies whether or not the edge is also physical. -/
theorem links_avoid_old_root_edge {s t x y : V} (L : G.Walk s x) (R : G.Walk t y)
    (hLR : Apart L R) : s(s,t)∉L.edges ∧ s(s,t)∉R.edges := by
  constructor
  · intro h
    exact hLR t (Walk.mem_support_of_mem_edges h (by simp)) R.start_mem_support
  · intro h
    exact hLR s L.start_mem_support (Walk.mem_support_of_mem_edges h (by simp))

/-- Single valid strict descent from old rooted graph, after a separating pair.
This theorem packages the root-free shore selection and all connectivity and
order consequences, independently of any weighted-route assumptions. -/
theorem cap_descent [Fintype V] [DecidableRel G.Adj] {s t x y a b : V}
    (he : G.Adj s t) (hG : OneDeletionRoutes G) (hxy : x≠y)
    (ha : Survives x y a) (hb : Survives x y b)
    (hab : ¬(doubleDelete G x y).Reachable a b) :
    ∃C : Set V,(∃c,c∈C)∧x∉C∧y∉C∧s∉C∧t∉C∧Boundary G C x y∧
      OneDeletionRoutes (capCore G C x y) ∧
      (Nat.card (Carrier C x y)<Nat.card V) := by
  classical
  obtain ⟨C,hC,hx,hy,hs,ht,hd,⟨v,hv⟩⟩ := root_free_shore he ha hb hab
  let _ : Fintype (Carrier C x y) := Fintype.ofFinite _
  refine ⟨C,hC,hx,hy,hs,ht,hd,capCore_oneDeletion hG hxy hd,?_⟩
  simpa only [Nat.card_eq_fintype_card] using cap_order_decreases v hv


/-- Exact positive gap preservation, not just modular rigidity:
any two nonvirtual cap routes whose physical lengths differ by d
give actual old-root routes with the same signed difference. -/
theorem cap_preserves_gap {C : Set V} {x y s t : V}
    (hxy : x≠y) (hbd : Boundary G C x y) (hx : x∉C) (hy : y∉C)
    (hs : s∉C) (ht : t∉C)
    (L : G.Walk s x) (R : G.Walk t y)
    (hL : L.IsPath) (hR : R.IsPath) (hLR : Apart L R)
    (W : Sym2 V→Nat)
    (p q : (cap G C x y).Walk x y) (hp : p.IsPath) (hq : q.IsPath)
    (hlp : 2≤p.length) (hlq : 2≤q.length) (d : Nat)
    (hgap : weightLength W p=weightLength W q+d) :
    ∃P Q : G.Walk s t,P.IsPath∧Q.IsPath∧2≤P.length∧2≤Q.length∧
      weightLength W P=weightLength W Q+d := by
  obtain ⟨P,hP,hPl,hlenP⟩ := cap_extend_weighted hxy hbd hx hy hs ht L R hL hR hLR W p hp hlp
  obtain ⟨Q,hQ,hQl,hlenQ⟩ := cap_extend_weighted hxy hbd hx hy hs ht L R hL hR hLR W q hq hlq
  exact ⟨P,Q,hP,hQ,hPl,hQl,by omega⟩


def leftPole (C : Set V) (x y : V) : Carrier C x y := ⟨x,Or.inr (Or.inl rfl)⟩
def rightPole (C : Set V) (x y : V) : Carrier C x y := ⟨y,Or.inr (Or.inr rfl)⟩

/-- The genuine smaller typed cap inherits nonvirtual weighted rigidity
from the old roots, with the edge weights pulled back by the inclusion. -/
theorem capCore_inherits_rigidity {C : Set V} {x y s t : V}
    (hxy : x≠y) (hbd : Boundary G C x y) (hx : x∉C) (hy : y∉C)
    (hs : s∉C) (ht : t∉C)
    (L : G.Walk s x) (R : G.Walk t y)
    (hL : L.IsPath) (hR : R.IsPath) (hLR : Apart L R)
    (W : Sym2 V→Nat) (m : Nat) (hRigid : WeightedRigid G s t W m) :
    WeightedRigid (capCore G C x y) (leftPole C x y) (rightPole C x y)
      (W ∘ Sym2.map Subtype.val) m := by
  intro p q hp hq hlp hlq
  let f := (SimpleGraph.Embedding.induce (Carrier C x y) (G:=cap G C x y)).toHom
  have hf : Function.Injective f := Subtype.val_injective
  let P : (cap G C x y).Walk x y := p.map f
  let Q : (cap G C x y).Walk x y := q.map f
  have hP : P.IsPath := (Walk.isPath_map_iff_of_injective (f:=f) hf).mpr hp
  have hQ : Q.IsPath := (Walk.isPath_map_iff_of_injective (f:=f) hf).mpr hq
  have hPl : 2≤P.length := by
    change 2≤(p.map f).length
    rw [Walk.length_map]
    exact hlp
  have hQl : 2≤Q.length := by
    change 2≤(q.map f).length
    rw [Walk.length_map]
    exact hlq
  have h := cap_inherits_rigidity hxy hbd hx hy hs ht L R hL hR hLR W m hRigid P Q hP hQ hPl hQl
  change (weightLength W (p.map f))≡(weightLength W (q.map f)) [MOD m] at h
  unfold weightLength at h ⊢
  rw [Walk.edges_map,Walk.edges_map,List.map_map,List.map_map] at h
  exact h


lemma weightedRigid_reverse {s t : V} {W : Sym2 V→Nat} {m : Nat}
    (h : WeightedRigid G s t W m) : WeightedRigid G t s W m := by
  intro p q hp hq hlp hlq
  have h' := h p.reverse q.reverse hp.reverse hq.reverse
    (by simpa only [Walk.length_reverse] using hlp)
    (by simpa only [Walk.length_reverse] using hlq)
  simpa only [weightLength_reverse] using h'

def TwoLinkProperty (G : SimpleGraph V) : Prop :=
  ∀s t x y : V,s≠t→x≠y→
    (∃L : G.Walk s x,∃R : G.Walk t y,L.IsPath∧R.IsPath∧Apart L R)∨
    (∃L : G.Walk t x,∃R : G.Walk s y,L.IsPath∧R.IsPath∧Apart L R)

/-- Complete one-step descent of the weighted rigid carrier, conditional only
on the standard size-two vertex-disjoint link property.  All other
conditions here concern the actual input graph and cut. -/
theorem weighted_cap_descent [Fintype V] {s t x y a b : V}
    (he : G.Adj s t) (hG : OneDeletionRoutes G) (hLinks : TwoLinkProperty G)
    (hxy : x≠y) (ha : Survives x y a) (hb : Survives x y b)
    (hab : ¬(doubleDelete G x y).Reachable a b)
    (W : Sym2 V→Nat) (m : Nat) (hRigid : WeightedRigid G s t W m) :
    ∃C : Set V,(∃c,c∈C)∧x∉C∧y∉C∧s∉C∧t∉C∧Boundary G C x y∧
      OneDeletionRoutes (capCore G C x y) ∧
      Nat.card (Carrier C x y)<Nat.card V ∧
      WeightedRigid (capCore G C x y) (leftPole C x y) (rightPole C x y)
        (W ∘ Sym2.map Subtype.val) m := by
  obtain ⟨C,hC,hx,hy,hs,ht,hbd,hconn,hcard⟩ := cap_descent he hG hxy ha hb hab
  refine ⟨C,hC,hx,hy,hs,ht,hbd,hconn,hcard,?_⟩
  rcases hLinks s t x y he.ne hxy with h|h
  · obtain ⟨L,R,hL,hR,hLR⟩ := h
    exact capCore_inherits_rigidity hxy hbd hx hy hs ht L R hL hR hLR W m hRigid
  · obtain ⟨L,R,hL,hR,hLR⟩ := h
    exact capCore_inherits_rigidity hxy hbd hx hy ht hs L R hL hR hLR W m (weightedRigid_reverse hRigid)


/-- The new poles are genuinely distinct and joined by the virtual edge. -/
theorem capCore_root_edge {C : Set V} {x y : V} (hxy : x≠y) :
    (capCore G C x y).Adj (leftPole C x y) (rightPole C x y) :=
  cap_poles hxy

/-- Every new nonroot was an old nonroot when the selected component
misses the two previous roots, so the degree-three invariant survives. -/
theorem capCore_nonroot_minDegree [Fintype V] [DecidableRel G.Adj]
    {C : Set V} {x y s t : V} [Fintype (Carrier C x y)] [DecidableRel (cap G C x y).Adj]
    (hbd : Boundary G C x y) (hs : s∉C) (ht : t∉C)
    (hdeg : ∀v : V,v≠s→v≠t→3≤G.degree v) :
    ∀v : Carrier C x y,v≠leftPole C x y→v≠rightPole C x y→
      3≤((cap G C x y).induce (Carrier C x y)).degree v := by
  intro v hvx hvy
  have hnx : v.val≠x := fun h=>hvx (Subtype.ext h)
  have hny : v.val≠y := fun h=>hvy (Subtype.ext h)
  have hv : v.val∈C := by
    rcases v.property with hc|he|he
    · exact hc
    · exact (hnx he).elim
    · exact (hny he).elim
  rw [capCore_interior_degree hbd v hv hnx hny]
  exact hdeg v.val (fun h=>hs (h ▸ hv)) (fun h=>ht (h ▸ hv))

end Vivian265
