import Resolution

namespace PrimeCover

def flip (l : Lit) : Lit := (l.1,!l.2)
def reverseUnits (assumedFalse : Clause) : List Clause → Bool
  | [] => false
  | c :: rest =>
    match c.filter (fun l => !assumedFalse.contains l) with
    | [] => true
    | [l] => reverseUnits (flip l :: assumedFalse) rest
    | _ => false

abbrev ParentsTrue (v : Val) (cs : List Clause) := ∀ c∈cs, Sat v c

theorem reverseUnits_unsat (v : Val) (a : Clause) (hs : List Clause)
    (h : reverseUnits a hs = true) (roots : ParentsTrue v hs)
    (falseA : ∀ l ∈ a, v l.1 ≠ l.2) : False := by
  induction hs generalizing a with
  | nil => simp [reverseUnits] at h
  | cons c cs ih =>
    obtain ⟨l,hl,vl⟩ := roots c (by simp)
    have ha : l ∉ a := fun hm => falseA l hm vl
    have hf : l ∈ c.filter (fun x => !a.contains x) :=
      List.mem_filter.mpr ⟨hl,by simpa using ha⟩
    cases he : c.filter (fun x => !a.contains x) with
    | nil => rw [he] at hf; simp at hf
    | cons z zs =>
      cases zs with
      | nil =>
        rw [he] at hf
        have le : l = z := by simpa using hf
        subst z
        apply ih (flip l :: a) (by simpa only [reverseUnits,he] using h)
        · intro d hd
          exact roots d (List.mem_cons_of_mem _ hd)
        · intro t ht
          rcases List.mem_cons.mp ht with ht | ht
          · subst t
            simp [flip,vl]
          · exact falseA t ht
      | cons w ws => simp only [reverseUnits,he] at h; contradiction

theorem rupSound {v : Val} {a : Clause} {hs : List Clause} (h : reverseUnits a hs = true)
    (roots : ParentsTrue v hs) : Sat v a := by
  apply Classical.byContradiction
  intro hnot
  apply reverseUnits_unsat v a hs h roots
  intro l hl hval
  exact hnot ⟨l,hl,hval⟩

theorem parents_nil (v : Val) : ParentsTrue v [] := by simp [ParentsTrue]
theorem parents_cons {v : Val} {c : Clause} {cs : List Clause} (p : Sat v c)
    (rest : ParentsTrue v cs) : ParentsTrue v (c :: cs) := by
  intro x hx
  rcases List.mem_cons.mp hx with hx | hx
  · simpa [hx] using p
  · exact rest x hx

#print axioms rupSound
end PrimeCover
