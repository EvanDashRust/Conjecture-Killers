import WidthPrelude
namespace WidthThree
set_option maxRecDepth 20000
set_option maxHeartbeats 4000000
theorem c0 : (next p0).filter clean = [p1] := by decide +kernel
theorem c1 : (next p1).filter clean = [p2,p3] := by decide +kernel
theorem c2 : (next p2).filter clean = [p4,p5,p6,p7] := by decide +kernel
theorem c3 : (next p3).filter clean = [p8,p9,p10,p11] := by decide +kernel
theorem c4 : (next p4).filter clean = [p12] := by decide +kernel
theorem c5 : (next p5).filter clean = [p13] := by decide +kernel
theorem c6 : (next p6).filter clean = [p14] := by decide +kernel
theorem c7 : (next p7).filter clean = [p15,p16,p17] := by decide +kernel
end WidthThree
