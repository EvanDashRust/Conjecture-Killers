import Mathlib.Data.Finset.SymmDiff
import Mathlib.Data.Finset.Card

/-! Binary cut equations in every finite-sheet lift of the marked oriented K4.
The six permutations below are arbitrary. The connection to maximum cuts of
triangle expansions, and the geometric length ceiling, are in PROOFS.md. -/
namespace CellInverse
open scoped symmDiff

variable {ι : Type*}

@[ext] structure Four (ι : Type*) where
  a : Finset ι
  b : Finset ι
  c : Finset ι
  d : Finset ι

structure Arcs (ι : Type*) where
  p30 : ι ≃ ι
  p01 : ι ≃ ι
  p02 : ι ≃ ι
  p12 : ι ≃ ι
  p13 : ι ≃ ι
  p23 : ι ≃ ι

def push (p : ι ≃ ι) (s : Finset ι) := p.finsetCongr s
def pull (p : ι ≃ ι) (s : Finset ι) := p.finsetCongr.symm s

@[simp] theorem push_pull (p : ι ≃ ι) (s : Finset ι) : push p (pull p s) = s :=
  p.finsetCongr.apply_symm_apply s
@[simp] theorem pull_push (p : ι ≃ ι) (s : Finset ι) : pull p (push p s) = s :=
  p.finsetCongr.symm_apply_apply s
@[simp] theorem card_push (p : ι ≃ ι) (s : Finset ι) : (push p s).card = s.card := by
  simp [push]
@[simp] theorem card_pull (p : ι ≃ ι) (s : Finset ι) : (pull p s).card = s.card := by
  simp [pull]

def weight (s : Four ι) := s.a.card+s.b.card+s.c.card+s.d.card

variable [DecidableEq ι]

def syndrome (p : Arcs ι) (z : Four ι) : Four ι :=
  ⟨push p.p30 z.d, push p.p01 z.a, push p.p02 z.a ∆ push p.p12 z.b,
   push p.p13 z.b ∆ push p.p23 z.c⟩

def decode (p : Arcs ι) (h : Four ι) : Four ι :=
  let a := pull p.p01 h.b
  let b := pull p.p12 (push p.p02 a ∆ h.c)
  ⟨a,b,pull p.p23 (push p.p13 b ∆ h.d),pull p.p30 h.a⟩

theorem decode_syndrome (p : Arcs ι) (z : Four ι) : decode p (syndrome p z) = z := by
  ext1 <;> simp [decode, syndrome, symmDiff_symmDiff_cancel_left]

theorem syndrome_decode (p : Arcs ι) (h : Four ι) : syndrome p (decode p h) = h := by
  ext1 <;> simp [decode, syndrome, symmDiff_symmDiff_cancel_left]

theorem unique_selection (p : Arcs ι) (h : Four ι) : ∃! z, syndrome p z = h := by
  refine ⟨decode p h, syndrome_decode p h, ?_⟩
  intro z hz
  rw [← hz,decode_syndrome]

private theorem card_xor_le (a b : Finset ι) : (a ∆ b).card ≤ a.card+b.card :=
  (Finset.card_le_card Finset.symmDiff_subset_union).trans (Finset.card_union_le _ _)

theorem decode_weight (p : Arcs ι) (h : Four ι) : weight (decode p h) ≤ 3 * weight h := by
  let a := pull p.p01 h.b
  let b := pull p.p12 (push p.p02 a ∆ h.c)
  have hb : b.card ≤ h.b.card+h.c.card := by
    simpa [a,b] using card_xor_le (push p.p02 a) h.c
  have hc := card_xor_le (push p.p13 b) h.d
  simp only [card_push] at hc
  change a.card + b.card + (pull p.p23 (push p.p13 b ∆ h.d)).card + (pull p.p30 h.a).card ≤ _
  simp only [card_pull,weight]
  have ha : a.card = h.b.card := card_pull _ _
  omega

theorem weight_le_three_syndrome (p : Arcs ι) (z : Four ι) : weight z ≤ 3 * weight (syndrome p z) := by
  simpa only [decode_syndrome] using decode_weight p (syndrome p z)

#print axioms unique_selection
#print axioms weight_le_three_syndrome
end CellInverse
