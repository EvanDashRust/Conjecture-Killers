import H7BData

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H7B

theorem leaf0 : matrixChecks basis0 (generators kind0) [[-1, 1, 0], [0, 0, 1]] = true := by decide +kernel

theorem leaf1 : matrixChecks basis1 (generators kind1) [[0, 1], [1, 0]] = true := by decide +kernel

theorem leaf2 : matrixChecks basis2 (generators kind4) [[1, 0], [0, 1]] = true := by decide +kernel

theorem leaf3 : matrixChecks basis3 (generators kind5) [[1, 0], [0, 1]] = true := by decide +kernel

theorem leaf4 : matrixChecks basis4 (generators kind2) [[1, 0], [0, -1]] = true := by decide +kernel

theorem leaf5 : matrixChecks basis5 (generators kind0) [[-1, 0], [0, 1]] = true := by decide +kernel

theorem leaf6 : matrixChecks basis6 (generators kind3) [[1, 0], [0, 1]] = true := by decide +kernel

theorem total7 : sameRow row009 (combination basis7 []) = true := by decide +kernel

theorem matrix7_0 : matrixChecks (basis7 ++ [row000]) basis8 [[-1]] = true := by decide +kernel

theorem matrix7_1 : matrixChecks (basis7 ++ [row001]) basis10 [[-1]] = true := by decide +kernel

theorem matrix7_2 : matrixChecks (basis7 ++ [row008]) basis11 [[-1]] = true := by decide +kernel

theorem total8 : sameRow row009 (combination basis8 [0]) = true := by decide +kernel

theorem matrix8_0 : matrixChecks (basis8 ++ [row001]) basis2 [[0, -1], [1, 1]] = true := by decide +kernel

theorem matrix8_1 : matrixChecks (basis8 ++ [row004]) basis9 [[1, 0], [1, 1]] = true := by decide +kernel

theorem matrix8_2 : matrixChecks (basis8 ++ [row006]) basis1 [[1, 0], [0, -1]] = true := by decide +kernel

theorem total9 : sameRow row018 (combination basis9 [2, -1]) = true := by decide +kernel

theorem matrix9_0 : matrixChecks (basis9 ++ [row003]) basis0 [[2, -1, 1], [1, 0, 1], [-1, 1, -1]] = true := by decide +kernel

theorem total10 : sameRow row009 (combination basis10 [0]) = true := by decide +kernel

theorem matrix10_0 : matrixChecks (basis10 ++ [row006]) basis3 [[1, 0], [0, -1]] = true := by decide +kernel

theorem matrix10_1 : matrixChecks (basis10 ++ [row007]) basis4 [[1, 0], [0, -1]] = true := by decide +kernel

theorem matrix10_2 : matrixChecks (basis10 ++ [row008]) basis2 [[1, 0], [0, -1]] = true := by decide +kernel

theorem total11 : sameRow row009 (combination basis11 [0]) = true := by decide +kernel

theorem matrix11_0 : matrixChecks (basis11 ++ [row001]) basis2 [[0, -1], [1, 0]] = true := by decide +kernel

theorem matrix11_1 : matrixChecks (basis11 ++ [row004]) basis5 [[0, -1], [1, 0]] = true := by decide +kernel

theorem matrix11_2 : matrixChecks (basis11 ++ [row006]) basis6 [[0, -1], [1, 0]] = true := by decide +kernel

end AbelianVoltage.H7B
