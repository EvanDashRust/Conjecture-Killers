import UnitProof

namespace PrimeCover
namespace Case07
set_option maxRecDepth 8192

def c1 : Clause := [(2,true),(9,true),(22,true)]
def c2 : Clause := [(22,false),(9,false),(2,false)]
def c3 : Clause := [(0,true),(3,true),(31,true)]
def c4 : Clause := [(31,false),(3,false),(0,false)]
def c5 : Clause := [(4,true),(11,true),(23,true)]
def c6 : Clause := [(23,false),(11,false),(4,false)]
def c7 : Clause := [(0,true),(4,true),(32,true)]
def c8 : Clause := [(32,false),(4,false),(0,false)]
def c9 : Clause := [(7,true),(11,true),(32,true)]
def c10 : Clause := [(32,false),(11,false),(7,false)]
def c11 : Clause := [(18,true),(23,true),(32,true)]
def c12 : Clause := [(32,false),(23,false),(18,false)]
def c13 : Clause := [(2,true),(4,true),(34,true),(39,true)]
def c14 : Clause := [(39,false),(34,false),(4,false),(2,false)]
def c15 : Clause := [(0,true),(5,true),(33,true)]
def c16 : Clause := [(33,false),(5,false),(0,false)]
def c17 : Clause := [(3,true),(5,true),(38,true)]
def c18 : Clause := [(38,false),(5,false),(3,false)]
def c19 : Clause := [(0,true),(6,true),(22,true)]
def c20 : Clause := [(22,false),(6,false),(0,false)]
def c21 : Clause := [(1,true),(6,true),(20,true),(32,true)]
def c22 : Clause := [(32,false),(20,false),(6,false),(1,false)]
def c23 : Clause := [(4,true),(6,true),(18,true),(39,true)]
def c24 : Clause := [(39,false),(18,false),(6,false),(4,false)]
def c25 : Clause := [(0,true),(7,true),(23,true)]
def c26 : Clause := [(23,false),(7,false),(0,false)]
def c27 : Clause := [(3,true),(7,true),(23,true),(31,true)]
def c28 : Clause := [(31,false),(23,false),(7,false),(3,false)]
def c29 : Clause := [(0,true),(10,true),(23,true),(31,true)]
def c30 : Clause := [(31,false),(23,false),(10,false),(0,false)]
def c33 : Clause := [(5,true),(8,true),(20,true)]
def c34 : Clause := [(20,false),(8,false),(5,false)]
def c35 : Clause := [(4,true),(8,true),(21,true),(35,true)]
def c37 : Clause := [(3,true),(9,true),(19,true)]
def c38 : Clause := [(19,false),(9,false),(3,false)]
def c39 : Clause := [(4,true),(9,true),(23,true),(34,true)]
def c40 : Clause := [(34,false),(23,false),(9,false),(4,false)]
def c41 : Clause := [(4,true),(9,true),(21,true),(37,true)]
def c42 : Clause := [(37,false),(21,false),(9,false),(4,false)]
def c43 : Clause := [(3,true),(10,true),(23,true)]
def c44 : Clause := [(23,false),(10,false),(3,false)]
def c45 : Clause := [(5,true),(10,true),(23,true),(38,true)]
def c46 : Clause := [(38,false),(23,false),(10,false),(5,false)]
def c47 : Clause := [(6,true),(10,true),(31,true),(39,true)]
def c48 : Clause := [(39,false),(31,false),(10,false),(6,false)]
def c51 : Clause := [(9,true),(10,true),(37,true),(38,true)]
def c52 : Clause := [(38,false),(37,false),(10,false),(9,false)]
def c53 : Clause := [(19,true),(23,true),(37,true),(38,true)]
def c54 : Clause := [(38,false),(37,false),(23,false),(19,false)]
def c55 : Clause := [(0,true),(11,true),(18,true)]
def c56 : Clause := [(18,false),(11,false),(0,false)]
def c57 : Clause := [(5,true),(11,true),(21,true)]
def c58 : Clause := [(21,false),(11,false),(5,false)]
def c59 : Clause := [(8,true),(11,true),(36,true),(38,true)]
def c60 : Clause := [(38,false),(36,false),(11,false),(8,false)]
def c62 : Clause := [(38,false),(36,false),(21,false),(20,false)]
def c63 : Clause := [(9,true),(11,true),(34,true)]
def c64 : Clause := [(34,false),(11,false),(9,false)]
def c65 : Clause := [(5,true),(12,true),(22,true)]
def c66 : Clause := [(22,false),(12,false),(5,false)]
def c67 : Clause := [(3,true),(12,true),(22,true),(38,true)]
def c68 : Clause := [(38,false),(22,false),(12,false),(3,false)]
def c70 : Clause := [(39,false),(33,false),(12,false),(7,false)]
def c71 : Clause := [(10,true),(12,true),(38,true),(39,true)]
def c72 : Clause := [(39,false),(38,false),(12,false),(10,false)]
def c73 : Clause := [(5,true),(13,true),(25,true)]
def c74 : Clause := [(25,false),(13,false),(5,false)]
def c75 : Clause := [(3,true),(14,true),(24,true)]
def c76 : Clause := [(24,false),(14,false),(3,false)]
def c77 : Clause := [(24,true),(26,true),(31,true),(37,true)]
def c78 : Clause := [(37,false),(31,false),(26,false),(24,false)]
def c79 : Clause := [(13,true),(17,true),(33,true),(36,true)]
def c80 : Clause := [(36,false),(33,false),(17,false),(13,false)]
def c81 : Clause := [(25,true),(26,true),(33,true),(36,true)]
def c82 : Clause := [(36,false),(33,false),(26,false),(25,false)]
def c83 : Clause := [(3,true),(15,true),(26,true)]
def c84 : Clause := [(26,false),(15,false),(3,false)]
def c85 : Clause := [(3,true),(17,true),(26,true),(38,true)]
def c86 : Clause := [(38,false),(26,false),(17,false),(3,false)]
def c89 : Clause := [(7,true),(15,true),(30,true),(31,true)]
def c91 : Clause := [(12,true),(15,true),(29,true),(38,true)]
def c92 : Clause := [(38,false),(29,false),(15,false),(12,false)]
def c93 : Clause := [(4,true),(16,true),(26,true)]
def c94 : Clause := [(26,false),(16,false),(4,false)]
def c95 : Clause := [(11,true),(16,true),(30,true)]
def c96 : Clause := [(30,false),(16,false),(11,false)]
def c97 : Clause := [(0,true),(16,true),(26,true),(32,true)]
def c98 : Clause := [(32,false),(26,false),(16,false),(0,false)]
def c99 : Clause := [(5,true),(17,true),(26,true)]
def c100 : Clause := [(26,false),(17,false),(5,false)]
def c104 : Clause := [(33,false),(29,false),(17,false),(6,false)]
def c105 : Clause := [(10,true),(17,true),(30,true),(38,true)]
def c107 : Clause := [(11,true),(17,true),(28,true)]
def c108 : Clause := [(28,false),(17,false),(11,false)]
def c109 : Clause := [(21,true),(26,true),(28,true)]
def c110 : Clause := [(28,false),(26,false),(21,false)]
def c112 : Clause := [(31,false),(18,false),(11,false),(3,false)]
def c113 : Clause := [(0,true),(11,true),(21,true),(33,true)]
def c115 : Clause := [(0,true),(9,true),(18,true),(34,true)]
def c116 : Clause := [(34,false),(18,false),(9,false),(0,false)]
def c117 : Clause := [(4,true),(10,true),(18,true),(31,true)]
def c118 : Clause := [(31,false),(18,false),(10,false),(4,false)]
def c121 : Clause := [(0,true),(9,true),(19,true),(31,true)]
def c122 : Clause := [(31,false),(19,false),(9,false),(0,false)]
def c123 : Clause := [(4,true),(10,true),(19,true),(34,true)]
def c124 : Clause := [(34,false),(19,false),(10,false),(4,false)]
def c125 : Clause := [(5,true),(9,true),(19,true),(38,true)]
def c126 : Clause := [(38,false),(19,false),(9,false),(5,false)]
def c127 : Clause := [(3,true),(11,true),(19,true),(34,true)]
def c128 : Clause := [(34,false),(19,false),(11,false),(3,false)]
def c129 : Clause := [(2,true),(12,true),(19,true),(38,true)]
def c130 : Clause := [(38,false),(19,false),(12,false),(2,false)]
def c131 : Clause := [(18,true),(19,true),(31,true),(34,true)]
def c132 : Clause := [(34,false),(31,false),(19,false),(18,false)]
def c133 : Clause := [(4,true),(10,true),(20,true),(36,true)]
def c134 : Clause := [(36,false),(20,false),(10,false),(4,false)]
def c135 : Clause := [(1,true),(10,true),(22,true),(36,true)]
def c136 : Clause := [(36,false),(22,false),(10,false),(1,false)]
def c137 : Clause := [(3,true),(11,true),(20,true),(36,true)]
def c139 : Clause := [(2,true),(12,true),(23,true),(37,true)]
def c140 : Clause := [(37,false),(23,false),(12,false),(2,false)]
def c141 : Clause := [(5,true),(9,true),(23,true),(37,true)]
def c142 : Clause := [(37,false),(23,false),(9,false),(5,false)]
def c143 : Clause := [(3,true),(11,true),(21,true),(38,true)]
def c144 : Clause := [(38,false),(21,false),(11,false),(3,false)]
def c146 : Clause := [(32,false),(21,false),(7,false),(5,false)]
def c147 : Clause := [(4,true),(7,true),(21,true),(33,true)]
def c148 : Clause := [(33,false),(21,false),(7,false),(4,false)]
def c149 : Clause := [(5,true),(9,true),(21,true),(34,true)]
def c150 : Clause := [(34,false),(21,false),(9,false),(5,false)]
def c151 : Clause := [(4,true),(10,true),(21,true),(38,true)]
def c152 : Clause := [(38,false),(21,false),(10,false),(4,false)]
def c153 : Clause := [(19,true),(21,true),(34,true),(38,true)]
def c154 : Clause := [(38,false),(34,false),(21,false),(19,false)]
def c155 : Clause := [(4,true),(11,true),(22,true),(39,true)]
def c156 : Clause := [(39,false),(22,false),(11,false),(4,false)]
def c157 : Clause := [(0,true),(7,true),(22,true),(39,true)]
def c158 : Clause := [(39,false),(22,false),(7,false),(0,false)]
def c159 : Clause := [(3,true),(10,true),(22,true),(39,true)]
def c160 : Clause := [(39,false),(22,false),(10,false),(3,false)]
def c161 : Clause := [(5,true),(12,true),(23,true),(39,true)]
def c162 : Clause := [(39,false),(23,false),(12,false),(5,false)]
def c163 : Clause := [(20,true),(23,true),(35,true)]
def c164 : Clause := [(35,false),(23,false),(20,false)]
def c165 : Clause := [(22,true),(23,true),(39,true)]
def c166 : Clause := [(39,false),(23,false),(22,false)]
def c169 : Clause := [(0,true),(14,true),(26,true),(37,true)]
def c170 : Clause := [(37,false),(26,false),(14,false),(0,false)]
def c171 : Clause := [(22,true),(26,true),(29,true)]
def c172 : Clause := [(29,false),(26,false),(22,false)]
def c173 : Clause := [(23,true),(26,true),(30,true)]
def c174 : Clause := [(30,false),(26,false),(23,false)]
def c178 : Clause := [(35,false),(30,false),(17,false),(8,false)]
def c181 : Clause := [(12,true),(17,true),(30,true),(39,true)]
def c182 : Clause := [(39,false),(30,false),(17,false),(12,false)]
def c186 : Clause := [(11,true),(18,true),(23,true),(32,false)]
def c188 : Clause := [(11,true),(23,true),(22,true),(32,false),(39,false)]
def c190 : Clause := [(11,false),(26,true),(30,false),(32,false)]
def c191 : Clause := [(23,true),(11,true),(31,false),(32,false),(33,false),(38,false)]
def c197 : Clause := [(0,false),(22,true),(26,true),(31,false),(33,false),(38,false)]
def c201 : Clause := [(11,true),(23,true),(31,true),(32,false),(39,false)]
def c203 : Clause := [(11,false),(31,true),(18,false),(34,false)]
def c204 : Clause := [(31,true),(23,true),(32,true),(33,false),(34,false),(38,false)]
def c205 : Clause := [(11,true),(31,false),(23,true),(32,true),(33,false),(38,false)]
def c206 : Clause := [(23,true),(32,true),(33,false),(34,false),(38,false)]
def c207 : Clause := [(11,false),(31,false),(19,true),(23,false),(32,true),(34,false)]
def c208 : Clause := [(31,false),(19,true),(34,false),(23,false),(32,true)]
def c209 : Clause := [(0,true),(19,true),(23,false),(32,true),(34,false)]
def c211 : Clause := [(19,true),(23,false),(34,false),(32,true)]
def c212 : Clause := [(23,false),(32,true),(34,false),(37,false),(38,false)]
def c213 : Clause := [(0,false),(23,true),(32,true),(34,false),(39,false)]
def c214 : Clause := [(32,true),(33,true),(34,false),(37,false),(38,false),(39,false)]
def c215 : Clause := [(0,true),(23,true),(32,false),(33,true)]
def c216 : Clause := [(23,true),(32,false),(33,true),(34,false),(38,false)]
def c217 : Clause := [(11,false),(21,false),(19,true),(34,false),(38,false)]
def c218 : Clause := [(26,true),(12,false),(3,true),(22,true),(38,false)]
def c219 : Clause := [(26,false),(11,true),(0,false),(23,false),(32,false)]
def c220 : Clause := [(3,true),(26,true),(22,true),(23,false),(37,false),(38,false)]
def c221 : Clause := [(0,false),(22,true),(32,false),(33,true),(34,false),(37,false),(38,false)]
def c222 : Clause := [(33,true),(34,false),(39,false),(37,false),(38,false)]
def c226 : Clause := [(11,true),(5,true),(23,true),(34,true),(37,false)]
def c228 : Clause := [(0,false),(11,false),(4,false),(23,true)]
def c231 : Clause := [(11,true),(23,false),(34,true),(37,false),(38,false)]
def c235 : Clause := [(11,true),(32,false),(23,true),(33,false),(38,false),(39,false)]
def c237 : Clause := [(26,true),(11,false),(32,false),(23,true)]
def c238 : Clause := [(3,true),(26,false),(7,true),(23,true),(37,false)]
def c239 : Clause := [(23,true),(34,false),(37,false),(38,false),(39,false)]
def c240 : Clause := [(9,true),(22,true),(23,false),(37,false),(38,false)]
def c241 : Clause := [(34,false),(37,false),(39,false),(38,false)]
def c242 : Clause := [(23,false),(37,false),(38,false),(39,false)]
def c243 : Clause := [(9,false),(22,true),(11,false),(37,false),(38,false),(39,false)]
def c244 : Clause := [(22,true),(11,false),(37,false),(38,false),(39,false)]
def c245 : Clause := [(4,true),(23,true),(34,true),(37,false),(38,false)]
def c246 : Clause := [(11,false),(37,false),(38,false),(39,false)]
def c247 : Clause := [(37,false),(38,false),(39,false)]
def c248 : Clause := [(22,false),(3,false),(9,false),(23,true),(37,true),(38,false)]
def c249 : Clause := [(26,false),(3,false),(11,true),(38,false)]
def c250 : Clause := [(3,false),(9,false),(23,true),(11,true),(38,false),(39,false)]
def c251 : Clause := [(34,true),(23,true),(11,true),(38,false),(39,false)]
def c252 : Clause := [(23,true),(11,true),(38,false),(39,false)]
def c253 : Clause := [(0,false),(30,true),(15,true),(3,false),(23,false)]
def c254 : Clause := [(3,false),(11,true),(38,false),(39,false)]
def c255 : Clause := [(0,true),(4,true),(23,false),(11,true)]
def c256 : Clause := [(26,false),(23,false),(11,true)]
def c257 : Clause := [(34,false),(21,false),(5,false),(3,true),(38,false)]
def c258 : Clause := [(34,true),(5,false),(3,true),(11,true),(38,false)]
def c259 : Clause := [(4,true),(21,true),(5,false),(23,false),(11,true)]
def c260 : Clause := [(11,true),(38,false),(39,false)]
def c261 : Clause := [(34,false),(21,true),(22,true),(38,false),(39,false)]
def c262 : Clause := [(9,true),(21,true),(22,true),(38,false),(39,false)]
def c263 : Clause := [(4,false),(22,true),(3,true),(11,false),(39,false)]
def c264 : Clause := [(0,true),(23,true),(4,true),(11,false)]
def c265 : Clause := [(22,true),(12,true),(3,true),(38,false),(39,false)]
def c266 : Clause := [(12,true),(3,true),(38,false),(39,false)]
def c267 : Clause := [(9,true),(22,true),(12,false),(3,true),(38,false)]
def c268 : Clause := [(0,false),(9,false),(4,true),(10,true),(11,false)]
def c269 : Clause := [(36,true),(32,false),(6,false),(4,true),(22,true),(10,true)]
def c270 : Clause := [(3,true),(38,false),(39,false)]
def c271 : Clause := [(22,true),(38,false),(39,false)]
def c272 : Clause := [(38,false),(39,false)]
def c273 : Clause := [(3,false),(11,false),(22,false),(39,false)]
def c274 : Clause := [(11,false),(22,false),(39,false)]
def c275 : Clause := [(0,false),(22,false),(39,false)]
def c276 : Clause := [(3,true),(18,false),(0,true),(4,false),(23,true)]
def c277 : Clause := [(9,false),(21,false),(3,false),(4,false),(23,true),(38,true)]
def c278 : Clause := [(34,false),(22,false),(39,false)]
def c279 : Clause := [(22,false),(39,false)]
def c280 : Clause := [(19,true),(9,false),(34,true),(23,true),(4,false),(38,true)]
def c281 : Clause := [(26,false),(21,false),(5,false),(11,true)]
def c282 : Clause := [(0,false),(4,false),(11,true),(39,false)]
def c283 : Clause := [(4,false),(11,true),(39,false)]
def c284 : Clause := [(3,true),(23,false),(39,false)]
def c285 : Clause := [(11,true),(39,false)]
def c286 : Clause := [(0,false),(10,true),(3,false),(4,true),(11,false)]
def c287 : Clause := [(26,true),(33,false),(6,false),(5,true),(22,true)]
def c288 : Clause := [(23,false),(3,false),(4,true),(39,false)]
def c289 : Clause := [(9,true),(5,true),(3,false),(4,true),(39,false)]
def c290 : Clause := [(9,false),(31,true),(18,true),(3,false),(11,false)]
def c291 : Clause := [(3,false),(4,true),(39,false)]
def c292 : Clause := [(4,true),(39,false)]
def c293 : Clause := [(39,false)]
def c294 : Clause := [(26,false),(38,true),(3,false),(12,true),(22,false)]
def c295 : Clause := [(4,false),(5,false),(11,false)]
def c296 : Clause := [(23,true),(4,true),(11,false)]
def c298 : Clause := [(0,false),(22,false),(4,true),(11,false)]
def c299 : Clause := [(26,true),(32,false),(12,true),(21,true),(11,false)]
def c300 : Clause := [(22,false),(5,false),(11,false)]
def c301 : Clause := [(0,true),(5,false),(11,false)]
def c302 : Clause := [(5,false),(11,false)]
def c303 : Clause := [(3,true),(0,false),(4,true),(11,false)]
def c304 : Clause := [(0,false),(4,true),(11,false)]
def c305 : Clause := [(9,false),(3,false),(4,true),(11,false)]
def c306 : Clause := [(3,false),(4,true),(11,false)]
def c307 : Clause := [(9,true),(38,false),(3,true),(0,true),(23,false),(4,true)]
def c308 : Clause := [(4,true),(11,false)]
def c309 : Clause := [(11,false)]
def c310 : Clause := [(23,true),(34,true),(9,false),(3,false),(4,false)]
def c311 : Clause := [(5,true),(7,false),(0,true),(4,false)]
def c312 : Clause := [(0,true),(23,false),(9,false),(3,false),(4,false)]
def c313 : Clause := [(23,false),(9,false),(4,false),(3,false)]
def c314 : Clause := [(0,false),(34,false),(23,true),(9,false),(4,false)]
def c315 : Clause := [(9,false),(3,false),(4,false)]
def c316 : Clause := [(10,false),(0,true),(9,true),(4,false)]
def c317 : Clause := [(19,true),(12,false),(38,true),(0,true),(9,true)]
def c318 : Clause := [(38,true),(0,true),(9,true),(4,false)]
def c319 : Clause := [(0,true),(3,false),(4,false)]
def c320 : Clause := [(38,false),(3,false),(4,false)]
def c321 : Clause := [(36,false),(3,false),(4,false)]
def c322 : Clause := [(3,false),(4,false)]
def c323 : Clause := [(38,true),(36,true),(3,true)]
def c324 : Clause := [(38,false),(32,true),(10,false),(4,false)]
def c325 : Clause := [(0,true),(10,false),(4,false)]
def c326 : Clause := [(32,true),(10,false),(4,false)]
def c327 : Clause := [(10,false),(4,false)]
def c328 : Clause := [(0,false),(4,false)]
def c329 : Clause := [(4,false)]
def c330 : Clause := [(22,true)]
def c331 : Clause := [(23,true)]
def c333 : Clause := [(0,true)]
def c335 : Clause := [(7,false)]
def c336 : Clause := [(6,false)]
def c337 : Clause := [(32,true)]
def c338 : Clause := [(18,true)]
def c339 : Clause := []

def root (i : Nat) : Clause := (if i < 85 then (if i < 42 then (if i < 20 then (if i < 10 then (if i < 5 then (if i < 3 then (if i < 2 then c1 else c2) else (if i < 4 then c3 else c4)) else (if i < 7 then (if i < 6 then c5 else c6) else (if i < 8 then c7 else (if i < 9 then c8 else c9)))) else (if i < 15 then (if i < 12 then (if i < 11 then c10 else c11) else (if i < 13 then c12 else (if i < 14 then c13 else c14))) else (if i < 17 then (if i < 16 then c15 else c16) else (if i < 18 then c17 else (if i < 19 then c18 else c19))))) else (if i < 29 then (if i < 24 then (if i < 22 then (if i < 21 then c20 else c21) else (if i < 23 then c22 else c23)) else (if i < 26 then (if i < 25 then c24 else c25) else (if i < 27 then c26 else (if i < 28 then c27 else c28)))) else (if i < 37 then (if i < 33 then (if i < 30 then c29 else c30) else (if i < 34 then c33 else (if i < 35 then c34 else c35))) else (if i < 39 then (if i < 38 then c37 else c38) else (if i < 40 then c39 else (if i < 41 then c40 else c41)))))) else (if i < 64 then (if i < 53 then (if i < 46 then (if i < 44 then (if i < 43 then c42 else c43) else (if i < 45 then c44 else c45)) else (if i < 48 then (if i < 47 then c46 else c47) else (if i < 51 then c48 else (if i < 52 then c51 else c52)))) else (if i < 58 then (if i < 55 then (if i < 54 then c53 else c54) else (if i < 56 then c55 else (if i < 57 then c56 else c57))) else (if i < 60 then (if i < 59 then c58 else c59) else (if i < 62 then c60 else (if i < 63 then c62 else c63))))) else (if i < 75 then (if i < 70 then (if i < 66 then (if i < 65 then c64 else c65) else (if i < 67 then c66 else (if i < 68 then c67 else c68))) else (if i < 72 then (if i < 71 then c70 else c71) else (if i < 73 then c72 else (if i < 74 then c73 else c74)))) else (if i < 80 then (if i < 77 then (if i < 76 then c75 else c76) else (if i < 78 then c77 else (if i < 79 then c78 else c79))) else (if i < 82 then (if i < 81 then c80 else c81) else (if i < 83 then c82 else (if i < 84 then c83 else c84))))))) else (if i < 135 then (if i < 112 then (if i < 97 then (if i < 92 then (if i < 89 then (if i < 86 then c85 else c86) else (if i < 91 then c89 else c91)) else (if i < 94 then (if i < 93 then c92 else c93) else (if i < 95 then c94 else (if i < 96 then c95 else c96)))) else (if i < 105 then (if i < 99 then (if i < 98 then c97 else c98) else (if i < 100 then c99 else (if i < 104 then c100 else c104))) else (if i < 108 then (if i < 107 then c105 else c107) else (if i < 109 then c108 else (if i < 110 then c109 else c110))))) else (if i < 125 then (if i < 118 then (if i < 115 then (if i < 113 then c112 else c113) else (if i < 116 then c115 else (if i < 117 then c116 else c117))) else (if i < 122 then (if i < 121 then c118 else c121) else (if i < 123 then c122 else (if i < 124 then c123 else c124)))) else (if i < 130 then (if i < 127 then (if i < 126 then c125 else c126) else (if i < 128 then c127 else (if i < 129 then c128 else c129))) else (if i < 132 then (if i < 131 then c130 else c131) else (if i < 133 then c132 else (if i < 134 then c133 else c134)))))) else (if i < 156 then (if i < 146 then (if i < 140 then (if i < 137 then (if i < 136 then c135 else c136) else (if i < 139 then c137 else c139)) else (if i < 142 then (if i < 141 then c140 else c141) else (if i < 143 then c142 else (if i < 144 then c143 else c144)))) else (if i < 151 then (if i < 148 then (if i < 147 then c146 else c147) else (if i < 149 then c148 else (if i < 150 then c149 else c150))) else (if i < 153 then (if i < 152 then c151 else c152) else (if i < 154 then c153 else (if i < 155 then c154 else c155))))) else (if i < 166 then (if i < 161 then (if i < 158 then (if i < 157 then c156 else c157) else (if i < 159 then c158 else (if i < 160 then c159 else c160))) else (if i < 163 then (if i < 162 then c161 else c162) else (if i < 164 then c163 else (if i < 165 then c164 else c165)))) else (if i < 173 then (if i < 170 then (if i < 169 then c166 else c169) else (if i < 171 then c170 else (if i < 172 then c171 else c172))) else (if i < 178 then (if i < 174 then c173 else c174) else (if i < 181 then c178 else (if i < 182 then c181 else c182))))))))

variable (v : Val) (h : ∀ i, Sat v (root i))
include h

theorem t1 : Sat v c1 := h 1
theorem t2 : Sat v c2 := h 2
theorem t3 : Sat v c3 := h 3
theorem t4 : Sat v c4 := h 4
theorem t5 : Sat v c5 := h 5
theorem t6 : Sat v c6 := h 6
theorem t7 : Sat v c7 := h 7
theorem t8 : Sat v c8 := h 8
theorem t9 : Sat v c9 := h 9
theorem t10 : Sat v c10 := h 10
theorem t11 : Sat v c11 := h 11
theorem t12 : Sat v c12 := h 12
theorem t13 : Sat v c13 := h 13
theorem t14 : Sat v c14 := h 14
theorem t15 : Sat v c15 := h 15
theorem t16 : Sat v c16 := h 16
theorem t17 : Sat v c17 := h 17
theorem t18 : Sat v c18 := h 18
theorem t19 : Sat v c19 := h 19
theorem t20 : Sat v c20 := h 20
theorem t21 : Sat v c21 := h 21
theorem t22 : Sat v c22 := h 22
theorem t23 : Sat v c23 := h 23
theorem t24 : Sat v c24 := h 24
theorem t25 : Sat v c25 := h 25
theorem t26 : Sat v c26 := h 26
theorem t27 : Sat v c27 := h 27
theorem t28 : Sat v c28 := h 28
theorem t29 : Sat v c29 := h 29
theorem t30 : Sat v c30 := h 30
theorem t33 : Sat v c33 := h 33
theorem t34 : Sat v c34 := h 34
theorem t35 : Sat v c35 := h 35
theorem t37 : Sat v c37 := h 37
theorem t38 : Sat v c38 := h 38
theorem t39 : Sat v c39 := h 39
theorem t40 : Sat v c40 := h 40
theorem t41 : Sat v c41 := h 41
theorem t42 : Sat v c42 := h 42
theorem t43 : Sat v c43 := h 43
theorem t44 : Sat v c44 := h 44
theorem t45 : Sat v c45 := h 45
theorem t46 : Sat v c46 := h 46
theorem t47 : Sat v c47 := h 47
theorem t48 : Sat v c48 := h 48
theorem t51 : Sat v c51 := h 51
theorem t52 : Sat v c52 := h 52
theorem t53 : Sat v c53 := h 53
theorem t54 : Sat v c54 := h 54
theorem t55 : Sat v c55 := h 55
theorem t56 : Sat v c56 := h 56
theorem t57 : Sat v c57 := h 57
theorem t58 : Sat v c58 := h 58
theorem t59 : Sat v c59 := h 59
theorem t60 : Sat v c60 := h 60
theorem t62 : Sat v c62 := h 62
theorem t63 : Sat v c63 := h 63
theorem t64 : Sat v c64 := h 64
theorem t65 : Sat v c65 := h 65
theorem t66 : Sat v c66 := h 66
theorem t67 : Sat v c67 := h 67
theorem t68 : Sat v c68 := h 68
theorem t70 : Sat v c70 := h 70
theorem t71 : Sat v c71 := h 71
theorem t72 : Sat v c72 := h 72
theorem t73 : Sat v c73 := h 73
theorem t74 : Sat v c74 := h 74
theorem t75 : Sat v c75 := h 75
theorem t76 : Sat v c76 := h 76
theorem t77 : Sat v c77 := h 77
theorem t78 : Sat v c78 := h 78
theorem t79 : Sat v c79 := h 79
theorem t80 : Sat v c80 := h 80
theorem t81 : Sat v c81 := h 81
theorem t82 : Sat v c82 := h 82
theorem t83 : Sat v c83 := h 83
theorem t84 : Sat v c84 := h 84
theorem t85 : Sat v c85 := h 85
theorem t86 : Sat v c86 := h 86
theorem t89 : Sat v c89 := h 89
theorem t91 : Sat v c91 := h 91
theorem t92 : Sat v c92 := h 92
theorem t93 : Sat v c93 := h 93
theorem t94 : Sat v c94 := h 94
theorem t95 : Sat v c95 := h 95
theorem t96 : Sat v c96 := h 96
theorem t97 : Sat v c97 := h 97
theorem t98 : Sat v c98 := h 98
theorem t99 : Sat v c99 := h 99
theorem t100 : Sat v c100 := h 100
theorem t104 : Sat v c104 := h 104
theorem t105 : Sat v c105 := h 105
theorem t107 : Sat v c107 := h 107
theorem t108 : Sat v c108 := h 108
theorem t109 : Sat v c109 := h 109
theorem t110 : Sat v c110 := h 110
theorem t112 : Sat v c112 := h 112
theorem t113 : Sat v c113 := h 113
theorem t115 : Sat v c115 := h 115
theorem t116 : Sat v c116 := h 116
theorem t117 : Sat v c117 := h 117
theorem t118 : Sat v c118 := h 118
theorem t121 : Sat v c121 := h 121
theorem t122 : Sat v c122 := h 122
theorem t123 : Sat v c123 := h 123
theorem t124 : Sat v c124 := h 124
theorem t125 : Sat v c125 := h 125
theorem t126 : Sat v c126 := h 126
theorem t127 : Sat v c127 := h 127
theorem t128 : Sat v c128 := h 128
theorem t129 : Sat v c129 := h 129
theorem t130 : Sat v c130 := h 130
theorem t131 : Sat v c131 := h 131
theorem t132 : Sat v c132 := h 132
theorem t133 : Sat v c133 := h 133
theorem t134 : Sat v c134 := h 134
theorem t135 : Sat v c135 := h 135
theorem t136 : Sat v c136 := h 136
theorem t137 : Sat v c137 := h 137
theorem t139 : Sat v c139 := h 139
theorem t140 : Sat v c140 := h 140
theorem t141 : Sat v c141 := h 141
theorem t142 : Sat v c142 := h 142
theorem t143 : Sat v c143 := h 143
theorem t144 : Sat v c144 := h 144
theorem t146 : Sat v c146 := h 146
theorem t147 : Sat v c147 := h 147
theorem t148 : Sat v c148 := h 148
theorem t149 : Sat v c149 := h 149
theorem t150 : Sat v c150 := h 150
theorem t151 : Sat v c151 := h 151
theorem t152 : Sat v c152 := h 152
theorem t153 : Sat v c153 := h 153
theorem t154 : Sat v c154 := h 154
theorem t155 : Sat v c155 := h 155
theorem t156 : Sat v c156 := h 156
theorem t157 : Sat v c157 := h 157
theorem t158 : Sat v c158 := h 158
theorem t159 : Sat v c159 := h 159
theorem t160 : Sat v c160 := h 160
theorem t161 : Sat v c161 := h 161
theorem t162 : Sat v c162 := h 162
theorem t163 : Sat v c163 := h 163
theorem t164 : Sat v c164 := h 164
theorem t165 : Sat v c165 := h 165
theorem t166 : Sat v c166 := h 166
theorem t169 : Sat v c169 := h 169
theorem t170 : Sat v c170 := h 170
theorem t171 : Sat v c171 := h 171
theorem t172 : Sat v c172 := h 172
theorem t173 : Sat v c173 := h 173
theorem t174 : Sat v c174 := h 174
theorem t178 : Sat v c178 := h 178
theorem t181 : Sat v c181 := h 181
theorem t182 : Sat v c182 := h 182
theorem t186 : Sat v c186 := rupSound (a:=c186) (hs:=[c5,c55,c8]) (by decide +kernel) (parents_cons (t5 v h) (parents_cons (t55 v h) (parents_cons (t8 v h) (parents_nil v))))
theorem t188 : Sat v c188 := rupSound (a:=c188) (hs:=[c5,c186,c8,c24,c19]) (by decide +kernel) (parents_cons (t5 v h) (parents_cons (t186 v h) (parents_cons (t8 v h) (parents_cons (t24 v h) (parents_cons (t19 v h) (parents_nil v))))))
theorem t190 : Sat v c190 := rupSound (a:=c190) (hs:=[c10,c96,c93,c8,c6,c25]) (by decide +kernel) (parents_cons (t10 v h) (parents_cons (t96 v h) (parents_cons (t93 v h) (parents_cons (t8 v h) (parents_cons (t6 v h) (parents_cons (t25 v h) (parents_nil v)))))))
theorem t191 : Sat v c191 := rupSound (a:=c191) (hs:=[c5,c186,c8,c118,c25,c43,c148,c18,c57]) (by decide +kernel) (parents_cons (t5 v h) (parents_cons (t186 v h) (parents_cons (t8 v h) (parents_cons (t118 v h) (parents_cons (t25 v h) (parents_cons (t43 v h) (parents_cons (t148 v h) (parents_cons (t18 v h) (parents_cons (t57 v h) (parents_nil v))))))))))
theorem t197 : Sat v c197 := rupSound (a:=c197) (hs:=[c171,c16,c4,c65,c83,c92]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t16 v h) (parents_cons (t4 v h) (parents_cons (t65 v h) (parents_cons (t83 v h) (parents_cons (t92 v h) (parents_nil v)))))))
theorem t201 : Sat v c201 := rupSound (a:=c201) (hs:=[c188,c5,c8,c3,c29,c160]) (by decide +kernel) (parents_cons (t188 v h) (parents_cons (t5 v h) (parents_cons (t8 v h) (parents_cons (t3 v h) (parents_cons (t29 v h) (parents_cons (t160 v h) (parents_nil v)))))))
theorem t203 : Sat v c203 := rupSound (a:=c203) (hs:=[c64,c56,c121,c3,c128]) (by decide +kernel) (parents_cons (t64 v h) (parents_cons (t56 v h) (parents_cons (t121 v h) (parents_cons (t3 v h) (parents_cons (t128 v h) (parents_nil v))))))
theorem t204 : Sat v c204 := rupSound (a:=c204) (hs:=[c11,c203,c9,c5,c148,c57,c16,c18,c3]) (by decide +kernel) (parents_cons (t11 v h) (parents_cons (t203 v h) (parents_cons (t9 v h) (parents_cons (t5 v h) (parents_cons (t148 v h) (parents_cons (t57 v h) (parents_cons (t16 v h) (parents_cons (t18 v h) (parents_cons (t3 v h) (parents_nil v))))))))))
theorem t205 : Sat v c205 := rupSound (a:=c205) (hs:=[c11,c9,c5,c148,c118,c57,c43,c18]) (by decide +kernel) (parents_cons (t11 v h) (parents_cons (t9 v h) (parents_cons (t5 v h) (parents_cons (t148 v h) (parents_cons (t118 v h) (parents_cons (t57 v h) (parents_cons (t43 v h) (parents_cons (t18 v h) (parents_nil v)))))))))
theorem t206 : Sat v c206 := rupSound (a:=c206) (hs:=[c11,c204,c132,c205,c64,c112,c37]) (by decide +kernel) (parents_cons (t11 v h) (parents_cons (t204 v h) (parents_cons (t132 v h) (parents_cons (t205 v h) (parents_cons (t64 v h) (parents_cons (t112 v h) (parents_cons (t37 v h) (parents_nil v))))))))
theorem t207 : Sat v c207 := rupSound (a:=c207) (hs:=[c64,c6,c37,c7,c4]) (by decide +kernel) (parents_cons (t64 v h) (parents_cons (t6 v h) (parents_cons (t37 v h) (parents_cons (t7 v h) (parents_cons (t4 v h) (parents_nil v))))))
theorem t208 : Sat v c208 := rupSound (a:=c208) (hs:=[c207,c9,c26,c28,c7,c37,c40]) (by decide +kernel) (parents_cons (t207 v h) (parents_cons (t9 v h) (parents_cons (t26 v h) (parents_cons (t28 v h) (parents_cons (t7 v h) (parents_cons (t37 v h) (parents_cons (t40 v h) (parents_nil v))))))))
theorem t209 : Sat v c209 := rupSound (a:=c209) (hs:=[c208,c7,c121,c40]) (by decide +kernel) (parents_cons (t208 v h) (parents_cons (t7 v h) (parents_cons (t121 v h) (parents_cons (t40 v h) (parents_nil v)))))
theorem t211 : Sat v c211 := rupSound (a:=c211) (hs:=[c208,c209,c26,c9,c64,c6,c203,c37,c117,c44]) (by decide +kernel) (parents_cons (t208 v h) (parents_cons (t209 v h) (parents_cons (t26 v h) (parents_cons (t9 v h) (parents_cons (t64 v h) (parents_cons (t6 v h) (parents_cons (t203 v h) (parents_cons (t37 v h) (parents_cons (t117 v h) (parents_cons (t44 v h) (parents_nil v)))))))))))
theorem t212 : Sat v c212 := rupSound (a:=c212) (hs:=[c54,c211]) (by decide +kernel) (parents_cons (t54 v h) (parents_cons (t211 v h) (parents_nil v)))
theorem t213 : Sat v c213 := rupSound (a:=c213) (hs:=[c11,c56,c116,c9,c5,c158,c14,c1]) (by decide +kernel) (parents_cons (t11 v h) (parents_cons (t56 v h) (parents_cons (t116 v h) (parents_cons (t9 v h) (parents_cons (t5 v h) (parents_cons (t158 v h) (parents_cons (t14 v h) (parents_cons (t1 v h) (parents_nil v)))))))))
theorem t214 : Sat v c214 := rupSound (a:=c214) (hs:=[c212,c11,c213,c15,c7,c18,c3,c43,c118]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t11 v h) (parents_cons (t213 v h) (parents_cons (t15 v h) (parents_cons (t7 v h) (parents_cons (t18 v h) (parents_cons (t3 v h) (parents_cons (t43 v h) (parents_cons (t118 v h) (parents_nil v))))))))))
theorem t215 : Sat v c215 := rupSound (a:=c215) (hs:=[c15,c25,c146,c10,c113]) (by decide +kernel) (parents_cons (t15 v h) (parents_cons (t25 v h) (parents_cons (t146 v h) (parents_cons (t10 v h) (parents_cons (t113 v h) (parents_nil v))))))
theorem t216 : Sat v c216 := rupSound (a:=c216) (hs:=[c215,c8,c5,c10,c64,c147,c144,c154,c37]) (by decide +kernel) (parents_cons (t215 v h) (parents_cons (t8 v h) (parents_cons (t5 v h) (parents_cons (t10 v h) (parents_cons (t64 v h) (parents_cons (t147 v h) (parents_cons (t144 v h) (parents_cons (t154 v h) (parents_cons (t37 v h) (parents_nil v))))))))))
theorem t217 : Sat v c217 := rupSound (a:=c217) (hs:=[c64,c144,c37]) (by decide +kernel) (parents_cons (t64 v h) (parents_cons (t144 v h) (parents_cons (t37 v h) (parents_nil v))))
theorem t218 : Sat v c218 := rupSound (a:=c218) (hs:=[c171,c83,c92]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t83 v h) (parents_cons (t92 v h) (parents_nil v))))
theorem t219 : Sat v c219 := rupSound (a:=c219) (hs:=[c174,c98,c95]) (by decide +kernel) (parents_cons (t174 v h) (parents_cons (t98 v h) (parents_cons (t95 v h) (parents_nil v))))
theorem t220 : Sat v c220 := rupSound (a:=c220) (hs:=[c54,c37,c218,c142,c65]) (by decide +kernel) (parents_cons (t54 v h) (parents_cons (t37 v h) (parents_cons (t218 v h) (parents_cons (t142 v h) (parents_cons (t65 v h) (parents_nil v))))))
theorem t221 : Sat v c221 := rupSound (a:=c221) (hs:=[c216,c54,c12,c26,c8,c147,c217,c219,c220,c4,c44,c117]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t54 v h) (parents_cons (t12 v h) (parents_cons (t26 v h) (parents_cons (t8 v h) (parents_cons (t147 v h) (parents_cons (t217 v h) (parents_cons (t219 v h) (parents_cons (t220 v h) (parents_cons (t4 v h) (parents_cons (t44 v h) (parents_cons (t117 v h) (parents_nil v)))))))))))))
theorem t222 : Sat v c222 := rupSound (a:=c222) (hs:=[c214,c216,c166,c54,c221,c15,c18,c142,c37]) (by decide +kernel) (parents_cons (t214 v h) (parents_cons (t216 v h) (parents_cons (t166 v h) (parents_cons (t54 v h) (parents_cons (t221 v h) (parents_cons (t15 v h) (parents_cons (t18 v h) (parents_cons (t142 v h) (parents_cons (t37 v h) (parents_nil v))))))))))
theorem t226 : Sat v c226 := rupSound (a:=c226) (hs:=[c63,c5,c57,c42]) (by decide +kernel) (parents_cons (t63 v h) (parents_cons (t5 v h) (parents_cons (t57 v h) (parents_cons (t42 v h) (parents_nil v)))))
theorem t228 : Sat v c228 := rupSound (a:=c228) (hs:=[c8,c56,c11]) (by decide +kernel) (parents_cons (t8 v h) (parents_cons (t56 v h) (parents_cons (t11 v h) (parents_nil v))))
theorem t231 : Sat v c231 := rupSound (a:=c231) (hs:=[c54,c63,c142,c52,c57,c123,c42]) (by decide +kernel) (parents_cons (t54 v h) (parents_cons (t63 v h) (parents_cons (t142 v h) (parents_cons (t52 v h) (parents_cons (t57 v h) (parents_cons (t123 v h) (parents_cons (t42 v h) (parents_nil v))))))))
theorem t235 : Sat v c235 := rupSound (a:=c235) (hs:=[c191,c201]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t201 v h) (parents_nil v)))
theorem t237 : Sat v c237 := rupSound (a:=c237) (hs:=[c173,c190]) (by decide +kernel) (parents_cons (t173 v h) (parents_cons (t190 v h) (parents_nil v)))
theorem t238 : Sat v c238 := rupSound (a:=c238) (hs:=[c25,c170,c27,c78,c75]) (by decide +kernel) (parents_cons (t25 v h) (parents_cons (t170 v h) (parents_cons (t27 v h) (parents_cons (t78 v h) (parents_cons (t75 v h) (parents_nil v))))))
theorem t239 : Sat v c239 := rupSound (a:=c239) (hs:=[c222,c206,c235,c10,c25,c16,c8,c56,c237,c238,c4,c117,c72,c160,c65]) (by decide +kernel) (parents_cons (t222 v h) (parents_cons (t206 v h) (parents_cons (t235 v h) (parents_cons (t10 v h) (parents_cons (t25 v h) (parents_cons (t16 v h) (parents_cons (t8 v h) (parents_cons (t56 v h) (parents_cons (t237 v h) (parents_cons (t238 v h) (parents_cons (t4 v h) (parents_cons (t117 v h) (parents_cons (t72 v h) (parents_cons (t160 v h) (parents_cons (t65 v h) (parents_nil v))))))))))))))))
theorem t240 : Sat v c240 := rupSound (a:=c240) (hs:=[c54,c1,c37,c140,c18,c65]) (by decide +kernel) (parents_cons (t54 v h) (parents_cons (t1 v h) (parents_cons (t37 v h) (parents_cons (t140 v h) (parents_cons (t18 v h) (parents_cons (t65 v h) (parents_nil v)))))))
theorem t241 : Sat v c241 := rupSound (a:=c241) (hs:=[c222,c239,c166,c212,c12,c240,c52,c40,c64,c117,c55,c197,c219]) (by decide +kernel) (parents_cons (t222 v h) (parents_cons (t239 v h) (parents_cons (t166 v h) (parents_cons (t212 v h) (parents_cons (t12 v h) (parents_cons (t240 v h) (parents_cons (t52 v h) (parents_cons (t40 v h) (parents_cons (t64 v h) (parents_cons (t117 v h) (parents_cons (t55 v h) (parents_cons (t197 v h) (parents_cons (t219 v h) (parents_nil v))))))))))))))
theorem t242 : Sat v c242 := rupSound (a:=c242) (hs:=[c241,c166,c54,c231,c240,c6,c52,c123]) (by decide +kernel) (parents_cons (t241 v h) (parents_cons (t166 v h) (parents_cons (t54 v h) (parents_cons (t231 v h) (parents_cons (t240 v h) (parents_cons (t6 v h) (parents_cons (t52 v h) (parents_cons (t123 v h) (parents_nil v)))))))))
theorem t243 : Sat v c243 := rupSound (a:=c243) (hs:=[c242,c241,c52,c43,c18,c38,c65,c123,c228,c15,c25,c70]) (by decide +kernel) (parents_cons (t242 v h) (parents_cons (t241 v h) (parents_cons (t52 v h) (parents_cons (t43 v h) (parents_cons (t18 v h) (parents_cons (t38 v h) (parents_cons (t65 v h) (parents_cons (t123 v h) (parents_cons (t228 v h) (parents_cons (t15 v h) (parents_cons (t25 v h) (parents_cons (t70 v h) (parents_nil v)))))))))))))
theorem t244 : Sat v c244 := rupSound (a:=c244) (hs:=[c242,c241,c243,c39,c228,c19,c115,c24]) (by decide +kernel) (parents_cons (t242 v h) (parents_cons (t241 v h) (parents_cons (t243 v h) (parents_cons (t39 v h) (parents_cons (t228 v h) (parents_cons (t19 v h) (parents_cons (t115 v h) (parents_cons (t24 v h) (parents_nil v)))))))))
theorem t245 : Sat v c245 := rupSound (a:=c245) (hs:=[c39,c52,c43,c123,c38]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t52 v h) (parents_cons (t43 v h) (parents_cons (t123 v h) (parents_cons (t38 v h) (parents_nil v))))))
theorem t246 : Sat v c246 := rupSound (a:=c246) (hs:=[c241,c242,c245,c244,c156]) (by decide +kernel) (parents_cons (t241 v h) (parents_cons (t242 v h) (parents_cons (t245 v h) (parents_cons (t244 v h) (parents_cons (t156 v h) (parents_nil v))))))
theorem t247 : Sat v c247 := rupSound (a:=c247) (hs:=[c241,c242,c246,c63,c226,c52,c18,c43]) (by decide +kernel) (parents_cons (t241 v h) (parents_cons (t242 v h) (parents_cons (t246 v h) (parents_cons (t63 v h) (parents_cons (t226 v h) (parents_cons (t52 v h) (parents_cons (t18 v h) (parents_cons (t43 v h) (parents_nil v)))))))))
theorem t248 : Sat v c248 := rupSound (a:=c248) (hs:=[c2,c68,c139]) (by decide +kernel) (parents_cons (t2 v h) (parents_cons (t68 v h) (parents_cons (t139 v h) (parents_nil v))))
theorem t249 : Sat v c249 := rupSound (a:=c249) (hs:=[c18,c57,c86,c110,c107]) (by decide +kernel) (parents_cons (t18 v h) (parents_cons (t57 v h) (parents_cons (t86 v h) (parents_cons (t110 v h) (parents_cons (t107 v h) (parents_nil v))))))
theorem t250 : Sat v c250 := rupSound (a:=c250) (hs:=[c247,c18,c248,c65,c249,c173,c99,c182]) (by decide +kernel) (parents_cons (t247 v h) (parents_cons (t18 v h) (parents_cons (t248 v h) (parents_cons (t65 v h) (parents_cons (t249 v h) (parents_cons (t173 v h) (parents_cons (t99 v h) (parents_cons (t182 v h) (parents_nil v)))))))))
theorem t251 : Sat v c251 := rupSound (a:=c251) (hs:=[c5,c63,c250,c43,c127,c152,c126,c57]) (by decide +kernel) (parents_cons (t5 v h) (parents_cons (t63 v h) (parents_cons (t250 v h) (parents_cons (t43 v h) (parents_cons (t127 v h) (parents_cons (t152 v h) (parents_cons (t126 v h) (parents_cons (t57 v h) (parents_nil v)))))))))
theorem t252 : Sat v c252 := rupSound (a:=c252) (hs:=[c247,c5,c251,c14,c139,c72,c43,c18,c250,c141]) (by decide +kernel) (parents_cons (t247 v h) (parents_cons (t5 v h) (parents_cons (t251 v h) (parents_cons (t14 v h) (parents_cons (t139 v h) (parents_cons (t72 v h) (parents_cons (t43 v h) (parents_cons (t18 v h) (parents_cons (t250 v h) (parents_cons (t141 v h) (parents_nil v)))))))))))
theorem t253 : Sat v c253 := rupSound (a:=c253) (hs:=[c26,c4,c89]) (by decide +kernel) (parents_cons (t26 v h) (parents_cons (t4 v h) (parents_cons (t89 v h) (parents_nil v))))
theorem t254 : Sat v c254 := rupSound (a:=c254) (hs:=[c252,c166,c18,c249,c65,c171,c99,c92,c182,c253,c19,c15,c104]) (by decide +kernel) (parents_cons (t252 v h) (parents_cons (t166 v h) (parents_cons (t18 v h) (parents_cons (t249 v h) (parents_cons (t65 v h) (parents_cons (t171 v h) (parents_cons (t99 v h) (parents_cons (t92 v h) (parents_cons (t182 v h) (parents_cons (t253 v h) (parents_cons (t19 v h) (parents_cons (t15 v h) (parents_cons (t104 v h) (parents_nil v))))))))))))))
theorem t255 : Sat v c255 := rupSound (a:=c255) (hs:=[c55,c7,c12]) (by decide +kernel) (parents_cons (t55 v h) (parents_cons (t7 v h) (parents_cons (t12 v h) (parents_nil v))))
theorem t256 : Sat v c256 := rupSound (a:=c256) (hs:=[c174,c95,c94,c255,c26,c219,c9]) (by decide +kernel) (parents_cons (t174 v h) (parents_cons (t95 v h) (parents_cons (t94 v h) (parents_cons (t255 v h) (parents_cons (t26 v h) (parents_cons (t219 v h) (parents_cons (t9 v h) (parents_nil v))))))))
theorem t257 : Sat v c257 := rupSound (a:=c257) (hs:=[c154,c150,c37]) (by decide +kernel) (parents_cons (t154 v h) (parents_cons (t150 v h) (parents_cons (t37 v h) (parents_nil v))))
theorem t258 : Sat v c258 := rupSound (a:=c258) (hs:=[c63,c127,c126]) (by decide +kernel) (parents_cons (t63 v h) (parents_cons (t127 v h) (parents_cons (t126 v h) (parents_nil v))))
theorem t259 : Sat v c259 := rupSound (a:=c259) (hs:=[c255,c26,c16,c147]) (by decide +kernel) (parents_cons (t255 v h) (parents_cons (t26 v h) (parents_cons (t16 v h) (parents_cons (t147 v h) (parents_nil v)))))
theorem t260 : Sat v c260 := rupSound (a:=c260) (hs:=[c252,c166,c254,c256,c218,c65,c258,c257,c259,c14,c40,c1]) (by decide +kernel) (parents_cons (t252 v h) (parents_cons (t166 v h) (parents_cons (t254 v h) (parents_cons (t256 v h) (parents_cons (t218 v h) (parents_cons (t65 v h) (parents_cons (t258 v h) (parents_cons (t257 v h) (parents_cons (t259 v h) (parents_cons (t14 v h) (parents_cons (t40 v h) (parents_cons (t1 v h) (parents_nil v)))))))))))))
theorem t261 : Sat v c261 := rupSound (a:=c261) (hs:=[c260,c247,c64,c41,c1,c14]) (by decide +kernel) (parents_cons (t260 v h) (parents_cons (t247 v h) (parents_cons (t64 v h) (parents_cons (t41 v h) (parents_cons (t1 v h) (parents_cons (t14 v h) (parents_nil v)))))))
theorem t262 : Sat v c262 := rupSound (a:=c262) (hs:=[c261,c260,c247,c41,c6,c228,c19,c115,c24]) (by decide +kernel) (parents_cons (t261 v h) (parents_cons (t260 v h) (parents_cons (t247 v h) (parents_cons (t41 v h) (parents_cons (t6 v h) (parents_cons (t228 v h) (parents_cons (t19 v h) (parents_cons (t115 v h) (parents_cons (t24 v h) (parents_nil v))))))))))
theorem t263 : Sat v c263 := rupSound (a:=c263) (hs:=[c6,c228,c43,c19,c3,c48]) (by decide +kernel) (parents_cons (t6 v h) (parents_cons (t228 v h) (parents_cons (t43 v h) (parents_cons (t19 v h) (parents_cons (t3 v h) (parents_cons (t48 v h) (parents_nil v)))))))
theorem t264 : Sat v c264 := rupSound (a:=c264) (hs:=[c25,c7,c10]) (by decide +kernel) (parents_cons (t25 v h) (parents_cons (t7 v h) (parents_cons (t10 v h) (parents_nil v))))
theorem t265 : Sat v c265 := rupSound (a:=c265) (hs:=[c260,c65,c58,c261,c262,c126,c263,c123,c46,c264,c16,c56,c147,c11,c10]) (by decide +kernel) (parents_cons (t260 v h) (parents_cons (t65 v h) (parents_cons (t58 v h) (parents_cons (t261 v h) (parents_cons (t262 v h) (parents_cons (t126 v h) (parents_cons (t263 v h) (parents_cons (t123 v h) (parents_cons (t46 v h) (parents_cons (t264 v h) (parents_cons (t16 v h) (parents_cons (t56 v h) (parents_cons (t147 v h) (parents_cons (t11 v h) (parents_cons (t10 v h) (parents_nil v))))))))))))))))
theorem t266 : Sat v c266 := rupSound (a:=c266) (hs:=[c260,c247,c265,c156,c166,c139,c2,c41,c141,c58]) (by decide +kernel) (parents_cons (t260 v h) (parents_cons (t247 v h) (parents_cons (t265 v h) (parents_cons (t156 v h) (parents_cons (t166 v h) (parents_cons (t139 v h) (parents_cons (t2 v h) (parents_cons (t41 v h) (parents_cons (t141 v h) (parents_cons (t58 v h) (parents_nil v)))))))))))
theorem t267 : Sat v c267 := rupSound (a:=c267) (hs:=[c1,c37,c130]) (by decide +kernel) (parents_cons (t1 v h) (parents_cons (t37 v h) (parents_cons (t130 v h) (parents_nil v))))
theorem t268 : Sat v c268 := rupSound (a:=c268) (hs:=[c64,c123,c56,c122,c117]) (by decide +kernel) (parents_cons (t64 v h) (parents_cons (t123 v h) (parents_cons (t56 v h) (parents_cons (t122 v h) (parents_cons (t117 v h) (parents_nil v))))))
theorem t269 : Sat v c269 := rupSound (a:=c269) (hs:=[c135,c133,c22]) (by decide +kernel) (parents_cons (t135 v h) (parents_cons (t133 v h) (parents_cons (t22 v h) (parents_nil v))))
theorem t270 : Sat v c270 := rupSound (a:=c270) (hs:=[c260,c266,c72,c43,c166,c6,c162,c267,c268,c19,c7,c269,c60,c33,c164,c62,c35]) (by decide +kernel) (parents_cons (t260 v h) (parents_cons (t266 v h) (parents_cons (t72 v h) (parents_cons (t43 v h) (parents_cons (t166 v h) (parents_cons (t6 v h) (parents_cons (t162 v h) (parents_cons (t267 v h) (parents_cons (t268 v h) (parents_cons (t19 v h) (parents_cons (t7 v h) (parents_cons (t269 v h) (parents_cons (t60 v h) (parents_cons (t33 v h) (parents_cons (t164 v h) (parents_cons (t62 v h) (parents_cons (t35 v h) (parents_nil v))))))))))))))))))
theorem t271 : Sat v c271 := rupSound (a:=c271) (hs:=[c260,c270,c144,c18,c65,c261,c262,c72,c38,c123,c6,c228,c25,c15,c70]) (by decide +kernel) (parents_cons (t260 v h) (parents_cons (t270 v h) (parents_cons (t144 v h) (parents_cons (t18 v h) (parents_cons (t65 v h) (parents_cons (t261 v h) (parents_cons (t262 v h) (parents_cons (t72 v h) (parents_cons (t38 v h) (parents_cons (t123 v h) (parents_cons (t6 v h) (parents_cons (t228 v h) (parents_cons (t25 v h) (parents_cons (t15 v h) (parents_cons (t70 v h) (parents_nil v))))))))))))))))
theorem t272 : Sat v c272 := rupSound (a:=c272) (hs:=[c247,c260,c270,c144,c271,c156,c166,c248,c41]) (by decide +kernel) (parents_cons (t247 v h) (parents_cons (t260 v h) (parents_cons (t270 v h) (parents_cons (t144 v h) (parents_cons (t271 v h) (parents_cons (t156 v h) (parents_cons (t166 v h) (parents_cons (t248 v h) (parents_cons (t41 v h) (parents_nil v))))))))))
theorem t273 : Sat v c273 := rupSound (a:=c273) (hs:=[c166,c156,c264,c56,c160,c4,c117]) (by decide +kernel) (parents_cons (t166 v h) (parents_cons (t156 v h) (parents_cons (t264 v h) (parents_cons (t56 v h) (parents_cons (t160 v h) (parents_cons (t4 v h) (parents_cons (t117 v h) (parents_nil v))))))))
theorem t274 : Sat v c274 := rupSound (a:=c274) (hs:=[c166,c272,c156,c264,c158,c273,c17,c58,c16,c147]) (by decide +kernel) (parents_cons (t166 v h) (parents_cons (t272 v h) (parents_cons (t156 v h) (parents_cons (t264 v h) (parents_cons (t158 v h) (parents_cons (t273 v h) (parents_cons (t17 v h) (parents_cons (t58 v h) (parents_cons (t16 v h) (parents_cons (t147 v h) (parents_nil v)))))))))))
theorem t275 : Sat v c275 := rupSound (a:=c275) (hs:=[c166,c274,c5,c158,c8,c9]) (by decide +kernel) (parents_cons (t166 v h) (parents_cons (t274 v h) (parents_cons (t5 v h) (parents_cons (t158 v h) (parents_cons (t8 v h) (parents_cons (t9 v h) (parents_nil v)))))))
theorem t276 : Sat v c276 := rupSound (a:=c276) (hs:=[c43,c3,c118]) (by decide +kernel) (parents_cons (t43 v h) (parents_cons (t3 v h) (parents_cons (t118 v h) (parents_nil v))))
theorem t277 : Sat v c277 := rupSound (a:=c277) (hs:=[c42,c38,c53]) (by decide +kernel) (parents_cons (t42 v h) (parents_cons (t38 v h) (parents_cons (t53 v h) (parents_nil v))))
theorem t278 : Sat v c278 := rupSound (a:=c278) (hs:=[c272,c166,c274,c5,c275,c55,c276,c160,c45,c66,c29,c14,c132,c129]) (by decide +kernel) (parents_cons (t272 v h) (parents_cons (t166 v h) (parents_cons (t274 v h) (parents_cons (t5 v h) (parents_cons (t275 v h) (parents_cons (t55 v h) (parents_cons (t276 v h) (parents_cons (t160 v h) (parents_cons (t45 v h) (parents_cons (t66 v h) (parents_cons (t29 v h) (parents_cons (t14 v h) (parents_cons (t132 v h) (parents_cons (t129 v h) (parents_nil v)))))))))))))))
theorem t279 : Sat v c279 := rupSound (a:=c279) (hs:=[c272,c166,c274,c5,c275,c55,c276,c278,c63,c38,c277,c153]) (by decide +kernel) (parents_cons (t272 v h) (parents_cons (t166 v h) (parents_cons (t274 v h) (parents_cons (t5 v h) (parents_cons (t275 v h) (parents_cons (t55 v h) (parents_cons (t276 v h) (parents_cons (t278 v h) (parents_cons (t63 v h) (parents_cons (t38 v h) (parents_cons (t277 v h) (parents_cons (t153 v h) (parents_nil v)))))))))))))
theorem t280 : Sat v c280 := rupSound (a:=c280) (hs:=[c53,c153,c42]) (by decide +kernel) (parents_cons (t53 v h) (parents_cons (t153 v h) (parents_cons (t42 v h) (parents_nil v))))
theorem t281 : Sat v c281 := rupSound (a:=c281) (hs:=[c100,c110,c107]) (by decide +kernel) (parents_cons (t100 v h) (parents_cons (t110 v h) (parents_cons (t107 v h) (parents_nil v))))
theorem t282 : Sat v c282 := rupSound (a:=c282) (hs:=[c279,c272,c8,c9,c26,c213,c63,c280,c38,c17,c143,c67,c281,c173,c85,c182]) (by decide +kernel) (parents_cons (t279 v h) (parents_cons (t272 v h) (parents_cons (t8 v h) (parents_cons (t9 v h) (parents_cons (t26 v h) (parents_cons (t213 v h) (parents_cons (t63 v h) (parents_cons (t280 v h) (parents_cons (t38 v h) (parents_cons (t17 v h) (parents_cons (t143 v h) (parents_cons (t67 v h) (parents_cons (t281 v h) (parents_cons (t173 v h) (parents_cons (t85 v h) (parents_cons (t182 v h) (parents_nil v)))))))))))))))))
theorem t283 : Sat v c283 := rupSound (a:=c283) (hs:=[c279,c282,c55,c19,c24]) (by decide +kernel) (parents_cons (t279 v h) (parents_cons (t282 v h) (parents_cons (t55 v h) (parents_cons (t19 v h) (parents_cons (t24 v h) (parents_nil v))))))
theorem t284 : Sat v c284 := rupSound (a:=c284) (hs:=[c279,c272,c17,c67,c162]) (by decide +kernel) (parents_cons (t279 v h) (parents_cons (t272 v h) (parents_cons (t17 v h) (parents_cons (t67 v h) (parents_cons (t162 v h) (parents_nil v))))))
theorem t285 : Sat v c285 := rupSound (a:=c285) (hs:=[c283,c5,c255,c26,c9,c12,c284,c4,c44,c117]) (by decide +kernel) (parents_cons (t283 v h) (parents_cons (t5 v h) (parents_cons (t255 v h) (parents_cons (t26 v h) (parents_cons (t9 v h) (parents_cons (t12 v h) (parents_cons (t284 v h) (parents_cons (t4 v h) (parents_cons (t44 v h) (parents_cons (t117 v h) (parents_nil v)))))))))))
theorem t286 : Sat v c286 := rupSound (a:=c286) (hs:=[c56,c4,c117]) (by decide +kernel) (parents_cons (t56 v h) (parents_cons (t4 v h) (parents_cons (t117 v h) (parents_nil v))))
theorem t287 : Sat v c287 := rupSound (a:=c287) (hs:=[c171,c99,c104]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t99 v h) (parents_cons (t104 v h) (parents_nil v))))
theorem t288 : Sat v c288 := rupSound (a:=c288) (hs:=[c285,c279,c272,c44,c151,c58,c286,c19,c7,c15,c269,c287,c174,c82,c105,c73,c80]) (by decide +kernel) (parents_cons (t285 v h) (parents_cons (t279 v h) (parents_cons (t272 v h) (parents_cons (t44 v h) (parents_cons (t151 v h) (parents_cons (t58 v h) (parents_cons (t286 v h) (parents_cons (t19 v h) (parents_cons (t7 v h) (parents_cons (t15 v h) (parents_cons (t269 v h) (parents_cons (t287 v h) (parents_cons (t174 v h) (parents_cons (t82 v h) (parents_cons (t105 v h) (parents_cons (t73 v h) (parents_cons (t80 v h) (parents_nil v))))))))))))))))))
theorem t289 : Sat v c289 := rupSound (a:=c289) (hs:=[c288,c285,c272,c125,c39,c128]) (by decide +kernel) (parents_cons (t288 v h) (parents_cons (t285 v h) (parents_cons (t272 v h) (parents_cons (t125 v h) (parents_cons (t39 v h) (parents_cons (t128 v h) (parents_nil v)))))))
theorem t290 : Sat v c290 := rupSound (a:=c290) (hs:=[c64,c38,c131]) (by decide +kernel) (parents_cons (t64 v h) (parents_cons (t38 v h) (parents_cons (t131 v h) (parents_nil v))))
theorem t291 : Sat v c291 := rupSound (a:=c291) (hs:=[c285,c288,c264,c56,c4,c11,c10,c290,c289,c58,c16,c147]) (by decide +kernel) (parents_cons (t285 v h) (parents_cons (t288 v h) (parents_cons (t264 v h) (parents_cons (t56 v h) (parents_cons (t4 v h) (parents_cons (t11 v h) (parents_cons (t10 v h) (parents_cons (t290 v h) (parents_cons (t289 v h) (parents_cons (t58 v h) (parents_cons (t16 v h) (parents_cons (t147 v h) (parents_nil v)))))))))))))
theorem t292 : Sat v c292 := rupSound (a:=c292) (hs:=[c285,c272,c291,c17,c284,c58,c264,c56,c16,c11,c147,c10]) (by decide +kernel) (parents_cons (t285 v h) (parents_cons (t272 v h) (parents_cons (t291 v h) (parents_cons (t17 v h) (parents_cons (t284 v h) (parents_cons (t58 v h) (parents_cons (t264 v h) (parents_cons (t56 v h) (parents_cons (t16 v h) (parents_cons (t11 v h) (parents_cons (t147 v h) (parents_cons (t10 v h) (parents_nil v)))))))))))))
theorem t293 : Sat v c293 := rupSound (a:=c293) (hs:=[c279,c285,c292,c6,c228,c19,c25,c24,c10,c11]) (by decide +kernel) (parents_cons (t279 v h) (parents_cons (t285 v h) (parents_cons (t292 v h) (parents_cons (t6 v h) (parents_cons (t228 v h) (parents_cons (t19 v h) (parents_cons (t25 v h) (parents_cons (t24 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_nil v)))))))))))
theorem t294 : Sat v c294 := rupSound (a:=c294) (hs:=[c172,c84,c91]) (by decide +kernel) (parents_cons (t172 v h) (parents_cons (t84 v h) (parents_cons (t91 v h) (parents_nil v))))
theorem t295 : Sat v c295 := rupSound (a:=c295) (hs:=[c293,c6,c228,c165,c25,c66,c10,c11,c276,c18,c294,c173,c97,c96]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t6 v h) (parents_cons (t228 v h) (parents_cons (t165 v h) (parents_cons (t25 v h) (parents_cons (t66 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t276 v h) (parents_cons (t18 v h) (parents_cons (t294 v h) (parents_cons (t173 v h) (parents_cons (t97 v h) (parents_cons (t96 v h) (parents_nil v)))))))))))))))
theorem t296 : Sat v c296 := rupSound (a:=c296) (hs:=[c293,c165,c264,c56,c20,c23]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t165 v h) (parents_cons (t264 v h) (parents_cons (t56 v h) (parents_cons (t20 v h) (parents_cons (t23 v h) (parents_nil v)))))))
theorem t298 : Sat v c298 := rupSound (a:=c298) (hs:=[c293,c56,c20,c23]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t56 v h) (parents_cons (t20 v h) (parents_cons (t23 v h) (parents_nil v)))))
theorem t299 : Sat v c299 := rupSound (a:=c299) (hs:=[c293,c190,c109,c181,c108]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t190 v h) (parents_cons (t109 v h) (parents_cons (t181 v h) (parents_cons (t108 v h) (parents_nil v))))))
theorem t300 : Sat v c300 := rupSound (a:=c300) (hs:=[c293,c295,c296,c58,c66,c298,c7,c299,c174,c100,c181]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t295 v h) (parents_cons (t296 v h) (parents_cons (t58 v h) (parents_cons (t66 v h) (parents_cons (t298 v h) (parents_cons (t7 v h) (parents_cons (t299 v h) (parents_cons (t174 v h) (parents_cons (t100 v h) (parents_cons (t181 v h) (parents_nil v))))))))))))
theorem t301 : Sat v c301 := rupSound (a:=c301) (hs:=[c293,c300,c295,c157,c7,c10]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t300 v h) (parents_cons (t295 v h) (parents_cons (t157 v h) (parents_cons (t7 v h) (parents_cons (t10 v h) (parents_nil v)))))))
theorem t302 : Sat v c302 := rupSound (a:=c302) (hs:=[c58,c295,c296,c301,c26,c16,c147]) (by decide +kernel) (parents_cons (t58 v h) (parents_cons (t295 v h) (parents_cons (t296 v h) (parents_cons (t301 v h) (parents_cons (t26 v h) (parents_cons (t16 v h) (parents_cons (t147 v h) (parents_nil v))))))))
theorem t303 : Sat v c303 := rupSound (a:=c303) (hs:=[c293,c302,c298,c65,c56,c296,c17,c159,c267,c30,c64,c131,c13,c130]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t302 v h) (parents_cons (t298 v h) (parents_cons (t65 v h) (parents_cons (t56 v h) (parents_cons (t296 v h) (parents_cons (t17 v h) (parents_cons (t159 v h) (parents_cons (t267 v h) (parents_cons (t30 v h) (parents_cons (t64 v h) (parents_cons (t131 v h) (parents_cons (t13 v h) (parents_cons (t130 v h) (parents_nil v)))))))))))))))
theorem t304 : Sat v c304 := rupSound (a:=c304) (hs:=[c296,c303,c44,c286]) (by decide +kernel) (parents_cons (t296 v h) (parents_cons (t303 v h) (parents_cons (t44 v h) (parents_cons (t286 v h) (parents_nil v)))))
theorem t305 : Sat v c305 := rupSound (a:=c305) (hs:=[c296,c44,c64,c38,c123]) (by decide +kernel) (parents_cons (t296 v h) (parents_cons (t44 v h) (parents_cons (t64 v h) (parents_cons (t38 v h) (parents_cons (t123 v h) (parents_nil v))))))
theorem t306 : Sat v c306 := rupSound (a:=c306) (hs:=[c293,c304,c7,c10,c157,c296,c12,c302,c305,c115,c128,c125,c68,c144,c299,c174,c86,c181]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t304 v h) (parents_cons (t7 v h) (parents_cons (t10 v h) (parents_cons (t157 v h) (parents_cons (t296 v h) (parents_cons (t12 v h) (parents_cons (t302 v h) (parents_cons (t305 v h) (parents_cons (t115 v h) (parents_cons (t128 v h) (parents_cons (t125 v h) (parents_cons (t68 v h) (parents_cons (t144 v h) (parents_cons (t299 v h) (parents_cons (t174 v h) (parents_cons (t86 v h) (parents_cons (t181 v h) (parents_nil v)))))))))))))))))))
theorem t307 : Sat v c307 := rupSound (a:=c307) (hs:=[c7,c12,c37,c115,c54,c154,c41]) (by decide +kernel) (parents_cons (t7 v h) (parents_cons (t12 v h) (parents_cons (t37 v h) (parents_cons (t115 v h) (parents_cons (t54 v h) (parents_cons (t154 v h) (parents_cons (t41 v h) (parents_nil v))))))))
theorem t308 : Sat v c308 := rupSound (a:=c308) (hs:=[c293,c302,c296,c304,c7,c10,c157,c306,c17,c307,c64,c2,c13]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t302 v h) (parents_cons (t296 v h) (parents_cons (t304 v h) (parents_cons (t7 v h) (parents_cons (t10 v h) (parents_cons (t157 v h) (parents_cons (t306 v h) (parents_cons (t17 v h) (parents_cons (t307 v h) (parents_cons (t64 v h) (parents_cons (t2 v h) (parents_cons (t13 v h) (parents_nil v))))))))))))))
theorem t309 : Sat v c309 := rupSound (a:=c309) (hs:=[c293,c302,c308,c6,c228,c165,c161,c25,c15,c10,c148,c11,c276,c112,c68,c203,c149,c153,c38]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t302 v h) (parents_cons (t308 v h) (parents_cons (t6 v h) (parents_cons (t228 v h) (parents_cons (t165 v h) (parents_cons (t161 v h) (parents_cons (t25 v h) (parents_cons (t15 v h) (parents_cons (t10 v h) (parents_cons (t148 v h) (parents_cons (t11 v h) (parents_cons (t276 v h) (parents_cons (t112 v h) (parents_cons (t68 v h) (parents_cons (t203 v h) (parents_cons (t149 v h) (parents_cons (t153 v h) (parents_cons (t38 v h) (parents_nil v))))))))))))))))))))
theorem t310 : Sat v c310 := rupSound (a:=c310) (hs:=[c293,c38,c165,c280,c18,c68,c161]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t38 v h) (parents_cons (t165 v h) (parents_cons (t280 v h) (parents_cons (t18 v h) (parents_cons (t68 v h) (parents_cons (t161 v h) (parents_nil v))))))))
theorem t311 : Sat v c311 := rupSound (a:=c311) (hs:=[c309,c57,c15,c148]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t57 v h) (parents_cons (t15 v h) (parents_cons (t148 v h) (parents_nil v)))))
theorem t312 : Sat v c312 := rupSound (a:=c312) (hs:=[c309,c256,c55,c12,c9,c28,c311,c142,c77,c169,c76]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t256 v h) (parents_cons (t55 v h) (parents_cons (t12 v h) (parents_cons (t9 v h) (parents_cons (t28 v h) (parents_cons (t311 v h) (parents_cons (t142 v h) (parents_cons (t77 v h) (parents_cons (t169 v h) (parents_cons (t76 v h) (parents_nil v))))))))))))
theorem t313 : Sat v c313 := rupSound (a:=c313) (hs:=[c309,c312,c8,c26,c9]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t312 v h) (parents_cons (t8 v h) (parents_cons (t26 v h) (parents_cons (t9 v h) (parents_nil v))))))
theorem t314 : Sat v c314 := rupSound (a:=c314) (hs:=[c8,c116,c11]) (by decide +kernel) (parents_cons (t8 v h) (parents_cons (t116 v h) (parents_cons (t11 v h) (parents_nil v))))
theorem t315 : Sat v c315 := rupSound (a:=c315) (hs:=[c293,c38,c313,c165,c310,c2,c314,c25,c311,c18,c66,c129]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t38 v h) (parents_cons (t313 v h) (parents_cons (t165 v h) (parents_cons (t310 v h) (parents_cons (t2 v h) (parents_cons (t314 v h) (parents_cons (t25 v h) (parents_cons (t311 v h) (parents_cons (t18 v h) (parents_cons (t66 v h) (parents_cons (t129 v h) (parents_nil v)))))))))))))
theorem t316 : Sat v c316 := rupSound (a:=c316) (hs:=[c309,c55,c63,c118,c124,c121]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t55 v h) (parents_cons (t63 v h) (parents_cons (t118 v h) (parents_cons (t124 v h) (parents_cons (t121 v h) (parents_nil v)))))))
theorem t317 : Sat v c317 := rupSound (a:=c317) (hs:=[c309,c293,c55,c63,c125,c66,c165,c209,c12]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t293 v h) (parents_cons (t55 v h) (parents_cons (t63 v h) (parents_cons (t125 v h) (parents_cons (t66 v h) (parents_cons (t165 v h) (parents_cons (t209 v h) (parents_cons (t12 v h) (parents_nil v))))))))))
theorem t318 : Sat v c318 := rupSound (a:=c318) (hs:=[c293,c309,c316,c55,c63,c71,c51,c317,c132,c29,c12,c140,c9,c1,c311,c66]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t309 v h) (parents_cons (t316 v h) (parents_cons (t55 v h) (parents_cons (t63 v h) (parents_cons (t71 v h) (parents_cons (t51 v h) (parents_cons (t317 v h) (parents_cons (t132 v h) (parents_cons (t29 v h) (parents_cons (t12 v h) (parents_cons (t140 v h) (parents_cons (t9 v h) (parents_cons (t1 v h) (parents_cons (t311 v h) (parents_cons (t66 v h) (parents_nil v)))))))))))))))))
theorem t319 : Sat v c319 := rupSound (a:=c319) (hs:=[c309,c315,c55,c318,c18,c311,c9,c25,c12]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t315 v h) (parents_cons (t55 v h) (parents_cons (t318 v h) (parents_cons (t18 v h) (parents_cons (t311 v h) (parents_cons (t9 v h) (parents_cons (t25 v h) (parents_cons (t12 v h) (parents_nil v))))))))))
theorem t320 : Sat v c320 := rupSound (a:=c320) (hs:=[c293,c309,c319,c4,c8,c9,c26,c165,c20,c47,c18,c152,c57]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t309 v h) (parents_cons (t319 v h) (parents_cons (t4 v h) (parents_cons (t8 v h) (parents_cons (t9 v h) (parents_cons (t26 v h) (parents_cons (t165 v h) (parents_cons (t20 v h) (parents_cons (t47 v h) (parents_cons (t18 v h) (parents_cons (t152 v h) (parents_cons (t57 v h) (parents_nil v))))))))))))))
theorem t321 : Sat v c321 := rupSound (a:=c321) (hs:=[c309,c293,c319,c4,c8,c9,c26,c165,c20,c47,c136,c134,c21]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t293 v h) (parents_cons (t319 v h) (parents_cons (t4 v h) (parents_cons (t8 v h) (parents_cons (t9 v h) (parents_cons (t26 v h) (parents_cons (t165 v h) (parents_cons (t20 v h) (parents_cons (t47 v h) (parents_cons (t136 v h) (parents_cons (t134 v h) (parents_cons (t21 v h) (parents_nil v))))))))))))))
theorem t322 : Sat v c322 := rupSound (a:=c322) (hs:=[c309,c293,c315,c63,c319,c8,c4,c9,c26,c165,c20,c47,c124,c320,c125,c16,c66,c294,c173,c321,c81,c59,c74,c34,c79,c163,c178]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t293 v h) (parents_cons (t315 v h) (parents_cons (t63 v h) (parents_cons (t319 v h) (parents_cons (t8 v h) (parents_cons (t4 v h) (parents_cons (t9 v h) (parents_cons (t26 v h) (parents_cons (t165 v h) (parents_cons (t20 v h) (parents_cons (t47 v h) (parents_cons (t124 v h) (parents_cons (t320 v h) (parents_cons (t125 v h) (parents_cons (t16 v h) (parents_cons (t66 v h) (parents_cons (t294 v h) (parents_cons (t173 v h) (parents_cons (t321 v h) (parents_cons (t81 v h) (parents_cons (t59 v h) (parents_cons (t74 v h) (parents_cons (t34 v h) (parents_cons (t79 v h) (parents_cons (t163 v h) (parents_cons (t178 v h) (parents_nil v))))))))))))))))))))))))))))
theorem t323 : Sat v c323 := rupSound (a:=c323) (hs:=[c309,c137,c17,c59,c34]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t137 v h) (parents_cons (t17 v h) (parents_cons (t59 v h) (parents_cons (t34 v h) (parents_nil v))))))
theorem t324 : Sat v c324 := rupSound (a:=c324) (hs:=[c309,c322,c152,c57,c258,c46,c124,c11,c37,c276,c116]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t322 v h) (parents_cons (t152 v h) (parents_cons (t57 v h) (parents_cons (t258 v h) (parents_cons (t46 v h) (parents_cons (t124 v h) (parents_cons (t11 v h) (parents_cons (t37 v h) (parents_cons (t276 v h) (parents_cons (t116 v h) (parents_nil v))))))))))))
theorem t325 : Sat v c325 := rupSound (a:=c325) (hs:=[c309,c322,c55,c3,c118]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t322 v h) (parents_cons (t55 v h) (parents_cons (t3 v h) (parents_cons (t118 v h) (parents_nil v))))))
theorem t326 : Sat v c326 := rupSound (a:=c326) (hs:=[c309,c293,c325,c322,c9,c324,c323,c134,c26,c165,c136,c20,c21]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t293 v h) (parents_cons (t325 v h) (parents_cons (t322 v h) (parents_cons (t9 v h) (parents_cons (t324 v h) (parents_cons (t323 v h) (parents_cons (t134 v h) (parents_cons (t26 v h) (parents_cons (t165 v h) (parents_cons (t136 v h) (parents_cons (t20 v h) (parents_cons (t21 v h) (parents_nil v))))))))))))))
theorem t327 : Sat v c327 := rupSound (a:=c327) (hs:=[c325,c326,c8]) (by decide +kernel) (parents_cons (t325 v h) (parents_cons (t326 v h) (parents_cons (t8 v h) (parents_nil v))))
theorem t328 : Sat v c328 := rupSound (a:=c328) (hs:=[c309,c322,c327,c43,c8,c26,c9]) (by decide +kernel) (parents_cons (t309 v h) (parents_cons (t322 v h) (parents_cons (t327 v h) (parents_cons (t43 v h) (parents_cons (t8 v h) (parents_cons (t26 v h) (parents_cons (t9 v h) (parents_nil v))))))))
theorem t329 : Sat v c329 := rupSound (a:=c329) (hs:=[c293,c309,c322,c327,c43,c159,c328,c55,c3,c12,c9,c311,c66,c71,c258,c132,c209]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t309 v h) (parents_cons (t322 v h) (parents_cons (t327 v h) (parents_cons (t43 v h) (parents_cons (t159 v h) (parents_cons (t328 v h) (parents_cons (t55 v h) (parents_cons (t3 v h) (parents_cons (t12 v h) (parents_cons (t9 v h) (parents_cons (t311 v h) (parents_cons (t66 v h) (parents_cons (t71 v h) (parents_cons (t258 v h) (parents_cons (t132 v h) (parents_cons (t209 v h) (parents_nil v))))))))))))))))))
theorem t330 : Sat v c330 := rupSound (a:=c330) (hs:=[c329,c309,c293,c155]) (by decide +kernel) (parents_cons (t329 v h) (parents_cons (t309 v h) (parents_cons (t293 v h) (parents_cons (t155 v h) (parents_nil v)))))
theorem t331 : Sat v c331 := rupSound (a:=c331) (hs:=[c329,c309,c5]) (by decide +kernel) (parents_cons (t329 v h) (parents_cons (t309 v h) (parents_cons (t5 v h) (parents_nil v))))
theorem t333 : Sat v c333 := rupSound (a:=c333) (hs:=[c331,c329,c309,c255]) (by decide +kernel) (parents_cons (t331 v h) (parents_cons (t329 v h) (parents_cons (t309 v h) (parents_cons (t255 v h) (parents_nil v)))))
theorem t335 : Sat v c335 := rupSound (a:=c335) (hs:=[c333,c331,c26]) (by decide +kernel) (parents_cons (t333 v h) (parents_cons (t331 v h) (parents_cons (t26 v h) (parents_nil v))))
theorem t336 : Sat v c336 := rupSound (a:=c336) (hs:=[c333,c330,c20]) (by decide +kernel) (parents_cons (t333 v h) (parents_cons (t330 v h) (parents_cons (t20 v h) (parents_nil v))))
theorem t337 : Sat v c337 := rupSound (a:=c337) (hs:=[c335,c309,c9]) (by decide +kernel) (parents_cons (t335 v h) (parents_cons (t309 v h) (parents_cons (t9 v h) (parents_nil v))))
theorem t338 : Sat v c338 := rupSound (a:=c338) (hs:=[c336,c329,c293,c23]) (by decide +kernel) (parents_cons (t336 v h) (parents_cons (t329 v h) (parents_cons (t293 v h) (parents_cons (t23 v h) (parents_nil v)))))
theorem t339 : Sat v c339 := rupSound (a:=c339) (hs:=[c337,c338,c331,c12]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t338 v h) (parents_cons (t331 v h) (parents_cons (t12 v h) (parents_nil v)))))
theorem no_assignment : False := by simpa [Sat,c339] using t339 v h
#print axioms no_assignment
end Case07
end PrimeCover
