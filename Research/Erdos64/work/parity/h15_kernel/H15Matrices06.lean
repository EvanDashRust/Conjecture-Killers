import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf6 : matrixChecks basis6 (generators kind16) [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem leaf18 : matrixChecks basis18 (generators kind10) [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total30 : sameRow row257 (combination basis30 [1, 0, 1, 0, 0]) = true := by decide +kernel

theorem matrix30_0 : matrixChecks (basis30 ++ [row130]) basis1 [[1, 0, 1, 0, 0, 1], [0, 1, -1, 0, 0, -1], [0, 0, 0, 0, 0, -1], [0, 0, 1, 1, 0, 1], [0, 0, 0, 0, 1, 0], [0, 0, -1, 0, 0, -1]] = true := by decide +kernel

theorem total42 : sameRow row268 (combination basis42 [2, 1, 0, 0, 0]) = true := by decide +kernel

theorem matrix42_0 : matrixChecks (basis42 ++ [row000]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [2, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix42_1 : matrixChecks (basis42 ++ [row001]) basis43 [[1, 0, 0, 0, 0, 0], [2, 1, 0, 0, -1, 1], [2, 0, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix42_2 : matrixChecks (basis42 ++ [row007]) basis44 [[1, 0, 0, 0, 0, 0], [-1, 0, 0, 0, -1, -1], [-1, -1, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix42_3 : matrixChecks (basis42 ++ [row013]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [1, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix42_4 : matrixChecks (basis42 ++ [row037]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix42_5 : matrixChecks (basis42 ++ [row045]) basis4 [[1, 0, 0, 0, 0, 0], [1, 1, 0, 0, -1, 1], [1, 0, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix42_6 : matrixChecks (basis42 ++ [row049]) basis43 [[1, 0, 0, 0, 0, 0], [1, 1, 0, 0, -1, 1], [1, 0, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix42_7 : matrixChecks (basis42 ++ [row089]) basis4 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, -1, -1], [0, -1, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix42_8 : matrixChecks (basis42 ++ [row143]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total54 : sameRow row240 (combination basis54 [1, 0, -1, 0]) = true := by decide +kernel

theorem matrix54_0 : matrixChecks (basis54 ++ [row037]) basis47 [[0, 0, 1, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [1, 0, -1, 0, 1]] = true := by decide +kernel

theorem total66 : sameRow row250 (combination basis66 [1, 0, 0, 1, 1]) = true := by decide +kernel

theorem matrix66_0 : matrixChecks (basis66 ++ [row147]) basis2 [[1, 0, 0, 1, 1, 1], [0, 1, 0, 1, 1, 1], [0, 0, 1, 1, 1, 1], [0, 0, 0, 0, -1, -1], [0, 0, 0, -1, -1, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total78 : sameRow row230 (combination basis78 [1, 0, -1, 0, 1, -1]) = true := by decide +kernel

theorem matrix78_0 : matrixChecks (basis78 ++ [row148]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total90 : sameRow row254 (combination basis90 [1, 1, 0, 1]) = true := by decide +kernel

theorem matrix90_0 : matrixChecks (basis90 ++ [row003]) basis94 [[1, 0, 0, 0, 0], [-1, 0, 0, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix90_1 : matrixChecks (basis90 ++ [row018]) basis95 [[0, -1, 0, -1, -1], [-1, 0, 0, -1, -1], [0, 0, 1, 0, 0], [1, 1, 0, 1, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix90_2 : matrixChecks (basis90 ++ [row019]) basis95 [[0, -1, 0, 0, -1], [-1, 0, 0, 0, -1], [0, 0, 1, 0, 0], [1, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix90_3 : matrixChecks (basis90 ++ [row028]) basis95 [[0, 0, 0, 0, -1], [-1, 1, 0, 0, -1], [0, 0, 1, 0, 0], [1, 0, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix90_4 : matrixChecks (basis90 ++ [row062]) basis92 [[1, 0, 0, 0, 0], [1, 1, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix90_5 : matrixChecks (basis90 ++ [row063]) basis91 [[1, 0, 0, 0, 0], [1, 1, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix90_6 : matrixChecks (basis90 ++ [row089]) basis92 [[1, 0, 0, 0, 0], [0, 0, 0, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix90_7 : matrixChecks (basis90 ++ [row092]) basis94 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix90_8 : matrixChecks (basis90 ++ [row101]) basis92 [[1, 0, 0, 0, 0], [0, 1, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix90_9 : matrixChecks (basis90 ++ [row143]) basis95 [[1, -1, 0, 0, -1], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total102 : sameRow row110 (combination basis102 [0, -1, 0, -1, 0]) = true := by decide +kernel

theorem matrix102_0 : matrixChecks (basis102 ++ [row109]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, 0, -1, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -1, 0, -1, 0, -1]] = true := by decide +kernel

theorem total114 : sameRow row230 (combination basis114 [1, 0, -1, 0, -1]) = true := by decide +kernel

theorem matrix114_0 : matrixChecks (basis114 ++ [row148]) basis14 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 1]] = true := by decide +kernel

theorem total126 : sameRow row251 (combination basis126 [1, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix126_0 : matrixChecks (basis126 ++ [row148]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total138 : sameRow row153 (combination basis138 [0, 0, 0]) = true := by decide +kernel

theorem matrix138_0 : matrixChecks (basis138 ++ [row115]) basis139 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix138_1 : matrixChecks (basis138 ++ [row116]) basis109 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix138_2 : matrixChecks (basis138 ++ [row152]) basis140 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1], [0, 0, 0, -1]] = true := by decide +kernel

theorem total150 : sameRow row259 (combination basis150 [1, 1, -1, 0]) = true := by decide +kernel

theorem matrix150_0 : matrixChecks (basis150 ++ [row109]) basis25 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, -1, 1, 0, -1], [0, -1, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total162 : sameRow row263 (combination basis162 [1, 1, 0, 0, 0, 0]) = true := by decide +kernel

theorem matrix162_0 : matrixChecks (basis162 ++ [row089]) basis0 [[1, 1, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0, 1], [0, 1, 0, 1, 0, 0, 1], [0, 1, 0, 0, 1, 0, 1], [0, 0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total174 : sameRow row251 (combination basis174 [1, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix174_0 : matrixChecks (basis174 ++ [row148]) basis2 [[1, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 1], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total186 : sameRow row153 (combination basis186 [0, 0, 0]) = true := by decide +kernel

theorem matrix186_0 : matrixChecks (basis186 ++ [row115]) basis187 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix186_1 : matrixChecks (basis186 ++ [row116]) basis159 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix186_2 : matrixChecks (basis186 ++ [row152]) basis188 [[1, 0, 0, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total198 : sameRow row080 (combination basis198 [-2, 1, 0, 0, 1]) = true := by decide +kernel

theorem matrix198_0 : matrixChecks (basis198 ++ [row092]) basis18 [[0, 0, 0, 0, 1, -1], [-2, 1, 0, 0, 2, -2], [0, 0, 1, 0, 0, 0], [-1, 0, 0, 1, 1, -1], [0, 0, 0, 0, 1, 0], [1, 0, 0, 0, -1, 1]] = true := by decide +kernel

theorem total210 : sameRow row264 (combination basis210 [1, 1, 0, 0, 0, 1]) = true := by decide +kernel

theorem matrix210_0 : matrixChecks (basis210 ++ [row090]) basis0 [[1, 1, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, -1], [0, -1, 1, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 1, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total222 : sameRow row108 (combination basis222 [-1, 0, -1, 0]) = true := by decide +kernel

theorem matrix222_0 : matrixChecks (basis222 ++ [row109]) basis203 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [-1, 0, 0, 0, -1], [0, 0, 0, 1, 0], [1, 0, 1, 0, 1]] = true := by decide +kernel

end AbelianVoltage.H15
