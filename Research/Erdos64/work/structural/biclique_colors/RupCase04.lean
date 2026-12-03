import UnitProof

namespace PrimeCover
namespace Case04
set_option maxRecDepth 8192

def c1 : Clause := [(0,true),(5,true),(15,true)]
def c2 : Clause := [(15,false),(5,false),(0,false)]
def c3 : Clause := [(0,true),(11,true),(20,true)]
def c4 : Clause := [(20,false),(11,false),(0,false)]
def c5 : Clause := [(1,true),(8,true),(12,true)]
def c6 : Clause := [(12,false),(8,false),(1,false)]
def c7 : Clause := [(9,true),(10,true),(31,true),(35,true)]
def c8 : Clause := [(35,false),(31,false),(10,false),(9,false)]
def c9 : Clause := [(2,true),(11,true),(23,true)]
def c10 : Clause := [(23,false),(11,false),(2,false)]
def c11 : Clause := [(3,true),(4,true),(12,true)]
def c12 : Clause := [(12,false),(4,false),(3,false)]
def c13 : Clause := [(5,true),(11,true),(26,true)]
def c14 : Clause := [(26,false),(11,false),(5,false)]
def c15 : Clause := [(13,true),(19,true),(30,true),(35,true)]
def c16 : Clause := [(35,false),(30,false),(19,false),(13,false)]
def c17 : Clause := [(7,true),(11,true),(29,true)]
def c18 : Clause := [(29,false),(11,false),(7,false)]
def c19 : Clause := [(6,true),(8,true),(35,true)]
def c20 : Clause := [(35,false),(8,false),(6,false)]
def c21 : Clause := [(14,true),(19,true),(26,true)]
def c22 : Clause := [(26,false),(19,false),(14,false)]
def c23 : Clause := [(3,true),(9,true),(20,true)]
def c24 : Clause := [(20,false),(9,false),(3,false)]
def c25 : Clause := [(6,true),(10,true),(30,true)]
def c26 : Clause := [(30,false),(10,false),(6,false)]
def c27 : Clause := [(14,true),(25,true),(30,true),(35,true)]
def c28 : Clause := [(35,false),(30,false),(25,false),(14,false)]
def c29 : Clause := [(12,true),(23,true),(26,true)]
def c30 : Clause := [(26,false),(23,false),(12,false)]
def c31 : Clause := [(13,true),(25,true),(26,true)]
def c32 : Clause := [(26,false),(25,false),(13,false)]
def c33 : Clause := [(13,true),(15,true),(31,true)]
def c34 : Clause := [(31,false),(15,false),(13,false)]
def c35 : Clause := [(20,true),(25,true),(31,true)]
def c36 : Clause := [(31,false),(25,false),(20,false)]
def c37 : Clause := [(26,true),(27,true),(31,true)]
def c38 : Clause := [(31,false),(27,false),(26,false)]
def c39 : Clause := [(16,true),(23,true),(30,true)]
def c40 : Clause := [(30,false),(23,false),(16,false)]
def c41 : Clause := [(2,true),(7,true),(16,true),(38,true)]
def c42 : Clause := [(38,false),(16,false),(7,false),(2,false)]
def c43 : Clause := [(13,true),(16,true),(34,true),(37,true)]
def c44 : Clause := [(37,false),(34,false),(16,false),(13,false)]
def c45 : Clause := [(17,true),(25,true),(29,true)]
def c46 : Clause := [(29,false),(25,false),(17,false)]
def c47 : Clause := [(0,true),(7,true),(17,true),(31,true)]
def c48 : Clause := [(31,false),(17,false),(7,false),(0,false)]
def c49 : Clause := [(1,true),(4,true),(17,true),(38,true)]
def c50 : Clause := [(38,false),(17,false),(4,false),(1,false)]
def c51 : Clause := [(3,true),(11,true),(24,true),(38,true)]
def c52 : Clause := [(38,false),(24,false),(11,false),(3,false)]
def c54 : Clause := [(37,false),(33,false),(17,false),(12,false)]
def c56 : Clause := [(38,false),(37,false),(17,false),(16,false)]
def c57 : Clause := [(12,true),(18,true),(32,true)]
def c58 : Clause := [(32,false),(18,false),(12,false)]
def c59 : Clause := [(21,true),(23,true),(32,true)]
def c60 : Clause := [(32,false),(23,false),(21,false)]
def c61 : Clause := [(26,true),(28,true),(32,true)]
def c62 : Clause := [(32,false),(28,false),(26,false)]
def c63 : Clause := [(15,true),(18,true),(36,true)]
def c64 : Clause := [(36,false),(18,false),(15,false)]
def c65 : Clause := [(15,true),(20,true),(26,true)]
def c66 : Clause := [(26,false),(20,false),(15,false)]
def c69 : Clause := [(17,true),(20,true),(27,true),(33,true)]
def c70 : Clause := [(33,false),(27,false),(20,false),(17,false)]
def c71 : Clause := [(18,true),(20,true),(26,true),(36,true)]
def c72 : Clause := [(36,false),(26,false),(20,false),(18,false)]
def c73 : Clause := [(15,true),(21,true),(26,true),(36,true)]
def c74 : Clause := [(36,false),(26,false),(21,false),(15,false)]
def c75 : Clause := [(18,true),(21,true),(26,true)]
def c76 : Clause := [(26,false),(21,false),(18,false)]
def c77 : Clause := [(16,true),(21,true),(28,true),(34,true)]
def c78 : Clause := [(34,false),(28,false),(21,false),(16,false)]
def c79 : Clause := [(15,true),(22,true),(30,true)]
def c80 : Clause := [(30,false),(22,false),(15,false)]
def c81 : Clause := [(13,true),(22,true),(30,true),(31,true)]
def c82 : Clause := [(31,false),(30,false),(22,false),(13,false)]
def c83 : Clause := [(13,true),(22,true),(27,true),(34,true)]
def c84 : Clause := [(34,false),(27,false),(22,false),(13,false)]
def c85 : Clause := [(17,true),(22,true),(27,true),(38,true)]
def c86 : Clause := [(38,false),(27,false),(22,false),(17,false)]
def c87 : Clause := [(18,true),(22,true),(30,true),(36,true)]
def c88 : Clause := [(36,false),(30,false),(22,false),(18,false)]
def c89 : Clause := [(21,true),(22,true),(34,true),(36,true)]
def c90 : Clause := [(36,false),(34,false),(22,false),(21,false)]
def c91 : Clause := [(13,true),(23,true),(26,true),(37,true)]
def c92 : Clause := [(37,false),(26,false),(23,false),(13,false)]
def c93 : Clause := [(12,true),(25,true),(26,true),(37,true)]
def c94 : Clause := [(37,false),(26,false),(25,false),(12,false)]
def c95 : Clause := [(17,true),(23,true),(29,true),(37,true)]
def c96 : Clause := [(37,false),(29,false),(23,false),(17,false)]
def c97 : Clause := [(18,true),(23,true),(28,true)]
def c98 : Clause := [(28,false),(23,false),(18,false)]
def c99 : Clause := [(18,true),(24,true),(29,true)]
def c100 : Clause := [(29,false),(24,false),(18,false)]
def c101 : Clause := [(12,true),(24,true),(28,true),(33,true)]
def c102 : Clause := [(33,false),(28,false),(24,false),(12,false)]
def c103 : Clause := [(15,true),(24,true),(29,true),(36,true)]
def c104 : Clause := [(36,false),(29,false),(24,false),(15,false)]
def c105 : Clause := [(16,true),(24,true),(28,true),(38,true)]
def c106 : Clause := [(38,false),(28,false),(24,false),(16,false)]
def c107 : Clause := [(22,true),(24,true),(36,true),(38,true)]
def c108 : Clause := [(38,false),(36,false),(24,false),(22,false)]
def c109 : Clause := [(0,true),(11,true),(25,true),(31,true)]
def c110 : Clause := [(31,false),(25,false),(11,false),(0,false)]
def c111 : Clause := [(15,true),(25,true),(27,true)]
def c112 : Clause := [(27,false),(25,false),(15,false)]
def c113 : Clause := [(16,true),(25,true),(30,true),(37,true)]
def c114 : Clause := [(37,false),(30,false),(25,false),(16,false)]
def c115 : Clause := [(23,true),(25,true),(37,true)]
def c116 : Clause := [(37,false),(25,false),(23,false)]
def c119 : Clause := [(16,true),(23,true),(26,true),(34,true)]
def c120 : Clause := [(34,false),(26,false),(23,false),(16,false)]
def c121 : Clause := [(12,true),(23,true),(30,true),(34,true)]
def c125 : Clause := [(13,true),(25,true),(29,true),(33,true)]
def c127 : Clause := [(15,true),(22,true),(26,true),(34,true)]
def c128 : Clause := [(34,false),(26,false),(22,false),(15,false)]
def c131 : Clause := [(12,true),(23,true),(27,true),(31,true)]
def c133 : Clause := [(12,true),(20,true),(27,true),(37,true)]
def c134 : Clause := [(37,false),(27,false),(20,false),(12,false)]
def c136 : Clause := [(37,false),(27,false),(22,false),(16,false)]
def c137 : Clause := [(18,true),(25,true),(27,true),(36,true)]
def c138 : Clause := [(36,false),(27,false),(25,false),(18,false)]
def c141 : Clause := [(18,true),(21,true),(27,true),(31,true)]
def c143 : Clause := [(13,true),(21,true),(27,true),(36,true)]
def c144 : Clause := [(36,false),(27,false),(21,false),(13,false)]
def c145 : Clause := [(15,true),(23,true),(27,true),(37,true)]
def c146 : Clause := [(37,false),(27,false),(23,false),(15,false)]
def c148 : Clause := [(36,false),(28,false),(23,false),(15,false)]
def c149 : Clause := [(12,true),(20,true),(28,true),(36,true)]
def c150 : Clause := [(36,false),(28,false),(20,false),(12,false)]
def c153 : Clause := [(18,true),(25,true),(28,true),(37,true)]
def c154 : Clause := [(37,false),(28,false),(25,false),(18,false)]
def c155 : Clause := [(27,true),(28,true),(36,true),(37,true)]
def c156 : Clause := [(37,false),(36,false),(28,false),(27,false)]
def c157 : Clause := [(12,true),(23,true),(29,true),(33,true)]
def c159 : Clause := [(16,true),(23,true),(29,true),(38,true)]
def c160 : Clause := [(38,false),(29,false),(23,false),(16,false)]
def c162 : Clause := [(33,false),(29,false),(20,false),(15,false)]
def c163 : Clause := [(15,true),(22,true),(29,true),(38,true)]
def c164 : Clause := [(38,false),(29,false),(22,false),(15,false)]
def c165 : Clause := [(26,true),(29,true),(33,true)]
def c166 : Clause := [(33,false),(29,false),(26,false)]
def c167 : Clause := [(13,true),(25,true),(30,true),(34,true)]
def c168 : Clause := [(34,false),(30,false),(25,false),(13,false)]
def c169 : Clause := [(17,true),(25,true),(30,true),(38,true)]
def c170 : Clause := [(38,false),(30,false),(25,false),(17,false)]
def c171 : Clause := [(18,true),(24,true),(30,true),(38,true)]
def c172 : Clause := [(38,false),(30,false),(24,false),(18,false)]
def c173 : Clause := [(26,true),(30,true),(34,true)]
def c174 : Clause := [(34,false),(30,false),(26,false)]
def c175 : Clause := [(29,true),(30,true),(38,true)]
def c176 : Clause := [(38,false),(30,false),(29,false)]
def c177 : Clause := [(25,false),(28,false),(29,true),(26,true),(33,false),(37,false)]
def c178 : Clause := [(28,false),(29,true),(26,true),(31,false),(33,false),(36,false),(37,false)]
def c179 : Clause := [(25,true),(29,true),(26,true),(31,false),(33,false)]
def c180 : Clause := [(29,true),(26,true),(37,false),(31,false),(33,false),(36,false)]
def c181 : Clause := [(30,false),(31,false),(33,false),(34,false),(36,false),(37,false),(38,false)]
def c182 : Clause := [(11,false),(15,true),(25,false),(26,false),(31,false)]
def c183 : Clause := [(25,false),(28,true),(26,false),(29,true),(30,true),(31,false),(36,false),(37,false),(38,false)]
def c184 : Clause := [(11,true),(20,true),(17,false),(29,true),(31,false)]
def c185 : Clause := [(29,true),(30,true),(31,false),(32,false),(33,false),(35,false),(36,false),(37,false),(38,false)]
def c186 : Clause := [(25,true),(26,true),(30,true),(31,false),(34,false)]
def c187 : Clause := [(31,false),(32,false),(33,false),(34,false),(35,false),(36,false),(37,false),(38,false)]
def c188 : Clause := [(25,false),(27,false),(36,false),(37,false)]
def c189 : Clause := [(29,false),(31,true),(33,false),(34,false),(36,false),(37,false),(38,false)]
def c190 : Clause := [(27,false),(29,true),(31,true),(33,false),(36,false),(37,false)]
def c191 : Clause := [(25,true),(27,true),(31,true)]
def c192 : Clause := [(29,true),(31,true),(37,false),(33,false),(36,false)]
def c193 : Clause := [(31,true),(33,false),(38,false),(34,false),(36,false),(37,false)]
def c194 : Clause := [(25,false),(26,false),(29,true),(32,true),(30,true),(31,false),(36,false),(37,false),(38,false)]
def c195 : Clause := [(29,true),(32,true),(30,true),(31,false),(33,false),(36,false),(37,false),(38,false)]
def c196 : Clause := [(33,false),(34,false),(35,false),(36,false),(37,false),(38,false)]
def c197 : Clause := [(25,false),(29,false),(31,false),(33,true),(36,false),(37,false)]
def c198 : Clause := [(29,false),(31,false),(33,true),(34,false),(36,false),(37,false),(38,false)]
def c199 : Clause := [(25,true),(29,true),(31,false),(33,true)]
def c200 : Clause := [(31,false),(33,true),(38,false),(34,false),(36,false),(37,false)]
def c201 : Clause := [(25,false),(29,true),(33,true),(37,false)]
def c202 : Clause := [(29,true),(31,true),(33,true),(34,false),(37,false)]
def c204 : Clause := [(15,true),(30,true),(31,true),(34,false),(37,false)]
def c205 : Clause := [(33,true),(34,false),(38,false),(37,false),(36,false)]
def c206 : Clause := [(34,false),(35,false),(38,false),(36,false),(37,false)]
def c207 : Clause := [(15,false),(31,true),(26,false),(29,false),(38,false)]
def c208 : Clause := [(31,true),(29,false),(34,true),(37,false),(38,false)]
def c209 : Clause := [(29,false),(33,true),(34,true),(36,false),(37,false),(38,false)]
def c210 : Clause := [(33,true),(34,true),(38,false),(36,false),(37,false)]
def c211 : Clause := [(13,false),(26,false),(31,false)]
def c212 : Clause := [(30,true),(31,false),(38,false),(29,true),(33,false),(35,false),(36,false),(37,false)]
def c213 : Clause := [(29,true),(35,false),(36,false),(37,false),(38,false)]
def c214 : Clause := [(35,false),(36,false),(38,false),(37,false)]
def c215 : Clause := [(33,false),(29,false),(36,false),(37,false),(38,false)]
def c216 : Clause := [(33,true),(36,false),(38,false),(37,false)]
def c217 : Clause := [(22,false),(36,false),(37,false),(38,false)]
def c218 : Clause := [(36,false),(37,false),(38,false)]
def c219 : Clause := [(18,true),(26,false),(30,true),(34,false),(36,true)]
def c220 : Clause := [(31,false),(21,true),(26,false),(36,true)]
def c221 : Clause := [(26,false),(30,true),(34,false),(36,true),(37,false)]
def c223 : Clause := [(25,false),(18,false),(26,true),(29,true),(37,false)]
def c224 : Clause := [(25,true),(26,true),(29,true)]
def c225 : Clause := [(26,true),(29,true),(37,false)]
def c226 : Clause := [(26,false),(34,false),(36,true),(37,false)]
def c227 : Clause := [(18,false),(25,false),(26,true),(37,false)]
def c228 : Clause := [(18,true),(29,false),(36,true),(38,false)]
def c229 : Clause := [(34,false),(37,false),(38,false)]
def c230 : Clause := [(26,true),(37,false),(38,false)]
def c231 : Clause := [(18,false),(30,false),(37,false),(38,false)]
def c232 : Clause := [(25,true),(18,true),(26,false),(36,true)]
def c233 : Clause := [(30,false),(37,false),(38,false)]
def c234 : Clause := [(25,false),(30,true),(26,false),(34,true),(37,false)]
def c235 : Clause := [(37,false),(38,false)]
def c236 : Clause := [(25,true),(21,true),(36,true),(30,true),(26,false),(38,false)]
def c237 : Clause := [(21,true),(36,true),(30,true),(26,false),(38,false)]
def c238 : Clause := [(36,true),(30,true),(26,false),(38,false)]
def c239 : Clause := [(21,false),(13,true),(18,true),(30,true),(26,false),(38,false)]
def c240 : Clause := [(23,true),(21,true),(18,true),(26,false)]
def c241 : Clause := [(27,true),(12,true),(21,true),(25,false),(18,true),(37,true)]
def c242 : Clause := [(25,false),(18,true),(30,true),(26,false),(38,false)]
def c243 : Clause := [(18,true),(30,true),(26,false),(38,false)]
def c244 : Clause := [(27,false),(18,false),(36,false),(26,false)]
def c245 : Clause := [(30,true),(26,false),(38,false)]
def c246 : Clause := [(12,false),(18,false),(26,false)]
def c247 : Clause := [(23,true),(30,false),(38,false)]
def c248 : Clause := [(18,false),(16,true),(23,false),(34,true),(26,false)]
def c249 : Clause := [(26,false),(38,false)]
def c250 : Clause := [(18,true),(29,true),(23,false),(26,true)]
def c251 : Clause := [(27,false),(24,true),(18,false),(25,false),(29,true)]
def c252 : Clause := [(30,false),(23,false),(38,false)]
def c253 : Clause := [(27,true),(12,true),(38,false)]
def c254 : Clause := [(18,false),(23,false),(38,false)]
def c255 : Clause := [(23,false),(38,false)]
def c256 : Clause := [(18,true),(38,false)]
def c257 : Clause := [(38,false)]
def c258 : Clause := [(36,false),(12,false),(18,false),(26,true)]
def c259 : Clause := [(25,false),(34,false),(23,true),(18,false),(26,true)]
def c260 : Clause := [(34,false),(23,true),(18,false),(26,true)]
def c261 : Clause := [(25,true),(23,true),(18,false),(26,true)]
def c262 : Clause := [(3,false),(35,true),(17,true),(31,true),(20,false),(30,false),(12,false)]
def c263 : Clause := [(11,false),(17,true),(29,false),(31,true),(20,false)]
def c264 : Clause := [(35,false),(13,false),(25,false),(30,false),(26,true)]
def c265 : Clause := [(17,true),(31,true),(20,false),(35,true),(37,true),(30,false),(12,false),(23,true),(18,false)]
def c266 : Clause := [(15,true),(23,true),(18,false),(26,true)]
def c267 : Clause := [(23,true),(18,false),(26,true)]
def c269 : Clause := [(20,true),(18,false),(26,true)]
def c270 : Clause := [(25,false),(18,false),(26,true)]
def c271 : Clause := [(18,false),(26,true)]
def c272 : Clause := [(12,true),(26,true)]
def c274 : Clause := [(36,false),(23,false),(26,true)]
def c275 : Clause := [(11,false),(16,true),(23,false),(29,false)]
def c276 : Clause := [(11,true),(15,false),(25,true),(26,true)]
def c277 : Clause := [(23,false),(25,true),(26,true)]
def c278 : Clause := [(31,true),(25,true),(26,true)]
def c280 : Clause := [(25,true),(26,true)]
def c281 : Clause := [(15,true),(26,true)]
def c282 : Clause := [(26,true)]
def c283 : Clause := [(16,true),(37,true),(13,true),(23,true)]
def c284 : Clause := [(12,false),(15,false)]
def c285 : Clause := [(29,false),(27,true),(25,false),(20,true)]
def c286 : Clause := [(25,false),(23,true),(15,false)]
def c287 : Clause := [(30,false),(31,false),(15,false)]
def c288 : Clause := [(23,true),(15,false)]
def c289 : Clause := [(25,true),(15,false)]
def c290 : Clause := [(15,false)]
def c291 : Clause := [(37,false),(25,false)]
def c292 : Clause := [(25,false)]
def c293 : Clause := [(27,true)]
def c294 : Clause := [(31,false)]
def c295 : Clause := [(20,true)]
def c296 : Clause := [(13,true)]
def c297 : Clause := [(12,false)]
def c298 : Clause := [(29,true),(23,true)]
def c299 : Clause := [(18,true),(23,true)]
def c300 : Clause := [(23,true)]
def c301 : Clause := [(37,false)]
def c302 : Clause := [(18,true)]
def c304 : Clause := [(28,false)]
def c306 : Clause := [(29,false)]
def c307 : Clause := [(30,true)]
def c311 : Clause := [(34,false)]
def c312 : Clause := [(16,false)]
def c314 : Clause := []

def root (i : Nat) : Clause := (if i < 82 then (if i < 39 then (if i < 20 then (if i < 10 then (if i < 5 then (if i < 3 then (if i < 2 then c1 else c2) else (if i < 4 then c3 else c4)) else (if i < 7 then (if i < 6 then c5 else c6) else (if i < 8 then c7 else (if i < 9 then c8 else c9)))) else (if i < 15 then (if i < 12 then (if i < 11 then c10 else c11) else (if i < 13 then c12 else (if i < 14 then c13 else c14))) else (if i < 17 then (if i < 16 then c15 else c16) else (if i < 18 then c17 else (if i < 19 then c18 else c19))))) else (if i < 29 then (if i < 24 then (if i < 22 then (if i < 21 then c20 else c21) else (if i < 23 then c22 else c23)) else (if i < 26 then (if i < 25 then c24 else c25) else (if i < 27 then c26 else (if i < 28 then c27 else c28)))) else (if i < 34 then (if i < 31 then (if i < 30 then c29 else c30) else (if i < 32 then c31 else (if i < 33 then c32 else c33))) else (if i < 36 then (if i < 35 then c34 else c35) else (if i < 37 then c36 else (if i < 38 then c37 else c38)))))) else (if i < 60 then (if i < 48 then (if i < 43 then (if i < 41 then (if i < 40 then c39 else c40) else (if i < 42 then c41 else c42)) else (if i < 45 then (if i < 44 then c43 else c44) else (if i < 46 then c45 else (if i < 47 then c46 else c47)))) else (if i < 54 then (if i < 50 then (if i < 49 then c48 else c49) else (if i < 51 then c50 else (if i < 52 then c51 else c52))) else (if i < 57 then (if i < 56 then c54 else c56) else (if i < 58 then c57 else (if i < 59 then c58 else c59))))) else (if i < 72 then (if i < 65 then (if i < 62 then (if i < 61 then c60 else c61) else (if i < 63 then c62 else (if i < 64 then c63 else c64))) else (if i < 69 then (if i < 66 then c65 else c66) else (if i < 70 then c69 else (if i < 71 then c70 else c71)))) else (if i < 77 then (if i < 74 then (if i < 73 then c72 else c73) else (if i < 75 then c74 else (if i < 76 then c75 else c76))) else (if i < 79 then (if i < 78 then c77 else c78) else (if i < 80 then c79 else (if i < 81 then c80 else c81))))))) else (if i < 125 then (if i < 101 then (if i < 91 then (if i < 86 then (if i < 84 then (if i < 83 then c82 else c83) else (if i < 85 then c84 else c85)) else (if i < 88 then (if i < 87 then c86 else c87) else (if i < 89 then c88 else (if i < 90 then c89 else c90)))) else (if i < 96 then (if i < 93 then (if i < 92 then c91 else c92) else (if i < 94 then c93 else (if i < 95 then c94 else c95))) else (if i < 98 then (if i < 97 then c96 else c97) else (if i < 99 then c98 else (if i < 100 then c99 else c100))))) else (if i < 110 then (if i < 105 then (if i < 103 then (if i < 102 then c101 else c102) else (if i < 104 then c103 else c104)) else (if i < 107 then (if i < 106 then c105 else c106) else (if i < 108 then c107 else (if i < 109 then c108 else c109)))) else (if i < 115 then (if i < 112 then (if i < 111 then c110 else c111) else (if i < 113 then c112 else (if i < 114 then c113 else c114))) else (if i < 119 then (if i < 116 then c115 else c116) else (if i < 120 then c119 else (if i < 121 then c120 else c121)))))) else (if i < 155 then (if i < 141 then (if i < 133 then (if i < 128 then (if i < 127 then c125 else c127) else (if i < 131 then c128 else c131)) else (if i < 136 then (if i < 134 then c133 else c134) else (if i < 137 then c136 else (if i < 138 then c137 else c138)))) else (if i < 148 then (if i < 144 then (if i < 143 then c141 else c143) else (if i < 145 then c144 else (if i < 146 then c145 else c146))) else (if i < 150 then (if i < 149 then c148 else c149) else (if i < 153 then c150 else (if i < 154 then c153 else c154))))) else (if i < 167 then (if i < 162 then (if i < 157 then (if i < 156 then c155 else c156) else (if i < 159 then c157 else (if i < 160 then c159 else c160))) else (if i < 164 then (if i < 163 then c162 else c163) else (if i < 165 then c164 else (if i < 166 then c165 else c166)))) else (if i < 172 then (if i < 169 then (if i < 168 then c167 else c168) else (if i < 170 then c169 else (if i < 171 then c170 else c171))) else (if i < 174 then (if i < 173 then c172 else c173) else (if i < 175 then c174 else (if i < 176 then c175 else c176))))))))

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
theorem t31 : Sat v c31 := h 31
theorem t32 : Sat v c32 := h 32
theorem t33 : Sat v c33 := h 33
theorem t34 : Sat v c34 := h 34
theorem t35 : Sat v c35 := h 35
theorem t36 : Sat v c36 := h 36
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
theorem t49 : Sat v c49 := h 49
theorem t50 : Sat v c50 := h 50
theorem t51 : Sat v c51 := h 51
theorem t52 : Sat v c52 := h 52
theorem t54 : Sat v c54 := h 54
theorem t56 : Sat v c56 := h 56
theorem t57 : Sat v c57 := h 57
theorem t58 : Sat v c58 := h 58
theorem t59 : Sat v c59 := h 59
theorem t60 : Sat v c60 := h 60
theorem t61 : Sat v c61 := h 61
theorem t62 : Sat v c62 := h 62
theorem t63 : Sat v c63 := h 63
theorem t64 : Sat v c64 := h 64
theorem t65 : Sat v c65 := h 65
theorem t66 : Sat v c66 := h 66
theorem t69 : Sat v c69 := h 69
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
theorem t87 : Sat v c87 := h 87
theorem t88 : Sat v c88 := h 88
theorem t89 : Sat v c89 := h 89
theorem t90 : Sat v c90 := h 90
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
theorem t101 : Sat v c101 := h 101
theorem t102 : Sat v c102 := h 102
theorem t103 : Sat v c103 := h 103
theorem t104 : Sat v c104 := h 104
theorem t105 : Sat v c105 := h 105
theorem t106 : Sat v c106 := h 106
theorem t107 : Sat v c107 := h 107
theorem t108 : Sat v c108 := h 108
theorem t109 : Sat v c109 := h 109
theorem t110 : Sat v c110 := h 110
theorem t111 : Sat v c111 := h 111
theorem t112 : Sat v c112 := h 112
theorem t113 : Sat v c113 := h 113
theorem t114 : Sat v c114 := h 114
theorem t115 : Sat v c115 := h 115
theorem t116 : Sat v c116 := h 116
theorem t119 : Sat v c119 := h 119
theorem t120 : Sat v c120 := h 120
theorem t121 : Sat v c121 := h 121
theorem t125 : Sat v c125 := h 125
theorem t127 : Sat v c127 := h 127
theorem t128 : Sat v c128 := h 128
theorem t131 : Sat v c131 := h 131
theorem t133 : Sat v c133 := h 133
theorem t134 : Sat v c134 := h 134
theorem t136 : Sat v c136 := h 136
theorem t137 : Sat v c137 := h 137
theorem t138 : Sat v c138 := h 138
theorem t141 : Sat v c141 := h 141
theorem t143 : Sat v c143 := h 143
theorem t144 : Sat v c144 := h 144
theorem t145 : Sat v c145 := h 145
theorem t146 : Sat v c146 := h 146
theorem t148 : Sat v c148 := h 148
theorem t149 : Sat v c149 := h 149
theorem t150 : Sat v c150 := h 150
theorem t153 : Sat v c153 := h 153
theorem t154 : Sat v c154 := h 154
theorem t155 : Sat v c155 := h 155
theorem t156 : Sat v c156 := h 156
theorem t157 : Sat v c157 := h 157
theorem t159 : Sat v c159 := h 159
theorem t160 : Sat v c160 := h 160
theorem t162 : Sat v c162 := h 162
theorem t163 : Sat v c163 := h 163
theorem t164 : Sat v c164 := h 164
theorem t165 : Sat v c165 := h 165
theorem t166 : Sat v c166 := h 166
theorem t167 : Sat v c167 := h 167
theorem t168 : Sat v c168 := h 168
theorem t169 : Sat v c169 := h 169
theorem t170 : Sat v c170 := h 170
theorem t171 : Sat v c171 := h 171
theorem t172 : Sat v c172 := h 172
theorem t173 : Sat v c173 := h 173
theorem t174 : Sat v c174 := h 174
theorem t175 : Sat v c175 := h 175
theorem t176 : Sat v c176 := h 176
theorem t177 : Sat v c177 := rupSound (a:=c177) (hs:=[c116,c154,c29,c99,c102]) (by decide +kernel) (parents_cons (t116 v h) (parents_cons (t154 v h) (parents_cons (t29 v h) (parents_cons (t99 v h) (parents_cons (t102 v h) (parents_nil v))))))
theorem t178 : Sat v c178 := rupSound (a:=c178) (hs:=[c156,c177,c31,c111,c34]) (by decide +kernel) (parents_cons (t156 v h) (parents_cons (t177 v h) (parents_cons (t31 v h) (parents_cons (t111 v h) (parents_cons (t34 v h) (parents_nil v))))))
theorem t179 : Sat v c179 := rupSound (a:=c179) (hs:=[c31,c45,c34,c65,c111,c70]) (by decide +kernel) (parents_cons (t31 v h) (parents_cons (t45 v h) (parents_cons (t34 v h) (parents_cons (t65 v h) (parents_cons (t111 v h) (parents_cons (t70 v h) (parents_nil v)))))))
theorem t180 : Sat v c180 := rupSound (a:=c180) (hs:=[c178,c179,c36,c116,c65,c97,c64]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t179 v h) (parents_cons (t36 v h) (parents_cons (t116 v h) (parents_cons (t65 v h) (parents_cons (t97 v h) (parents_cons (t64 v h) (parents_nil v))))))))
theorem t181 : Sat v c181 := rupSound (a:=c181) (hs:=[c174,c176,c180]) (by decide +kernel) (parents_cons (t174 v h) (parents_cons (t176 v h) (parents_cons (t180 v h) (parents_nil v))))
theorem t182 : Sat v c182 := rupSound (a:=c182) (hs:=[c14,c110,c1]) (by decide +kernel) (parents_cons (t14 v h) (parents_cons (t110 v h) (parents_cons (t1 v h) (parents_nil v))))
theorem t183 : Sat v c183 := rupSound (a:=c183) (hs:=[c116,c39,c97,c64,c182,c9,c17,c42]) (by decide +kernel) (parents_cons (t116 v h) (parents_cons (t39 v h) (parents_cons (t97 v h) (parents_cons (t64 v h) (parents_cons (t182 v h) (parents_cons (t9 v h) (parents_cons (t17 v h) (parents_cons (t42 v h) (parents_nil v)))))))))
theorem t184 : Sat v c184 := rupSound (a:=c184) (hs:=[c3,c17,c48]) (by decide +kernel) (parents_cons (t3 v h) (parents_cons (t17 v h) (parents_cons (t48 v h) (parents_nil v))))
theorem t185 : Sat v c185 := rupSound (a:=c185) (hs:=[c180,c62,c38,c183,c45,c111,c54,c66,c64,c99,c184,c52,c11,c23,c50,c8,c5,c25,c20]) (by decide +kernel) (parents_cons (t180 v h) (parents_cons (t62 v h) (parents_cons (t38 v h) (parents_cons (t183 v h) (parents_cons (t45 v h) (parents_cons (t111 v h) (parents_cons (t54 v h) (parents_cons (t66 v h) (parents_cons (t64 v h) (parents_cons (t99 v h) (parents_cons (t184 v h) (parents_cons (t52 v h) (parents_cons (t11 v h) (parents_cons (t23 v h) (parents_cons (t50 v h) (parents_cons (t8 v h) (parents_cons (t5 v h) (parents_cons (t25 v h) (parents_cons (t20 v h) (parents_nil v))))))))))))))))))))
theorem t186 : Sat v c186 := rupSound (a:=c186) (hs:=[c31,c34,c79,c111,c84]) (by decide +kernel) (parents_cons (t31 v h) (parents_cons (t34 v h) (parents_cons (t79 v h) (parents_cons (t111 v h) (parents_cons (t84 v h) (parents_nil v))))))
theorem t187 : Sat v c187 := rupSound (a:=c187) (hs:=[c181,c185,c166,c186,c36,c116,c65,c39,c64,c75,c97,c78]) (by decide +kernel) (parents_cons (t181 v h) (parents_cons (t185 v h) (parents_cons (t166 v h) (parents_cons (t186 v h) (parents_cons (t36 v h) (parents_cons (t116 v h) (parents_cons (t65 v h) (parents_cons (t39 v h) (parents_cons (t64 v h) (parents_cons (t75 v h) (parents_cons (t97 v h) (parents_cons (t78 v h) (parents_nil v)))))))))))))
theorem t188 : Sat v c188 := rupSound (a:=c188) (hs:=[c156,c116,c138,c97]) (by decide +kernel) (parents_cons (t156 v h) (parents_cons (t116 v h) (parents_cons (t138 v h) (parents_cons (t97 v h) (parents_nil v)))))
theorem t189 : Sat v c189 := rupSound (a:=c189) (hs:=[c166,c176,c37,c188,c31,c35,c84,c162,c79]) (by decide +kernel) (parents_cons (t166 v h) (parents_cons (t176 v h) (parents_cons (t37 v h) (parents_cons (t188 v h) (parents_cons (t31 v h) (parents_cons (t35 v h) (parents_cons (t84 v h) (parents_cons (t162 v h) (parents_cons (t79 v h) (parents_nil v))))))))))
theorem t190 : Sat v c190 := rupSound (a:=c190) (hs:=[c188,c35,c45,c70]) (by decide +kernel) (parents_cons (t188 v h) (parents_cons (t35 v h) (parents_cons (t45 v h) (parents_cons (t70 v h) (parents_nil v)))))
theorem t191 : Sat v c191 := rupSound (a:=c191) (hs:=[c37,c35,c111,c66]) (by decide +kernel) (parents_cons (t37 v h) (parents_cons (t35 v h) (parents_cons (t111 v h) (parents_cons (t66 v h) (parents_nil v)))))
theorem t192 : Sat v c192 := rupSound (a:=c192) (hs:=[c190,c37,c191,c94,c116,c131]) (by decide +kernel) (parents_cons (t190 v h) (parents_cons (t37 v h) (parents_cons (t191 v h) (parents_cons (t94 v h) (parents_cons (t116 v h) (parents_cons (t131 v h) (parents_nil v)))))))
theorem t193 : Sat v c193 := rupSound (a:=c193) (hs:=[c189,c192]) (by decide +kernel) (parents_cons (t189 v h) (parents_cons (t192 v h) (parents_nil v)))
theorem t194 : Sat v c194 := rupSound (a:=c194) (hs:=[c94,c183,c57,c154]) (by decide +kernel) (parents_cons (t94 v h) (parents_cons (t183 v h) (parents_cons (t57 v h) (parents_cons (t154 v h) (parents_nil v)))))
theorem t195 : Sat v c195 := rupSound (a:=c195) (hs:=[c180,c38,c194,c45,c111,c54,c64,c57]) (by decide +kernel) (parents_cons (t180 v h) (parents_cons (t38 v h) (parents_cons (t194 v h) (parents_cons (t45 v h) (parents_cons (t111 v h) (parents_cons (t54 v h) (parents_cons (t64 v h) (parents_cons (t57 v h) (parents_nil v)))))))))
theorem t196 : Sat v c196 := rupSound (a:=c196) (hs:=[c193,c181,c187,c195,c166,c61,c186,c154,c116,c75,c39,c78]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t181 v h) (parents_cons (t187 v h) (parents_cons (t195 v h) (parents_cons (t166 v h) (parents_cons (t61 v h) (parents_cons (t186 v h) (parents_cons (t154 v h) (parents_cons (t116 v h) (parents_cons (t75 v h) (parents_cons (t39 v h) (parents_cons (t78 v h) (parents_nil v)))))))))))))
theorem t197 : Sat v c197 := rupSound (a:=c197) (hs:=[c36,c46,c188,c69]) (by decide +kernel) (parents_cons (t36 v h) (parents_cons (t46 v h) (parents_cons (t188 v h) (parents_cons (t69 v h) (parents_nil v)))))
theorem t198 : Sat v c198 := rupSound (a:=c198) (hs:=[c176,c197,c186,c38,c111,c66,c69,c56,c96,c39]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t197 v h) (parents_cons (t186 v h) (parents_cons (t38 v h) (parents_cons (t111 v h) (parents_cons (t66 v h) (parents_cons (t69 v h) (parents_cons (t56 v h) (parents_cons (t96 v h) (parents_cons (t39 v h) (parents_nil v)))))))))))
theorem t199 : Sat v c199 := rupSound (a:=c199) (hs:=[c165,c38,c125,c111,c34]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t38 v h) (parents_cons (t125 v h) (parents_cons (t111 v h) (parents_cons (t34 v h) (parents_nil v))))))
theorem t200 : Sat v c200 := rupSound (a:=c200) (hs:=[c198,c165,c199,c94,c116,c157]) (by decide +kernel) (parents_cons (t198 v h) (parents_cons (t165 v h) (parents_cons (t199 v h) (parents_cons (t94 v h) (parents_cons (t116 v h) (parents_cons (t157 v h) (parents_nil v)))))))
theorem t201 : Sat v c201 := rupSound (a:=c201) (hs:=[c165,c94,c116,c157]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t94 v h) (parents_cons (t116 v h) (parents_cons (t157 v h) (parents_nil v)))))
theorem t202 : Sat v c202 := rupSound (a:=c202) (hs:=[c165,c174,c201,c35,c125,c191,c66,c84,c79]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t174 v h) (parents_cons (t201 v h) (parents_cons (t35 v h) (parents_cons (t125 v h) (parents_cons (t191 v h) (parents_cons (t66 v h) (parents_cons (t84 v h) (parents_cons (t79 v h) (parents_nil v))))))))))
theorem t204 : Sat v c204 := rupSound (a:=c204) (hs:=[c33,c79,c44,c84,c39,c37,c92]) (by decide +kernel) (parents_cons (t33 v h) (parents_cons (t79 v h) (parents_cons (t44 v h) (parents_cons (t84 v h) (parents_cons (t39 v h) (parents_cons (t37 v h) (parents_cons (t92 v h) (parents_nil v))))))))
theorem t205 : Sat v c205 := rupSound (a:=c205) (hs:=[c200,c202,c176,c204,c164,c81,c44,c39,c92,c146,c37]) (by decide +kernel) (parents_cons (t200 v h) (parents_cons (t202 v h) (parents_cons (t176 v h) (parents_cons (t204 v h) (parents_cons (t164 v h) (parents_cons (t81 v h) (parents_cons (t44 v h) (parents_cons (t39 v h) (parents_cons (t92 v h) (parents_cons (t146 v h) (parents_cons (t37 v h) (parents_nil v))))))))))))
theorem t206 : Sat v c206 := rupSound (a:=c206) (hs:=[c196,c205]) (by decide +kernel) (parents_cons (t196 v h) (parents_cons (t205 v h) (parents_nil v)))
theorem t207 : Sat v c207 := rupSound (a:=c207) (hs:=[c176,c164,c66,c81,c35,c32]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t164 v h) (parents_cons (t66 v h) (parents_cons (t81 v h) (parents_cons (t35 v h) (parents_cons (t32 v h) (parents_nil v)))))))
theorem t208 : Sat v c208 := rupSound (a:=c208) (hs:=[c176,c173,c207,c33,c32,c92,c35,c191,c121,c134]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t173 v h) (parents_cons (t207 v h) (parents_cons (t33 v h) (parents_cons (t32 v h) (parents_cons (t92 v h) (parents_cons (t35 v h) (parents_cons (t191 v h) (parents_cons (t121 v h) (parents_cons (t134 v h) (parents_nil v)))))))))))
theorem t209 : Sat v c209 := rupSound (a:=c209) (hs:=[c176,c173,c208,c197,c38,c167,c111,c34]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t173 v h) (parents_cons (t208 v h) (parents_cons (t197 v h) (parents_cons (t38 v h) (parents_cons (t167 v h) (parents_cons (t111 v h) (parents_cons (t34 v h) (parents_nil v)))))))))
theorem t210 : Sat v c210 := rupSound (a:=c210) (hs:=[c209,c165,c201,c125,c199,c92,c35,c191,c157,c134]) (by decide +kernel) (parents_cons (t209 v h) (parents_cons (t165 v h) (parents_cons (t201 v h) (parents_cons (t125 v h) (parents_cons (t199 v h) (parents_cons (t92 v h) (parents_cons (t35 v h) (parents_cons (t191 v h) (parents_cons (t157 v h) (parents_cons (t134 v h) (parents_nil v)))))))))))
theorem t211 : Sat v c211 := rupSound (a:=c211) (hs:=[c38,c34,c32,c111]) (by decide +kernel) (parents_cons (t38 v h) (parents_cons (t34 v h) (parents_cons (t32 v h) (parents_cons (t111 v h) (parents_nil v)))))
theorem t212 : Sat v c212 := rupSound (a:=c212) (hs:=[c185,c195]) (by decide +kernel) (parents_cons (t185 v h) (parents_cons (t195 v h) (parents_nil v)))
theorem t213 : Sat v c213 := rupSound (a:=c213) (hs:=[c206,c210,c192,c180,c38,c211,c83,c108,c99,c88,c212]) (by decide +kernel) (parents_cons (t206 v h) (parents_cons (t210 v h) (parents_cons (t192 v h) (parents_cons (t180 v h) (parents_cons (t38 v h) (parents_cons (t211 v h) (parents_cons (t83 v h) (parents_cons (t108 v h) (parents_cons (t99 v h) (parents_cons (t88 v h) (parents_cons (t212 v h) (parents_nil v))))))))))))
theorem t214 : Sat v c214 := rupSound (a:=c214) (hs:=[c206,c210,c213,c166,c176,c173]) (by decide +kernel) (parents_cons (t206 v h) (parents_cons (t210 v h) (parents_cons (t213 v h) (parents_cons (t166 v h) (parents_cons (t176 v h) (parents_cons (t173 v h) (parents_nil v)))))))
theorem t215 : Sat v c215 := rupSound (a:=c215) (hs:=[c176,c166,c173,c193,c186,c36,c116,c65,c39,c64,c97,c75,c78]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t166 v h) (parents_cons (t173 v h) (parents_cons (t193 v h) (parents_cons (t186 v h) (parents_cons (t36 v h) (parents_cons (t116 v h) (parents_cons (t65 v h) (parents_cons (t39 v h) (parents_cons (t64 v h) (parents_cons (t97 v h) (parents_cons (t75 v h) (parents_cons (t78 v h) (parents_nil v))))))))))))))
theorem t216 : Sat v c216 := rupSound (a:=c216) (hs:=[c205,c210]) (by decide +kernel) (parents_cons (t205 v h) (parents_cons (t210 v h) (parents_nil v)))
theorem t217 : Sat v c217 := rupSound (a:=c217) (hs:=[c216,c215,c192,c180,c38,c108,c99,c64,c88,c111,c183,c154]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t215 v h) (parents_cons (t192 v h) (parents_cons (t180 v h) (parents_cons (t38 v h) (parents_cons (t108 v h) (parents_cons (t99 v h) (parents_cons (t64 v h) (parents_cons (t88 v h) (parents_cons (t111 v h) (parents_cons (t183 v h) (parents_cons (t154 v h) (parents_nil v)))))))))))))
theorem t218 : Sat v c218 := rupSound (a:=c218) (hs:=[c214,c216,c215,c192,c180,c38,c211,c217,c83,c181,c195,c15,c62,c22,c183,c27]) (by decide +kernel) (parents_cons (t214 v h) (parents_cons (t216 v h) (parents_cons (t215 v h) (parents_cons (t192 v h) (parents_cons (t180 v h) (parents_cons (t38 v h) (parents_cons (t211 v h) (parents_cons (t217 v h) (parents_cons (t83 v h) (parents_cons (t181 v h) (parents_cons (t195 v h) (parents_cons (t15 v h) (parents_cons (t62 v h) (parents_cons (t22 v h) (parents_cons (t183 v h) (parents_cons (t27 v h) (parents_nil v)))))))))))))))))
theorem t219 : Sat v c219 := rupSound (a:=c219) (hs:=[c63,c87,c128]) (by decide +kernel) (parents_cons (t63 v h) (parents_cons (t87 v h) (parents_cons (t128 v h) (parents_nil v))))
theorem t220 : Sat v c220 := rupSound (a:=c220) (hs:=[c38,c211,c143]) (by decide +kernel) (parents_cons (t38 v h) (parents_cons (t211 v h) (parents_cons (t143 v h) (parents_nil v))))
theorem t221 : Sat v c221 := rupSound (a:=c221) (hs:=[c219,c76,c220,c204,c66,c128,c35,c81,c32]) (by decide +kernel) (parents_cons (t219 v h) (parents_cons (t76 v h) (parents_cons (t220 v h) (parents_cons (t204 v h) (parents_cons (t66 v h) (parents_cons (t128 v h) (parents_cons (t35 v h) (parents_cons (t81 v h) (parents_cons (t32 v h) (parents_nil v))))))))))
theorem t223 : Sat v c223 := rupSound (a:=c223) (hs:=[c165,c116,c177,c29,c61,c58]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t116 v h) (parents_cons (t177 v h) (parents_cons (t29 v h) (parents_cons (t61 v h) (parents_cons (t58 v h) (parents_nil v)))))))
theorem t224 : Sat v c224 := rupSound (a:=c224) (hs:=[c165,c45,c179,c35,c191,c70]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t45 v h) (parents_cons (t179 v h) (parents_cons (t35 v h) (parents_cons (t191 v h) (parents_cons (t70 v h) (parents_nil v)))))))
theorem t225 : Sat v c225 := rupSound (a:=c225) (hs:=[c165,c224,c116,c177,c223,c97]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t224 v h) (parents_cons (t116 v h) (parents_cons (t177 v h) (parents_cons (t223 v h) (parents_cons (t97 v h) (parents_nil v)))))))
theorem t226 : Sat v c226 := rupSound (a:=c226) (hs:=[c174,c221]) (by decide +kernel) (parents_cons (t174 v h) (parents_cons (t221 v h) (parents_nil v)))
theorem t227 : Sat v c227 := rupSound (a:=c227) (hs:=[c116,c29,c154,c58,c61]) (by decide +kernel) (parents_cons (t116 v h) (parents_cons (t29 v h) (parents_cons (t154 v h) (parents_cons (t58 v h) (parents_cons (t61 v h) (parents_nil v))))))
theorem t228 : Sat v c228 := rupSound (a:=c228) (hs:=[c176,c63,c87,c164]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t63 v h) (parents_cons (t87 v h) (parents_cons (t164 v h) (parents_nil v)))))
theorem t229 : Sat v c229 := rupSound (a:=c229) (hs:=[c218,c226,c225,c176,c228,c227,c186,c31,c191,c204,c44,c146,c39]) (by decide +kernel) (parents_cons (t218 v h) (parents_cons (t226 v h) (parents_cons (t225 v h) (parents_cons (t176 v h) (parents_cons (t228 v h) (parents_cons (t227 v h) (parents_cons (t186 v h) (parents_cons (t31 v h) (parents_cons (t191 v h) (parents_cons (t204 v h) (parents_cons (t44 v h) (parents_cons (t146 v h) (parents_cons (t39 v h) (parents_nil v))))))))))))))
theorem t230 : Sat v c230 := rupSound (a:=c230) (hs:=[c229,c173,c225,c176]) (by decide +kernel) (parents_cons (t229 v h) (parents_cons (t173 v h) (parents_cons (t225 v h) (parents_cons (t176 v h) (parents_nil v)))))
theorem t231 : Sat v c231 := rupSound (a:=c231) (hs:=[c176,c230,c229,c218,c76,c172,c89,c103,c80]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t230 v h) (parents_cons (t229 v h) (parents_cons (t218 v h) (parents_cons (t76 v h) (parents_cons (t172 v h) (parents_cons (t89 v h) (parents_cons (t103 v h) (parents_cons (t80 v h) (parents_nil v))))))))))
theorem t232 : Sat v c232 := rupSound (a:=c232) (hs:=[c63,c66,c137,c38,c35]) (by decide +kernel) (parents_cons (t63 v h) (parents_cons (t66 v h) (parents_cons (t137 v h) (parents_cons (t38 v h) (parents_cons (t35 v h) (parents_nil v))))))
theorem t233 : Sat v c233 := rupSound (a:=c233) (hs:=[c230,c229,c218,c231,c63,c80,c232,c112,c83,c32]) (by decide +kernel) (parents_cons (t230 v h) (parents_cons (t229 v h) (parents_cons (t218 v h) (parents_cons (t231 v h) (parents_cons (t63 v h) (parents_cons (t80 v h) (parents_cons (t232 v h) (parents_cons (t112 v h) (parents_cons (t83 v h) (parents_cons (t32 v h) (parents_nil v)))))))))))
theorem t234 : Sat v c234 := rupSound (a:=c234) (hs:=[c94,c116,c121]) (by decide +kernel) (parents_cons (t94 v h) (parents_cons (t116 v h) (parents_cons (t121 v h) (parents_nil v))))
theorem t235 : Sat v c235 := rupSound (a:=c235) (hs:=[c218,c229,c230,c233,c234,c167,c232,c92,c76,c121,c59,c58]) (by decide +kernel) (parents_cons (t218 v h) (parents_cons (t229 v h) (parents_cons (t230 v h) (parents_cons (t233 v h) (parents_cons (t234 v h) (parents_cons (t167 v h) (parents_cons (t232 v h) (parents_cons (t92 v h) (parents_cons (t76 v h) (parents_cons (t121 v h) (parents_cons (t59 v h) (parents_cons (t58 v h) (parents_nil v)))))))))))))
theorem t236 : Sat v c236 := rupSound (a:=c236) (hs:=[c220,c235,c113,c115,c191,c120,c160,c89,c45,c86]) (by decide +kernel) (parents_cons (t220 v h) (parents_cons (t235 v h) (parents_cons (t113 v h) (parents_cons (t115 v h) (parents_cons (t191 v h) (parents_cons (t120 v h) (parents_cons (t160 v h) (parents_cons (t89 v h) (parents_cons (t45 v h) (parents_cons (t86 v h) (parents_nil v)))))))))))
theorem t237 : Sat v c237 := rupSound (a:=c237) (hs:=[c220,c236,c32,c143,c33,c112]) (by decide +kernel) (parents_cons (t220 v h) (parents_cons (t236 v h) (parents_cons (t32 v h) (parents_cons (t143 v h) (parents_cons (t33 v h) (parents_cons (t112 v h) (parents_nil v)))))))
theorem t238 : Sat v c238 := rupSound (a:=c238) (hs:=[c235,c237,c76,c63,c219,c228,c232,c112,c99,c32,c155,c43,c106]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t237 v h) (parents_cons (t76 v h) (parents_cons (t63 v h) (parents_cons (t219 v h) (parents_cons (t228 v h) (parents_cons (t232 v h) (parents_cons (t112 v h) (parents_cons (t99 v h) (parents_cons (t32 v h) (parents_cons (t155 v h) (parents_cons (t43 v h) (parents_cons (t106 v h) (parents_nil v))))))))))))))
theorem t239 : Sat v c239 := rupSound (a:=c239) (hs:=[c238,c235,c74,c79,c33,c90,c108,c38,c43,c99,c145,c160]) (by decide +kernel) (parents_cons (t238 v h) (parents_cons (t235 v h) (parents_cons (t74 v h) (parents_cons (t79 v h) (parents_cons (t33 v h) (parents_cons (t90 v h) (parents_cons (t108 v h) (parents_cons (t38 v h) (parents_cons (t43 v h) (parents_cons (t99 v h) (parents_cons (t145 v h) (parents_cons (t160 v h) (parents_nil v)))))))))))))
theorem t240 : Sat v c240 := rupSound (a:=c240) (hs:=[c59,c97,c62]) (by decide +kernel) (parents_cons (t59 v h) (parents_cons (t97 v h) (parents_cons (t62 v h) (parents_nil v))))
theorem t241 : Sat v c241 := rupSound (a:=c241) (hs:=[c141,c133,c36]) (by decide +kernel) (parents_cons (t141 v h) (parents_cons (t133 v h) (parents_cons (t36 v h) (parents_nil v))))
theorem t242 : Sat v c242 := rupSound (a:=c242) (hs:=[c235,c32,c239,c240,c30,c241,c38,c112,c33]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t32 v h) (parents_cons (t239 v h) (parents_cons (t240 v h) (parents_cons (t30 v h) (parents_cons (t241 v h) (parents_cons (t38 v h) (parents_cons (t112 v h) (parents_cons (t33 v h) (parents_nil v))))))))))
theorem t243 : Sat v c243 := rupSound (a:=c243) (hs:=[c235,c242,c113,c115,c153,c160,c106,c99]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t242 v h) (parents_cons (t113 v h) (parents_cons (t115 v h) (parents_cons (t153 v h) (parents_cons (t160 v h) (parents_cons (t106 v h) (parents_cons (t99 v h) (parents_nil v)))))))))
theorem t244 : Sat v c244 := rupSound (a:=c244) (hs:=[c72,c38,c138,c35]) (by decide +kernel) (parents_cons (t72 v h) (parents_cons (t38 v h) (parents_cons (t138 v h) (parents_cons (t35 v h) (parents_nil v)))))
theorem t245 : Sat v c245 := rupSound (a:=c245) (hs:=[c235,c238,c243,c64,c72,c244,c133,c145,c30]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t238 v h) (parents_cons (t243 v h) (parents_cons (t64 v h) (parents_cons (t72 v h) (parents_cons (t244 v h) (parents_cons (t133 v h) (parents_cons (t145 v h) (parents_cons (t30 v h) (parents_nil v))))))))))
theorem t246 : Sat v c246 := rupSound (a:=c246) (hs:=[c76,c30,c58,c59]) (by decide +kernel) (parents_cons (t76 v h) (parents_cons (t30 v h) (parents_cons (t58 v h) (parents_cons (t59 v h) (parents_nil v)))))
theorem t247 : Sat v c247 := rupSound (a:=c247) (hs:=[c176,c235,c115,c95,c170]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t235 v h) (parents_cons (t115 v h) (parents_cons (t95 v h) (parents_cons (t170 v h) (parents_nil v))))))
theorem t248 : Sat v c248 := rupSound (a:=c248) (hs:=[c76,c98,c77]) (by decide +kernel) (parents_cons (t76 v h) (parents_cons (t98 v h) (parents_cons (t77 v h) (parents_nil v))))
theorem t249 : Sat v c249 := rupSound (a:=c249) (hs:=[c235,c245,c174,c247,c40,c43,c248,c30,c32,c57,c153,c62]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t245 v h) (parents_cons (t174 v h) (parents_cons (t247 v h) (parents_cons (t40 v h) (parents_cons (t43 v h) (parents_cons (t248 v h) (parents_cons (t30 v h) (parents_cons (t32 v h) (parents_cons (t57 v h) (parents_cons (t153 v h) (parents_cons (t62 v h) (parents_nil v)))))))))))))
theorem t250 : Sat v c250 := rupSound (a:=c250) (hs:=[c165,c75,c99,c60,c61,c57,c102]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t75 v h) (parents_cons (t99 v h) (parents_cons (t60 v h) (parents_cons (t61 v h) (parents_cons (t57 v h) (parents_cons (t102 v h) (parents_nil v))))))))
theorem t251 : Sat v c251 := rupSound (a:=c251) (hs:=[c138,c112,c103]) (by decide +kernel) (parents_cons (t138 v h) (parents_cons (t112 v h) (parents_cons (t103 v h) (parents_nil v))))
theorem t252 : Sat v c252 := rupSound (a:=c252) (hs:=[c249,c235,c176,c224,c250,c172,c98,c61,c58,c251,c37,c133,c36]) (by decide +kernel) (parents_cons (t249 v h) (parents_cons (t235 v h) (parents_cons (t176 v h) (parents_cons (t224 v h) (parents_cons (t250 v h) (parents_cons (t172 v h) (parents_cons (t98 v h) (parents_cons (t61 v h) (parents_cons (t58 v h) (parents_cons (t251 v h) (parents_cons (t37 v h) (parents_cons (t133 v h) (parents_cons (t36 v h) (parents_nil v))))))))))))))
theorem t253 : Sat v c253 := rupSound (a:=c253) (hs:=[c235,c249,c93,c37,c133,c36]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t249 v h) (parents_cons (t93 v h) (parents_cons (t37 v h) (parents_cons (t133 v h) (parents_cons (t36 v h) (parents_nil v)))))))
theorem t254 : Sat v c254 := rupSound (a:=c254) (hs:=[c249,c235,c98,c61,c60,c58,c93,c253,c138,c112,c73]) (by decide +kernel) (parents_cons (t249 v h) (parents_cons (t235 v h) (parents_cons (t98 v h) (parents_cons (t61 v h) (parents_cons (t60 v h) (parents_cons (t58 v h) (parents_cons (t93 v h) (parents_cons (t253 v h) (parents_cons (t138 v h) (parents_cons (t112 v h) (parents_cons (t73 v h) (parents_nil v))))))))))))
theorem t255 : Sat v c255 := rupSound (a:=c255) (hs:=[c249,c252,c173,c254,c75,c250,c60,c228,c61,c148,c90,c79]) (by decide +kernel) (parents_cons (t249 v h) (parents_cons (t252 v h) (parents_cons (t173 v h) (parents_cons (t254 v h) (parents_cons (t75 v h) (parents_cons (t250 v h) (parents_cons (t60 v h) (parents_cons (t228 v h) (parents_cons (t61 v h) (parents_cons (t148 v h) (parents_cons (t90 v h) (parents_cons (t79 v h) (parents_nil v)))))))))))))
theorem t256 : Sat v c256 := rupSound (a:=c256) (hs:=[c255,c247,c39,c249,c173,c75,c97,c78]) (by decide +kernel) (parents_cons (t255 v h) (parents_cons (t247 v h) (parents_cons (t39 v h) (parents_cons (t249 v h) (parents_cons (t173 v h) (parents_cons (t75 v h) (parents_cons (t97 v h) (parents_cons (t78 v h) (parents_nil v)))))))))
theorem t257 : Sat v c257 := rupSound (a:=c257) (hs:=[c249,c255,c29,c247,c173,c39,c256,c58,c61,c59,c78]) (by decide +kernel) (parents_cons (t249 v h) (parents_cons (t255 v h) (parents_cons (t29 v h) (parents_cons (t247 v h) (parents_cons (t173 v h) (parents_cons (t39 v h) (parents_cons (t256 v h) (parents_cons (t58 v h) (parents_cons (t61 v h) (parents_cons (t59 v h) (parents_cons (t78 v h) (parents_nil v))))))))))))
theorem t258 : Sat v c258 := rupSound (a:=c258) (hs:=[c58,c61,c64,c150,c65]) (by decide +kernel) (parents_cons (t58 v h) (parents_cons (t61 v h) (parents_cons (t64 v h) (parents_cons (t150 v h) (parents_cons (t65 v h) (parents_nil v))))))
theorem t259 : Sat v c259 := rupSound (a:=c259) (hs:=[c29,c58,c61,c59,c78,c39,c227,c168,c91]) (by decide +kernel) (parents_cons (t29 v h) (parents_cons (t58 v h) (parents_cons (t61 v h) (parents_cons (t59 v h) (parents_cons (t78 v h) (parents_cons (t39 v h) (parents_cons (t227 v h) (parents_cons (t168 v h) (parents_cons (t91 v h) (parents_nil v))))))))))
theorem t260 : Sat v c260 := rupSound (a:=c260) (hs:=[c257,c29,c258,c58,c59,c61,c78,c39,c159,c100,c107,c80,c65,c259,c115,c111,c134]) (by decide +kernel) (parents_cons (t257 v h) (parents_cons (t29 v h) (parents_cons (t258 v h) (parents_cons (t58 v h) (parents_cons (t59 v h) (parents_cons (t61 v h) (parents_cons (t78 v h) (parents_cons (t39 v h) (parents_cons (t159 v h) (parents_cons (t100 v h) (parents_cons (t107 v h) (parents_cons (t80 v h) (parents_cons (t65 v h) (parents_cons (t259 v h) (parents_cons (t115 v h) (parents_cons (t111 v h) (parents_cons (t134 v h) (parents_nil v))))))))))))))))))
theorem t261 : Sat v c261 := rupSound (a:=c261) (hs:=[c257,c260,c119,c173,c29,c258,c115,c224,c100,c107,c80,c136,c111]) (by decide +kernel) (parents_cons (t257 v h) (parents_cons (t260 v h) (parents_cons (t119 v h) (parents_cons (t173 v h) (parents_cons (t29 v h) (parents_cons (t258 v h) (parents_cons (t115 v h) (parents_cons (t224 v h) (parents_cons (t100 v h) (parents_cons (t107 v h) (parents_cons (t80 v h) (parents_cons (t136 v h) (parents_cons (t111 v h) (parents_nil v))))))))))))))
theorem t262 : Sat v c262 := rupSound (a:=c262) (hs:=[c257,c24,c12,c7,c49,c26,c6,c19]) (by decide +kernel) (parents_cons (t257 v h) (parents_cons (t24 v h) (parents_cons (t12 v h) (parents_cons (t7 v h) (parents_cons (t49 v h) (parents_cons (t26 v h) (parents_cons (t6 v h) (parents_cons (t19 v h) (parents_nil v)))))))))
theorem t263 : Sat v c263 := rupSound (a:=c263) (hs:=[c4,c18,c47]) (by decide +kernel) (parents_cons (t4 v h) (parents_cons (t18 v h) (parents_cons (t47 v h) (parents_nil v))))
theorem t264 : Sat v c264 := rupSound (a:=c264) (hs:=[c28,c16,c21]) (by decide +kernel) (parents_cons (t28 v h) (parents_cons (t16 v h) (parents_cons (t21 v h) (parents_nil v))))
theorem t265 : Sat v c265 := rupSound (a:=c265) (hs:=[c257,c95,c263,c262,c100,c51]) (by decide +kernel) (parents_cons (t257 v h) (parents_cons (t95 v h) (parents_cons (t263 v h) (parents_cons (t262 v h) (parents_cons (t100 v h) (parents_cons (t51 v h) (parents_nil v)))))))
theorem t266 : Sat v c266 := rupSound (a:=c266) (hs:=[c260,c173,c261,c119,c114,c91,c264,c29,c127,c65,c145,c82,c265,c46,c70,c165]) (by decide +kernel) (parents_cons (t260 v h) (parents_cons (t173 v h) (parents_cons (t261 v h) (parents_cons (t119 v h) (parents_cons (t114 v h) (parents_cons (t91 v h) (parents_cons (t264 v h) (parents_cons (t29 v h) (parents_cons (t127 v h) (parents_cons (t65 v h) (parents_cons (t145 v h) (parents_cons (t82 v h) (parents_cons (t265 v h) (parents_cons (t46 v h) (parents_cons (t70 v h) (parents_cons (t165 v h) (parents_nil v)))))))))))))))))
theorem t267 : Sat v c267 := rupSound (a:=c267) (hs:=[c260,c173,c119,c261,c114,c91,c266,c112,c34,c37]) (by decide +kernel) (parents_cons (t260 v h) (parents_cons (t173 v h) (parents_cons (t119 v h) (parents_cons (t261 v h) (parents_cons (t114 v h) (parents_cons (t91 v h) (parents_cons (t266 v h) (parents_cons (t112 v h) (parents_cons (t34 v h) (parents_cons (t37 v h) (parents_nil v)))))))))))
theorem t269 : Sat v c269 := rupSound (a:=c269) (hs:=[c267,c98,c61,c58,c65,c149,c64]) (by decide +kernel) (parents_cons (t267 v h) (parents_cons (t98 v h) (parents_cons (t61 v h) (parents_cons (t58 v h) (parents_cons (t65 v h) (parents_cons (t149 v h) (parents_cons (t64 v h) (parents_nil v))))))))
theorem t270 : Sat v c270 := rupSound (a:=c270) (hs:=[c269,c267,c98,c61,c60,c36,c37,c138,c112,c73]) (by decide +kernel) (parents_cons (t269 v h) (parents_cons (t267 v h) (parents_cons (t98 v h) (parents_cons (t61 v h) (parents_cons (t60 v h) (parents_cons (t36 v h) (parents_cons (t37 v h) (parents_cons (t138 v h) (parents_cons (t112 v h) (parents_cons (t73 v h) (parents_nil v)))))))))))
theorem t271 : Sat v c271 := rupSound (a:=c271) (hs:=[c257,c267,c98,c61,c58,c270,c93,c224,c96,c100,c169,c105,c40]) (by decide +kernel) (parents_cons (t257 v h) (parents_cons (t267 v h) (parents_cons (t98 v h) (parents_cons (t61 v h) (parents_cons (t58 v h) (parents_cons (t270 v h) (parents_cons (t93 v h) (parents_cons (t224 v h) (parents_cons (t96 v h) (parents_cons (t100 v h) (parents_cons (t169 v h) (parents_cons (t105 v h) (parents_cons (t40 v h) (parents_nil v))))))))))))))
theorem t272 : Sat v c272 := rupSound (a:=c272) (hs:=[c271,c75,c57,c29,c60]) (by decide +kernel) (parents_cons (t271 v h) (parents_cons (t75 v h) (parents_cons (t57 v h) (parents_cons (t29 v h) (parents_cons (t60 v h) (parents_nil v))))))
theorem t274 : Sat v c274 := rupSound (a:=c274) (hs:=[c271,c75,c60,c61,c272,c148,c150,c65]) (by decide +kernel) (parents_cons (t271 v h) (parents_cons (t75 v h) (parents_cons (t60 v h) (parents_cons (t61 v h) (parents_cons (t272 v h) (parents_cons (t148 v h) (parents_cons (t150 v h) (parents_cons (t65 v h) (parents_nil v)))))))))
theorem t275 : Sat v c275 := rupSound (a:=c275) (hs:=[c257,c10,c18,c41]) (by decide +kernel) (parents_cons (t257 v h) (parents_cons (t10 v h) (parents_cons (t18 v h) (parents_cons (t41 v h) (parents_nil v)))))
theorem t276 : Sat v c276 := rupSound (a:=c276) (hs:=[c31,c34,c13,c109,c2]) (by decide +kernel) (parents_cons (t31 v h) (parents_cons (t34 v h) (parents_cons (t13 v h) (parents_cons (t109 v h) (parents_cons (t2 v h) (parents_nil v))))))
theorem t277 : Sat v c277 := rupSound (a:=c277) (hs:=[c224,c271,c75,c60,c61,c274,c63,c276,c275,c40,c78,c173]) (by decide +kernel) (parents_cons (t224 v h) (parents_cons (t271 v h) (parents_cons (t75 v h) (parents_cons (t60 v h) (parents_cons (t61 v h) (parents_cons (t274 v h) (parents_cons (t63 v h) (parents_cons (t276 v h) (parents_cons (t275 v h) (parents_cons (t40 v h) (parents_cons (t78 v h) (parents_cons (t173 v h) (parents_nil v)))))))))))))
theorem t278 : Sat v c278 := rupSound (a:=c278) (hs:=[c277,c115,c272,c37,c35,c134]) (by decide +kernel) (parents_cons (t277 v h) (parents_cons (t115 v h) (parents_cons (t272 v h) (parents_cons (t37 v h) (parents_cons (t35 v h) (parents_cons (t134 v h) (parents_nil v)))))))
theorem t280 : Sat v c280 := rupSound (a:=c280) (hs:=[c272,c271,c31,c277,c97,c278,c34,c63,c65,c150]) (by decide +kernel) (parents_cons (t272 v h) (parents_cons (t271 v h) (parents_cons (t31 v h) (parents_cons (t277 v h) (parents_cons (t97 v h) (parents_cons (t278 v h) (parents_cons (t34 v h) (parents_cons (t63 v h) (parents_cons (t65 v h) (parents_cons (t150 v h) (parents_nil v)))))))))))
theorem t281 : Sat v c281 := rupSound (a:=c281) (hs:=[c272,c271,c63,c65,c274,c150,c97]) (by decide +kernel) (parents_cons (t272 v h) (parents_cons (t271 v h) (parents_cons (t63 v h) (parents_cons (t65 v h) (parents_cons (t274 v h) (parents_cons (t150 v h) (parents_cons (t97 v h) (parents_nil v))))))))
theorem t282 : Sat v c282 := rupSound (a:=c282) (hs:=[c257,c271,c280,c281,c112,c37,c36,c34,c71,c274,c91,c225,c46,c104,c85,c171,c80]) (by decide +kernel) (parents_cons (t257 v h) (parents_cons (t271 v h) (parents_cons (t280 v h) (parents_cons (t281 v h) (parents_cons (t112 v h) (parents_cons (t37 v h) (parents_cons (t36 v h) (parents_cons (t34 v h) (parents_cons (t71 v h) (parents_cons (t274 v h) (parents_cons (t91 v h) (parents_cons (t225 v h) (parents_cons (t46 v h) (parents_cons (t104 v h) (parents_cons (t85 v h) (parents_cons (t171 v h) (parents_cons (t80 v h) (parents_nil v))))))))))))))))))
theorem t283 : Sat v c283 := rupSound (a:=c283) (hs:=[c282,c39,c43,c174]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t39 v h) (parents_cons (t43 v h) (parents_cons (t174 v h) (parents_nil v)))))
theorem t284 : Sat v c284 := rupSound (a:=c284) (hs:=[c257,c282,c66,c30,c246,c97,c240,c74,c232,c32,c94,c112,c283,c78,c83,c80,c175,c166,c46,c69]) (by decide +kernel) (parents_cons (t257 v h) (parents_cons (t282 v h) (parents_cons (t66 v h) (parents_cons (t30 v h) (parents_cons (t246 v h) (parents_cons (t97 v h) (parents_cons (t240 v h) (parents_cons (t74 v h) (parents_cons (t232 v h) (parents_cons (t32 v h) (parents_cons (t94 v h) (parents_cons (t112 v h) (parents_cons (t283 v h) (parents_cons (t78 v h) (parents_cons (t83 v h) (parents_cons (t80 v h) (parents_cons (t175 v h) (parents_cons (t166 v h) (parents_cons (t46 v h) (parents_cons (t69 v h) (parents_nil v)))))))))))))))))))))
theorem t285 : Sat v c285 := rupSound (a:=c285) (hs:=[c282,c166,c46,c69]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t166 v h) (parents_cons (t46 v h) (parents_cons (t69 v h) (parents_nil v)))))
theorem t286 : Sat v c286 := rupSound (a:=c286) (hs:=[c282,c257,c284,c66,c112,c133,c285,c175,c159,c114]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t257 v h) (parents_cons (t284 v h) (parents_cons (t66 v h) (parents_cons (t112 v h) (parents_cons (t133 v h) (parents_cons (t285 v h) (parents_cons (t175 v h) (parents_cons (t159 v h) (parents_cons (t114 v h) (parents_nil v)))))))))))
theorem t287 : Sat v c287 := rupSound (a:=c287) (hs:=[c282,c211,c38,c174,c80,c83]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t211 v h) (parents_cons (t38 v h) (parents_cons (t174 v h) (parents_cons (t80 v h) (parents_cons (t83 v h) (parents_nil v)))))))
theorem t288 : Sat v c288 := rupSound (a:=c288) (hs:=[c282,c284,c66,c286,c35,c115,c287,c121,c226,c64,c74,c240]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t284 v h) (parents_cons (t66 v h) (parents_cons (t286 v h) (parents_cons (t35 v h) (parents_cons (t115 v h) (parents_cons (t287 v h) (parents_cons (t121 v h) (parents_cons (t226 v h) (parents_cons (t64 v h) (parents_cons (t74 v h) (parents_cons (t240 v h) (parents_nil v)))))))))))))
theorem t289 : Sat v c289 := rupSound (a:=c289) (hs:=[c282,c257,c288,c284,c66,c35,c38,c287,c133,c175,c169,c96]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t257 v h) (parents_cons (t288 v h) (parents_cons (t284 v h) (parents_cons (t66 v h) (parents_cons (t35 v h) (parents_cons (t38 v h) (parents_cons (t287 v h) (parents_cons (t133 v h) (parents_cons (t175 v h) (parents_cons (t169 v h) (parents_cons (t96 v h) (parents_nil v)))))))))))))
theorem t290 : Sat v c290 := rupSound (a:=c290) (hs:=[c282,c66,c284,c288,c289,c112,c116,c133]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t66 v h) (parents_cons (t284 v h) (parents_cons (t288 v h) (parents_cons (t289 v h) (parents_cons (t112 v h) (parents_cons (t116 v h) (parents_cons (t133 v h) (parents_nil v)))))))))
theorem t291 : Sat v c291 := rupSound (a:=c291) (hs:=[c282,c290,c257,c32,c33,c36,c38,c285,c175,c116,c114,c159]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t290 v h) (parents_cons (t257 v h) (parents_cons (t32 v h) (parents_cons (t33 v h) (parents_cons (t36 v h) (parents_cons (t38 v h) (parents_cons (t285 v h) (parents_cons (t175 v h) (parents_cons (t116 v h) (parents_cons (t114 v h) (parents_cons (t159 v h) (parents_nil v)))))))))))))
theorem t292 : Sat v c292 := rupSound (a:=c292) (hs:=[c290,c282,c32,c33,c38,c36,c291,c145,c133,c30]) (by decide +kernel) (parents_cons (t290 v h) (parents_cons (t282 v h) (parents_cons (t32 v h) (parents_cons (t33 v h) (parents_cons (t38 v h) (parents_cons (t36 v h) (parents_cons (t291 v h) (parents_cons (t145 v h) (parents_cons (t133 v h) (parents_cons (t30 v h) (parents_nil v)))))))))))
theorem t293 : Sat v c293 := rupSound (a:=c293) (hs:=[c292,c290,c111]) (by decide +kernel) (parents_cons (t292 v h) (parents_cons (t290 v h) (parents_cons (t111 v h) (parents_nil v))))
theorem t294 : Sat v c294 := rupSound (a:=c294) (hs:=[c293,c282,c38]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t282 v h) (parents_cons (t38 v h) (parents_nil v))))
theorem t295 : Sat v c295 := rupSound (a:=c295) (hs:=[c294,c292,c35]) (by decide +kernel) (parents_cons (t294 v h) (parents_cons (t292 v h) (parents_cons (t35 v h) (parents_nil v))))
theorem t296 : Sat v c296 := rupSound (a:=c296) (hs:=[c294,c290,c33]) (by decide +kernel) (parents_cons (t294 v h) (parents_cons (t290 v h) (parents_cons (t33 v h) (parents_nil v))))
theorem t297 : Sat v c297 := rupSound (a:=c297) (hs:=[c282,c295,c293,c292,c30,c134,c115]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t295 v h) (parents_cons (t293 v h) (parents_cons (t292 v h) (parents_cons (t30 v h) (parents_cons (t134 v h) (parents_cons (t115 v h) (parents_nil v))))))))
theorem t298 : Sat v c298 := rupSound (a:=c298) (hs:=[c292,c290,c257,c293,c115,c163,c159,c136]) (by decide +kernel) (parents_cons (t292 v h) (parents_cons (t290 v h) (parents_cons (t257 v h) (parents_cons (t293 v h) (parents_cons (t115 v h) (parents_cons (t163 v h) (parents_cons (t159 v h) (parents_cons (t136 v h) (parents_nil v)))))))))
theorem t299 : Sat v c299 := rupSound (a:=c299) (hs:=[c296,c293,c282,c292,c240,c232,c144]) (by decide +kernel) (parents_cons (t296 v h) (parents_cons (t293 v h) (parents_cons (t282 v h) (parents_cons (t292 v h) (parents_cons (t240 v h) (parents_cons (t232 v h) (parents_cons (t144 v h) (parents_nil v))))))))
theorem t300 : Sat v c300 := rupSound (a:=c300) (hs:=[c297,c282,c298,c166,c299,c76,c100,c59,c101,c62]) (by decide +kernel) (parents_cons (t297 v h) (parents_cons (t282 v h) (parents_cons (t298 v h) (parents_cons (t166 v h) (parents_cons (t299 v h) (parents_cons (t76 v h) (parents_cons (t100 v h) (parents_cons (t59 v h) (parents_cons (t101 v h) (parents_cons (t62 v h) (parents_nil v)))))))))))
theorem t301 : Sat v c301 := rupSound (a:=c301) (hs:=[c300,c296,c282,c92]) (by decide +kernel) (parents_cons (t300 v h) (parents_cons (t296 v h) (parents_cons (t282 v h) (parents_cons (t92 v h) (parents_nil v)))))
theorem t302 : Sat v c302 := rupSound (a:=c302) (hs:=[c297,c292,c301,c282,c57,c153,c62]) (by decide +kernel) (parents_cons (t297 v h) (parents_cons (t292 v h) (parents_cons (t301 v h) (parents_cons (t282 v h) (parents_cons (t57 v h) (parents_cons (t153 v h) (parents_cons (t62 v h) (parents_nil v))))))))
theorem t304 : Sat v c304 := rupSound (a:=c304) (hs:=[c302,c300,c98]) (by decide +kernel) (parents_cons (t302 v h) (parents_cons (t300 v h) (parents_cons (t98 v h) (parents_nil v))))
theorem t306 : Sat v c306 := rupSound (a:=c306) (hs:=[c282,c302,c304,c297,c166,c100,c101]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t302 v h) (parents_cons (t304 v h) (parents_cons (t297 v h) (parents_cons (t166 v h) (parents_cons (t100 v h) (parents_cons (t101 v h) (parents_nil v))))))))
theorem t307 : Sat v c307 := rupSound (a:=c307) (hs:=[c306,c257,c175]) (by decide +kernel) (parents_cons (t306 v h) (parents_cons (t257 v h) (parents_cons (t175 v h) (parents_nil v))))
theorem t311 : Sat v c311 := rupSound (a:=c311) (hs:=[c307,c282,c174]) (by decide +kernel) (parents_cons (t307 v h) (parents_cons (t282 v h) (parents_cons (t174 v h) (parents_nil v))))
theorem t312 : Sat v c312 := rupSound (a:=c312) (hs:=[c307,c300,c40]) (by decide +kernel) (parents_cons (t307 v h) (parents_cons (t300 v h) (parents_cons (t40 v h) (parents_nil v))))
theorem t314 : Sat v c314 := rupSound (a:=c314) (hs:=[c311,c312,c300,c302,c282,c248]) (by decide +kernel) (parents_cons (t311 v h) (parents_cons (t312 v h) (parents_cons (t300 v h) (parents_cons (t302 v h) (parents_cons (t282 v h) (parents_cons (t248 v h) (parents_nil v)))))))
theorem no_assignment : False := by simpa [Sat,c314] using t314 v h
#print axioms no_assignment
end Case04
end PrimeCover
