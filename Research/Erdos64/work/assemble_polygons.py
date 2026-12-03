from pathlib import Path

work = Path(__file__).resolve().parent
positive = (work / "PolygonPositive.lean").read_text(encoding="utf-8")
negative = (work / "PolygonNegative.lean").read_text(encoding="utf-8")
start = negative.index("private theorem multiple_four_of_power")
end = negative.index("end PolygonLifts")
classification = """
/-- Exactly triangles and pentagons always allow a dyadic cycle in the
quotient to be lifted by traversing one arc in each replacement polygon. -/
theorem classification {n : Nat} (hn : 3 ≤ n) :
    Universal n ↔ n = 3 ∨ n = 5 := by
  constructor
  · exact necessary hn
  · intro h
    rcases h with rfl | rfl
    · exact triangles
    · exact pentagons

end PolygonLifts
"""
proof = positive[:positive.index("end PolygonLifts")] + negative[start:end] + classification
(work.parent / "outputs" / "PolygonLifts.lean").write_text(proof, encoding="utf-8")
