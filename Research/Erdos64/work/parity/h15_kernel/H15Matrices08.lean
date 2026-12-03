import H15Data

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem leaf8 : matrixChecks basis8 (generators kind8) [[1, 0, 0, 0, 0, 0, 0], [0, -1, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 1, 0, 0, 0, 0, 0]] = true := by decide +kernel

theorem total20 : sameRow row153 (combination basis20 []) = true := by decide +kernel

theorem matrix20_0 : matrixChecks (basis20 ++ [row026]) basis21 [[-1]] = true := by decide +kernel

theorem matrix20_1 : matrixChecks (basis20 ++ [row028]) basis96 [[-1]] = true := by decide +kernel

theorem matrix20_2 : matrixChecks (basis20 ++ [row150]) basis156 [[-1]] = true := by decide +kernel

theorem total32 : sameRow row254 (combination basis32 [1, 0, 1, 0, 1]) = true := by decide +kernel

theorem matrix32_0 : matrixChecks (basis32 ++ [row003]) basis34 [[1, 0, 0, 0, 0, 0], [-1, 0, 0, 0, -1, -1], [-1, -1, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix32_1 : matrixChecks (basis32 ++ [row018]) basis2 [[0, 0, -1, 0, -1, -1], [0, 1, 0, 0, 0, 0], [-1, 0, 0, 0, -1, -1], [0, 0, 0, 1, 0, 0], [1, 0, 1, 0, 1, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix32_2 : matrixChecks (basis32 ++ [row019]) basis2 [[0, 0, -1, 0, 0, -1], [0, 1, 0, 0, 0, 0], [-1, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [1, 0, 1, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix32_3 : matrixChecks (basis32 ++ [row028]) basis2 [[0, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [-1, 0, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [1, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix32_4 : matrixChecks (basis32 ++ [row062]) basis3 [[1, 0, 0, 0, 0, 0], [1, 0, 1, 0, 0, 1], [1, -1, 1, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix32_5 : matrixChecks (basis32 ++ [row063]) basis33 [[1, 0, 0, 0, 0, 0], [1, 0, 1, 0, 0, 1], [1, -1, 1, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix32_6 : matrixChecks (basis32 ++ [row089]) basis3 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, -1, -1], [0, -1, 0, 0, -1, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix32_7 : matrixChecks (basis32 ++ [row092]) basis34 [[1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, -1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix32_8 : matrixChecks (basis32 ++ [row101]) basis3 [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, -1], [0, -1, 1, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix32_9 : matrixChecks (basis32 ++ [row143]) basis2 [[1, 0, -1, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, 0, 1, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total44 : sameRow row262 (combination basis44 [1, 1, 0, 1, -1, 0]) = true := by decide +kernel

theorem matrix44_0 : matrixChecks (basis44 ++ [row037]) basis0 [[1, 0, 0, 0, 0, 0, 0], [1, 1, 0, 0, 0, 0, 1], [1, 0, 1, 0, 0, 0, 1], [1, 0, 0, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total56 : sameRow row267 (combination basis56 [2, 0, -1, 1, 0]) = true := by decide +kernel

theorem matrix56_0 : matrixChecks (basis56 ++ [row037]) basis5 [[1, 0, 0, 0, 0, 0], [-1, 1, 0, 0, 0, -1], [-1, 0, 1, 0, 0, -1], [1, 0, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total68 : sameRow row202 (combination basis68 [0, 1, 1, 0]) = true := by decide +kernel

theorem matrix68_0 : matrixChecks (basis68 ++ [row115]) basis42 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix68_1 : matrixChecks (basis68 ++ [row124]) basis63 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix68_2 : matrixChecks (basis68 ++ [row125]) basis69 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix68_3 : matrixChecks (basis68 ++ [row143]) basis63 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix68_4 : matrixChecks (basis68 ++ [row145]) basis70 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix68_5 : matrixChecks (basis68 ++ [row148]) basis42 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 1], [0, 0, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total80 : sameRow row014 (combination basis80 [-1, -1, 2, 1, 0]) = true := by decide +kernel

theorem matrix80_0 : matrixChecks (basis80 ++ [row109]) basis34 [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, -1], [0, -1, 2, 0, 0, -1], [0, 0, 0, 1, 0, 0], [0, -1, 1, 0, 0, -1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total92 : sameRow row027 (combination basis92 [-1, 0, 0, 0, 1]) = true := by decide +kernel

theorem matrix92_0 : matrixChecks (basis92 ++ [row004]) basis12 [[0, -1, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [-1, -1, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [1, 1, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix92_1 : matrixChecks (basis92 ++ [row010]) basis3 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [1, 1, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix92_2 : matrixChecks (basis92 ++ [row015]) basis93 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [-1, 0, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix92_3 : matrixChecks (basis92 ++ [row028]) basis12 [[0, 0, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [-1, 0, 1, 0, 0, -1], [0, 0, 0, 1, 0, 0], [1, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix92_4 : matrixChecks (basis92 ++ [row055]) basis93 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [-1, 1, 0, 0, 0, -1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix92_5 : matrixChecks (basis92 ++ [row115]) basis3 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix92_6 : matrixChecks (basis92 ++ [row116]) basis3 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 1, 0, 0, -1, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total104 : sameRow row258 (combination basis104 [1, 1, -2, 0, 0, 0]) = true := by decide +kernel

theorem matrix104_0 : matrixChecks (basis104 ++ [row109]) basis0 [[1, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, -1], [0, -1, 2, 0, 0, 0, -1], [0, 0, 0, 1, 0, 0, 0], [0, -1, 1, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total116 : sameRow row252 (combination basis116 [1, 0, 1, -1]) = true := by decide +kernel

theorem matrix116_0 : matrixChecks (basis116 ++ [row021]) basis47 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [-1, 0, -1, 1, -1]] = true := by decide +kernel

theorem matrix116_1 : matrixChecks (basis116 ++ [row026]) basis47 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [-1, 0, 0, 0, -1]] = true := by decide +kernel

theorem matrix116_2 : matrixChecks (basis116 ++ [row032]) basis47 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [-1, 0, 0, 1, -1]] = true := by decide +kernel

theorem matrix116_3 : matrixChecks (basis116 ++ [row064]) basis120 [[1, 0, 0, 0, 0], [1, 0, 1, -1, 1], [1, -1, 1, -1, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix116_4 : matrixChecks (basis116 ++ [row068]) basis120 [[1, 0, 0, 0, 0], [1, 0, 0, -1, 1], [1, -1, 0, -1, 1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix116_5 : matrixChecks (basis116 ++ [row089]) basis117 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, -1, 0, 0, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix116_6 : matrixChecks (basis116 ++ [row095]) basis117 [[1, 0, 0, 0, 0], [0, 0, 1, -1, -1], [0, -1, 1, -1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix116_7 : matrixChecks (basis116 ++ [row097]) basis120 [[1, 0, 0, 0, 0], [0, 0, 1, -1, -1], [0, -1, 1, -1, -1], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix116_8 : matrixChecks (basis116 ++ [row150]) basis47 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total128 : sameRow row153 (combination basis128 [0, 0, 0]) = true := by decide +kernel

theorem matrix128_0 : matrixChecks (basis128 ++ [row108]) basis129 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, -1, 0, -1]] = true := by decide +kernel

theorem matrix128_1 : matrixChecks (basis128 ++ [row109]) basis109 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, -1, 0, -1]] = true := by decide +kernel

theorem matrix128_2 : matrixChecks (basis128 ++ [row110]) basis130 [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, -1, 0, -1]] = true := by decide +kernel

theorem matrix128_3 : matrixChecks (basis128 ++ [row152]) basis131 [[1, 0, 0, 0], [0, 1, 0, -1], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total140 : sameRow row166 (combination basis140 [0, 1, -1, 0]) = true := by decide +kernel

theorem matrix140_0 : matrixChecks (basis140 ++ [row096]) basis141 [[1, 0, 0, 0, 0], [0, 1, -1, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix140_1 : matrixChecks (basis140 ++ [row104]) basis115 [[1, 0, 0, 0, 0], [0, -1, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix140_2 : matrixChecks (basis140 ++ [row109]) basis115 [[1, 0, 0, 0, 0], [0, 0, -1, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix140_3 : matrixChecks (basis140 ++ [row115]) basis115 [[1, 0, 0, 0, 0], [0, 0, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix140_4 : matrixChecks (basis140 ++ [row136]) basis144 [[1, 0, 0, 0, 0], [0, 1, -1, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix140_5 : matrixChecks (basis140 ++ [row137]) basis144 [[1, 0, 0, 0, 0], [0, 1, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total152 : sameRow row108 (combination basis152 [0, -1, -1, 0]) = true := by decide +kernel

theorem matrix152_0 : matrixChecks (basis152 ++ [row109]) basis42 [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, -1, 0, 0, -1], [0, 0, 0, 1, 0], [0, 1, 1, 0, 1]] = true := by decide +kernel

theorem total164 : sameRow row050 (combination basis164 [-1, 0, 1, 1, 0]) = true := by decide +kernel

theorem matrix164_0 : matrixChecks (basis164 ++ [row049]) basis16 [[1, 0, 0, 0, 0, 0], [1, 1, -1, 0, 0, 1], [0, 0, 1, 0, 0, 0], [-1, 0, 1, 1, 0, -1], [0, 0, 0, 0, 1, 0], [1, 0, -1, 0, 0, 1]] = true := by decide +kernel

theorem matrix164_1 : matrixChecks (basis164 ++ [row148]) basis16 [[1, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, 1], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 1, 0], [0, 0, 0, 1, 0, 1]] = true := by decide +kernel

theorem total176 : sameRow row153 (combination basis176 [0, 0, 0]) = true := by decide +kernel

theorem matrix176_0 : matrixChecks (basis176 ++ [row108]) basis177 [[1, 0, 0, 0], [0, 1, 0, 0], [0, -1, 0, -1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix176_1 : matrixChecks (basis176 ++ [row109]) basis159 [[1, 0, 0, 0], [0, 1, 0, 0], [0, -1, 0, -1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix176_2 : matrixChecks (basis176 ++ [row110]) basis178 [[1, 0, 0, 0], [0, 1, 0, 0], [0, -1, 0, -1], [0, 0, 1, 0]] = true := by decide +kernel

theorem matrix176_3 : matrixChecks (basis176 ++ [row152]) basis179 [[1, 0, 0, 0], [0, 1, 0, -1], [0, 0, 1, 0], [0, 0, 0, -1]] = true := by decide +kernel

theorem total188 : sameRow row035 (combination basis188 [-1, -1, 2, 0]) = true := by decide +kernel

theorem matrix188_0 : matrixChecks (basis188 ++ [row005]) basis189 [[1, 0, 0, 0, 0], [-1, -1, 1, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix188_1 : matrixChecks (basis188 ++ [row006]) basis189 [[1, 0, 0, 0, 0], [-1, -1, 2, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix188_2 : matrixChecks (basis188 ++ [row024]) basis95 [[0, -1, 1, 0, -1], [-1, -1, 1, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix188_3 : matrixChecks (basis188 ++ [row028]) basis95 [[0, 0, 0, 0, -1], [-1, 0, 0, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix188_4 : matrixChecks (basis188 ++ [row030]) basis95 [[0, 0, 1, 0, -1], [-1, 0, 1, 0, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix188_5 : matrixChecks (basis188 ++ [row067]) basis192 [[1, 0, 0, 0, 0], [1, 0, 0, -1, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix188_6 : matrixChecks (basis188 ++ [row087]) basis189 [[1, 0, 0, 0, 0], [0, -1, 1, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix188_7 : matrixChecks (basis188 ++ [row089]) basis189 [[1, 0, 0, 0, 0], [0, 0, 0, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix188_8 : matrixChecks (basis188 ++ [row097]) basis192 [[1, 0, 0, 0, 0], [0, -1, 1, -1, -1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total200 : sameRow row263 (combination basis200 [1, 1, 0, 0, 0, 0]) = true := by decide +kernel

theorem matrix200_0 : matrixChecks (basis200 ++ [row089]) basis0 [[1, 1, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 1, 0, 1], [0, 0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 0, 0, -1]] = true := by decide +kernel

theorem total212 : sameRow row225 (combination basis212 [2, -2, 0, 1, 1]) = true := by decide +kernel

theorem matrix212_0 : matrixChecks (basis212 ++ [row028]) basis9 [[0, 0, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix212_1 : matrixChecks (basis212 ++ [row055]) basis213 [[1, -1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix212_2 : matrixChecks (basis212 ++ [row057]) basis9 [[1, -1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix212_3 : matrixChecks (basis212 ++ [row058]) basis9 [[1, -1, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix212_4 : matrixChecks (basis212 ++ [row059]) basis214 [[1, -1, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix212_5 : matrixChecks (basis212 ++ [row075]) basis9 [[2, -2, 0, 0, 1, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix212_6 : matrixChecks (basis212 ++ [row106]) basis18 [[2, -1, 0, 0, 1, 1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [-1, 1, 0, 0, -1, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix212_7 : matrixChecks (basis212 ++ [row115]) basis18 [[0, 1, 0, 0, 0, -1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [1, -1, 0, 0, 0, 1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix212_8 : matrixChecks (basis212 ++ [row147]) basis18 [[1, 0, 0, 0, 1, 1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, -1, -1], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem total224 : sameRow row153 (combination basis224 [0, 0, 0, 0, 0]) = true := by decide +kernel

theorem matrix224_0 : matrixChecks (basis224 ++ [row012]) basis226 [[-1, 1, -1, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix224_1 : matrixChecks (basis224 ++ [row037]) basis12 [[0, 1, 0, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix224_2 : matrixChecks (basis224 ++ [row061]) basis225 [[1, 1, 1, 0, 0, -1], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

theorem matrix224_3 : matrixChecks (basis224 ++ [row109]) basis18 [[1, 0, 0, 0, 0, 0], [1, 0, 1, 0, 0, 1], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]] = true := by decide +kernel

end AbelianVoltage.H15
