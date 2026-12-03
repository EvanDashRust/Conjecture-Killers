import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Data.List.Nodup

namespace Erdos64.CalibratedDiamond

open SimpleGraph

/-- Four actual routed wires and the physical central edge. For wires joined
at a common endpoint, the tail list omits precisely that first occurrence. -/
structure Diamond {V : Type*} (G : SimpleGraph V) (s t : V) where
  u : V
  v : V
  center : G.Adj u v
  leftU : G.Walk s u
  leftV : G.Walk s v
  rightU : G.Walk u t
  rightV : G.Walk v t
  pLeftU : leftU.IsPath
  pLeftV : leftV.IsPath
  pRightU : rightU.IsPath
  pRightV : rightV.IsPath
  meetU : leftU.support.Disjoint rightU.support.tail
  meetV : leftV.support.Disjoint rightV.support.tail
  crossUV : leftU.support.Disjoint rightV.support
  crossVU : leftV.support.Disjoint rightU.support

variable {V : Type*} {G : SimpleGraph V} {s t : V}

inductive Choice where
  | throughU | throughV | forward | backward

def Diamond.menu (K : Diamond G s t) : Choice → G.Walk s t
  | .throughU => K.leftU.append K.rightU
  | .throughV => K.leftV.append K.rightV
  | .forward => K.leftU.append (.cons K.center K.rightV)
  | .backward => K.leftV.append (.cons K.center.symm K.rightU)

/-- Each choice is a simple physical path, including either orientation of
the central unit edge. -/
theorem Diamond.menu_isPath (K : Diamond G s t) (i : Choice) : (K.menu i).IsPath := by
  cases i <;> simp only [Diamond.menu, Walk.isPath_def, Walk.support_append, Walk.support_cons,
    List.tail_cons, List.nodup_append']
  · exact ⟨K.pLeftU.support_nodup, K.pRightU.support_nodup.tail, K.meetU⟩
  · exact ⟨K.pLeftV.support_nodup, K.pRightV.support_nodup.tail, K.meetV⟩
  · exact ⟨K.pLeftU.support_nodup, K.pRightV.support_nodup, K.crossUV⟩
  · exact ⟨K.pLeftV.support_nodup, K.pRightU.support_nodup, K.crossVU⟩

variable {V' : Type*} {G' : SimpleGraph V'} {s' t' : V'}

/-- Two independent simple paths gain exactly two edges whenever the right
wire differences agree. The left wires have unrestricted lengths. -/
theorem paired_gain (K : Diamond G s t) (J : Diamond G' s' t')
    (balanced : K.rightV.length + J.rightU.length = K.rightU.length + J.rightV.length) :
    (K.menu .forward).IsPath ∧ (J.menu .backward).IsPath ∧
    (K.menu .throughU).IsPath ∧ (J.menu .throughV).IsPath ∧
    (K.menu .forward).length + (J.menu .backward).length =
      (K.menu .throughU).length + (J.menu .throughV).length + 2 := by
  refine ⟨K.menu_isPath _, J.menu_isPath _, K.menu_isPath _, J.menu_isPath _, ?_⟩
  simp only [Diamond.menu, Walk.length_append, Walk.length_cons]
  omega

#print axioms Diamond.menu_isPath
#print axioms paired_gain

end Erdos64.CalibratedDiamond
