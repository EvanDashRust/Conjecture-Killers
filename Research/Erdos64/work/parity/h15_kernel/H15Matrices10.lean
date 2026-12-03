import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf10 : matrixChecks basis10 (generators kind1) [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, -1, 0, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total22 : sameRow row153 (combination basis22 [0, 0]) = true := by decide +kernel

theorem matrix22_0 : matrixChecks (basis22 ++ [row115]) basis45 [[1, 0, 0], [0, 0, -1], [0, 1, 1]] = true := by decide +kernel

theorem matrix22_1 : matrixChecks (basis22 ++ [row116]) basis23 [[1, 0, 0], [0, 0, -1], [0, 1, 1]] = true := by decide +kernel

theorem matrix22_2 : matrixChecks (basis22 ++ [row152]) basis61 [[1, 0, 0], [0, 1, 0], [0, 0, -1]] = true := by decide +kernel

theorem total34 : sameRow row263 (combination basis34 [1, 1, 0, 0, 0, 1]) = true := by decide +kernel

theorem matrix34_0 : matrixChecks (basis34 ++ [row089]) basis0 [[1, 1, 0, 0, 0, 1, 1], [0, 0, 0, 0, 0, -1, -1], [0, -1, 1, 0, 0, -1, -1], [0, 1, 0, 1, 0, 1, 1], [0, 0, 0, 0, 1, 0, 0], [0, -1, 0, 0, 0, -1, -1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total46 : sameRow row238 (combination basis46 [1, 0, -1, 0]) = true := by decide +kernel

theorem matrix46_0 : matrixChecks (basis46 ++ [row037]) basis47 [[2, 0, -1, 0, 1], [0, 1, 0, 0, 0], [2, 0, -1, 0, 2], [0, 0, 0, 1, 0], [-1, 0, 1, 0, -1]] = true := by decide +kernel

theorem total58 : sameRow row262 (combination basis58 [1, 1, 0, -1, 1, -1]) = true := by decide +kernel

theorem matrix58_0 : matrixChecks (basis58 ++ [row037]) basis0 [[1, 0, 0, 0, 0, 0, 0], [1, 1, 0, -1, 0, 0, 1], [1, 0, 1, -1, 0, 0, 1], [1, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [-1, 0, 0, 1, 0, 0, -1]] = true := by decide +kernel

theorem total70 : sameRow row204 (combination basis70 [0, 1, 1, 1, 0]) = true := by decide +kernel

theorem matrix70_0 : matrixChecks (basis70 ++ [row115]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 1, 1, 0, 0, 1], [0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total82 : sameRow row153 (combination basis82 [0, 0]) = true := by decide +kernel

theorem matrix82_0 : matrixChecks (basis82 ++ [row115]) basis83 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem matrix82_1 : matrixChecks (basis82 ++ [row116]) basis23 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem matrix82_2 : matrixChecks (basis82 ++ [row152]) basis87 [[1, 0, 0], [0, 1, 1], [0, 0, -1]] = true := by decide +kernel

theorem total94 : sameRow row263 (combination basis94 [1, 1, 0, 0, 1]) = true := by decide +kernel

theorem matrix94_0 : matrixChecks (basis94 ++ [row089]) basis12 [[1, 1, 0, 0, 1, 1], [0, 0, 0, 0, -1, -1], [0, 1, 1, 0, 1, 1], [0, 0, 0, 1, 0, 0], [0, -1, 0, 0, -1, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total106 : sameRow row108 (combination basis106 [0, -1, 0, -1, 0]) = true := by decide +kernel

theorem matrix106_0 : matrixChecks (basis106 ++ [row109]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, -1, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0], [0, 1, 0, 1, 0, 1]] = true := by decide +kernel

theorem total118 : sameRow row248 (combination basis118 [1, 0, 0, 0, 0, 1]) = true := by decide +kernel

theorem matrix118_0 : matrixChecks (basis118 ++ [row152]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 1], [0, 0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total130 : sameRow row110 (combination basis130 [0, -1, 0, -1]) = true := by decide +kernel

theorem matrix130_0 : matrixChecks (basis130 ++ [row109]) basis115 [[1, 0, 0, 0, 0], [0, 0, 0, -1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, -1, 0, -1, -1]] = true := by decide +kernel

theorem total142 : sameRow row234 (combination basis142 [1, 0, -1, 0, 1, -1]) = true := by decide +kernel

theorem matrix142_0 : matrixChecks (basis142 ++ [row150]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total154 : sameRow row061 (combination basis154 [-1, 1, 1, 0, 0]) = true := by decide +kernel

theorem matrix154_0 : matrixChecks (basis154 ++ [row109]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, -1, 0, 0, -1], [0, 1, 1, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total166 : sameRow row035 (combination basis166 [-1, 0, -1, 2]) = true := by decide +kernel

theorem matrix166_0 : matrixChecks (basis166 ++ [row005]) basis167 [[1, 0, 0, 0, 0], [-1, 0, -1, 1, -1], [-1, -1, -1, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix166_1 : matrixChecks (basis166 ++ [row006]) basis167 [[1, 0, 0, 0, 0], [-1, 0, -1, 2, -1], [-1, -1, -1, 2, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix166_2 : matrixChecks (basis166 ++ [row024]) basis47 [[0, 0, -1, 1, -1], [0, 1, 0, 0, 0], [-1, 0, -1, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix166_3 : matrixChecks (basis166 ++ [row028]) basis47 [[0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [-1, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix166_4 : matrixChecks (basis166 ++ [row030]) basis47 [[0, 0, 0, 1, -1], [0, 1, 0, 0, 0], [-1, 0, 0, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix166_5 : matrixChecks (basis166 ++ [row067]) basis170 [[1, 0, 0, 0, 0], [1, 0, 0, 0, 1], [1, -1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix166_6 : matrixChecks (basis166 ++ [row087]) basis167 [[1, 0, 0, 0, 0], [0, 0, -1, 1, -1], [0, -1, -1, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix166_7 : matrixChecks (basis166 ++ [row089]) basis167 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, -1, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix166_8 : matrixChecks (basis166 ++ [row097]) basis170 [[1, 0, 0, 0, 0], [0, 0, -1, 1, -1], [0, -1, -1, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total178 : sameRow row110 (combination basis178 [0, -1, -1, 0]) = true := by decide +kernel

theorem matrix178_0 : matrixChecks (basis178 ++ [row109]) basis165 [[1, 0, 0, 0, 0], [0, 0, -1, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, -1, -1, 0, -1]] = true := by decide +kernel

theorem total190 : sameRow row257 (combination basis190 [1, 0, 1, 0, 0, 1]) = true := by decide +kernel

theorem matrix190_0 : matrixChecks (basis190 ++ [row130]) basis0 [[1, 0, 1, 0, 0, 1, 1], [0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1, -1], [0, 0, 1, 0, 0, 1, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total202 : sameRow row140 (combination basis202 [0, -1, 1, 1, 0]) = true := by decide +kernel

theorem matrix202_0 : matrixChecks (basis202 ++ [row152]) basis18 [[1, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 1], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total214 : sameRow row264 (combination basis214 [1, 1, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix214_0 : matrixChecks (basis214 ++ [row090]) basis0 [[1, 1, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total226 : sameRow row260 (combination basis226 [1, 1, 0, 0, 1, -1]) = true := by decide +kernel

theorem matrix226_0 : matrixChecks (basis226 ++ [row116]) basis0 [[1, 1, 0, 0, 0, -1, 1], [0, 1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
