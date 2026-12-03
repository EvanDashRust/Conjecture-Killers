import PackedUnit
namespace PackedPrimeCover

theorem forceStep (v : Val) (a c j : Nat) (b : Bool)
    (cover : c &&& (a ||| atom j b) = c) (first : Holds v c)
    (later : Holds v (a ||| atom j (!b))) : Holds v a := by
  rcases holds_or.mp (weaken cover first) with found | forced
  · exact found
  rcases holds_or.mp later with found | opposite
  · exact found
  have positive := holds_atom.mp forced
  have negative := holds_atom.mp opposite
  simp [positive] at negative

#print axioms forceStep
end PackedPrimeCover
