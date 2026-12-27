import VivianApexFan
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Two actual complementary cycle arcs between ordered contacts;
their physical lengths reflect the exact cyclic positions. -/
theorem ordered_cycle_arcs (G : SimpleGraph V) {v x y : V} (c : G.Walk v v)
    (hc : c.IsCycle) (hx : x∈c.support) (hy : y∈c.support)
    (hxy : c.support.idxOf x<c.support.idxOf y) :
    ∃ p q : G.Walk x y,p.IsPath∧q.IsPath∧
      p.length=c.support.idxOf y-c.support.idxOf x ∧
      p.length+q.length=c.length ∧
      (∀w∈p.support,w∈c.support)∧(∀w∈q.support,w∈c.support) := by
  let i := c.support.idxOf x
  let j := c.support.idxOf y
  have hij : i<j := hxy
  have hne : x≠y := by intro he;subst y;omega
  have hj : j<c.length := by
    have h := c.length_takeUntil_lt_length hy
    by_cases hY : y=v
    · subst y
      have hzero : c.support.idxOf v=0 := by
        have hlen := c.length_takeUntil c.start_mem_support
        rw [SimpleGraph.Walk.takeUntil_first] at hlen
        simp at hlen
        exact hlen.symm
      change j=0 at hzero
      omega
    · simpa only [SimpleGraph.Walk.length_takeUntil] using h hY
  let r := c.rotate x hx
  have hr : r.IsCycle := hc.rotate hx
  have hry : y∈r.support := (c.mem_support_rotate_iff x hx).mpr hy
  have hrlen : r.length=c.length := c.length_rotate _ _
  have hpos : (r.takeUntil y hry).length=j-i := by
    have hget : r.getVert (j-i)=y := by
      unfold r SimpleGraph.Walk.rotate
      rw [SimpleGraph.Walk.getVert_append,SimpleGraph.Walk.length_dropUntil]
      change (if j-i<c.length-i then (c.dropUntil x hx).getVert (j-i)
        else (c.takeUntil x hx).getVert (j-i-(c.length-i)))=y
      rw [if_pos (by omega),SimpleGraph.Walk.dropUntil_eq_drop,SimpleGraph.Walk.getVert_copy,
        SimpleGraph.Walk.drop_getVert]
      change c.getVert (i+(j-i))=y
      rw [Nat.add_sub_of_le (by omega : i≤j)]
      exact c.getVert_support_idxOf hy
    have htake := r.length_takeUntil_lt_length hry hne.symm
    exact hr.getVert_injOn' (show (r.takeUntil y hry).length<r.length from htake)
      (show j-i<r.length by omega) ((r.getVert_length_takeUntil hry).trans hget.symm)
  let p := r.takeUntil y hry
  let q := (r.dropUntil y hry).reverse
  have hq : (r.dropUntil y hry).IsPath := SimpleGraph.Walk.IsCycle.isPath_of_append_right (p:=r.takeUntil y hry)
    (SimpleGraph.Walk.not_nil_of_ne hne) (by rwa [SimpleGraph.Walk.take_spec])
  refine ⟨p,q,hr.isPath_takeUntil hry,hq.reverse,hpos,?_,?_,?_⟩
  · have hsum := congrArg SimpleGraph.Walk.length (r.take_spec hry)
    rw [SimpleGraph.Walk.length_append] at hsum
    simpa [p,q,hrlen] using hsum
  · intro w hw
    exact (c.mem_support_rotate_iff x hx).mp (r.support_takeUntil_subset_support hry hw)
  · intro w hw
    rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hw
    exact (c.mem_support_rotate_iff x hx).mp (r.support_dropUntil_subset_support hry hw)

lemma simple_path_length_lt_set_card (G : SimpleGraph V) (C : Finset V) {u v : V}
    (p : G.Walk u v) (hp : p.IsPath) (hsub : ∀w∈p.support,w∈C) : p.length<C.card := by
  have hc : p.support.toFinset.card≤C.card := Finset.card_le_card (fun w hw=>hsub w (List.mem_toFinset.mp hw))
  rw [List.toFinset_card_of_nodup hp.support_nodup,SimpleGraph.Walk.length_support] at hc
  omega

/-- Any two simple, supported paths of one port pair give a signed
difference divisible by the actual finite menu gcd. -/
theorem LinkedModule.menu_gcd_dvd_path_difference {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS)
    (i j : Fin P.ports) (hij : i≠j)
    (p q : G.Walk (P.center i) (P.center j)) (hp : p.IsPath) (hq : q.IsPath)
    (hpC : ∀v∈p.support,v∈P.C) (hqC : ∀v∈q.support,v∈P.C) :
    (↑(P.menu.gcd (id : Nat→Nat)):Int)∣(q.length:Int)-(p.length:Int) := by
  by_cases h : p.length=q.length
  · rw [h,sub_self];exact dvd_zero _
  · have hmax := P.eligible.1.2.1
    have hpLen := simple_path_length_lt_set_card G P.C p hp hpC
    have hqLen := simple_path_length_lt_set_card G P.C q hq hqC
    by_cases hle : p.length<q.length
    · let d := q.length-p.length
      have hd : d∈P.menu := Finset.mem_filter.mpr
        ⟨Finset.mem_Icc.mpr ⟨by omega,by omega⟩,i,j,hij,p,q,hp,hq,hpC,hqC,by omega⟩
      have hdiv : P.menu.gcd (id : Nat→Nat)∣d := Finset.gcd_dvd hd
      have hcast : (↑(P.menu.gcd (id : Nat→Nat)):Int)∣(d:Int) := Int.ofNat_dvd.mpr hdiv
      have he : (d:Int)=(q.length:Int)-(p.length:Int) := by omega
      rwa [he] at hcast
    · let d := p.length-q.length
      have hd : d∈P.menu := Finset.mem_filter.mpr
        ⟨Finset.mem_Icc.mpr ⟨by omega,by omega⟩,i,j,hij,q,p,hq,hp,hqC,hpC,by omega⟩
      have hdiv : P.menu.gcd (id : Nat→Nat)∣d := Finset.gcd_dvd hd
      have hcast : (↑(P.menu.gcd (id : Nat→Nat)):Int)∣(d:Int) := Int.ofNat_dvd.mpr hdiv
      have he : -(d:Int)=(q.length:Int)-(p.length:Int) := by omega
      rw [←he];exact dvd_neg.mpr hcast

/-- Fan stems supply same-port-pair paths via both complementary arcs.
Their length difference is exactly cycle length minus twice the forward
arc's length, and the actual menu gcd divides that signed difference. -/
theorem fan_pair_price_difference {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : LinkedModule G W RS)
    {root x y a b : V} (c : G.Walk root root) (hc : c.IsCycle)
    (hcC : ∀w∈c.support,w∈P.C)
    (hx : x∈c.support) (hy : y∈c.support)
    (hxy : c.support.idxOf x<c.support.idxOf y)
    (s : G.Walk a x) (t : G.Walk b y) (hs : s.IsPath) (ht : t.IsPath)
    (hsC : ∀w∈s.support,w∈P.C) (htC : ∀w∈t.support,w∈P.C)
    (hsQ : ∀w∈s.support,w∈c.support→w=x) (htQ : ∀w∈t.support,w∈c.support→w=y)
    (hdis : ∀w∈s.support,w∉t.support)
    (i j : Fin P.ports) (hij : i≠j) (ha : a=P.center i) (hb : b=P.center j) :
    (↑(P.menu.gcd (id : Nat→Nat)):Int)∣
      (c.length:Int)-2*((c.support.idxOf y:Int)-(c.support.idxOf x:Int)) := by
  subst a
  subst b
  obtain ⟨p,q,hp,hq,hpLen,hqLen,hpSup,hqSup⟩ := ordered_cycle_arcs G c hc hx hy hxy
  have hJoin : ∀(r : G.Walk x y),r.IsPath→(∀w∈r.support,w∈c.support)→
      (s.append (r.append t.reverse)).IsPath ∧
      (∀w∈(s.append (r.append t.reverse)).support,w∈P.C) := by
    intro r hr hrs
    have hrt : (r.append t.reverse).IsPath := by
      apply Erdos64VivianAssembly.isPath_append_of_disj hr ht.reverse
      intro w hwr hwt
      rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hwt
      exact htQ w hwt (hrs w hwr)
    refine ⟨?_,?_⟩
    · apply Erdos64VivianAssembly.isPath_append_of_disj hs hrt
      intro w hws hwrt
      rcases walk_support_append_mem _ _ hwrt with hwr|hwt
      · exact hsQ w hws (hrs w hwr)
      · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hwt
        exact (hdis w hws hwt).elim
    · intro w hw
      rcases walk_support_append_mem _ _ hw with hws|hwrt
      · exact hsC w hws
      · rcases walk_support_append_mem _ _ hwrt with hwr|hwt
        · exact hcC w (hrs w hwr)
        · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hwt
          exact htC w hwt
  have hP := hJoin p hp hpSup
  have hQ := hJoin q hq hqSup
  have hdiv := P.menu_gcd_dvd_path_difference i j hij _ _ hP.1 hQ.1 hP.2 hQ.2
  simp only [SimpleGraph.Walk.length_append,SimpleGraph.Walk.length_reverse,Nat.cast_add] at hdiv
  have he : (s.length:Int)+(q.length:Int)+(t.length:Int)-
      ((s.length:Int)+(p.length:Int)+(t.length:Int)) =
      (c.length:Int)-2*((c.support.idxOf y:Int)-(c.support.idxOf x:Int)) := by omega
  -- associate additions before replacing equal difference
  rw [←he]
  simpa only [add_assoc] using hdiv

#print axioms ordered_cycle_arcs
#print axioms LinkedModule.menu_gcd_dvd_path_difference
#print axioms fan_pair_price_difference
end VivianPortFlow
