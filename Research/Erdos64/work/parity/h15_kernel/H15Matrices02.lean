import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf2 : matrixChecks basis2 (generators kind2) [[1, 0, 0, 0, 0, 0], [0, -1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem leaf14 : matrixChecks basis14 (generators kind5) [[1, 0, 0, 0, 0, 0], [0, -1, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total26 : sameRow row236 (combination basis26 [1, 0, -1, 0, 2, 1]) = true := by decide +kernel

theorem matrix26_0 : matrixChecks (basis26 ++ [row148]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, -1, 0, -1], [0, 0, 1, 0, -2, 0, -2], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem total38 : sameRow row202 (combination basis38 [0, 1, -1, 1, 1]) = true := by decide +kernel

theorem matrix38_0 : matrixChecks (basis38 ++ [row115]) basis4 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 1, -1, 1, 0, 1], [0, 0, 0, 0, 1, 0], [0, -1, 1, 0, 0, -1]] = true := by decide +kernel

theorem matrix38_1 : matrixChecks (basis38 ++ [row124]) basis1 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 1, -1, 1, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix38_2 : matrixChecks (basis38 ++ [row125]) basis40 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 1, -1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix38_3 : matrixChecks (basis38 ++ [row143]) basis1 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix38_4 : matrixChecks (basis38 ++ [row145]) basis39 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix38_5 : matrixChecks (basis38 ++ [row148]) basis4 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, -1, 0, -1], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0], [0, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem total50 : sameRow row168 (combination basis50 [0, 0, 1, 0, -1, 1]) = true := by decide +kernel

theorem matrix50_0 : matrixChecks (basis50 ++ [row099]) basis7 [[1, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, -1], [0, -1, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix50_1 : matrixChecks (basis50 ++ [row100]) basis8 [[1, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 1, -1], [0, -1, 1, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix50_2 : matrixChecks (basis50 ++ [row103]) basis2 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, -1, -1, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix50_3 : matrixChecks (basis50 ++ [row113]) basis2 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 1, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem matrix50_4 : matrixChecks (basis50 ++ [row114]) basis2 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, -1, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix50_5 : matrixChecks (basis50 ++ [row116]) basis2 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 1, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem matrix50_6 : matrixChecks (basis50 ++ [row137]) basis7 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix50_7 : matrixChecks (basis50 ++ [row138]) basis8 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 1, -1], [0, 0, 1, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix50_8 : matrixChecks (basis50 ++ [row152]) basis2 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total62 : sameRow row238 (combination basis62 [1, 0, -1, 0]) = true := by decide +kernel

theorem matrix62_0 : matrixChecks (basis62 ++ [row037]) basis63 [[2, 0, -1, 0, 1], [0, 1, 0, 0, 0], [2, 0, -1, 0, 2], [-1, 0, 1, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total74 : sameRow row108 (combination basis74 [0, -1, 0, -1]) = true := by decide +kernel

theorem matrix74_0 : matrixChecks (basis74 ++ [row109]) basis32 [[1, 0, 0, 0, 0], [0, 2, 0, 1, 1], [0, 0, 1, 0, 0], [0, -2, 0, -1, -2], [0, 1, 0, 1, 1]] = true := by decide +kernel

theorem total86 : sameRow row240 (combination basis86 [1, 0, -1, 0, 0]) = true := by decide +kernel

theorem matrix86_0 : matrixChecks (basis86 ++ [row037]) basis2 [[0, 0, 1, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [1, 0, -1, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total98 : sameRow row153 (combination basis98 [0, 0, 0]) = true := by decide +kernel

theorem matrix98_0 : matrixChecks (basis98 ++ [row109]) basis99 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix98_1 : matrixChecks (basis98 ++ [row116]) basis100 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix98_2 : matrixChecks (basis98 ++ [row147]) basis105 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]] = true := by decide +kernel

theorem total110 : sameRow row236 (combination basis110 [1, 0, -1, 0, 2]) = true := by decide +kernel

theorem matrix110_0 : matrixChecks (basis110 ++ [row148]) basis14 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, -1, -1], [0, 0, 1, 0, -2, -2], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 1]] = true := by decide +kernel

theorem total122 : sameRow row260 (combination basis122 [1, 1, -1, 0, 0, 1]) = true := by decide +kernel

theorem matrix122_0 : matrixChecks (basis122 ++ [row116]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 1, -1, 0, 0, 1, 1], [0, 1, -1, 0, 0, 0, 1]] = true := by decide +kernel

theorem total134 : sameRow row243 (combination basis134 [1, 0, 0, 0, -1, 0]) = true := by decide +kernel

theorem matrix134_0 : matrixChecks (basis134 ++ [row148]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, -1, 0, -1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total146 : sameRow row153 (combination basis146 [0, 0]) = true := by decide +kernel

theorem matrix146_0 : matrixChecks (basis146 ++ [row109]) basis147 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem matrix146_1 : matrixChecks (basis146 ++ [row116]) basis148 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem matrix146_2 : matrixChecks (basis146 ++ [row147]) basis151 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem total158 : sameRow row153 (combination basis158 [0, 0, 0]) = true := by decide +kernel

theorem matrix158_0 : matrixChecks (basis158 ++ [row115]) basis166 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix158_1 : matrixChecks (basis158 ++ [row116]) basis159 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix158_2 : matrixChecks (basis158 ++ [row152]) basis173 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total170 : sameRow row149 (combination basis170 [0, 0, 0, -1, 1]) = true := by decide +kernel

theorem matrix170_0 : matrixChecks (basis170 ++ [row022]) basis171 [[0, 0, 0, -1, 0, -1], [-1, 1, 0, -1, 0, -1], [-1, 0, 1, -1, 0, -1], [-1, 0, 0, -1, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix170_1 : matrixChecks (basis170 ++ [row023]) basis5 [[0, 0, 0, -1, 0, -1], [-1, 1, 0, -1, 0, -1], [-1, 0, 1, -1, 0, -1], [-1, 0, 0, -1, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix170_2 : matrixChecks (basis170 ++ [row028]) basis5 [[0, 0, 0, 0, 0, -1], [-1, 1, 0, 0, 0, -1], [-1, 0, 1, 0, 0, -1], [-1, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix170_3 : matrixChecks (basis170 ++ [row029]) basis172 [[0, 0, 0, 0, 0, -1], [-1, 1, 0, 0, 0, -1], [-1, 0, 1, 0, 0, -1], [-1, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix170_4 : matrixChecks (basis170 ++ [row147]) basis17 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, 1], [0, 0, 1, 1, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, -1, 0, -1]] = true := by decide +kernel

theorem matrix170_5 : matrixChecks (basis170 ++ [row152]) basis17 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total182 : sameRow row255 (combination basis182 [1, 0, 1, 0, 0, 0]) = true := by decide +kernel

theorem matrix182_0 : matrixChecks (basis182 ++ [row134]) basis0 [[1, 0, 1, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 1, 1, 0, 0, 1], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total194 : sameRow row260 (combination basis194 [1, 1, -1, 0, 1, -1]) = true := by decide +kernel

theorem matrix194_0 : matrixChecks (basis194 ++ [row116]) basis0 [[1, 1, -1, 0, 0, -1, 1], [0, 2, -1, 0, 0, -1, 1], [0, 2, -1, 0, 0, -2, 2], [0, 1, -1, 0, 0, -1, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total206 : sameRow row266 (combination basis206 [2, 0, -1, -1, 0, 0]) = true := by decide +kernel

theorem matrix206_0 : matrixChecks (basis206 ++ [row037]) basis0 [[0, 0, 0, 1, 0, 0, -1], [-2, 1, 0, 2, 0, 0, -2], [-2, 0, 1, 2, 0, 0, -2], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [1, 0, 0, -1, 0, 0, 1]] = true := by decide +kernel

theorem total218 : sameRow row153 (combination basis218 [0, 0, 0]) = true := by decide +kernel

theorem matrix218_0 : matrixChecks (basis218 ++ [row012]) basis219 [[-1, 1, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix218_1 : matrixChecks (basis218 ++ [row037]) basis100 [[0, 1, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix218_2 : matrixChecks (basis218 ++ [row061]) basis220 [[1, 1, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix218_3 : matrixChecks (basis218 ++ [row109]) basis197 [[1, 0, 0, 0], [0, 1, 0, 0], [-1, 0, 0, -1], [0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
