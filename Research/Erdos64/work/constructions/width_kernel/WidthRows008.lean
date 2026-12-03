import WidthPrelude
namespace WidthThree
set_option maxRecDepth 20000
set_option maxHeartbeats 4000000
theorem c8 : (next p8).filter clean = [p18] := by decide +kernel
theorem c9 : (next p9).filter clean = [p19,p20,p21] := by decide +kernel
theorem c10 : (next p10).filter clean = [p22,p23,p24] := by decide +kernel
theorem c11 : (next p11).filter clean = [p25,p26,p27] := by decide +kernel
theorem c12 : (next p12).filter clean = [] := by decide +kernel
theorem c13 : (next p13).filter clean = [p28,p29] := by decide +kernel
theorem c14 : (next p14).filter clean = [p30,p31] := by decide +kernel
theorem c15 : (next p15).filter clean = [] := by decide +kernel
end WidthThree
