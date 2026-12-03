import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf5 : matrixChecks basis5 (generators kind8) [[1, 0, 0, 0, 0, 0], [0, -1, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0]] = true := by decide +kernel

theorem leaf17 : matrixChecks basis17 (generators kind3) [[-1, 1, 0, 0, 0, 0], [-1, 0, 1, 0, 0, 0], [-1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total29 : sameRow row263 (combination basis29 [1, 1, 0, 0, 0]) = true := by decide +kernel

theorem matrix29_0 : matrixChecks (basis29 ++ [row089]) basis26 [[1, 1, 0, 0, 0, 1], [0, 0, 0, 0, 0, -1], [0, -1, 1, 0, 0, -1], [0, 1, 0, 1, 0, 1], [0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 0, -1]] = true := by decide +kernel

theorem total41 : sameRow row230 (combination basis41 [1, 0, -1, -1, 1]) = true := by decide +kernel

theorem matrix41_0 : matrixChecks (basis41 ++ [row148]) basis4 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0], [0, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem total53 : sameRow row250 (combination basis53 [1, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix53_0 : matrixChecks (basis53 ++ [row147]) basis2 [[1, 0, 0, 1, 0, 1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 1, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, -1, 1, -1], [0, 0, 0, -1, 0, -1]] = true := by decide +kernel

theorem total65 : sameRow row241 (combination basis65 [1, 0, 0, -1, -1]) = true := by decide +kernel

theorem matrix65_0 : matrixChecks (basis65 ++ [row147]) basis2 [[1, 0, 0, -1, -1, -1], [0, 1, 0, 1, 1, 1], [0, 0, 1, -1, -1, -1], [0, 0, 0, 0, -1, -1], [0, 0, 0, 1, 1, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total77 : sameRow row226 (combination basis77 [1, -1, 0, 0, 0]) = true := by decide +kernel

theorem matrix77_0 : matrixChecks (basis77 ++ [row150]) basis78 [[1, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, -1], [0, 0, 0, 1, 0, 1], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total89 : sameRow row259 (combination basis89 [1, 1, 1, 0]) = true := by decide +kernel

theorem matrix89_0 : matrixChecks (basis89 ++ [row109]) basis32 [[1, 0, 0, 0, 0], [0, 0, -1, 0, -1], [0, -1, -1, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total101 : sameRow row108 (combination basis101 [0, -1, 0, -1, 0]) = true := by decide +kernel

theorem matrix101_0 : matrixChecks (basis101 ++ [row109]) basis2 [[1, 0, 0, 0, 0, 0], [0, 2, 0, 1, 0, 1], [0, 0, 1, 0, 0, 0], [0, -2, 0, -1, 0, -2], [0, 0, 0, 0, 1, 0], [0, 1, 0, 1, 0, 1]] = true := by decide +kernel

theorem total113 : sameRow row251 (combination basis113 [1, 0, 0, 0, 1, 1]) = true := by decide +kernel

theorem matrix113_0 : matrixChecks (basis113 ++ [row148]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 0, 1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 1, 1], [0, 0, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem total125 : sameRow row245 (combination basis125 [1, 0, 0, 0]) = true := by decide +kernel

theorem matrix125_0 : matrixChecks (basis125 ++ [row026]) basis63 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [-1, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix125_1 : matrixChecks (basis125 ++ [row052]) basis126 [[1, 0, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [-1, 1, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix125_2 : matrixChecks (basis125 ++ [row055]) basis115 [[1, 0, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [-1, 1, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix125_3 : matrixChecks (basis125 ++ [row112]) basis127 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix125_4 : matrixChecks (basis125 ++ [row115]) basis115 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix125_5 : matrixChecks (basis125 ++ [row118]) basis126 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix125_6 : matrixChecks (basis125 ++ [row150]) basis63 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total137 : sameRow row258 (combination basis137 [1, 1, -2, 0, 1, 0]) = true := by decide +kernel

theorem matrix137_0 : matrixChecks (basis137 ++ [row109]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, -1, 0, -1], [0, -1, 2, 0, -1, 0, -1], [0, 0, 0, 1, 0, 0, 0], [0, -1, 1, 0, 0, 0, -1], [0, -1, 1, 0, -1, 0, -1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total149 : sameRow row061 (combination basis149 [-1, 1, 1, 0]) = true := by decide +kernel

theorem matrix149_0 : matrixChecks (basis149 ++ [row109]) basis25 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 1, 1, 0, 1], [0, -1, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total161 : sameRow row202 (combination basis161 [0, 1, -1, 1, 1]) = true := by decide +kernel

theorem matrix161_0 : matrixChecks (basis161 ++ [row115]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 1, -1, 1, 0, 1], [0, 0, 0, 0, 1, 0], [0, -1, 1, 0, 0, -1]] = true := by decide +kernel

theorem matrix161_1 : matrixChecks (basis161 ++ [row124]) basis1 [[1, 1, -1, 1, 0, 1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 1, -1, 1, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix161_2 : matrixChecks (basis161 ++ [row125]) basis163 [[1, 1, -1, 0, 0, 1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 1, -1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix161_3 : matrixChecks (basis161 ++ [row143]) basis1 [[1, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix161_4 : matrixChecks (basis161 ++ [row145]) basis162 [[1, 0, 0, 1, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix161_5 : matrixChecks (basis161 ++ [row148]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, -1, 0, -1], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0], [0, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem total173 : sameRow row202 (combination basis173 [0, 1, 1, 0]) = true := by decide +kernel

theorem matrix173_0 : matrixChecks (basis173 ++ [row115]) basis165 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix173_1 : matrixChecks (basis173 ++ [row124]) basis63 [[1, 1, 0, 0, 1], [0, 1, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix173_2 : matrixChecks (basis173 ++ [row125]) basis174 [[1, 1, 0, 0, 1], [0, 1, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix173_3 : matrixChecks (basis173 ++ [row143]) basis63 [[1, 0, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix173_4 : matrixChecks (basis173 ++ [row145]) basis175 [[1, 0, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix173_5 : matrixChecks (basis173 ++ [row148]) basis165 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total185 : sameRow row014 (combination basis185 [-1, -1, 2, 1, -1, 0]) = true := by decide +kernel

theorem matrix185_0 : matrixChecks (basis185 ++ [row109]) basis0 [[1, -1, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0, -1], [0, -1, 2, 0, 0, 0, -1], [0, -1, 1, 1, 0, 0, -1], [0, -1, 1, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total197 : sameRow row119 (combination basis197 [-1, 0, 0, 1]) = true := by decide +kernel

theorem matrix197_0 : matrixChecks (basis197 ++ [row080]) basis198 [[-1, 0, 0, 1, -1], [-2, 0, 0, 1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix197_1 : matrixChecks (basis197 ++ [row083]) basis203 [[-1, 0, 0, 0, -1], [0, 1, 0, 0, 0], [2, 0, 1, 0, 1], [0, 0, 0, 1, 0], [-2, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix197_2 : matrixChecks (basis197 ++ [row092]) basis199 [[0, 0, 0, 1, -1], [-1, 0, 0, 1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix197_3 : matrixChecks (basis197 ++ [row115]) basis203 [[0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [1, 0, 1, 0, 1], [0, 0, 0, 1, 0], [-1, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix197_4 : matrixChecks (basis197 ++ [row133]) basis202 [[1, 0, 0, 1, -1], [0, 0, 0, 1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total209 : sameRow row250 (combination basis209 [1, 0, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix209_0 : matrixChecks (basis209 ++ [row147]) basis0 [[1, 0, 0, 0, 1, 0, 1], [0, 1, 0, 0, 1, 0, 1], [0, 0, 1, 0, 1, 0, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, -1, 0, -1]] = true := by decide +kernel

theorem total221 : sameRow row153 (combination basis221 [0, 0, 0]) = true := by decide +kernel

theorem matrix221_0 : matrixChecks (basis221 ++ [row115]) basis222 [[0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix221_1 : matrixChecks (basis221 ++ [row116]) basis197 [[0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix221_2 : matrixChecks (basis221 ++ [row152]) basis223 [[1, 0, 0, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

end AbelianVoltage.H15
