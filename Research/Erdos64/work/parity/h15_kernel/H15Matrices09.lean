import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf9 : matrixChecks basis9 (generators kind6) [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total21 : sameRow row153 (combination basis21 [0]) = true := by decide +kernel

theorem matrix21_0 : matrixChecks (basis21 ++ [row109]) basis22 [[1, 0], [0, -1]] = true := by decide +kernel

theorem matrix21_1 : matrixChecks (basis21 ++ [row116]) basis71 [[1, 0], [0, -1]] = true := by decide +kernel

theorem matrix21_2 : matrixChecks (basis21 ++ [row147]) basis82 [[1, 0], [0, -1]] = true := by decide +kernel

theorem total33 : sameRow row071 (combination basis33 [-1, 1, 0, 1, 1, 0]) = true := by decide +kernel

theorem matrix33_0 : matrixChecks (basis33 ++ [row150]) basis0 [[1, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total45 : sameRow row153 (combination basis45 [0, 0, 0]) = true := by decide +kernel

theorem matrix45_0 : matrixChecks (basis45 ++ [row036]) basis54 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix45_1 : matrixChecks (basis45 ++ [row037]) basis51 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix45_2 : matrixChecks (basis45 ++ [row038]) basis46 [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix45_3 : matrixChecks (basis45 ++ [row150]) basis55 [[1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total57 : sameRow row153 (combination basis57 [0, 0, 0, 0, 0]) = true := by decide +kernel

theorem matrix57_0 : matrixChecks (basis57 ++ [row085]) basis5 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, -1, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix57_1 : matrixChecks (basis57 ++ [row086]) basis59 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, -1, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix57_2 : matrixChecks (basis57 ++ [row142]) basis58 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix57_3 : matrixChecks (basis57 ++ [row143]) basis5 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix57_4 : matrixChecks (basis57 ++ [row144]) basis59 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix57_5 : matrixChecks (basis57 ++ [row152]) basis4 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total69 : sameRow row126 (combination basis69 [0, -1, 1, 0, 1]) = true := by decide +kernel

theorem matrix69_0 : matrixChecks (basis69 ++ [row116]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, -1], [0, -1, 1, 0, 1, -1], [0, 1, 0, 0, -1, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total81 : sameRow row259 (combination basis81 [1, 1, -1]) = true := by decide +kernel

theorem matrix81_0 : matrixChecks (basis81 ++ [row109]) basis28 [[1, 0, 0, 0], [0, 1, 0, 0], [0, -1, 1, -1], [0, -1, 0, -1]] = true := by decide +kernel

theorem total93 : sameRow row257 (combination basis93 [1, 0, 1, 0, 0, 1]) = true := by decide +kernel

theorem matrix93_0 : matrixChecks (basis93 ++ [row130]) basis0 [[1, 0, 1, 0, 0, 1, 1], [0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1, -1], [0, 0, 1, 1, 0, 1, 1], [0, 0, 0, 0, 1, 0, 0], [0, 0, -1, 0, 0, -1, -1], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total105 : sameRow row153 (combination basis105 [0, 0, 0, 0]) = true := by decide +kernel

theorem matrix105_0 : matrixChecks (basis105 ++ [row115]) basis106 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix105_1 : matrixChecks (basis105 ++ [row116]) basis25 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix105_2 : matrixChecks (basis105 ++ [row152]) basis95 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 1], [0, 0, 0, 1, 0], [0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total117 : sameRow row231 (combination basis117 [1, 0, -1, 0, 0]) = true := by decide +kernel

theorem matrix117_0 : matrixChecks (basis117 ++ [row043]) basis5 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [-1, 0, 1, 0, 0, -1]] = true := by decide +kernel

theorem matrix117_1 : matrixChecks (basis117 ++ [row044]) basis119 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [-1, 0, 1, 0, 0, -1]] = true := by decide +kernel

theorem matrix117_2 : matrixChecks (basis117 ++ [row046]) basis15 [[1, 0, 0, 0, 0, 0], [-1, 1, 1, 0, 0, -1], [-1, 0, 2, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [1, 0, -1, 0, 0, 1]] = true := by decide +kernel

theorem matrix117_3 : matrixChecks (basis117 ++ [row091]) basis5 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 1, 0, 0, 0, 1]] = true := by decide +kernel

theorem matrix117_4 : matrixChecks (basis117 ++ [row092]) basis118 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 1, 0, 0, 0, 1]] = true := by decide +kernel

theorem matrix117_5 : matrixChecks (basis117 ++ [row131]) basis119 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 1, 0, 0, 1]] = true := by decide +kernel

theorem matrix117_6 : matrixChecks (basis117 ++ [row132]) basis5 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 1, 0, 0, 1]] = true := by decide +kernel

theorem matrix117_7 : matrixChecks (basis117 ++ [row150]) basis5 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix117_8 : matrixChecks (basis117 ++ [row152]) basis15 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total129 : sameRow row108 (combination basis129 [0, -1, 0, -1]) = true := by decide +kernel

theorem matrix129_0 : matrixChecks (basis129 ++ [row109]) basis115 [[1, 0, 0, 0, 0], [0, 2, 0, 1, 1], [0, 0, 1, 0, 0], [0, -2, 0, -1, -2], [0, 1, 0, 1, 1]] = true := by decide +kernel

theorem total141 : sameRow row245 (combination basis141 [1, 0, 0, 0, 0]) = true := by decide +kernel

theorem matrix141_0 : matrixChecks (basis141 ++ [row026]) basis12 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [-1, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix141_1 : matrixChecks (basis141 ++ [row052]) basis142 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [-1, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix141_2 : matrixChecks (basis141 ++ [row055]) basis15 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [-1, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix141_3 : matrixChecks (basis141 ++ [row112]) basis143 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix141_4 : matrixChecks (basis141 ++ [row115]) basis15 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix141_5 : matrixChecks (basis141 ++ [row118]) basis142 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix141_6 : matrixChecks (basis141 ++ [row150]) basis12 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total153 : sameRow row153 (combination basis153 [0, 0, 0, 0]) = true := by decide +kernel

theorem matrix153_0 : matrixChecks (basis153 ++ [row012]) basis155 [[1, 0, 0, 0, 0], [-1, -1, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix153_1 : matrixChecks (basis153 ++ [row037]) basis95 [[1, 0, 0, 0, 0], [1, 0, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix153_2 : matrixChecks (basis153 ++ [row061]) basis154 [[1, 0, 0, 0, 0], [1, -1, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix153_3 : matrixChecks (basis153 ++ [row109]) basis42 [[1, 0, 0, 0, 0], [0, -1, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total165 : sameRow row035 (combination basis165 [-1, 0, -1, 2, 0]) = true := by decide +kernel

theorem matrix165_0 : matrixChecks (basis165 ++ [row005]) basis16 [[1, 0, 0, 0, 0, 0], [-1, 0, -1, 1, -1, -1], [-1, -1, -1, 1, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix165_1 : matrixChecks (basis165 ++ [row006]) basis16 [[1, 0, 0, 0, 0, 0], [-1, 0, -1, 2, -1, -1], [-1, -1, -1, 2, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix165_2 : matrixChecks (basis165 ++ [row024]) basis2 [[0, 0, -1, 1, 0, -1], [0, 1, 0, 0, 0, 0], [-1, 0, -1, 1, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix165_3 : matrixChecks (basis165 ++ [row028]) basis2 [[0, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [-1, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix165_4 : matrixChecks (basis165 ++ [row030]) basis2 [[0, 0, 0, 1, 0, -1], [0, 1, 0, 0, 0, 0], [-1, 0, 0, 1, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix165_5 : matrixChecks (basis165 ++ [row067]) basis17 [[1, 0, 0, 0, 0, 0], [1, 0, 0, 0, -1, 1], [1, -1, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix165_6 : matrixChecks (basis165 ++ [row087]) basis16 [[1, 0, 0, 0, 0, 0], [0, 0, -1, 1, -1, -1], [0, -1, -1, 1, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix165_7 : matrixChecks (basis165 ++ [row089]) basis16 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, -1, -1], [0, -1, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix165_8 : matrixChecks (basis165 ++ [row097]) basis17 [[1, 0, 0, 0, 0, 0], [0, 0, -1, 1, -1, -1], [0, -1, -1, 1, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total177 : sameRow row108 (combination basis177 [0, -1, -1, 0]) = true := by decide +kernel

theorem matrix177_0 : matrixChecks (basis177 ++ [row109]) basis165 [[1, 0, 0, 0, 0], [0, 2, 1, 0, 1], [0, -2, -1, 0, -2], [0, 0, 0, 1, 0], [0, 1, 1, 0, 1]] = true := by decide +kernel

theorem total189 : sameRow row159 (combination basis189 [0, 0, 0, 1, 1]) = true := by decide +kernel

theorem matrix189_0 : matrixChecks (basis189 ++ [row105]) basis191 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix189_1 : matrixChecks (basis189 ++ [row115]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix189_2 : matrixChecks (basis189 ++ [row116]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix189_3 : matrixChecks (basis189 ++ [row125]) basis190 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix189_4 : matrixChecks (basis189 ++ [row143]) basis12 [[1, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix189_5 : matrixChecks (basis189 ++ [row144]) basis12 [[1, 0, 0, 0, 1, -1], [0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total201 : sameRow row262 (combination basis201 [1, 1, 0, -1, 1, -1]) = true := by decide +kernel

theorem matrix201_0 : matrixChecks (basis201 ++ [row037]) basis0 [[0, 0, 0, 1, 0, 0, -1], [0, 1, 0, 0, 0, 0, 0], [1, 0, 1, -1, 0, 0, 1], [0, 0, 0, 1, 0, 0, 0], [1, 0, 0, -1, 1, 0, 1], [0, 0, 0, 0, 0, 1, 0], [-1, 0, 0, 1, 0, 0, -1]] = true := by decide +kernel

theorem total213 : sameRow row251 (combination basis213 [1, 0, 0, 0, 1, 0]) = true := by decide +kernel

theorem matrix213_0 : matrixChecks (basis213 ++ [row148]) basis0 [[1, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total225 : sameRow row257 (combination basis225 [1, 0, 0, 0, 0, 1]) = true := by decide +kernel

theorem matrix225_0 : matrixChecks (basis225 ++ [row130]) basis0 [[1, 0, 0, 0, 0, 1, 1], [0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
