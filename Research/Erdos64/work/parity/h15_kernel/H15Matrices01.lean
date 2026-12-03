import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf1 : matrixChecks basis1 (generators kind7) [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, -1, 0, 1, 0], [0, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0]] = true := by decide +kernel

theorem leaf13 : matrixChecks basis13 (generators kind11) [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total25 : sameRow row119 (combination basis25 [0, -1, 0, 0, 1]) = true := by decide +kernel

theorem matrix25_0 : matrixChecks (basis25 ++ [row080]) basis26 [[1, 0, 0, 0, 0, 0], [0, -1, 0, 0, 1, -1], [0, -2, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix25_1 : matrixChecks (basis25 ++ [row083]) basis2 [[1, 0, 0, 0, 0, 0], [0, -1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 2, 0, 1, 0, 1], [0, 0, 0, 0, 1, 0], [0, -2, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix25_2 : matrixChecks (basis25 ++ [row092]) basis1 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, -1], [0, -1, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix25_3 : matrixChecks (basis25 ++ [row115]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 1, 0, 1, 0, 1], [0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix25_4 : matrixChecks (basis25 ++ [row133]) basis27 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, -1], [0, 0, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total37 : sameRow row236 (combination basis37 [1, 0, -1, 2, 1]) = true := by decide +kernel

theorem matrix37_0 : matrixChecks (basis37 ++ [row148]) basis4 [[1, 0, 0, 0, 0, 0], [0, 1, 0, -1, 0, -1], [0, 0, 1, -2, 0, -2], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0], [0, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem total49 : sameRow row233 (combination basis49 [1, 0, -1, 0, 0, 0]) = true := by decide +kernel

theorem matrix49_0 : matrixChecks (basis49 ++ [row152]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total61 : sameRow row153 (combination basis61 [0, 0, 0]) = true := by decide +kernel

theorem matrix61_0 : matrixChecks (basis61 ++ [row036]) basis67 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix61_1 : matrixChecks (basis61 ++ [row037]) basis64 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix61_2 : matrixChecks (basis61 ++ [row038]) basis62 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix61_3 : matrixChecks (basis61 ++ [row150]) basis68 [[1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]] = true := by decide +kernel

theorem total73 : sameRow row153 (combination basis73 [0, 0, 0]) = true := by decide +kernel

theorem matrix73_0 : matrixChecks (basis73 ++ [row108]) basis74 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, -1, 0, -1]] = true := by decide +kernel

theorem matrix73_1 : matrixChecks (basis73 ++ [row109]) basis28 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, -1, 0, -1]] = true := by decide +kernel

theorem matrix73_2 : matrixChecks (basis73 ++ [row110]) basis75 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, -1, 0, -1]] = true := by decide +kernel

theorem matrix73_3 : matrixChecks (basis73 ++ [row152]) basis76 [[1, 0, 0, 0], [0, 1, 0, -1], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total85 : sameRow row238 (combination basis85 [1, 0, -1, 0, 0]) = true := by decide +kernel

theorem matrix85_0 : matrixChecks (basis85 ++ [row037]) basis2 [[2, 0, -1, 0, 0, 1], [0, 1, 0, 0, 0, 0], [2, 0, -1, 0, 0, 2], [0, 0, 0, 1, 0, 0], [-1, 0, 1, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total97 : sameRow row238 (combination basis97 [1, -1]) = true := by decide +kernel

theorem matrix97_0 : matrixChecks (basis97 ++ [row037]) basis98 [[1, 0, 0], [1, 0, 1], [-1, 1, -1]] = true := by decide +kernel

theorem total109 : sameRow row162 (combination basis109 [0, 0, 0, 1]) = true := by decide +kernel

theorem matrix109_0 : matrixChecks (basis109 ++ [row092]) basis111 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, -1, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix109_1 : matrixChecks (basis109 ++ [row094]) basis110 [[1, 0, 0, 0, 0], [0, 0, 0, 1, -1], [0, -1, 0, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix109_2 : matrixChecks (basis109 ++ [row115]) basis115 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 1, 1], [0, -1, 0, 0, -1]] = true := by decide +kernel

theorem matrix109_3 : matrixChecks (basis109 ++ [row122]) basis115 [[1, 0, 0, 0, 0], [0, 0, 0, 1, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, -1, 0, 1, -1]] = true := by decide +kernel

theorem matrix109_4 : matrixChecks (basis109 ++ [row133]) basis114 [[1, 0, 0, 0, 0], [0, 1, 0, 0, -1], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix109_5 : matrixChecks (basis109 ++ [row148]) basis115 [[1, 0, 0, 0, 0], [0, 1, 0, 1, 1], [0, 0, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 1]] = true := by decide +kernel

theorem total121 : sameRow row248 (combination basis121 [1, 0, 0, 0, 0, 1]) = true := by decide +kernel

theorem matrix121_0 : matrixChecks (basis121 ++ [row152]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 2], [0, 0, 1, 0, 0, 0, 2], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 1], [0, 0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total133 : sameRow row014 (combination basis133 [-1, -1, 2, 1, -1, 0]) = true := by decide +kernel

theorem matrix133_0 : matrixChecks (basis133 ++ [row109]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, -1, 1, 0, 0, 0, -1], [0, 1, -1, 0, 1, 0, 1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total145 : sameRow row228 (combination basis145 [1, -1, 1, 0, 0, 1]) = true := by decide +kernel

theorem matrix145_0 : matrixChecks (basis145 ++ [row116]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, -1, 1, 0, 0, 1, -1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total157 : sameRow row153 (combination basis157 [0, 0]) = true := by decide +kernel

theorem matrix157_0 : matrixChecks (basis157 ++ [row109]) basis158 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem matrix157_1 : matrixChecks (basis157 ++ [row116]) basis176 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem matrix157_2 : matrixChecks (basis157 ++ [row147]) basis186 [[1, 0, 0], [0, 0, -1], [0, 1, 0]] = true := by decide +kernel

theorem total169 : sameRow row264 (combination basis169 [1, 1, 0, 0, 0, 1]) = true := by decide +kernel

theorem matrix169_0 : matrixChecks (basis169 ++ [row090]) basis0 [[1, 1, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, -1], [0, -1, 1, 0, 0, 0, -1], [0, 1, 0, 1, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 1, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total181 : sameRow row258 (combination basis181 [1, 1, -2, 0, 0, 0]) = true := by decide +kernel

theorem matrix181_0 : matrixChecks (basis181 ++ [row109]) basis0 [[1, 1, -1, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 1, -1, 1, 0, 0, 1], [0, -1, 1, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total193 : sameRow row228 (combination basis193 [1, -1, 1, 0, 1, 1]) = true := by decide +kernel

theorem matrix193_0 : matrixChecks (basis193 ++ [row116]) basis0 [[1, -1, 1, 0, 0, 1, -1], [0, 0, 1, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0, 0], [0, -1, 1, 0, 0, 1, -1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total205 : sameRow row149 (combination basis205 [0, 0, 0, -1, 1]) = true := by decide +kernel

theorem matrix205_0 : matrixChecks (basis205 ++ [row022]) basis206 [[0, 0, 0, -1, 0, -1], [-1, 1, 0, -1, 0, -1], [-1, 0, 0, -1, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix205_1 : matrixChecks (basis205 ++ [row023]) basis5 [[0, 0, 0, -1, 0, -1], [-1, 1, 0, -1, 0, -1], [-1, 0, 0, -1, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix205_2 : matrixChecks (basis205 ++ [row028]) basis5 [[0, 0, 0, 0, 0, -1], [-1, 1, 0, 0, 0, -1], [-1, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix205_3 : matrixChecks (basis205 ++ [row029]) basis207 [[0, 0, 0, 0, 0, -1], [-1, 1, 0, 0, 0, -1], [-1, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix205_4 : matrixChecks (basis205 ++ [row147]) basis19 [[1, 0, 0, -1, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, -1, 0, -1]] = true := by decide +kernel

theorem matrix205_5 : matrixChecks (basis205 ++ [row152]) basis19 [[1, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total217 : sameRow row260 (combination basis217 [1, 1, -1, 0, 1, -1]) = true := by decide +kernel

theorem matrix217_0 : matrixChecks (basis217 ++ [row116]) basis0 [[1, 1, -1, 0, 0, -1, 1], [0, 1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, -1, 1], [0, 0, 0, 1, 0, 0, 0], [0, 1, -1, 0, 0, -1, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
