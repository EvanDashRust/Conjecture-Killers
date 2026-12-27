import Eastern.RouteUniform

/-! Arithmetic of independent menu choices. -/
namespace Eastern.Menu

def sums : List (Set ℕ) → Set ℕ
  | [] => {0}
  | M :: L => {n | ∃ x ∈ M, ∃ y ∈ sums L, x+y=n}

def Universal (P : Set ℕ → Prop) : Prop :=
  ∀ L : List (Set ℕ), L ≠ [] → (∀ M ∈ L, P M) →
    ∃ j : ℕ, 2≤j ∧ 2^j ∈ sums L

def Double (D : ℕ) (M : Set ℕ) : Prop := D∈M ∧ 2*D∈M

theorem doubled_sums {D : ℕ} {L : List (Set ℕ)}
    (H : ∀ M ∈ L, Double D M) (n : ℕ) (lo : L.length≤n) (hi : n≤2*L.length) :
    D*n∈sums L := by
  induction L generalizing n with
  | nil =>
    have : n=0 := by simpa using hi
    simp [this,sums]
  | cons M L ih =>
    have m := H M (by simp)
    simp only [List.length_cons] at lo hi
    have h : ∀ N ∈ L, Double D N := fun N hN => H N (List.mem_cons_of_mem _ hN)
    by_cases b : n=2*(L.length+1)
    · refine ⟨2*D, m.2, D*(n-2), ih h _ (by omega) (by omega), ?_⟩
      have e : 2+(n-2)=n := by omega
      rw [Nat.mul_comm 2 D, ← Nat.mul_add, e]
    · refine ⟨D, m.1, D*(n-1), ih h _ (by omega) (by omega), ?_⟩
      have e : 1+(n-1)=n := by omega
      calc D+D*(n-1) = D*(1+(n-1)) := by simp [Nat.mul_add]
           _ = D*n := by rw [e]

theorem ceil_dyadic {x : ℕ} (h : 0<x) :
    ∃ j : ℕ, x≤2^j ∧ 2^j≤2*x-1 ∧ (x%2=0 → 2^j≤x ∨ 2^j+4≤2*x) := by
  refine ⟨Nat.clog 2 x, Nat.le_pow_clog (by decide) _, ?_⟩
  by_cases hs : 2^(Nat.clog 2 x) ≤ x
  · omega
  have hb : 1 < x := by
    by_contra! hn
    rw [Nat.clog_of_right_le_one hn] at hs
    simp at hs
    omega
  have lt := Nat.pow_pred_clog_lt_self 2 hb
  have hg := Nat.clog_pos (by decide : 1<2) hb
  generalize Nat.clog 2 x = k at *
  cases k with
  | zero => omega
  | succ k =>
    rw [Nat.pred_succ] at lt
    rw [Nat.pow_succ] at hs ⊢
    cases k with
    | zero => simp at hs lt; omega
    | succ k =>
      rw [Nat.pow_succ] at lt hs ⊢
      omega

theorem universal_double {d D : ℕ} (pow : D=2^(d+1)) : Universal (Double D) := by
  intro L hL H
  obtain ⟨j,hj,hi,_⟩ := ceil_dyadic (List.length_pos_iff.mpr hL)
  by_cases low : j=0
  · subst j
    simp only [Nat.pow_zero] at hj
    have len := List.length_pos_iff.mpr hL
    refine ⟨d+1+1,by omega,?_⟩
    rw [Nat.pow_succ _ (d+1), ← pow]
    exact doubled_sums H 2 (by omega) (by omega)
  refine ⟨d+1+j, by omega, ?_⟩
  rw [Nat.pow_add, ← pow]
  exact doubled_sums H _ hj (by omega)

def Mixed (M : Set ℕ) : Prop :=
  (8∈M ∧ 12∈M ∧ 16∈M) ∨
  (6∈M ∧ 10∈M ∧ 14∈M ∧ 18∈M ∧ (4∈M ∨ 8∈M ∨ 16∈M))

def Pending (S : Set ℕ) (d u : ℕ) : Prop :=
  4*(u+d) ∈ S ∧ (0<d →
    4*u+6∈S ∧ 4*u+10∈S ∧ 4*u+14∈S ∧ 4*u+18∈S)

theorem addA {S : Set ℕ} {M : Set ℕ} {d u v : ℕ} (p : Pending S d u)
    (hm : 4*v∈M) :
    Pending {n | ∃ x∈M, ∃ y∈S, x+y=n} d (u+v) := by
  refine ⟨⟨_,hm,_,p.1,by omega⟩, fun hd => ?_⟩
  obtain ⟨a,b,c,e⟩ := p.2 hd
  exact ⟨⟨_,hm,_,a,by omega⟩,⟨_,hm,_,b,by omega⟩,⟨_,hm,_,c,by omega⟩,⟨_,hm,_,e,by omega⟩⟩

theorem addB {S M : Set ℕ} {u d : ℕ}
    (p : Pending S 0 u) (q : 6∈M ∧ 10∈M ∧ 14∈M ∧ 18∈M) (r : 4*d∈M) :
    Pending {n | ∃ x∈M, ∃ y∈S, x+y=n} d u := by
  rcases q with ⟨a,b,c,e⟩
  exact ⟨⟨_,r,_,p.1,by omega⟩, fun _ =>
    ⟨⟨_,a,_,p.1,by omega⟩,⟨_,b,_,p.1,by omega⟩,⟨_,c,_,p.1,by omega⟩,⟨_,e,_,p.1,by omega⟩⟩⟩

theorem pairB {S M : Set ℕ} {u d v : ℕ}
    (p : Pending S d u) (hd : 0<d) (q : 6∈M ∧ 10∈M ∧ 14∈M ∧ 18∈M)
    (low : 3≤v) (high : v≤9) :
    Pending {n | ∃ x∈M, ∃ y∈S, x+y=n} 0 (u+v) := by
  rcases q with ⟨a,b,c,e⟩
  obtain ⟨f,g,h,i⟩ := p.2 hd
  refine ⟨?_, fun h => False.elim (by omega)⟩
  rcases (show v=3 ∨ v=4 ∨ v=5 ∨ v=6 ∨ v=7 ∨ v=8 ∨ v=9 by omega)
    with hv|hv|hv|hv|hv|hv|hv
  · exact ⟨_,a,_,f,by omega⟩
  · exact ⟨_,a,_,g,by omega⟩
  · exact ⟨_,a,_,h,by omega⟩
  · exact ⟨_,a,_,i,by omega⟩
  · exact ⟨_,b,_,i,by omega⟩
  · exact ⟨_,c,_,i,by omega⟩
  · exact ⟨_,e,_,i,by omega⟩

theorem paired {L : List (Set ℕ)} (H : ∀ M∈L, Mixed M) :
    ∃ a b d : ℕ, (d=0 ∨ d=1 ∨ d=2 ∨ d=4) ∧
    L.length=a+2*b+(if d=0 then 0 else 1) ∧
    ∀ u, 2*a+3*b≤u → u≤4*a+9*b → Pending (sums L) d u := by
  induction L with
  | nil =>
    refine ⟨0,0,0,.inl rfl,rfl,fun u _ h => ?_⟩
    have : u=0 := by omega
    simp [this,Pending,sums]
  | cons M L ih =>
    obtain ⟨a,b,d,hd,hl,hi⟩ := ih (fun N e => H N (List.mem_cons_of_mem M e))
    rcases H M (by simp) with m|m
    · refine ⟨a+1,b,d,hd,by rw [List.length_cons]; omega,fun u h k => ?_⟩
      let w := min (4*a+9*b) (u-2)
      have p := hi w (by unfold w; omega) (by unfold w; omega)
      have hm : 4*(u-w) ∈ M := by
        have hw : u-w=2 ∨ u-w=3 ∨ u-w=4 := by unfold w; omega
        rcases hw with e|e|e <;> rw [e]
        · exact m.1
        · exact m.2.1
        · exact m.2.2
      have z := addA p hm
      rw [show w+(u-w)=u by unfold w; omega] at z
      exact z
    · obtain ⟨h₁,h₂,h₃,h₄,h₅⟩ := m
      have hm : 6∈M ∧ 10∈M ∧ 14∈M ∧ 18∈M := ⟨h₁,h₂,h₃,h₄⟩
      by_cases dz : d=0
      · subst d
        simp at hl
        obtain ⟨e,he,me⟩ : ∃ e : ℕ, (e=1 ∨ e=2 ∨ e=4) ∧ 4*e ∈ M := by
          rcases h₅ with e|e|e
          · exact ⟨1,.inl rfl,e⟩
          · exact ⟨2,.inr (.inl rfl),e⟩
          · exact ⟨4,.inr (.inr rfl),e⟩
        refine ⟨a,b,e,.inr he,by rw [List.length_cons]; split <;> omega,fun u h k => ?_⟩
        exact addB (hi u h k) hm me
      · simp only [dz, ↓reduceIte] at hl
        refine ⟨a,b+1,0,.inl rfl,by simp; omega,fun u h k => ?_⟩
        let w := min (4*a+9*b) (u-3)
        have p := hi w (by unfold w; omega) (by unfold w; omega)
        have z := pairB (v:=u-w) p (by omega) hm (by unfold w; omega) (by unfold w; omega)
        rw [show w+(u-w)=u by unfold w; omega] at z
        exact z

theorem universal_mixed : Universal Mixed := by
  intro L ne H
  obtain ⟨a,b,d,hd,hl,p⟩ := paired H
  have pos := List.length_pos_iff.mpr ne
  have start : 0<2*a+3*b+d := by split at hl <;> omega
  obtain ⟨j,hj,hk,he⟩ := ceil_dyadic start
  have hu : 2^j ≤ 4*a+9*b+d := by
    by_cases sm : 0<b ∨ d≤1
    · omega
    have := he (by omega)
    omega
  refine ⟨2+j, by omega, ?_⟩
  rw [Nat.pow_add]
  have hp := (p (2^j-d) (by omega) (by omega)).1
  rw [Nat.sub_add_cancel (by omega)] at hp
  exact hp

end Eastern.Menu
