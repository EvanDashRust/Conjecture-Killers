import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf7 : matrixChecks basis7 (generators kind16) [[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem leaf19 : matrixChecks basis19 (generators kind9) [[-1, 1, 0, 0, 0, 0], [-1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]] = true := by decide +kernel

theorem total31 : sameRow row226 (combination basis31 [1, -1, 0, 0, -1]) = true := by decide +kernel

theorem matrix31_0 : matrixChecks (basis31 ++ [row150]) basis27 [[1, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, -1], [0, 0, 0, 1, 0, 1], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total43 : sameRow row267 (combination basis43 [2, 0, -1, 1, 0, -1]) = true := by decide +kernel

theorem matrix43_0 : matrixChecks (basis43 ++ [row037]) basis0 [[1, 0, 0, 0, 0, 0, 0], [-1, 1, 0, 0, 0, 0, -1], [-1, 0, 1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total55 : sameRow row268 (combination basis55 [2, 1, 0, 0]) = true := by decide +kernel

theorem matrix55_0 : matrixChecks (basis55 ++ [row000]) basis47 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [2, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix55_1 : matrixChecks (basis55 ++ [row001]) basis56 [[1, 0, 0, 0, 0], [2, 1, 0, 0, 1], [2, 0, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix55_2 : matrixChecks (basis55 ++ [row007]) basis60 [[1, 0, 0, 0, 0], [-1, 0, 0, 0, -1], [-1, -1, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix55_3 : matrixChecks (basis55 ++ [row013]) basis47 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [1, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix55_4 : matrixChecks (basis55 ++ [row037]) basis47 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix55_5 : matrixChecks (basis55 ++ [row045]) basis57 [[1, 0, 0, 0, 0], [1, 1, 0, 0, 1], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix55_6 : matrixChecks (basis55 ++ [row049]) basis56 [[1, 0, 0, 0, 0], [1, 1, 0, 0, 1], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix55_7 : matrixChecks (basis55 ++ [row089]) basis57 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, -1, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix55_8 : matrixChecks (basis55 ++ [row143]) basis47 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total67 : sameRow row240 (combination basis67 [1, 0, -1, 0]) = true := by decide +kernel

theorem matrix67_0 : matrixChecks (basis67 ++ [row037]) basis63 [[0, 0, 1, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [1, 0, -1, 0, 1], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total79 : sameRow row263 (combination basis79 [1, 1, 0, 0, 1]) = true := by decide +kernel

theorem matrix79_0 : matrixChecks (basis79 ++ [row089]) basis11 [[1, 1, 0, 0, 1, 1], [0, 0, 0, 0, -1, -1], [0, -1, 1, 0, -1, -1], [0, 1, 0, 1, 1, 1], [0, -1, 0, 0, -1, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total91 : sameRow row071 (combination basis91 [-1, 1, 1, 1, 0]) = true := by decide +kernel

theorem matrix91_0 : matrixChecks (basis91 ++ [row150]) basis12 [[1, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total103 : sameRow row199 (combination basis103 [0, 1, 0, 0, 0]) = true := by decide +kernel

theorem matrix103_0 : matrixChecks (basis103 ++ [row121]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix103_1 : matrixChecks (basis103 ++ [row129]) basis78 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, -1], [0, 0, 0, 1, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix103_2 : matrixChecks (basis103 ++ [row133]) basis11 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, -1], [0, 0, 0, 1, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix103_3 : matrixChecks (basis103 ++ [row135]) basis104 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, -1], [0, 0, 0, 1, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix103_4 : matrixChecks (basis103 ++ [row148]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total115 : sameRow row252 (combination basis115 [1, 0, 1, -1, 0]) = true := by decide +kernel

theorem matrix115_0 : matrixChecks (basis115 ++ [row021]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [-1, 0, -1, 1, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix115_1 : matrixChecks (basis115 ++ [row026]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [-1, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix115_2 : matrixChecks (basis115 ++ [row032]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [-1, 0, 0, 1, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix115_3 : matrixChecks (basis115 ++ [row064]) basis14 [[1, 0, 0, 0, 0, 0], [1, 0, 1, -1, -1, 1], [1, -1, 1, -1, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix115_4 : matrixChecks (basis115 ++ [row068]) basis14 [[1, 0, 0, 0, 0, 0], [1, 0, 0, -1, -1, 1], [1, -1, 0, -1, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix115_5 : matrixChecks (basis115 ++ [row089]) basis15 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, -1, -1], [0, -1, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix115_6 : matrixChecks (basis115 ++ [row095]) basis15 [[1, 0, 0, 0, 0, 0], [0, 0, 1, -1, -1, -1], [0, -1, 1, -1, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix115_7 : matrixChecks (basis115 ++ [row097]) basis14 [[1, 0, 0, 0, 0, 0], [0, 0, 1, -1, -1, -1], [0, -1, 1, -1, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix115_8 : matrixChecks (basis115 ++ [row150]) basis2 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total127 : sameRow row260 (combination basis127 [1, 1, 0, 0, -1]) = true := by decide +kernel

theorem matrix127_0 : matrixChecks (basis127 ++ [row116]) basis2 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, -1], [0, 0, 1, 0, 0, 0], [0, 1, 0, 1, -1, 1], [0, 1, 0, 0, -1, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total139 : sameRow row108 (combination basis139 [0, -1, 0, -1]) = true := by decide +kernel

theorem matrix139_0 : matrixChecks (basis139 ++ [row109]) basis115 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, -1, 0, 0, -1], [0, 1, 0, 1, 1]] = true := by decide +kernel

theorem total151 : sameRow row153 (combination basis151 [0, 0, 0]) = true := by decide +kernel

theorem matrix151_0 : matrixChecks (basis151 ++ [row115]) basis152 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix151_1 : matrixChecks (basis151 ++ [row116]) basis36 [[1, 0, 0, 0], [0, 0, 0, -1], [0, 1, 0, 0], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix151_2 : matrixChecks (basis151 ++ [row152]) basis153 [[1, 0, 0, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total163 : sameRow row251 (combination basis163 [1, 0, 0, 0, 1, 1]) = true := by decide +kernel

theorem matrix163_0 : matrixChecks (basis163 ++ [row148]) basis0 [[1, 0, 0, 0, 1, 0, 1], [0, 1, 0, 0, 0, 0, 0], [0, 0, 1, 0, -1, 0, -1], [0, 0, 0, 1, 1, 0, 1], [0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem total175 : sameRow row260 (combination basis175 [1, 1, 0, 1, -1]) = true := by decide +kernel

theorem matrix175_0 : matrixChecks (basis175 ++ [row116]) basis2 [[1, 1, 0, 0, -1, 1], [0, 0, 0, 0, 1, -1], [0, 1, 1, 0, -1, 1], [0, 1, 0, 0, -1, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total187 : sameRow row108 (combination basis187 [0, -1, -1, 0]) = true := by decide +kernel

theorem matrix187_0 : matrixChecks (basis187 ++ [row109]) basis165 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, -1, 0, 0, -1], [0, 0, 0, 1, 0], [0, 1, 1, 0, 1]] = true := by decide +kernel

theorem total199 : sameRow row223 (combination basis199 [2, -2, 0, 0, 0]) = true := by decide +kernel

theorem matrix199_0 : matrixChecks (basis199 ++ [row028]) basis1 [[0, 0, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix199_1 : matrixChecks (basis199 ++ [row053]) basis200 [[1, -1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix199_2 : matrixChecks (basis199 ++ [row054]) basis1 [[1, -1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix199_3 : matrixChecks (basis199 ++ [row055]) basis201 [[1, -1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix199_4 : matrixChecks (basis199 ++ [row073]) basis1 [[2, -2, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix199_5 : matrixChecks (basis199 ++ [row115]) basis18 [[1, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [1, -1, 0, 1, 0, 1], [0, 0, 0, 0, 1, 0], [-1, 1, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix199_6 : matrixChecks (basis199 ++ [row117]) basis18 [[1, 0, 0, 0, 0, 0], [-1, 2, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [-1, 1, 0, 1, 0, -1], [0, 0, 0, 0, 1, 0], [1, -1, 0, 0, 0, 1]] = true := by decide +kernel

theorem matrix199_7 : matrixChecks (basis199 ++ [row152]) basis18 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 1], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total211 : sameRow row123 (combination basis211 [-1, 1, -1, -1]) = true := by decide +kernel

theorem matrix211_0 : matrixChecks (basis211 ++ [row081]) basis215 [[-1, 1, 0, -1, -1], [-2, 1, 0, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix211_1 : matrixChecks (basis211 ++ [row095]) basis212 [[0, 1, 0, -1, -1], [-1, 1, 0, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix211_2 : matrixChecks (basis211 ++ [row098]) basis215 [[0, 1, 0, -1, -1], [-1, 1, 0, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix211_3 : matrixChecks (basis211 ++ [row111]) basis203 [[0, 0, -1, -1, -1], [0, 1, 0, 0, 0], [1, 0, 1, 1, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix211_4 : matrixChecks (basis211 ++ [row114]) basis203 [[0, 0, 0, -1, -1], [0, 1, 0, 0, 0], [1, 0, 0, 1, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix211_5 : matrixChecks (basis211 ++ [row115]) basis203 [[0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix211_6 : matrixChecks (basis211 ++ [row145]) basis203 [[1, -1, 0, 0, -1], [0, 1, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix211_7 : matrixChecks (basis211 ++ [row148]) basis203 [[1, 0, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total223 : sameRow row166 (combination basis223 [1, -1, 0, 0]) = true := by decide +kernel

theorem matrix223_0 : matrixChecks (basis223 ++ [row096]) basis224 [[1, -1, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix223_1 : matrixChecks (basis223 ++ [row104]) basis203 [[-1, 0, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix223_2 : matrixChecks (basis223 ++ [row109]) basis203 [[0, -1, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix223_3 : matrixChecks (basis223 ++ [row115]) basis203 [[0, 0, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix223_4 : matrixChecks (basis223 ++ [row136]) basis227 [[1, -1, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix223_5 : matrixChecks (basis223 ++ [row137]) basis227 [[1, 0, 0, 0, -1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
