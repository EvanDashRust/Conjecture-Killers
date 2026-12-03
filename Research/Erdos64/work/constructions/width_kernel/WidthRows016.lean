import WidthPrelude
namespace WidthThree
set_option maxRecDepth 20000
set_option maxHeartbeats 4000000
theorem c16 : (next p16).filter clean = [p32,p33] := by decide +kernel
theorem c17 : (next p17).filter clean = [p34,p35] := by decide +kernel
theorem c18 : (next p18).filter clean = [p36,p37] := by decide +kernel
theorem c19 : (next p19).filter clean = [] := by decide +kernel
theorem c20 : (next p20).filter clean = [p38,p39] := by decide +kernel
theorem c21 : (next p21).filter clean = [p40,p41] := by decide +kernel
theorem c22 : (next p22).filter clean = [] := by decide +kernel
theorem c23 : (next p23).filter clean = [p42,p43] := by decide +kernel
end WidthThree
