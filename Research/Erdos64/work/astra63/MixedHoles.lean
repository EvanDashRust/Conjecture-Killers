import Std

/-!
Protection of previously visited sites in the two-hole mixed-factor proof.
Sites of a path have indices 0,...,m. Edge i joins i and i+1.
A mask p specifies edges joining ordinary pentagon sites.
We use a run of seven such edges between bad turns. In the proof's uses,
forward paths have these runs and reversal and rotation preserve them.
Neither the existence of the moves nor the physical cycle tests are assumed
to follow from the masks alone.
-/
namespace Erdos64.MixedHoles

abbrev Mask := Nat → Prop

def Run (p : Mask) (a : Nat) : Prop :=
  ∀ i, a ≤ i → i < a+7 → p i

def Forward (m : Nat) (p b : Mask) : Prop :=
  (∀ i, b i → 7 ≤ i ∧ i < m ∧ Run p (i-7)) ∧
  (∀ i j, b i → b j → i < j → i+7 ≤ j)

def Reversible (m : Nat) (p b : Mask) : Prop :=
  (∀ i, b i → 0 < i ∧ i < m ∧
    ((7 ≤ i ∧ Run p (i-7)) ∨ (i+7 ≤ m ∧ Run p i))) ∧
  (∀ i j, b i → b j → i < j →
    ∃ a, i ≤ a ∧ a+7 ≤ j ∧ Run p a)

def Protected (m : Nat) (b holes : Mask) : Prop :=
  ∀ h, holes h → h < m ∧ ∀ i, b i → i+1 ≠ h

theorem forwardToReversible {m : Nat} {p b : Mask}
    (f : Forward m p b) : Reversible m p b := by
  constructor
  · intro i bi
    obtain ⟨large, small, r⟩ := f.1 i bi
    exact ⟨by omega, small, Or.inl ⟨large, r⟩⟩
  · intro i j bi bj ij
    have := f.2 i j bi bj ij
    exact ⟨j-7, by omega, by omega, (f.1 j bj).2.2⟩

def revEdge (m : Nat) (p : Mask) : Mask := fun i => p (m-1-i)
def revSite (m : Nat) (b : Mask) : Mask := fun i => i ≤ m ∧ b (m-i)

theorem reverseRun {p : Mask} {m a : Nat} (r : Run p a) (ok : a+7 ≤ m) :
    Run (revEdge m p) (m-a-7) := by
  intro i lo hi
  exact r (m-1-i) (by omega) (by omega)

theorem reversePath {p b : Mask} {m : Nat} (h : Reversible m p b) :
    Reversible m (revEdge m p) (revSite m b) := by
  constructor
  · rintro i ⟨im, bi⟩
    obtain ⟨pos, lt, left | right⟩ := h.1 _ bi
    · have r := reverseRun left.2 (m := m) (by omega)
      have eq : m-(m-i-7)-7 = i := by omega
      rw [eq] at r
      exact ⟨by omega, by omega, Or.inr ⟨by omega, r⟩⟩
    · have r := reverseRun right.2 right.1
      have eq : m-(m-i)-7 = i-7 := by omega
      rw [eq] at r
      exact ⟨by omega, by omega, Or.inl ⟨by omega, r⟩⟩
  · rintro i j ⟨im, bi⟩ ⟨jm, bj⟩ ij
    obtain ⟨a, lo, hi, r⟩ := h.2 _ _ bj bi (by omega)
    exact ⟨m-a-7, by omega, by omega, reverseRun r (by omega)⟩

theorem reverseStart {m : Nat} {p b holes : Mask} (f : Forward m p b)
    (len : 3 ≤ m) (sites : ∀ i, holes i → i = 1 ∨ i = m-1 ∨ i = m) :
    Reversible m (revEdge m p) (revSite m b) ∧
    Protected m (revSite m b) (revSite m holes) := by
  refine ⟨reversePath (forwardToReversible f), ?_⟩
  rintro h ⟨hm, old⟩
  have := sites _ old
  refine ⟨by omega, ?_⟩
  rintro i ⟨im, bi⟩
  have := f.1 _ bi
  omega

-- Only the last bad turn disappears in the rotation.
def before (s : Nat) (b : Mask) : Mask := fun i => i < s ∧ b i
def rotateSite (m s i : Nat) : Nat :=
  if i ≤ s then i else s + 1 + (m-i)
def rotateHoles (m s : Nat) (holes : Mask) : Mask :=
  fun j => ∃ i, holes i ∧ j = rotateSite m s i

theorem keepRun {p p' : Mask} {a s : Nat}
    (keep : ∀ i, i < s → p i → p' i)
    (small : a+7 ≤ s) (r : Run p a) : Run p' a := by
  intro i lo hi
  exact keep i (by omega) (r i lo hi)

theorem rotatePath {p p' b : Mask} {m s : Nat}
    (h : Reversible m p b) (bs : b s)
    (keep : ∀ i, i < s → p i → p' i) :
    Reversible m p' (before s b) := by
  constructor
  · rintro i ⟨is, bi⟩
    obtain ⟨_, lo, hi, _⟩ := h.2 i s bi bs is
    obtain ⟨pos, lt, dirs⟩ := h.1 i bi
    refine ⟨pos, lt, ?_⟩
    rcases dirs with ⟨l, r⟩ | ⟨l, r⟩
    · exact Or.inl ⟨l, keepRun keep (by omega) r⟩
    exact Or.inr ⟨l, keepRun keep (by omega) r⟩
  · rintro i j ⟨_, bi⟩ ⟨js, bj⟩ ij
    obtain ⟨a, lo, hi, r⟩ := h.2 i j bi bj ij
    exact ⟨a, lo, hi, keepRun keep (by omega) r⟩

theorem rotateProtected {m s : Nat} {b holes : Mask}
    (h : Protected m b holes) (bs : b s) :
    Protected m (before s b) (rotateHoles m s holes) := by
  rintro _ ⟨i, hi, rfl⟩
  obtain ⟨im, prev⟩ := h i hi
  have after := prev s bs
  unfold rotateSite
  split
  · exact ⟨im, fun j bj => prev j bj.2⟩
  · refine ⟨by omega, ?_⟩
    rintro j ⟨js, _⟩
    omega

theorem extendProtected {m : Nat} {b b' holes : Mask}
    (h : Protected m b holes) (keep : ∀ i, b' i → i = m ∨ b i) :
    Protected (m+1) b' holes := by
  intro j hj
  obtain ⟨jm, prev⟩ := h j hj
  refine ⟨by omega, ?_⟩
  intro i bi
  rcases keep i bi with eq | old
  · omega
  exact prev i old

theorem extendPath {m : Nat} {p p' b b' : Mask}
    (h : Reversible m p b)
    (keep : ∀ i, i < m → p i → p' i)
    (new : ∀ i, b' i → b i ∨ i = m)
    (tail : b' m → 7 ≤ m ∧ Run p (m-7) ∧ ∀ i, b i → i+7 ≤ m) :
    Reversible (m+1) p' b' := by
  constructor
  · intro i bi
    rcases new i bi with old | rfl
    · obtain ⟨pos, lt, dirs⟩ := h.1 _ old
      refine ⟨pos, by omega, ?_⟩
      rcases dirs with ⟨l, r⟩ | ⟨l, r⟩
      · exact Or.inl ⟨l, keepRun keep (by omega) r⟩
      exact Or.inr ⟨by omega, keepRun keep l r⟩
    · obtain ⟨large, r, _⟩ := tail bi
      exact ⟨by omega, by omega, Or.inl ⟨large, keepRun keep (by omega) r⟩⟩
  · intro i j bi bj ij
    have left : b i := by
      rcases new i bi with old | eq
      · exact old
      rcases new j bj with old | eq'
      · have := h.1 j old
        omega
      omega
    rcases new j bj with old | eq
    · obtain ⟨a, lo, hi, r⟩ := h.2 i j left old ij
      have := h.1 j old
      exact ⟨a, lo, hi, keepRun keep (by omega) r⟩
    · subst j
      obtain ⟨_, r, gap⟩ := tail bj
      have := gap i left
      exact ⟨m-7, by omega, by omega, keepRun keep (by omega) r⟩

theorem suffixEntry {m s i : Nat} {p b : Mask}
    (h : Reversible m p b) (bs : b s) (old : i < s)
    (only : ∀ x y, i ≤ x → x < y → y < m → p x → p y → False) :
    s = i+1 ∧ p i := by
  obtain ⟨_, last, dirs⟩ := h.1 s bs
  rcases dirs with ⟨l, r⟩ | ⟨l, r⟩
  · have edge := r (s-1) (by omega) (by omega)
    have : s = i+1 := by
      apply Classical.byContradiction
      intro bad
      exact only (s-2) (s-1) (by omega) (by omega) (by omega)
        (r _ (by omega) (by omega)) edge
    exact ⟨this, by rw [show i = s-1 by omega]; exact edge⟩
  · exact False.elim (only s (s+1) (by omega) (by omega) (by omega)
      (r _ (by omega) (by omega)) (r _ (by omega) (by omega)))

#print axioms reversePath
#print axioms reverseStart
#print axioms rotatePath
#print axioms rotateProtected
#print axioms extendProtected
#print axioms extendPath
#print axioms suffixEntry

end Erdos64.MixedHoles
