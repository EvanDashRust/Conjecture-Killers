import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf11 : matrixChecks basis11 (generators kind14) [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total23 : sameRow row153 (combination basis23 [0, 0, 0]) = true := by decide +kernel

theorem matrix23_0 : matrixChecks (basis23 ++ [row036]) basis35 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix23_1 : matrixChecks (basis23 ++ [row037]) basis28 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix23_2 : matrixChecks (basis23 ++ [row038]) basis24 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix23_3 : matrixChecks (basis23 ++ [row150]) basis36 [[1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total35 : sameRow row240 (combination basis35 [1, 0, -1, 0]) = true := by decide +kernel

theorem matrix35_0 : matrixChecks (basis35 ++ [row037]) basis25 [[0, 0, 1, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [1, 0, -1, 0, 1]] = true := by decide +kernel

theorem total47 : sameRow row115 (combination basis47 [0, -1, 0, 0, 0]) = true := by decide +kernel

theorem matrix47_0 : matrixChecks (basis47 ++ [row077]) basis5 [[1, 0, 0, 0, 0, 0], [0, -1, 0, 0, 0, -1], [0, -2, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix47_1 : matrixChecks (basis47 ++ [row078]) basis6 [[1, 0, 0, 0, 0, 0], [0, -1, 0, 0, 0, -1], [0, -2, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix47_2 : matrixChecks (basis47 ++ [row079]) basis49 [[1, 0, 0, 0, 0, 0], [0, -1, 0, 0, 0, -1], [0, -2, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix47_3 : matrixChecks (basis47 ++ [row088]) basis48 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, -1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix47_4 : matrixChecks (basis47 ++ [row089]) basis5 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, -1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix47_5 : matrixChecks (basis47 ++ [row090]) basis6 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, -1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix47_6 : matrixChecks (basis47 ++ [row116]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 1, 0, 0, 0, 1]] = true := by decide +kernel

theorem matrix47_7 : matrixChecks (basis47 ++ [row117]) basis50 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 1, 0, 0, 0, 1]] = true := by decide +kernel

theorem matrix47_8 : matrixChecks (basis47 ++ [row151]) basis50 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix47_9 : matrixChecks (basis47 ++ [row152]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total59 : sameRow row266 (combination basis59 [2, 0, -1, -1, 0, 0]) = true := by decide +kernel

theorem matrix59_0 : matrixChecks (basis59 ++ [row037]) basis0 [[1, 0, 0, 0, 0, 0, 0], [-1, 1, 0, 1, 0, 0, -1], [-1, 0, 1, 1, 0, 0, -1], [1, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [1, 0, 0, -1, 0, 0, 1]] = true := by decide +kernel

theorem total71 : sameRow row153 (combination basis71 [0, 0]) = true := by decide +kernel

theorem matrix71_0 : matrixChecks (basis71 ++ [row012]) basis81 [[1, 0, 0], [0, 1, 0], [1, 1, 1]] = true := by decide +kernel

theorem matrix71_1 : matrixChecks (basis71 ++ [row037]) basis73 [[1, 0, 0], [0, 1, 0], [1, 0, 1]] = true := by decide +kernel

theorem matrix71_2 : matrixChecks (basis71 ++ [row061]) basis72 [[1, 0, 0], [0, 1, 0], [1, -1, 1]] = true := by decide +kernel

theorem matrix71_3 : matrixChecks (basis71 ++ [row109]) basis23 [[1, 0, 0], [0, 1, 0], [0, -1, -1]] = true := by decide +kernel

theorem total83 : sameRow row108 (combination basis83 [0, -1, -1]) = true := by decide +kernel

theorem matrix83_0 : matrixChecks (basis83 ++ [row109]) basis84 [[1, 0, 0, 0], [0, 1, 0, 0], [0, -1, 0, -1], [0, 1, 1, 1]] = true := by decide +kernel

theorem total95 : sameRow row166 (combination basis95 [0, 1, -1, 0, 0]) = true := by decide +kernel

theorem matrix95_0 : matrixChecks (basis95 ++ [row096]) basis12 [[1, 0, 0, 0, 0, 0], [0, 1, -1, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix95_1 : matrixChecks (basis95 ++ [row104]) basis2 [[1, 0, 0, 0, 0, 0], [0, -1, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix95_2 : matrixChecks (basis95 ++ [row109]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, -1, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix95_3 : matrixChecks (basis95 ++ [row115]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix95_4 : matrixChecks (basis95 ++ [row136]) basis13 [[1, 0, 0, 0, 0, 0], [0, 1, -1, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix95_5 : matrixChecks (basis95 ++ [row137]) basis13 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total107 : sameRow row153 (combination basis107 [0, 0]) = true := by decide +kernel

theorem matrix107_0 : matrixChecks (basis107 ++ [row109]) basis108 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem matrix107_1 : matrixChecks (basis107 ++ [row116]) basis128 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem matrix107_2 : matrixChecks (basis107 ++ [row147]) basis138 [[1, 0, 0], [0, 1, 0], [0, 0, -1]] = true := by decide +kernel

theorem total119 : sameRow row264 (combination basis119 [1, 1, 0, 0, 0, 1]) = true := by decide +kernel

theorem matrix119_0 : matrixChecks (basis119 ++ [row090]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, -1, 1, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 1, 0, 0, 0, 1, 1], [0, 1, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total131 : sameRow row261 (combination basis131 [1, 1, 1, 1]) = true := by decide +kernel

theorem matrix131_0 : matrixChecks (basis131 ++ [row008]) basis103 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [-1, -1, -1, -1, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix131_1 : matrixChecks (basis131 ++ [row009]) basis103 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [-1, -1, 0, -1, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix131_2 : matrixChecks (basis131 ++ [row025]) basis103 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [-1, 0, 0, -1, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix131_3 : matrixChecks (basis131 ++ [row026]) basis103 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [-1, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix131_4 : matrixChecks (basis131 ++ [row041]) basis135 [[1, 0, 0, 0, 0], [1, 1, 1, 0, 1], [1, 0, 1, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix131_5 : matrixChecks (basis131 ++ [row042]) basis135 [[1, 0, 0, 0, 0], [1, 1, 0, 0, 1], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix131_6 : matrixChecks (basis131 ++ [row089]) basis132 [[1, 0, 0, 0, 0], [0, 0, 0, -1, -1], [0, -1, 0, -1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix131_7 : matrixChecks (basis131 ++ [row137]) basis132 [[1, 0, 0, 0, 0], [0, 1, 1, 0, -1], [0, 0, 1, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix131_8 : matrixChecks (basis131 ++ [row139]) basis135 [[1, 0, 0, 0, 0], [0, 1, 1, 0, -1], [0, 0, 1, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix131_9 : matrixChecks (basis131 ++ [row150]) basis103 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total143 : sameRow row260 (combination basis143 [1, 1, -1, 0, 0, -1]) = true := by decide +kernel

theorem matrix143_0 : matrixChecks (basis143 ++ [row116]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, -1, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 1, -1, 0, 0, -1, 1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total155 : sameRow row259 (combination basis155 [1, 1, 1, 0, 0]) = true := by decide +kernel

theorem matrix155_0 : matrixChecks (basis155 ++ [row109]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, -1, 0, 0, -1], [0, -1, -1, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total167 : sameRow row214 (combination basis167 [0, 1, 0, 0, 0]) = true := by decide +kernel

theorem matrix167_0 : matrixChecks (basis167 ++ [row028]) basis5 [[0, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix167_1 : matrixChecks (basis167 ++ [row029]) basis169 [[0, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix167_2 : matrixChecks (basis167 ++ [row065]) basis168 [[0, 1, 0, 0, -1, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 1, 0, 0, -1, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix167_3 : matrixChecks (basis167 ++ [row066]) basis5 [[0, 1, 0, 0, -1, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 1, 0, 0, -1, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix167_4 : matrixChecks (basis167 ++ [row092]) basis16 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, -1], [0, -1, 1, 0, 1, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 1, 0, 0, -1, 1]] = true := by decide +kernel

theorem matrix167_5 : matrixChecks (basis167 ++ [row152]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total179 : sameRow row060 (combination basis179 [-1, 1, 2, 1]) = true := by decide +kernel

theorem matrix179_0 : matrixChecks (basis179 ++ [row016]) basis180 [[1, 0, 0, 0, 0], [-1, 1, 1, 0, -1], [-1, 0, 1, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix179_1 : matrixChecks (basis179 ++ [row017]) basis180 [[1, 0, 0, 0, 0], [-1, 1, 2, 0, -1], [-1, 0, 2, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix179_2 : matrixChecks (basis179 ++ [row028]) basis103 [[0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [-1, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix179_3 : matrixChecks (basis179 ++ [row030]) basis103 [[0, 0, 1, 0, -1], [0, 1, 0, 0, 0], [-1, 0, 1, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix179_4 : matrixChecks (basis179 ++ [row031]) basis103 [[0, 0, 1, 1, -1], [0, 1, 0, 0, 0], [-1, 0, 1, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix179_5 : matrixChecks (basis179 ++ [row056]) basis103 [[0, 1, 1, 1, -1], [0, 1, 0, 0, 0], [-1, 1, 1, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix179_6 : matrixChecks (basis179 ++ [row067]) basis183 [[1, 0, 0, 0, 0], [1, 0, 0, -1, 1], [1, -1, 0, -1, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix179_7 : matrixChecks (basis179 ++ [row089]) basis180 [[1, 0, 0, 0, 0], [0, 0, 0, -1, -1], [0, -1, 0, -1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix179_8 : matrixChecks (basis179 ++ [row133]) basis180 [[1, 0, 0, 0, 0], [0, 1, 1, 0, -1], [0, 0, 1, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix179_9 : matrixChecks (basis179 ++ [row139]) basis183 [[1, 0, 0, 0, 0], [0, 1, 1, 0, -1], [0, 0, 1, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total191 : sameRow row260 (combination basis191 [1, 1, -1, 0, 1, -1]) = true := by decide +kernel

theorem matrix191_0 : matrixChecks (basis191 ++ [row116]) basis0 [[1, 1, -1, 0, 0, -1, 1], [0, 1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, -1, 1], [0, 1, -1, 0, 0, -1, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total203 : sameRow row177 (combination basis203 [0, 2, -1, 1, 0]) = true := by decide +kernel

theorem matrix203_0 : matrixChecks (basis203 ++ [row037]) basis2 [[0, 1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix203_1 : matrixChecks (basis203 ++ [row039]) basis2 [[0, 2, -1, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix203_2 : matrixChecks (basis203 ++ [row040]) basis2 [[0, 2, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix203_3 : matrixChecks (basis203 ++ [row068]) basis19 [[1, 0, 1, -1, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix203_4 : matrixChecks (basis203 ++ [row069]) basis19 [[1, 0, 1, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix203_5 : matrixChecks (basis203 ++ [row070]) basis19 [[1, 1, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix203_6 : matrixChecks (basis203 ++ [row072]) basis19 [[1, 2, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix203_7 : matrixChecks (basis203 ++ [row089]) basis18 [[0, 0, 0, 0, -1, -1], [-1, 0, 0, 0, -1, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix203_8 : matrixChecks (basis203 ++ [row095]) basis18 [[0, 1, -1, 0, -1, -1], [-1, 1, -1, 0, -1, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix203_9 : matrixChecks (basis203 ++ [row102]) basis18 [[0, 2, -1, 1, -1, -1], [-1, 2, -1, 1, -1, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total215 : sameRow row225 (combination basis215 [2, -2, 0, 1, 1]) = true := by decide +kernel

theorem matrix215_0 : matrixChecks (basis215 ++ [row028]) basis10 [[0, 0, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix215_1 : matrixChecks (basis215 ++ [row055]) basis216 [[1, -1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix215_2 : matrixChecks (basis215 ++ [row057]) basis10 [[1, -1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix215_3 : matrixChecks (basis215 ++ [row058]) basis10 [[1, -1, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix215_4 : matrixChecks (basis215 ++ [row059]) basis217 [[1, -1, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix215_5 : matrixChecks (basis215 ++ [row075]) basis10 [[2, -2, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix215_6 : matrixChecks (basis215 ++ [row106]) basis18 [[1, 0, 0, 0, 0, 0], [-1, 2, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0], [-1, 1, 0, 0, -1, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix215_7 : matrixChecks (basis215 ++ [row115]) basis18 [[1, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [1, -1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix215_8 : matrixChecks (basis215 ++ [row147]) basis18 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, -1, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total227 : sameRow row177 (combination basis227 [0, 2, -1, 1, 0]) = true := by decide +kernel

theorem matrix227_0 : matrixChecks (basis227 ++ [row037]) basis13 [[0, 1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix227_1 : matrixChecks (basis227 ++ [row039]) basis13 [[0, 2, -1, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix227_2 : matrixChecks (basis227 ++ [row040]) basis13 [[0, 2, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix227_3 : matrixChecks (basis227 ++ [row068]) basis228 [[0, 0, 1, -1, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix227_4 : matrixChecks (basis227 ++ [row069]) basis228 [[0, 0, 1, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix227_5 : matrixChecks (basis227 ++ [row070]) basis228 [[0, 1, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix227_6 : matrixChecks (basis227 ++ [row072]) basis228 [[0, 2, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix227_7 : matrixChecks (basis227 ++ [row089]) basis18 [[0, 0, 0, 0, -1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix227_8 : matrixChecks (basis227 ++ [row095]) basis18 [[0, 1, -1, 0, -1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix227_9 : matrixChecks (basis227 ++ [row102]) basis18 [[0, 2, -1, 1, -1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
