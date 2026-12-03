import H7AData

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H7A

theorem leaf0 : matrixChecks basis0 (generators kind0) [[0, 1, 0], [0, 0, 1]] = true := by decide +kernel

theorem leaf1 : matrixChecks basis1 (generators kind2) [[0, 1], [1, 0]] = true := by decide +kernel

theorem leaf2 : matrixChecks basis2 (generators kind3) [[1, 0], [0, 1]] = true := by decide +kernel

theorem leaf3 : matrixChecks basis3 (generators kind4) [[1, 0], [0, 1]] = true := by decide +kernel

theorem leaf4 : matrixChecks basis4 (generators kind1) [[-1, 0], [0, 1]] = true := by decide +kernel

theorem leaf5 : matrixChecks basis5 (generators kind0) [[1, 0], [0, 1]] = true := by decide +kernel

theorem total6 : sameRow row008 (combination basis6 []) = true := by decide +kernel

theorem matrix6_0 : matrixChecks (basis6 ++ [row000]) basis7 [[-1]] = true := by decide +kernel

theorem matrix6_1 : matrixChecks (basis6 ++ [row001]) basis9 [[-1]] = true := by decide +kernel

theorem matrix6_2 : matrixChecks (basis6 ++ [row007]) basis12 [[-1]] = true := by decide +kernel

theorem total7 : sameRow row008 (combination basis7 [0]) = true := by decide +kernel

theorem matrix7_0 : matrixChecks (basis7 ++ [row001]) basis2 [[0, -1], [1, 1]] = true := by decide +kernel

theorem matrix7_1 : matrixChecks (basis7 ++ [row003]) basis8 [[1, 0], [1, 1]] = true := by decide +kernel

theorem matrix7_2 : matrixChecks (basis7 ++ [row005]) basis1 [[1, 0], [0, -1]] = true := by decide +kernel

theorem total8 : sameRow row012 (combination basis8 [0, 1]) = true := by decide +kernel

theorem matrix8_0 : matrixChecks (basis8 ++ [row007]) basis0 [[1, 0, 1], [0, 1, 1], [0, 0, -1]] = true := by decide +kernel

theorem total9 : sameRow row008 (combination basis9 [0]) = true := by decide +kernel

theorem matrix9_0 : matrixChecks (basis9 ++ [row004]) basis10 [[1, 0], [0, -1]] = true := by decide +kernel

theorem matrix9_1 : matrixChecks (basis9 ++ [row005]) basis3 [[1, 0], [0, -1]] = true := by decide +kernel

theorem matrix9_2 : matrixChecks (basis9 ++ [row006]) basis11 [[1, 0], [0, -1]] = true := by decide +kernel

theorem matrix9_3 : matrixChecks (basis9 ++ [row007]) basis2 [[1, 0], [0, -1]] = true := by decide +kernel

theorem total10 : sameRow row012 (combination basis10 [0, 1]) = true := by decide +kernel

theorem matrix10_0 : matrixChecks (basis10 ++ [row007]) basis0 [[1, 0, 0], [0, 1, 1], [0, 0, -1]] = true := by decide +kernel

theorem total11 : sameRow row010 (combination basis11 [0, 1]) = true := by decide +kernel

theorem matrix11_0 : matrixChecks (basis11 ++ [row007]) basis0 [[1, 0, 0], [0, 1, -1], [0, 0, -1]] = true := by decide +kernel

theorem total12 : sameRow row008 (combination basis12 [0]) = true := by decide +kernel

theorem matrix12_0 : matrixChecks (basis12 ++ [row001]) basis2 [[0, -1], [1, 0]] = true := by decide +kernel

theorem matrix12_1 : matrixChecks (basis12 ++ [row003]) basis4 [[0, -1], [1, 0]] = true := by decide +kernel

theorem matrix12_2 : matrixChecks (basis12 ++ [row005]) basis5 [[0, -1], [1, 0]] = true := by decide +kernel

end AbelianVoltage.H7A
