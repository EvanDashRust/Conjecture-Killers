import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf3 : matrixChecks basis3 (generators kind4) [[0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem leaf15 : matrixChecks basis15 (generators kind15) [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total27 : sameRow row230 (combination basis27 [1, 0, -1, 0, -1, 1]) = true := by decide +kernel

theorem matrix27_0 : matrixChecks (basis27 ++ [row148]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 0, 1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem total39 : sameRow row267 (combination basis39 [2, 0, -1, -1, 1, 0]) = true := by decide +kernel

theorem matrix39_0 : matrixChecks (basis39 ++ [row037]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [1, 0, 1, -1, 0, 0, 1], [1, 0, 0, 0, 0, 0, 1], [1, 0, 0, -1, 1, 0, 1], [0, 0, 0, 0, 0, 1, 0], [-1, 0, 0, 1, 0, 0, -1]] = true := by decide +kernel

theorem total51 : sameRow row195 (combination basis51 [0, 1, -1, 0]) = true := by decide +kernel

theorem matrix51_0 : matrixChecks (basis51 ++ [row028]) basis47 [[0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [-1, 0, 1, 0, -1], [0, 0, 0, 1, 0], [1, 0, 0, 0, 1]] = true := by decide +kernel

theorem matrix51_1 : matrixChecks (basis51 ++ [row029]) basis52 [[0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [-1, 0, 1, 0, -1], [0, 0, 0, 1, 0], [1, 0, 0, 0, 1]] = true := by decide +kernel

theorem matrix51_2 : matrixChecks (basis51 ++ [row054]) basis53 [[0, 1, 0, 0, -1], [0, 1, 0, 0, 0], [-1, 1, 1, 0, -1], [0, 0, 0, 1, 0], [1, -1, 0, 0, 1]] = true := by decide +kernel

theorem matrix51_3 : matrixChecks (basis51 ++ [row055]) basis47 [[0, 1, 0, 0, -1], [0, 1, 0, 0, 0], [-1, 1, 1, 0, -1], [0, 0, 0, 1, 0], [1, -1, 0, 0, 1]] = true := by decide +kernel

theorem matrix51_4 : matrixChecks (basis51 ++ [row116]) basis32 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 1, 0, 0, 1]] = true := by decide +kernel

theorem matrix51_5 : matrixChecks (basis51 ++ [row125]) basis47 [[1, 1, -1, 0, 1], [0, 1, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0], [0, -1, 1, 0, -1]] = true := by decide +kernel

theorem matrix51_6 : matrixChecks (basis51 ++ [row126]) basis53 [[1, 1, -1, 0, 1], [0, 1, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0], [0, -1, 1, 0, -1]] = true := by decide +kernel

theorem matrix51_7 : matrixChecks (basis51 ++ [row127]) basis32 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 1, -1, 0, 1]] = true := by decide +kernel

theorem matrix51_8 : matrixChecks (basis51 ++ [row152]) basis32 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total63 : sameRow row123 (combination basis63 [0, -1, 1, -1, -1]) = true := by decide +kernel

theorem matrix63_0 : matrixChecks (basis63 ++ [row081]) basis10 [[1, 0, 0, 0, 0, 0], [0, -1, 1, 0, -1, -1], [0, -2, 1, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix63_1 : matrixChecks (basis63 ++ [row095]) basis9 [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, -1, -1], [0, -1, 1, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix63_2 : matrixChecks (basis63 ++ [row098]) basis10 [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, -1, -1], [0, -1, 1, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix63_3 : matrixChecks (basis63 ++ [row111]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, 0, -1, -1, -1], [0, 0, 1, 0, 0, 0], [0, 1, 0, 1, 1, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix63_4 : matrixChecks (basis63 ++ [row114]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 1, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix63_5 : matrixChecks (basis63 ++ [row115]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix63_6 : matrixChecks (basis63 ++ [row145]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, -1, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix63_7 : matrixChecks (basis63 ++ [row148]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total75 : sameRow row110 (combination basis75 [0, -1, 0, -1]) = true := by decide +kernel

theorem matrix75_0 : matrixChecks (basis75 ++ [row109]) basis32 [[1, 0, 0, 0, 0], [0, 0, 0, -1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, -1, 0, -1, -1]] = true := by decide +kernel

theorem total87 : sameRow row153 (combination basis87 [0, 0, 0]) = true := by decide +kernel

theorem matrix87_0 : matrixChecks (basis87 ++ [row012]) basis89 [[1, 0, 0, 0], [-1, -1, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix87_1 : matrixChecks (basis87 ++ [row037]) basis90 [[1, 0, 0, 0], [1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix87_2 : matrixChecks (basis87 ++ [row061]) basis88 [[1, 0, 0, 0], [1, -1, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix87_3 : matrixChecks (basis87 ++ [row109]) basis84 [[1, 0, 0, 0], [0, -1, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem total99 : sameRow row153 (combination basis99 [0, 0, 0, 0]) = true := by decide +kernel

theorem matrix99_0 : matrixChecks (basis99 ++ [row115]) basis47 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix99_1 : matrixChecks (basis99 ++ [row116]) basis25 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix99_2 : matrixChecks (basis99 ++ [row152]) basis63 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total111 : sameRow row245 (combination basis111 [1, 0, 0, 0, 0]) = true := by decide +kernel

theorem matrix111_0 : matrixChecks (basis111 ++ [row026]) basis1 [[1, 0, 0, 0, 0, 0], [-1, 1, 0, 0, 0, -1], [-1, 0, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [-1, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix111_1 : matrixChecks (basis111 ++ [row052]) basis113 [[1, 0, 0, 0, 0, 0], [-1, 2, -1, 0, 0, -1], [-1, 1, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [-1, 1, -1, 0, 0, -1]] = true := by decide +kernel

theorem matrix111_2 : matrixChecks (basis111 ++ [row055]) basis14 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [-1, 1, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [-1, 1, -1, 0, 1, -1], [1, -1, 1, 0, 0, 1]] = true := by decide +kernel

theorem matrix111_3 : matrixChecks (basis111 ++ [row112]) basis112 [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, -1], [0, -1, 2, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, -1, 1, 0, 0, -1]] = true := by decide +kernel

theorem matrix111_4 : matrixChecks (basis111 ++ [row115]) basis14 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 1, -1, 0, 1, 1], [0, -1, 1, 0, 0, -1]] = true := by decide +kernel

theorem matrix111_5 : matrixChecks (basis111 ++ [row118]) basis113 [[1, 0, 0, 0, 0, 0], [0, 2, -1, 0, 0, 1], [0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 1, -1, 0, 0, 1]] = true := by decide +kernel

theorem matrix111_6 : matrixChecks (basis111 ++ [row150]) basis1 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total123 : sameRow row233 (combination basis123 [1, 0, -1, 0, 0, 0]) = true := by decide +kernel

theorem matrix123_0 : matrixChecks (basis123 ++ [row152]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, -2], [0, 0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total135 : sameRow row224 (combination basis135 [0, 2, -2, 0, 0]) = true := by decide +kernel

theorem matrix135_0 : matrixChecks (basis135 ++ [row082]) basis11 [[1, 0, 0, 0, 0, 0], [0, -1, 2, 0, 0, -1], [0, -2, 3, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, -2, 2, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix135_1 : matrixChecks (basis135 ++ [row107]) basis136 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, -1, 1, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix135_2 : matrixChecks (basis135 ++ [row109]) basis14 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, -1, 1, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix135_3 : matrixChecks (basis135 ++ [row112]) basis11 [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, -1], [0, -1, 2, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, -1, 1, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix135_4 : matrixChecks (basis135 ++ [row120]) basis137 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 1, -1, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix135_5 : matrixChecks (basis135 ++ [row121]) basis14 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 1, -1, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix135_6 : matrixChecks (basis135 ++ [row148]) basis14 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix135_7 : matrixChecks (basis135 ++ [row150]) basis11 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total147 : sameRow row153 (combination basis147 [0, 0, 0]) = true := by decide +kernel

theorem matrix147_0 : matrixChecks (basis147 ++ [row115]) basis55 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix147_1 : matrixChecks (basis147 ++ [row116]) basis36 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix147_2 : matrixChecks (basis147 ++ [row152]) basis68 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total159 : sameRow row119 (combination basis159 [0, -1, 0, 1]) = true := by decide +kernel

theorem matrix159_0 : matrixChecks (basis159 ++ [row080]) basis160 [[1, 0, 0, 0, 0], [0, -1, 0, 1, -1], [0, -2, 0, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix159_1 : matrixChecks (basis159 ++ [row083]) basis165 [[1, 0, 0, 0, 0], [0, -1, 0, 0, -1], [0, 2, 1, 0, 1], [0, 0, 0, 1, 0], [0, -2, 0, 0, -1]] = true := by decide +kernel

theorem matrix159_2 : matrixChecks (basis159 ++ [row092]) basis161 [[1, 0, 0, 0, 0], [0, 0, 0, 1, -1], [0, -1, 0, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix159_3 : matrixChecks (basis159 ++ [row115]) basis165 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 1, 1, 0, 1], [0, 0, 0, 1, 0], [0, -1, 0, 0, -1]] = true := by decide +kernel

theorem matrix159_4 : matrixChecks (basis159 ++ [row133]) basis164 [[1, 0, 0, 0, 0], [0, 1, 0, 1, -1], [0, 0, 0, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total171 : sameRow row250 (combination basis171 [1, 0, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix171_0 : matrixChecks (basis171 ++ [row147]) basis0 [[1, 0, 0, 0, 1, 0, 1], [0, 1, 0, 0, 2, 0, 2], [0, 0, 1, 0, 2, 0, 2], [0, 0, 0, 1, 1, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, -1, 0, -1]] = true := by decide +kernel

theorem total183 : sameRow row199 (combination basis183 [0, 1, -1, 0, 0]) = true := by decide +kernel

theorem matrix183_0 : matrixChecks (basis183 ++ [row121]) basis17 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 1, -1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix183_1 : matrixChecks (basis183 ++ [row129]) basis184 [[1, 0, -1, 1, 0, -1], [0, 1, -1, 1, 0, -1], [0, 0, 0, 1, 0, -1], [0, 0, -1, 1, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix183_2 : matrixChecks (basis183 ++ [row133]) basis11 [[1, 0, -1, 1, 0, -1], [0, 1, -1, 1, 0, -1], [0, 0, 0, 1, 0, -1], [0, 0, -1, 1, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix183_3 : matrixChecks (basis183 ++ [row135]) basis185 [[1, 0, -1, 1, 0, -1], [0, 1, -1, 1, 0, -1], [0, 0, 0, 1, 0, -1], [0, 0, -1, 1, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix183_4 : matrixChecks (basis183 ++ [row148]) basis17 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total195 : sameRow row153 (combination basis195 [0, 0]) = true := by decide +kernel

theorem matrix195_0 : matrixChecks (basis195 ++ [row109]) basis196 [[0, 0, -1], [1, 0, 0], [0, 1, 0]] = true := by decide +kernel

theorem matrix195_1 : matrixChecks (basis195 ++ [row116]) basis218 [[0, 0, -1], [1, 0, 0], [0, 1, 0]] = true := by decide +kernel

theorem matrix195_2 : matrixChecks (basis195 ++ [row147]) basis221 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem total207 : sameRow row260 (combination basis207 [1, 1, -1, 0, 0, 1]) = true := by decide +kernel

theorem matrix207_0 : matrixChecks (basis207 ++ [row116]) basis0 [[1, 1, -1, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 1, -1, 0, 0, 0, 1]] = true := by decide +kernel

theorem total219 : sameRow row259 (combination basis219 [1, 1, -1, 0]) = true := by decide +kernel

theorem matrix219_0 : matrixChecks (basis219 ++ [row109]) basis25 [[1, 1, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, -1, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
