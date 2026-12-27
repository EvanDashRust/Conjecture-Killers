import VivianLinkedModule
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Two-edge-connected hosts have at least two actual outgoing edges
from every nonempty proper vertex set. -/
theorem two_edge_connected_cut_ge_two (G : SimpleGraph V)
    (hG : G.IsEdgeConnected 2) (C : Finset V)
    (hne : C.Nonempty) (hproper : C.card<Fintype.card V) :
    2≤(orientedCut G C).card := by
  classical
  by_contra h
  have hlt : (orientedCut G C).card<2 := by omega
  let E := (orientedCut G C).image (fun p=>Sym2.mk p.1 p.2)
  have hE : E.card<2 := lt_of_le_of_lt Finset.card_image_le hlt
  have henc : (↑E:Set (Sym2 V)).encard<2 := by rw [Set.encard_coe_eq_coe_finsetCard];exact_mod_cast hE
  obtain ⟨a,ha⟩ := hne
  obtain ⟨b,_,hb⟩ := Finset.exists_mem_notMem_of_card_lt_card (s:=C) (t:=Finset.univ)
    (by simpa using hproper)
  obtain ⟨p⟩ := hG a b henc
  have hclosed : ∀{u v},(G.deleteEdges (↑E:Set (Sym2 V))).Adj u v→u∈C→v∈C := by
    intro u v huv hu
    by_contra hv
    have hg := (SimpleGraph.deleteEdges_adj.mp huv).1
    have hx : Sym2.mk u v∈E := Finset.mem_image.mpr ⟨(u,v),mem_orientedCut.mpr ⟨hu,hv,hg⟩,rfl⟩
    exact (SimpleGraph.deleteEdges_adj.mp huv).2 hx
  have hw : ∀{u v} (q : (G.deleteEdges (↑E:Set (Sym2 V))).Walk u v),u∈C→v∈C := by
    intro u v q
    induction q with
    | nil => exact id
    | cons he p ih => exact fun hu=>ih (hclosed he hu)
  exact hb (hw p ha)

theorem no_low_shore_two_edge_connected (G : SimpleGraph V) (W : Finset V)
    (hG : G.IsEdgeConnected 2) (hW : 5354<W.card) :
    ∀C,SmallShore G W C→2≤(orientedCut G C).card := by
  intro C hc
  have hsize := smallShore_card_ge_three G hc
  have hCW := Finset.card_le_card hc.1
  have hWuniv := Finset.card_le_univ W
  exact two_edge_connected_cut_ge_two G hG C (Finset.card_pos.mp (by omega))
    (by have := hc.2.1;omega)

/-- Uniform eventual supply of a polynomial-logarithmic bank of entirely
physically disjoint linked modules using disjoint reservoir allocations.
No hypothesis on the module path-difference sets is made here. -/
theorem eventually_linked_module_bank (r₀ radius r : Nat)
    (hr₀ : 4*5354≤r₀) (hr : 5354≤radius) (hrbig : s₀+radius+1≤r) :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V), N≤W.card → MinimalCore G W →
      (∀v,G.degree v=3)→G.IsEdgeConnected 2→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k)) →
      ∃ (RS : ReservoirSystem G W) (P : Fin ((L W.card)^20)→LinkedModule G W RS),
        (∀ a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
        (∀a (i : Fin (P a).ports),((P a).resIdx i).val/4=a.val ∧
           ((P a).resIdx i).val<4*(L W.card)^20) := by
  obtain ⟨N₁,hN₁⟩ := eventually_clean_eligible_population r₀ r hr₀
  obtain ⟨N₂,hN₂⟩ := Filter.eventually_atTop.mp eventually_piece_budget
  refine ⟨max 5355 (max N₁ N₂),?_⟩
  intro T _ _ G W hn hW hcubic hG hNo
  have hn1 : N₁≤W.card := (le_max_left _ _).trans ((le_max_right _ _).trans hn)
  have hn2 : N₂≤W.card := (le_max_right _ _).trans ((le_max_right _ _).trans hn)
  have hn3 : 5354<W.card := by have := (le_max_left 5355 (max N₁ N₂)).trans hn;omega
  obtain ⟨hOk,hpop⟩ := hN₁ G W hn1 hW hcubic hNo
  have hBudget := hN₂ W.card hn2
  obtain ⟨RS⟩ := exists_reservoirSystem G hW hOk
  have hres_ok := hOk.res_count_ok
  let cap := (L W.card)^20
  have hcap : cap=(L W.card)^20 := rfl
  let pieceTgt : ∀ k<cap,Fin 4→Fin (tRes W.card) :=
    fun k hk j=>⟨4*k+j.val,by omega⟩
  have hbuild_all : ∀ m≤cap,
    ∃ P : Fin m→LinkedModule G W RS,
      (∀ a b,a≠b→Disjoint (P a).thin (P b).thin) ∧
      (∀ a (i : Fin (P a).ports),((P a).resIdx i).val/4=a.val ∧ ((P a).resIdx i).val<4*cap) := by
    intro m
    induction m with
    | zero => exact fun _=>⟨fun a=>Fin.elim0 a,fun a=>Fin.elim0 a,fun a=>Fin.elim0 a⟩
    | succ k ih =>
      intro hk
      obtain ⟨P,hdisj,hres⟩ := ih (by omega)
      let Xk := Finset.univ.biUnion (fun a : Fin k=>(P a).thin)
      have hX : Xk.card≤k*D W.card := by
        calc Xk.card ≤ ∑a : Fin k,(P a).thin.card := Finset.card_biUnion_le
          _ ≤ ∑_a : Fin k,D W.card := Finset.sum_le_sum (fun a _=>(P a).thin_size)
          _ = k*D W.card := by simp
      have hXbound : (Xk.card:ℝ)≤(L W.card:ℝ)^40 := by
        have h1 := hX.trans (Nat.mul_le_mul_right _ (show k≤cap by omega))
        have h2 : cap*D W.card≤(L W.card)^40 := by
          unfold cap D
          rw [←pow_add]
          exact Nat.pow_le_pow_right (by have := hOk.L_ge;omega) (by decide)
        exact_mod_cast h1.trans h2
      let tgt := pieceTgt k (by omega)
      have htgt : Function.Injective tgt := by
        intro i j hij
        apply Fin.ext
        have := congrArg Fin.val hij
        simp [tgt,pieceTgt] at this
        omega
      obtain ⟨Q,hQX,hQres⟩ := fresh_linked_module G hW hOk hcubic
        (no_low_shore_two_edge_connected G W hG hn3) hBudget RS hXbound radius hr r hrbig hpop tgt htgt
      let P' : Fin (k+1)→LinkedModule G W RS :=
        fun a=>if h : a.val<k then P ⟨a.val,h⟩ else Q
      refine ⟨P',?_,?_⟩
      · intro a b hab
        by_cases ha : a.val<k <;> by_cases hb : b.val<k
        · simp only [P',ha,hb,↓reduceDIte]
          exact hdisj ⟨a.val,ha⟩ ⟨b.val,hb⟩ (fun h=>hab (Fin.ext (by simpa using congrArg Fin.val h)))
        · simp only [P',ha,hb,↓reduceDIte]
          exact (Disjoint.mono_right (Finset.subset_biUnion_of_mem (fun x : Fin k=>(P x).thin)
            (Finset.mem_univ (⟨a.val,ha⟩ : Fin k))) hQX).symm
        · simp only [P',ha,hb,↓reduceDIte]
          exact Disjoint.mono_right (Finset.subset_biUnion_of_mem (fun x : Fin k=>(P x).thin)
            (Finset.mem_univ (⟨b.val,hb⟩ : Fin k))) hQX
        · exact (hab (Fin.ext (by omega))).elim
      · intro a i
        by_cases ha : a.val<k
        · have hPa : P' a=P ⟨a.val,ha⟩ := by simp [P',ha]
          revert i
          rw [hPa]
          exact hres ⟨a.val,ha⟩
        · have hPa : P' a=Q := by simp [P',ha]
          revert i
          rw [hPa]
          intro i
          obtain ⟨j,hj⟩ := hQres i
          have heq : a.val=k := by omega
          have hv : (Q.resIdx i).val=4*k+j.val := by rw [hj]
          rw [hv,heq]
          exact ⟨by omega,by omega⟩
  exact ⟨RS,hbuild_all cap le_rfl⟩

#print axioms two_edge_connected_cut_ge_two
#print axioms eventually_linked_module_bank
end VivianPortFlow
