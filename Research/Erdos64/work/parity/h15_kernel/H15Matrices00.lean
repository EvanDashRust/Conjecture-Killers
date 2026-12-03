import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf0 : matrixChecks basis0 (generators kind0) [[0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [-1, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem leaf12 : matrixChecks basis12 (generators kind12) [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total24 : sameRow row238 (combination basis24 [1, 0, -1, 0]) = true := by decide +kernel

theorem matrix24_0 : matrixChecks (basis24 ++ [row037]) basis25 [[2, 0, -1, 0, 1], [0, 1, 0, 0, 0], [2, 0, -1, 0, 2], [0, 0, 0, 1, 0], [-1, 0, 1, 0, -1]] = true := by decide +kernel

theorem total36 : sameRow row119 (combination basis36 [0, -1, 0, 1]) = true := by decide +kernel

theorem matrix36_0 : matrixChecks (basis36 ++ [row080]) basis37 [[1, 0, 0, 0, 0], [0, -1, 0, 1, -1], [0, -2, 0, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix36_1 : matrixChecks (basis36 ++ [row083]) basis42 [[1, 0, 0, 0, 0], [0, -1, 0, 0, -1], [0, 2, 1, 0, 1], [0, 0, 0, 1, 0], [0, -2, 0, 0, -1]] = true := by decide +kernel

theorem matrix36_2 : matrixChecks (basis36 ++ [row092]) basis38 [[1, 0, 0, 0, 0], [0, 0, 0, 1, -1], [0, -1, 0, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix36_3 : matrixChecks (basis36 ++ [row115]) basis42 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 1, 1, 0, 1], [0, 0, 0, 1, 0], [0, -1, 0, 0, -1]] = true := by decide +kernel

theorem matrix36_4 : matrixChecks (basis36 ++ [row133]) basis41 [[1, 0, 0, 0, 0], [0, 1, 0, 1, -1], [0, 0, 0, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total48 : sameRow row235 (combination basis48 [1, 0, -1, 0, 1, 0]) = true := by decide +kernel

theorem matrix48_0 : matrixChecks (basis48 ++ [row152]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 2], [0, 0, 1, 0, 0, 0, 2], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total60 : sameRow row237 (combination basis60 [1, 0, -1, 0, 1]) = true := by decide +kernel

theorem matrix60_0 : matrixChecks (basis60 ++ [row043]) basis5 [[1, 0, 0, 0, 0, 0], [1, 1, -1, 0, 1, 1], [1, 0, 0, 0, 1, 1], [1, 0, -1, 0, 1, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix60_1 : matrixChecks (basis60 ++ [row143]) basis5 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, -1], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total72 : sameRow row061 (combination basis72 [-1, 1, 1]) = true := by decide +kernel

theorem matrix72_0 : matrixChecks (basis72 ++ [row109]) basis28 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 1, 1, 1], [0, -1, 0, -1]] = true := by decide +kernel

theorem total84 : sameRow row153 (combination basis84 [0, 0, 0, 0]) = true := by decide +kernel

theorem matrix84_0 : matrixChecks (basis84 ++ [row036]) basis86 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix84_1 : matrixChecks (basis84 ++ [row037]) basis32 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix84_2 : matrixChecks (basis84 ++ [row038]) basis85 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix84_3 : matrixChecks (basis84 ++ [row150]) basis42 [[1, 0, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total96 : sameRow row153 (combination basis96 [0]) = true := by decide +kernel

theorem matrix96_0 : matrixChecks (basis96 ++ [row026]) basis146 [[1, 0], [-1, -1]] = true := by decide +kernel

theorem matrix96_1 : matrixChecks (basis96 ++ [row037]) basis107 [[1, 0], [1, 1]] = true := by decide +kernel

theorem matrix96_2 : matrixChecks (basis96 ++ [row141]) basis97 [[1, 0], [0, -1]] = true := by decide +kernel

theorem total108 : sameRow row153 (combination basis108 [0, 0, 0]) = true := by decide +kernel

theorem matrix108_0 : matrixChecks (basis108 ++ [row115]) basis116 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 1]] = true := by decide +kernel

theorem matrix108_1 : matrixChecks (basis108 ++ [row116]) basis109 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 1]] = true := by decide +kernel

theorem matrix108_2 : matrixChecks (basis108 ++ [row152]) basis125 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total120 : sameRow row115 (combination basis120 [0, -1, 1, 0, 0]) = true := by decide +kernel

theorem matrix120_0 : matrixChecks (basis120 ++ [row077]) basis5 [[1, 0, 0, 0, 0, 0], [0, -1, 1, 0, 0, -1], [0, -2, 2, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -2, 1, 0, 0, -1]] = true := by decide +kernel

theorem matrix120_1 : matrixChecks (basis120 ++ [row078]) basis122 [[1, 0, 0, 0, 0, 0], [0, -1, 1, 0, 0, -1], [0, -2, 2, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -2, 1, 0, 0, -1]] = true := by decide +kernel

theorem matrix120_2 : matrixChecks (basis120 ++ [row079]) basis123 [[1, 0, 0, 0, 0, 0], [0, -1, 1, 0, 0, -1], [0, -2, 2, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -2, 1, 0, 0, -1]] = true := by decide +kernel

theorem matrix120_3 : matrixChecks (basis120 ++ [row088]) basis121 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, -1, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix120_4 : matrixChecks (basis120 ++ [row089]) basis5 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, -1, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix120_5 : matrixChecks (basis120 ++ [row090]) basis122 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, -1, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix120_6 : matrixChecks (basis120 ++ [row116]) basis14 [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, -1], [0, -1, 2, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 1, -1, 0, 0, 1]] = true := by decide +kernel

theorem matrix120_7 : matrixChecks (basis120 ++ [row117]) basis124 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 1, -1, 0, 0, 1]] = true := by decide +kernel

theorem matrix120_8 : matrixChecks (basis120 ++ [row151]) basis124 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix120_9 : matrixChecks (basis120 ++ [row152]) basis14 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total132 : sameRow row199 (combination basis132 [0, 1, -1, 0, 0]) = true := by decide +kernel

theorem matrix132_0 : matrixChecks (basis132 ++ [row121]) basis15 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 1, -1, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix132_1 : matrixChecks (basis132 ++ [row129]) basis134 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, -1, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix132_2 : matrixChecks (basis132 ++ [row133]) basis11 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 1, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix132_3 : matrixChecks (basis132 ++ [row135]) basis133 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 1, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix132_4 : matrixChecks (basis132 ++ [row148]) basis15 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total144 : sameRow row252 (combination basis144 [1, 0, 1, -1, 0]) = true := by decide +kernel

theorem matrix144_0 : matrixChecks (basis144 ++ [row021]) basis13 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [-1, 0, -1, 1, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix144_1 : matrixChecks (basis144 ++ [row026]) basis13 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [-1, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix144_2 : matrixChecks (basis144 ++ [row032]) basis13 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [-1, 0, 0, 1, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix144_3 : matrixChecks (basis144 ++ [row064]) basis145 [[1, 0, 0, 0, 0, 0], [1, 0, 1, -1, -1, 1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix144_4 : matrixChecks (basis144 ++ [row068]) basis145 [[1, 0, 0, 0, 0, 0], [1, 0, 0, -1, -1, 1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix144_5 : matrixChecks (basis144 ++ [row089]) basis15 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, -1, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix144_6 : matrixChecks (basis144 ++ [row095]) basis15 [[1, 0, 0, 0, 0, 0], [0, 0, 1, -1, -1, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix144_7 : matrixChecks (basis144 ++ [row097]) basis145 [[1, 0, 0, 0, 0, 0], [0, 0, 1, -1, -1, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix144_8 : matrixChecks (basis144 ++ [row150]) basis13 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total156 : sameRow row153 (combination basis156 [0]) = true := by decide +kernel

theorem matrix156_0 : matrixChecks (basis156 ++ [row026]) basis146 [[-1, -1], [1, 0]] = true := by decide +kernel

theorem matrix156_1 : matrixChecks (basis156 ++ [row037]) basis157 [[0, -1], [1, 0]] = true := by decide +kernel

theorem matrix156_2 : matrixChecks (basis156 ++ [row141]) basis195 [[-1, -1], [1, 0]] = true := by decide +kernel

theorem total168 : sameRow row250 (combination basis168 [1, 0, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix168_0 : matrixChecks (basis168 ++ [row147]) basis0 [[1, 0, 0, 0, 1, 0, 1], [0, 1, 0, 0, 1, 0, 1], [0, 0, 1, 0, 1, 0, 1], [0, 0, 0, 1, 1, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, -1, 0, -1]] = true := by decide +kernel

theorem total180 : sameRow row076 (combination basis180 [-1, 2, -2, 1, 0]) = true := by decide +kernel

theorem matrix180_0 : matrixChecks (basis180 ++ [row028]) basis11 [[0, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix180_1 : matrixChecks (basis180 ++ [row051]) basis181 [[0, 1, -1, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 1, -1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix180_2 : matrixChecks (basis180 ++ [row055]) basis11 [[0, 1, -1, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 1, -1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix180_3 : matrixChecks (basis180 ++ [row057]) basis182 [[0, 1, -1, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 1, -1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix180_4 : matrixChecks (basis180 ++ [row061]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [1, -1, 1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix180_5 : matrixChecks (basis180 ++ [row074]) basis11 [[0, 2, -2, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 2, -2, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix180_6 : matrixChecks (basis180 ++ [row109]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, -1, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix180_7 : matrixChecks (basis180 ++ [row121]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 1, -1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix180_8 : matrixChecks (basis180 ++ [row148]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total192 : sameRow row159 (combination basis192 [0, 0, 0, 1, 1]) = true := by decide +kernel

theorem matrix192_0 : matrixChecks (basis192 ++ [row105]) basis194 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix192_1 : matrixChecks (basis192 ++ [row115]) basis17 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix192_2 : matrixChecks (basis192 ++ [row116]) basis17 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix192_3 : matrixChecks (basis192 ++ [row125]) basis193 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix192_4 : matrixChecks (basis192 ++ [row143]) basis12 [[1, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, -1], [0, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix192_5 : matrixChecks (basis192 ++ [row144]) basis12 [[1, 0, 0, 0, 1, -1], [0, 1, 0, 0, 1, -1], [0, 0, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total204 : sameRow row177 (combination basis204 [0, 2, -1, 1]) = true := by decide +kernel

theorem matrix204_0 : matrixChecks (basis204 ++ [row037]) basis47 [[0, 1, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix204_1 : matrixChecks (basis204 ++ [row039]) basis47 [[0, 2, -1, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix204_2 : matrixChecks (basis204 ++ [row040]) basis47 [[0, 2, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix204_3 : matrixChecks (basis204 ++ [row068]) basis205 [[1, 0, 1, -1, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix204_4 : matrixChecks (basis204 ++ [row069]) basis205 [[1, 0, 1, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix204_5 : matrixChecks (basis204 ++ [row070]) basis205 [[1, 1, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix204_6 : matrixChecks (basis204 ++ [row072]) basis205 [[1, 2, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix204_7 : matrixChecks (basis204 ++ [row089]) basis208 [[0, 0, 0, 0, -1], [-1, 0, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix204_8 : matrixChecks (basis204 ++ [row095]) basis208 [[0, 1, -1, 0, -1], [-1, 1, -1, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix204_9 : matrixChecks (basis204 ++ [row102]) basis208 [[0, 2, -1, 1, -1], [-1, 2, -1, 1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total216 : sameRow row262 (combination basis216 [1, 1, 0, -1, -1, 0]) = true := by decide +kernel

theorem matrix216_0 : matrixChecks (basis216 ++ [row037]) basis0 [[0, 0, 0, 1, 0, 0, -1], [0, 1, 0, 0, 0, 0, 0], [1, 0, 1, -1, 0, 0, 1], [0, 0, 0, 1, 0, 0, 0], [1, 0, 0, -1, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total228 : sameRow row228 (combination basis228 [1, 1, 0, 0, 1, 1]) = true := by decide +kernel

theorem matrix228_0 : matrixChecks (basis228 ++ [row116]) basis0 [[1, 1, 0, 0, 0, 1, -1], [0, 1, 0, 0, 0, 1, -1], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
