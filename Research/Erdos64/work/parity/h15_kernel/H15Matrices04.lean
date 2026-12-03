import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf4 : matrixChecks basis4 (generators kind13) [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem leaf16 : matrixChecks basis16 (generators kind0) [[0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total28 : sameRow row162 (combination basis28 [0, 0, 0, 1]) = true := by decide +kernel

theorem matrix28_0 : matrixChecks (basis28 ++ [row092]) basis30 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, -1, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix28_1 : matrixChecks (basis28 ++ [row094]) basis29 [[1, 0, 0, 0, 0], [0, 0, 0, 1, -1], [0, -1, 0, 1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix28_2 : matrixChecks (basis28 ++ [row115]) basis32 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 1, 1], [0, -1, 0, 0, -1]] = true := by decide +kernel

theorem matrix28_3 : matrixChecks (basis28 ++ [row122]) basis32 [[1, 0, 0, 0, 0], [0, 0, 0, 1, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, -1, 0, 1, -1]] = true := by decide +kernel

theorem matrix28_4 : matrixChecks (basis28 ++ [row133]) basis31 [[1, 0, 0, 0, 0], [0, 1, 0, 0, -1], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix28_5 : matrixChecks (basis28 ++ [row148]) basis32 [[1, 0, 0, 0, 0], [0, 1, 0, 1, 1], [0, 0, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 1]] = true := by decide +kernel

theorem total40 : sameRow row266 (combination basis40 [2, 0, -1, -1, 0, 0]) = true := by decide +kernel

theorem matrix40_0 : matrixChecks (basis40 ++ [row037]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [-1, 0, 1, 1, 0, 0, -1], [1, 0, 0, 0, 0, 0, 1], [-1, 0, 0, 1, 1, 0, -1], [0, 0, 0, 0, 0, 1, 0], [1, 0, 0, -1, 0, 0, 1]] = true := by decide +kernel

theorem total52 : sameRow row241 (combination basis52 [1, 0, 0, -1, 0]) = true := by decide +kernel

theorem matrix52_0 : matrixChecks (basis52 ++ [row147]) basis2 [[1, 0, 0, -1, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, -1, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 1, 1, 1], [0, 0, 0, -1, 0, -1]] = true := by decide +kernel

theorem total64 : sameRow row259 (combination basis64 [1, 1, -1, 0]) = true := by decide +kernel

theorem matrix64_0 : matrixChecks (basis64 ++ [row011]) basis63 [[2, 1, -1, 0, 1], [0, 1, 0, 0, 0], [1, 1, 0, 0, 1], [-1, -1, 1, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix64_1 : matrixChecks (basis64 ++ [row033]) basis65 [[1, 0, 0, 0, 0], [1, 1, -1, 0, 1], [0, 0, 1, 0, 0], [-1, 0, 1, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix64_2 : matrixChecks (basis64 ++ [row034]) basis32 [[1, 0, 0, 0, 0], [1, 1, -1, 0, 1], [0, 0, 1, 0, 0], [-1, 0, 1, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix64_3 : matrixChecks (basis64 ++ [row107]) basis63 [[1, 1, 0, 0, 1], [0, 1, 0, 0, 0], [0, 1, 1, 0, 1], [0, -1, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix64_4 : matrixChecks (basis64 ++ [row112]) basis66 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix64_5 : matrixChecks (basis64 ++ [row115]) basis32 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix64_6 : matrixChecks (basis64 ++ [row146]) basis65 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix64_7 : matrixChecks (basis64 ++ [row148]) basis32 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix64_8 : matrixChecks (basis64 ++ [row150]) basis63 [[1, 0, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 1], [0, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total76 : sameRow row199 (combination basis76 [0, 1, 0, 0]) = true := by decide +kernel

theorem matrix76_0 : matrixChecks (basis76 ++ [row121]) basis32 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix76_1 : matrixChecks (basis76 ++ [row129]) basis77 [[1, 0, 0, 0, 0], [0, 1, 0, 0, -1], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix76_2 : matrixChecks (basis76 ++ [row133]) basis79 [[1, 0, 0, 0, 0], [0, 1, 0, 0, -1], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix76_3 : matrixChecks (basis76 ++ [row135]) basis80 [[1, 0, 0, 0, 0], [0, 1, 0, 0, -1], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix76_4 : matrixChecks (basis76 ++ [row148]) basis32 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total88 : sameRow row061 (combination basis88 [-1, 1, 1, 0]) = true := by decide +kernel

theorem matrix88_0 : matrixChecks (basis88 ++ [row109]) basis32 [[1, 0, 0, 0, 0], [0, 0, -1, 0, -1], [0, 1, 1, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total100 : sameRow row153 (combination basis100 [0, 0, 0, 0]) = true := by decide +kernel

theorem matrix100_0 : matrixChecks (basis100 ++ [row108]) basis101 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, -1, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix100_1 : matrixChecks (basis100 ++ [row109]) basis25 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, -1, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix100_2 : matrixChecks (basis100 ++ [row110]) basis102 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, -1, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix100_3 : matrixChecks (basis100 ++ [row152]) basis103 [[1, 0, 0, 0, 0], [0, 1, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total112 : sameRow row248 (combination basis112 [1, 0, 0, 0, 0, 1]) = true := by decide +kernel

theorem matrix112_0 : matrixChecks (basis112 ++ [row152]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0, 2], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 1], [0, 0, 0, 0, 0, 1, 1], [0, 0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total124 : sameRow row048 (combination basis124 [-1, 0, 1, 1, 0, -1]) = true := by decide +kernel

theorem matrix124_0 : matrixChecks (basis124 ++ [row152]) basis14 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total136 : sameRow row251 (combination basis136 [1, 0, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix136_0 : matrixChecks (basis136 ++ [row148]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 0, 1], [0, 0, 1, 0, 1, 0, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0, 1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total148 : sameRow row153 (combination basis148 [0, 0, 0]) = true := by decide +kernel

theorem matrix148_0 : matrixChecks (basis148 ++ [row012]) basis150 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix148_1 : matrixChecks (basis148 ++ [row037]) basis100 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix148_2 : matrixChecks (basis148 ++ [row061]) basis149 [[1, 0, 0, 0], [0, 1, 0, 0], [1, -1, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix148_3 : matrixChecks (basis148 ++ [row109]) basis36 [[1, 0, 0, 0], [0, 1, 0, 0], [0, -1, 0, -1], [0, 0, 1, 0]] = true := by decide +kernel

theorem total160 : sameRow row229 (combination basis160 [1, 0, -1, 2, 0]) = true := by decide +kernel

theorem matrix160_0 : matrixChecks (basis160 ++ [row047]) basis16 [[1, 0, 0, 0, 0, 0], [1, 1, -1, 1, 0, 1], [2, 0, -1, 2, 0, 2], [1, 0, -1, 2, 0, 1], [0, 0, 0, 0, 1, 0], [-1, 0, 1, -1, 0, -1]] = true := by decide +kernel

theorem total172 : sameRow row260 (combination basis172 [1, 1, -1, 0, 0, 1]) = true := by decide +kernel

theorem matrix172_0 : matrixChecks (basis172 ++ [row116]) basis0 [[1, 1, -1, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 1, -1, 1, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 1, -1, 0, 0, 0, 1]] = true := by decide +kernel

theorem total184 : sameRow row251 (combination basis184 [1, 0, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix184_0 : matrixChecks (basis184 ++ [row148]) basis0 [[1, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0, 1], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total196 : sameRow row153 (combination basis196 [0, 0, 0]) = true := by decide +kernel

theorem matrix196_0 : matrixChecks (basis196 ++ [row115]) basis204 [[0, 0, 0, -1], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix196_1 : matrixChecks (basis196 ++ [row116]) basis197 [[0, 0, 0, -1], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix196_2 : matrixChecks (basis196 ++ [row152]) basis211 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total208 : sameRow row214 (combination basis208 [1, 0, 0, 0, 0]) = true := by decide +kernel

theorem matrix208_0 : matrixChecks (basis208 ++ [row028]) basis5 [[0, 0, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix208_1 : matrixChecks (basis208 ++ [row029]) basis210 [[0, 0, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix208_2 : matrixChecks (basis208 ++ [row065]) basis209 [[1, 0, 0, 0, -1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix208_3 : matrixChecks (basis208 ++ [row066]) basis5 [[1, 0, 0, 0, -1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix208_4 : matrixChecks (basis208 ++ [row092]) basis18 [[0, 0, 0, 0, 1, -1], [-1, 1, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [1, 0, 0, 0, -1, 1]] = true := by decide +kernel

theorem matrix208_5 : matrixChecks (basis208 ++ [row152]) basis18 [[1, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total220 : sameRow row241 (combination basis220 [1, 0, 0, 0]) = true := by decide +kernel

theorem matrix220_0 : matrixChecks (basis220 ++ [row147]) basis25 [[1, 0, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
