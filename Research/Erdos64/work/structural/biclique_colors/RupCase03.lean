import UnitProof

namespace PrimeCover
namespace Case03
set_option maxRecDepth 8192

def c1 : Clause := [(0,true),(14,true),(17,true)]
def c2 : Clause := [(17,false),(14,false),(0,false)]
def c3 : Clause := [(1,true),(16,true),(17,true)]
def c4 : Clause := [(17,false),(16,false),(1,false)]
def c5 : Clause := [(2,true),(14,true),(21,true)]
def c6 : Clause := [(21,false),(14,false),(2,false)]
def c7 : Clause := [(1,true),(3,true),(26,true)]
def c8 : Clause := [(26,false),(3,false),(1,false)]
def c9 : Clause := [(7,true),(16,true),(26,true)]
def c10 : Clause := [(26,false),(16,false),(7,false)]
def c11 : Clause := [(17,true),(22,true),(26,true)]
def c12 : Clause := [(26,false),(22,false),(17,false)]
def c13 : Clause := [(4,true),(14,true),(25,true)]
def c14 : Clause := [(25,false),(14,false),(4,false)]
def c15 : Clause := [(2,true),(5,true),(32,true),(36,true)]
def c16 : Clause := [(36,false),(32,false),(5,false),(2,false)]
def c17 : Clause := [(5,true),(16,true),(24,true)]
def c18 : Clause := [(24,false),(16,false),(5,false)]
def c20 : Clause := [(36,false),(28,false),(5,false),(0,false)]
def c21 : Clause := [(0,true),(6,true),(27,true)]
def c22 : Clause := [(27,false),(6,false),(0,false)]
def c23 : Clause := [(8,true),(14,true),(27,true)]
def c24 : Clause := [(27,false),(14,false),(8,false)]
def c25 : Clause := [(17,true),(23,true),(27,true)]
def c26 : Clause := [(27,false),(23,false),(17,false)]
def c27 : Clause := [(3,true),(6,true),(35,true)]
def c28 : Clause := [(35,false),(6,false),(3,false)]
def c29 : Clause := [(3,true),(7,true),(17,true)]
def c30 : Clause := [(17,false),(7,false),(3,false)]
def c31 : Clause := [(5,true),(7,true),(22,true),(28,true)]
def c32 : Clause := [(28,false),(22,false),(7,false),(5,false)]
def c33 : Clause := [(6,true),(7,true),(17,true),(35,true)]
def c34 : Clause := [(35,false),(17,false),(7,false),(6,false)]
def c35 : Clause := [(3,true),(8,true),(17,true),(35,true)]
def c36 : Clause := [(35,false),(17,false),(8,false),(3,false)]
def c37 : Clause := [(6,true),(8,true),(17,true)]
def c38 : Clause := [(17,false),(8,false),(6,false)]
def c39 : Clause := [(4,true),(8,true),(23,true),(29,true)]
def c40 : Clause := [(29,false),(23,false),(8,false),(4,false)]
def c41 : Clause := [(3,true),(9,true),(21,true)]
def c42 : Clause := [(21,false),(9,false),(3,false)]
def c43 : Clause := [(1,true),(9,true),(18,true),(29,true)]
def c44 : Clause := [(29,false),(18,false),(9,false),(1,false)]
def c45 : Clause := [(5,true),(9,true),(22,true),(32,true)]
def c46 : Clause := [(32,false),(22,false),(9,false),(5,false)]
def c47 : Clause := [(5,true),(10,true),(20,true),(36,true)]
def c48 : Clause := [(36,false),(20,false),(10,false),(5,false)]
def c49 : Clause := [(6,true),(10,true),(19,true)]
def c50 : Clause := [(19,false),(10,false),(6,false)]
def c51 : Clause := [(6,true),(11,true),(20,true)]
def c53 : Clause := [(3,true),(12,true),(18,true)]
def c54 : Clause := [(18,false),(12,false),(3,false)]
def c55 : Clause := [(4,true),(12,true),(21,true),(36,true)]
def c56 : Clause := [(36,false),(21,false),(12,false),(4,false)]
def c57 : Clause := [(2,true),(16,true),(23,true),(34,true)]
def c58 : Clause := [(34,false),(23,false),(16,false),(2,false)]
def c59 : Clause := [(3,true),(13,true),(25,true)]
def c60 : Clause := [(25,false),(13,false),(3,false)]
def c61 : Clause := [(12,true),(13,true),(34,true),(35,true)]
def c62 : Clause := [(35,false),(34,false),(13,false),(12,false)]
def c63 : Clause := [(9,true),(16,true),(34,true),(35,true)]
def c64 : Clause := [(35,false),(34,false),(16,false),(9,false)]
def c65 : Clause := [(21,true),(22,true),(34,true),(35,true)]
def c66 : Clause := [(35,false),(34,false),(22,false),(21,false)]
def c67 : Clause := [(18,true),(25,true),(34,true),(35,true)]
def c68 : Clause := [(35,false),(34,false),(25,false),(18,false)]
def c69 : Clause := [(1,true),(14,true),(17,true),(36,true)]
def c70 : Clause := [(36,false),(17,false),(14,false),(1,false)]
def c71 : Clause := [(0,true),(16,true),(17,true),(36,true)]
def c72 : Clause := [(36,false),(17,false),(16,false),(0,false)]
def c73 : Clause := [(5,true),(14,true),(24,true),(36,true)]
def c75 : Clause := [(6,true),(14,true),(23,true)]
def c76 : Clause := [(23,false),(14,false),(6,false)]
def c78 : Clause := [(35,false),(33,false),(14,false),(11,false)]
def c79 : Clause := [(10,true),(15,true),(33,true),(35,true)]
def c80 : Clause := [(35,false),(33,false),(15,false),(10,false)]
def c81 : Clause := [(12,true),(14,true),(30,true)]
def c82 : Clause := [(30,false),(14,false),(12,false)]
def c83 : Clause := [(6,true),(15,true),(24,true)]
def c84 : Clause := [(24,false),(15,false),(6,false)]
def c85 : Clause := [(0,true),(15,true),(23,true),(28,true)]
def c86 : Clause := [(28,false),(23,false),(15,false),(0,false)]
def c87 : Clause := [(3,true),(15,true),(24,true),(35,true)]
def c88 : Clause := [(35,false),(24,false),(15,false),(3,false)]
def c89 : Clause := [(9,true),(15,true),(32,true),(35,true)]
def c90 : Clause := [(35,false),(32,false),(15,false),(9,false)]
def c91 : Clause := [(3,true),(16,true),(22,true)]
def c92 : Clause := [(22,false),(16,false),(3,false)]
def c93 : Clause := [(4,true),(16,true),(25,true),(36,true)]
def c94 : Clause := [(36,false),(25,false),(16,false),(4,false)]
def c95 : Clause := [(10,true),(16,true),(31,true)]
def c96 : Clause := [(31,false),(16,false),(10,false)]
def c97 : Clause := [(14,true),(16,true),(36,true)]
def c98 : Clause := [(36,false),(16,false),(14,false)]
def c99 : Clause := [(4,true),(13,true),(18,true),(30,true)]
def c100 : Clause := [(30,false),(18,false),(13,false),(4,false)]
def c101 : Clause := [(2,true),(9,true),(22,true),(36,true)]
def c102 : Clause := [(36,false),(22,false),(9,false),(2,false)]
def c105 : Clause := [(5,true),(15,true),(19,true),(31,true)]
def c106 : Clause := [(31,false),(19,false),(15,false),(5,false)]
def c109 : Clause := [(2,true),(9,true),(20,true),(33,true)]
def c110 : Clause := [(33,false),(20,false),(9,false),(2,false)]
def c111 : Clause := [(1,true),(8,true),(21,true),(34,true)]
def c112 : Clause := [(34,false),(21,false),(8,false),(1,false)]
def c113 : Clause := [(5,true),(15,true),(21,true),(34,true)]
def c114 : Clause := [(34,false),(21,false),(15,false),(5,false)]
def c115 : Clause := [(6,true),(12,true),(25,true),(34,true)]
def c116 : Clause := [(34,false),(25,false),(12,false),(6,false)]
def c118 : Clause := [(36,false),(22,false),(7,false),(0,false)]
def c119 : Clause := [(6,true),(16,true),(22,true),(35,true)]
def c120 : Clause := [(35,false),(22,false),(16,false),(6,false)]
def c121 : Clause := [(1,true),(8,true),(22,true),(35,true)]
def c122 : Clause := [(35,false),(22,false),(8,false),(1,false)]
def c123 : Clause := [(3,true),(14,true),(22,true),(36,true)]
def c124 : Clause := [(36,false),(22,false),(14,false),(3,false)]
def c129 : Clause := [(1,true),(8,true),(23,true),(36,true)]
def c130 : Clause := [(36,false),(23,false),(8,false),(1,false)]
def c131 : Clause := [(3,true),(14,true),(23,true),(35,true)]
def c132 : Clause := [(35,false),(23,false),(14,false),(3,false)]
def c137 : Clause := [(0,true),(7,true),(23,true),(35,true)]
def c138 : Clause := [(35,false),(23,false),(7,false),(0,false)]
def c139 : Clause := [(6,true),(16,true),(23,true),(36,true)]
def c140 : Clause := [(36,false),(23,false),(16,false),(6,false)]
def c141 : Clause := [(22,true),(23,true),(35,true),(36,true)]
def c142 : Clause := [(36,false),(35,false),(23,false),(22,false)]
def c143 : Clause := [(17,true),(24,true),(28,true)]
def c144 : Clause := [(28,false),(24,false),(17,false)]
def c145 : Clause := [(21,true),(24,true),(32,true)]
def c146 : Clause := [(32,false),(24,false),(21,false)]
def c147 : Clause := [(17,true),(25,true),(29,true)]
def c148 : Clause := [(29,false),(25,false),(17,false)]
def c149 : Clause := [(16,false),(23,false),(21,true),(34,false),(36,false)]
def c150 : Clause := [(23,false),(21,true),(17,true),(26,false),(34,false),(35,false),(36,false)]
def c151 : Clause := [(12,false),(23,true),(25,false),(30,false),(34,false)]
def c152 : Clause := [(23,true),(17,true),(25,false),(26,false),(30,false),(34,false),(35,false),(36,false)]
def c153 : Clause := [(3,false),(24,true),(23,false),(17,true),(28,false),(35,false)]
def c154 : Clause := [(25,false),(26,false),(28,false),(29,false),(30,false),(32,false),(34,false),(35,false),(36,false)]
def c155 : Clause := [(23,false),(26,false),(27,false),(28,false),(32,false),(34,false),(35,false),(36,false)]
def c156 : Clause := [(3,true),(17,true),(22,true),(26,false)]
def c157 : Clause := [(17,true),(22,true),(23,true),(26,false),(35,false),(36,false)]
def c158 : Clause := [(6,true),(24,true),(21,false),(23,true),(34,false),(36,false)]
def c159 : Clause := [(21,false),(23,true),(25,true),(30,false),(32,false),(34,false),(35,false),(36,false)]
def c160 : Clause := [(3,true),(21,true),(25,true),(26,false),(29,false),(34,false),(35,false)]
def c161 : Clause := [(26,false),(27,false),(28,false),(29,false),(30,false),(31,false),(32,false),(33,false),(34,false),(35,false),(36,false)]
def c162 : Clause := [(16,true),(3,false),(26,true),(35,false)]
def c163 : Clause := [(3,false),(21,true),(26,true),(34,false),(35,false),(36,false)]
def c164 : Clause := [(21,true),(26,true),(29,false),(30,false),(34,false),(35,false),(36,false)]
def c165 : Clause := [(27,false),(28,false),(36,false),(29,false),(30,false),(31,false),(32,false),(33,false),(34,false),(35,false)]
def c166 : Clause := [(3,true),(22,true),(26,true)]
def c167 : Clause := [(26,true),(27,true),(29,false),(30,false),(34,false),(35,false),(36,false)]
def c168 : Clause := [(3,false),(17,false),(23,false),(27,true),(35,false)]
def c169 : Clause := [(17,false),(23,false),(22,true),(27,true),(35,false),(36,false)]
def c170 : Clause := [(21,false),(25,true),(26,false),(27,true),(28,false),(30,false),(32,false),(34,false),(35,false),(36,false)]
def c171 : Clause := [(17,true),(21,true),(26,false),(27,true),(34,false),(35,false),(36,false)]
def c172 : Clause := [(28,false),(29,false),(36,false),(35,false),(30,false),(31,false),(32,false),(33,false),(34,false)]
def c173 : Clause := [(17,false),(26,false),(21,true),(28,true),(29,false),(31,false),(32,false),(33,false),(34,false),(35,false),(36,false)]
def c174 : Clause := [(21,true),(29,false),(30,false),(31,false),(32,false),(33,false),(34,false),(35,false),(36,false)]
def c175 : Clause := [(29,false),(30,false),(36,false),(35,false),(34,false),(31,false),(32,false),(33,false)]
def c176 : Clause := [(23,false),(17,false),(22,true),(35,false),(36,false)]
def c177 : Clause := [(23,true),(21,false),(30,false),(32,false),(34,false),(35,false),(36,false)]
def c178 : Clause := [(21,false),(30,false),(32,false),(34,false),(35,false),(36,false)]
def c179 : Clause := [(23,false),(17,true),(21,true),(34,false),(35,false),(36,false)]
def c180 : Clause := [(17,true),(21,true),(29,true),(30,false),(34,false),(35,false),(36,false)]
def c181 : Clause := [(26,true),(17,false),(21,true),(34,false),(35,false),(36,false)]
def c182 : Clause := [(3,true),(22,true),(21,true),(34,false),(35,false)]
def c183 : Clause := [(15,true),(23,true),(6,true),(17,false)]
def c184 : Clause := [(23,true),(3,false),(17,false),(31,false),(33,false),(35,false),(36,false)]
def c185 : Clause := [(30,false),(31,false),(36,false),(35,false),(34,false),(33,false),(32,false)]
def c186 : Clause := [(17,false),(21,true),(31,false),(33,false),(34,false),(35,false),(36,false)]
def c187 : Clause := [(6,true),(23,true),(17,true)]
def c188 : Clause := [(29,true),(23,true),(17,true)]
def c189 : Clause := [(17,true),(21,true),(36,false),(34,false),(35,false)]
def c190 : Clause := [(21,true),(31,false),(36,false),(33,false),(34,false),(35,false)]
def c191 : Clause := [(17,true),(24,true),(22,true),(35,false),(36,false)]
def c192 : Clause := [(31,false),(32,false),(36,false),(35,false),(34,false),(33,false)]
def c193 : Clause := [(21,false),(32,false),(34,false),(35,false),(36,false)]
def c194 : Clause := [(32,false),(33,false),(36,false),(35,false),(34,false)]
def c195 : Clause := [(21,true),(32,true),(34,false),(35,false),(36,false)]
def c196 : Clause := [(3,false),(23,true),(17,false),(21,false),(32,true),(34,false),(35,false)]
def c197 : Clause := [(25,true),(14,true),(3,true),(34,false),(35,false)]
def c198 : Clause := [(17,false),(32,true),(34,false),(35,false),(36,false)]
def c199 : Clause := [(32,true),(34,false),(36,false),(35,false)]
def c200 : Clause := [(32,false),(34,false),(36,false),(35,false)]
def c201 : Clause := [(34,false),(35,false),(36,false)]
def c202 : Clause := [(3,false),(17,false),(21,true),(34,true),(35,false)]
def c203 : Clause := [(3,true),(21,true),(32,false),(35,false),(36,false)]
def c204 : Clause := [(21,true),(32,false),(35,false),(36,false)]
def c205 : Clause := [(17,true),(32,false),(35,false),(36,false)]
def c206 : Clause := [(23,false),(17,false),(35,false),(36,false)]
def c207 : Clause := [(16,true),(23,true),(24,true),(32,false),(34,true),(36,false)]
def c208 : Clause := [(25,false),(16,false),(23,true),(17,false),(36,false)]
def c209 : Clause := [(32,false),(35,false),(36,false)]
def c210 : Clause := [(16,false),(17,false),(35,false),(36,false)]
def c211 : Clause := [(6,false),(16,true),(17,false),(35,false)]
def c212 : Clause := [(17,false),(35,false),(36,false)]
def c213 : Clause := [(6,true),(1,false),(17,true),(36,false)]
def c214 : Clause := [(16,true),(35,false),(36,false)]
def c215 : Clause := [(6,false),(35,false),(36,false)]
def c216 : Clause := [(35,false),(36,false)]
def c217 : Clause := [(6,true),(16,false),(17,true),(35,true)]
def c218 : Clause := [(16,false),(17,true),(36,false)]
def c219 : Clause := [(27,false),(17,true),(36,false)]
def c220 : Clause := [(1,false),(17,true),(36,false)]
def c221 : Clause := [(17,true),(36,false)]
def c222 : Clause := [(6,false),(14,true),(36,false)]
def c223 : Clause := [(1,false),(36,false)]
def c224 : Clause := [(16,true),(6,true),(36,false)]
def c225 : Clause := [(6,true),(36,false)]
def c226 : Clause := [(36,false)]
def c227 : Clause := [(24,false),(14,false),(6,false),(17,false)]
def c228 : Clause := [(34,true),(24,true),(23,true),(35,true),(16,true)]
def c229 : Clause := [(16,true),(6,false),(17,false)]
def c230 : Clause := [(6,false),(17,false)]
def c231 : Clause := [(35,true),(34,true),(21,true),(16,false),(6,true)]
def c232 : Clause := [(3,true),(14,true),(1,true),(17,false)]
def c233 : Clause := [(21,true),(35,true),(14,true),(16,false),(6,true)]
def c234 : Clause := [(25,true),(34,true),(35,true),(3,false),(6,true)]
def c235 : Clause := [(14,true),(16,false),(17,false)]
def c236 : Clause := [(16,false),(17,false)]
def c237 : Clause := [(17,false)]
def c238 : Clause := [(34,true),(35,true),(6,true),(14,false)]
def c239 : Clause := [(25,false),(21,true),(3,false),(14,false)]
def c240 : Clause := [(25,true),(23,false),(16,true)]
def c241 : Clause := [(3,false),(23,false),(16,true)]
def c242 : Clause := [(23,false),(16,true)]
def c243 : Clause := [(16,true)]
def c244 : Clause := [(23,true),(3,true),(14,false)]
def c245 : Clause := [(3,true),(14,false)]
def c246 : Clause := [(23,false),(14,false)]
def c247 : Clause := [(14,false)]
def c248 : Clause := [(1,true)]
def c249 : Clause := [(0,true)]
def c250 : Clause := [(3,false)]
def c251 : Clause := [(7,true)]
def c252 : Clause := [(22,true)]
def c254 : Clause := [(23,true)]
def c255 : Clause := [(35,false)]
def c256 : Clause := [(6,true)]
def c260 : Clause := [(5,false)]
def c261 : Clause := [(24,true)]
def c262 : Clause := [(15,false)]
def c263 : Clause := [(10,false)]
def c264 : Clause := [(33,true)]
def c266 : Clause := [(20,true)]
def c267 : Clause := [(32,true)]
def c270 : Clause := [(21,false)]
def c271 : Clause := [(2,true)]
def c273 : Clause := [(34,true)]
def c274 : Clause := []

def root (i : Nat) : Clause := (if i < 68 then (if i < 34 then (if i < 17 then (if i < 9 then (if i < 5 then (if i < 3 then (if i < 2 then c1 else c2) else (if i < 4 then c3 else c4)) else (if i < 7 then (if i < 6 then c5 else c6) else (if i < 8 then c7 else c8))) else (if i < 13 then (if i < 11 then (if i < 10 then c9 else c10) else (if i < 12 then c11 else c12)) else (if i < 15 then (if i < 14 then c13 else c14) else (if i < 16 then c15 else c16)))) else (if i < 26 then (if i < 22 then (if i < 20 then (if i < 18 then c17 else c18) else (if i < 21 then c20 else c21)) else (if i < 24 then (if i < 23 then c22 else c23) else (if i < 25 then c24 else c25))) else (if i < 30 then (if i < 28 then (if i < 27 then c26 else c27) else (if i < 29 then c28 else c29)) else (if i < 32 then (if i < 31 then c30 else c31) else (if i < 33 then c32 else c33))))) else (if i < 50 then (if i < 42 then (if i < 38 then (if i < 36 then (if i < 35 then c34 else c35) else (if i < 37 then c36 else c37)) else (if i < 40 then (if i < 39 then c38 else c39) else (if i < 41 then c40 else c41))) else (if i < 46 then (if i < 44 then (if i < 43 then c42 else c43) else (if i < 45 then c44 else c45)) else (if i < 48 then (if i < 47 then c46 else c47) else (if i < 49 then c48 else c49)))) else (if i < 59 then (if i < 55 then (if i < 53 then (if i < 51 then c50 else c51) else (if i < 54 then c53 else c54)) else (if i < 57 then (if i < 56 then c55 else c56) else (if i < 58 then c57 else c58))) else (if i < 63 then (if i < 61 then (if i < 60 then c59 else c60) else (if i < 62 then c61 else c62)) else (if i < 65 then (if i < 64 then c63 else c64) else (if i < 66 then c65 else (if i < 67 then c66 else c67))))))) else (if i < 105 then (if i < 86 then (if i < 78 then (if i < 72 then (if i < 70 then (if i < 69 then c68 else c69) else (if i < 71 then c70 else c71)) else (if i < 75 then (if i < 73 then c72 else c73) else (if i < 76 then c75 else c76))) else (if i < 82 then (if i < 80 then (if i < 79 then c78 else c79) else (if i < 81 then c80 else c81)) else (if i < 84 then (if i < 83 then c82 else c83) else (if i < 85 then c84 else c85)))) else (if i < 94 then (if i < 90 then (if i < 88 then (if i < 87 then c86 else c87) else (if i < 89 then c88 else c89)) else (if i < 92 then (if i < 91 then c90 else c91) else (if i < 93 then c92 else c93))) else (if i < 98 then (if i < 96 then (if i < 95 then c94 else c95) else (if i < 97 then c96 else c97)) else (if i < 100 then (if i < 99 then c98 else c99) else (if i < 101 then c100 else (if i < 102 then c101 else c102)))))) else (if i < 124 then (if i < 115 then (if i < 111 then (if i < 109 then (if i < 106 then c105 else c106) else (if i < 110 then c109 else c110)) else (if i < 113 then (if i < 112 then c111 else c112) else (if i < 114 then c113 else c114))) else (if i < 120 then (if i < 118 then (if i < 116 then c115 else c116) else (if i < 119 then c118 else c119)) else (if i < 122 then (if i < 121 then c120 else c121) else (if i < 123 then c122 else c123)))) else (if i < 140 then (if i < 132 then (if i < 130 then (if i < 129 then c124 else c129) else (if i < 131 then c130 else c131)) else (if i < 138 then (if i < 137 then c132 else c137) else (if i < 139 then c138 else c139))) else (if i < 144 then (if i < 142 then (if i < 141 then c140 else c141) else (if i < 143 then c142 else c143)) else (if i < 146 then (if i < 145 then c144 else c145) else (if i < 147 then c146 else (if i < 148 then c147 else c148))))))))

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
theorem t53 : Sat v c53 := h 53
theorem t54 : Sat v c54 := h 54
theorem t55 : Sat v c55 := h 55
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
theorem t67 : Sat v c67 := h 67
theorem t68 : Sat v c68 := h 68
theorem t69 : Sat v c69 := h 69
theorem t70 : Sat v c70 := h 70
theorem t71 : Sat v c71 := h 71
theorem t72 : Sat v c72 := h 72
theorem t73 : Sat v c73 := h 73
theorem t75 : Sat v c75 := h 75
theorem t76 : Sat v c76 := h 76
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
theorem t105 : Sat v c105 := h 105
theorem t106 : Sat v c106 := h 106
theorem t109 : Sat v c109 := h 109
theorem t110 : Sat v c110 := h 110
theorem t111 : Sat v c111 := h 111
theorem t112 : Sat v c112 := h 112
theorem t113 : Sat v c113 := h 113
theorem t114 : Sat v c114 := h 114
theorem t115 : Sat v c115 := h 115
theorem t116 : Sat v c116 := h 116
theorem t118 : Sat v c118 := h 118
theorem t119 : Sat v c119 := h 119
theorem t120 : Sat v c120 := h 120
theorem t121 : Sat v c121 := h 121
theorem t122 : Sat v c122 := h 122
theorem t123 : Sat v c123 := h 123
theorem t124 : Sat v c124 := h 124
theorem t129 : Sat v c129 := h 129
theorem t130 : Sat v c130 := h 130
theorem t131 : Sat v c131 := h 131
theorem t132 : Sat v c132 := h 132
theorem t137 : Sat v c137 := h 137
theorem t138 : Sat v c138 := h 138
theorem t139 : Sat v c139 := h 139
theorem t140 : Sat v c140 := h 140
theorem t141 : Sat v c141 := h 141
theorem t142 : Sat v c142 := h 142
theorem t143 : Sat v c143 := h 143
theorem t144 : Sat v c144 := h 144
theorem t145 : Sat v c145 := h 145
theorem t146 : Sat v c146 := h 146
theorem t147 : Sat v c147 := h 147
theorem t148 : Sat v c148 := h 148
theorem t149 : Sat v c149 := rupSound (a:=c149) (hs:=[c98,c58,c5]) (by decide +kernel) (parents_cons (t98 v h) (parents_cons (t58 v h) (parents_cons (t5 v h) (parents_nil v))))
theorem t150 : Sat v c150 := rupSound (a:=c150) (hs:=[c142,c149,c3,c91,c8]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t149 v h) (parents_cons (t3 v h) (parents_cons (t91 v h) (parents_cons (t8 v h) (parents_nil v))))))
theorem t151 : Sat v c151 := rupSound (a:=c151) (hs:=[c116,c82,c75]) (by decide +kernel) (parents_cons (t116 v h) (parents_cons (t82 v h) (parents_cons (t75 v h) (parents_nil v))))
theorem t152 : Sat v c152 := rupSound (a:=c152) (hs:=[c68,c151,c53,c8,c28,c3,c75,c98]) (by decide +kernel) (parents_cons (t68 v h) (parents_cons (t151 v h) (parents_cons (t53 v h) (parents_cons (t8 v h) (parents_cons (t28 v h) (parents_cons (t3 v h) (parents_cons (t75 v h) (parents_cons (t98 v h) (parents_nil v)))))))))
theorem t153 : Sat v c153 := rupSound (a:=c153) (hs:=[c28,c132,c83,c1,c86]) (by decide +kernel) (parents_cons (t28 v h) (parents_cons (t132 v h) (parents_cons (t83 v h) (parents_cons (t1 v h) (parents_cons (t86 v h) (parents_nil v))))))
theorem t154 : Sat v c154 := rupSound (a:=c154) (hs:=[c148,c152,c142,c150,c146,c153,c29,c91,c10]) (by decide +kernel) (parents_cons (t148 v h) (parents_cons (t152 v h) (parents_cons (t142 v h) (parents_cons (t150 v h) (parents_cons (t146 v h) (parents_cons (t153 v h) (parents_cons (t29 v h) (parents_cons (t91 v h) (parents_cons (t10 v h) (parents_nil v))))))))))
theorem t155 : Sat v c155 := rupSound (a:=c155) (hs:=[c26,c142,c150,c146,c153,c29,c91,c10]) (by decide +kernel) (parents_cons (t26 v h) (parents_cons (t142 v h) (parents_cons (t150 v h) (parents_cons (t146 v h) (parents_cons (t153 v h) (parents_cons (t29 v h) (parents_cons (t91 v h) (parents_cons (t10 v h) (parents_nil v)))))))))
theorem t156 : Sat v c156 := rupSound (a:=c156) (hs:=[c29,c91,c10]) (by decide +kernel) (parents_cons (t29 v h) (parents_cons (t91 v h) (parents_cons (t10 v h) (parents_nil v))))
theorem t157 : Sat v c157 := rupSound (a:=c157) (hs:=[c156,c8,c28,c3,c75,c98]) (by decide +kernel) (parents_cons (t156 v h) (parents_cons (t8 v h) (parents_cons (t28 v h) (parents_cons (t3 v h) (parents_cons (t75 v h) (parents_cons (t98 v h) (parents_nil v)))))))
theorem t158 : Sat v c158 := rupSound (a:=c158) (hs:=[c83,c75,c114,c98,c17]) (by decide +kernel) (parents_cons (t83 v h) (parents_cons (t75 v h) (parents_cons (t114 v h) (parents_cons (t98 v h) (parents_cons (t17 v h) (parents_nil v))))))
theorem t159 : Sat v c159 := rupSound (a:=c159) (hs:=[c66,c146,c158,c28,c59,c91,c62,c98,c53,c13,c100]) (by decide +kernel) (parents_cons (t66 v h) (parents_cons (t146 v h) (parents_cons (t158 v h) (parents_cons (t28 v h) (parents_cons (t59 v h) (parents_cons (t91 v h) (parents_cons (t62 v h) (parents_cons (t98 v h) (parents_cons (t53 v h) (parents_cons (t13 v h) (parents_cons (t100 v h) (parents_nil v))))))))))))
theorem t160 : Sat v c160 := rupSound (a:=c160) (hs:=[c59,c41,c62,c64,c53,c91,c44,c12,c3]) (by decide +kernel) (parents_cons (t59 v h) (parents_cons (t41 v h) (parents_cons (t62 v h) (parents_cons (t64 v h) (parents_cons (t53 v h) (parents_cons (t91 v h) (parents_cons (t44 v h) (parents_cons (t12 v h) (parents_cons (t3 v h) (parents_nil v))))))))))
theorem t161 : Sat v c161 := rupSound (a:=c161) (hs:=[c154,c155,c159,c160,c8,c28,c75,c98,c78,c3,c51,c144,c17,c83,c48,c106,c49]) (by decide +kernel) (parents_cons (t154 v h) (parents_cons (t155 v h) (parents_cons (t159 v h) (parents_cons (t160 v h) (parents_cons (t8 v h) (parents_cons (t28 v h) (parents_cons (t75 v h) (parents_cons (t98 v h) (parents_cons (t78 v h) (parents_cons (t3 v h) (parents_cons (t51 v h) (parents_cons (t144 v h) (parents_cons (t17 v h) (parents_cons (t83 v h) (parents_cons (t48 v h) (parents_cons (t106 v h) (parents_cons (t49 v h) (parents_nil v))))))))))))))))))
theorem t162 : Sat v c162 := rupSound (a:=c162) (hs:=[c28,c9,c30,c11,c3,c37,c122]) (by decide +kernel) (parents_cons (t28 v h) (parents_cons (t9 v h) (parents_cons (t30 v h) (parents_cons (t11 v h) (parents_cons (t3 v h) (parents_cons (t37 v h) (parents_cons (t122 v h) (parents_nil v))))))))
theorem t163 : Sat v c163 := rupSound (a:=c163) (hs:=[c28,c162,c98,c149,c75]) (by decide +kernel) (parents_cons (t28 v h) (parents_cons (t162 v h) (parents_cons (t98 v h) (parents_cons (t149 v h) (parents_cons (t75 v h) (parents_nil v))))))
theorem t164 : Sat v c164 := rupSound (a:=c164) (hs:=[c163,c7,c41,c44,c64,c53,c91,c82,c102,c5]) (by decide +kernel) (parents_cons (t163 v h) (parents_cons (t7 v h) (parents_cons (t41 v h) (parents_cons (t44 v h) (parents_cons (t64 v h) (parents_cons (t53 v h) (parents_cons (t91 v h) (parents_cons (t82 v h) (parents_cons (t102 v h) (parents_cons (t5 v h) (parents_nil v)))))))))))
theorem t165 : Sat v c165 := rupSound (a:=c165) (hs:=[c161,c164,c66,c11,c26,c148,c159]) (by decide +kernel) (parents_cons (t161 v h) (parents_cons (t164 v h) (parents_cons (t66 v h) (parents_cons (t11 v h) (parents_cons (t26 v h) (parents_cons (t148 v h) (parents_cons (t159 v h) (parents_nil v))))))))
theorem t166 : Sat v c166 := rupSound (a:=c166) (hs:=[c11,c7,c91,c4]) (by decide +kernel) (parents_cons (t11 v h) (parents_cons (t7 v h) (parents_cons (t91 v h) (parents_cons (t4 v h) (parents_nil v)))))
theorem t167 : Sat v c167 := rupSound (a:=c167) (hs:=[c164,c66,c11,c166,c28,c162,c21,c72]) (by decide +kernel) (parents_cons (t164 v h) (parents_cons (t66 v h) (parents_cons (t11 v h) (parents_cons (t166 v h) (parents_cons (t28 v h) (parents_cons (t162 v h) (parents_cons (t21 v h) (parents_cons (t72 v h) (parents_nil v)))))))))
theorem t168 : Sat v c168 := rupSound (a:=c168) (hs:=[c36,c132,c23]) (by decide +kernel) (parents_cons (t36 v h) (parents_cons (t132 v h) (parents_cons (t23 v h) (parents_nil v))))
theorem t169 : Sat v c169 := rupSound (a:=c169) (hs:=[c168,c91,c140,c72,c21]) (by decide +kernel) (parents_cons (t168 v h) (parents_cons (t91 v h) (parents_cons (t140 v h) (parents_cons (t72 v h) (parents_cons (t21 v h) (parents_nil v))))))
theorem t170 : Sat v c170 := rupSound (a:=c170) (hs:=[c66,c146,c159,c169,c156,c153]) (by decide +kernel) (parents_cons (t66 v h) (parents_cons (t146 v h) (parents_cons (t159 v h) (parents_cons (t169 v h) (parents_cons (t156 v h) (parents_cons (t153 v h) (parents_nil v)))))))
theorem t171 : Sat v c171 := rupSound (a:=c171) (hs:=[c25,c150]) (by decide +kernel) (parents_cons (t25 v h) (parents_cons (t150 v h) (parents_nil v)))
theorem t172 : Sat v c172 := rupSound (a:=c172) (hs:=[c165,c167,c154,c170,c160,c28,c21,c20,c171,c144,c72,c17]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t167 v h) (parents_cons (t154 v h) (parents_cons (t170 v h) (parents_cons (t160 v h) (parents_cons (t28 v h) (parents_cons (t21 v h) (parents_cons (t20 v h) (parents_cons (t171 v h) (parents_cons (t144 v h) (parents_cons (t72 v h) (parents_cons (t17 v h) (parents_nil v)))))))))))))
theorem t173 : Sat v c173 := rupSound (a:=c173) (hs:=[c12,c148,c160,c28,c30,c31,c16,c5,c78,c132,c2,c51,c85,c48,c106,c49]) (by decide +kernel) (parents_cons (t12 v h) (parents_cons (t148 v h) (parents_cons (t160 v h) (parents_cons (t28 v h) (parents_cons (t30 v h) (parents_cons (t31 v h) (parents_cons (t16 v h) (parents_cons (t5 v h) (parents_cons (t78 v h) (parents_cons (t132 v h) (parents_cons (t2 v h) (parents_cons (t51 v h) (parents_cons (t85 v h) (parents_cons (t48 v h) (parents_cons (t106 v h) (parents_cons (t49 v h) (parents_nil v)))))))))))))))))
theorem t174 : Sat v c174 := rupSound (a:=c174) (hs:=[c172,c164,c173,c150,c152,c157,c160,c124,c28,c75]) (by decide +kernel) (parents_cons (t172 v h) (parents_cons (t164 v h) (parents_cons (t173 v h) (parents_cons (t150 v h) (parents_cons (t152 v h) (parents_cons (t157 v h) (parents_cons (t160 v h) (parents_cons (t124 v h) (parents_cons (t28 v h) (parents_cons (t75 v h) (parents_nil v)))))))))))
theorem t175 : Sat v c175 := rupSound (a:=c175) (hs:=[c172,c174,c66,c146,c143,c148,c159,c26,c169]) (by decide +kernel) (parents_cons (t172 v h) (parents_cons (t174 v h) (parents_cons (t66 v h) (parents_cons (t146 v h) (parents_cons (t143 v h) (parents_cons (t148 v h) (parents_cons (t159 v h) (parents_cons (t26 v h) (parents_cons (t169 v h) (parents_nil v))))))))))
theorem t176 : Sat v c176 := rupSound (a:=c176) (hs:=[c26,c169]) (by decide +kernel) (parents_cons (t26 v h) (parents_cons (t169 v h) (parents_nil v)))
theorem t177 : Sat v c177 := rupSound (a:=c177) (hs:=[c146,c159,c158,c68,c151,c28,c53]) (by decide +kernel) (parents_cons (t146 v h) (parents_cons (t159 v h) (parents_cons (t158 v h) (parents_cons (t68 v h) (parents_cons (t151 v h) (parents_cons (t28 v h) (parents_cons (t53 v h) (parents_nil v))))))))
theorem t178 : Sat v c178 := rupSound (a:=c178) (hs:=[c66,c146,c177,c176,c11,c143,c153,c156]) (by decide +kernel) (parents_cons (t66 v h) (parents_cons (t146 v h) (parents_cons (t177 v h) (parents_cons (t176 v h) (parents_cons (t11 v h) (parents_cons (t143 v h) (parents_cons (t153 v h) (parents_cons (t156 v h) (parents_nil v)))))))))
theorem t179 : Sat v c179 := rupSound (a:=c179) (hs:=[c142,c150,c11]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t150 v h) (parents_cons (t11 v h) (parents_nil v))))
theorem t180 : Sat v c180 := rupSound (a:=c180) (hs:=[c147,c68,c179,c152,c151,c163,c53]) (by decide +kernel) (parents_cons (t147 v h) (parents_cons (t68 v h) (parents_cons (t179 v h) (parents_cons (t152 v h) (parents_cons (t151 v h) (parents_cons (t163 v h) (parents_cons (t53 v h) (parents_nil v))))))))
theorem t181 : Sat v c181 := rupSound (a:=c181) (hs:=[c163,c7,c41,c166,c70,c102,c5]) (by decide +kernel) (parents_cons (t163 v h) (parents_cons (t7 v h) (parents_cons (t41 v h) (parents_cons (t166 v h) (parents_cons (t70 v h) (parents_cons (t102 v h) (parents_cons (t5 v h) (parents_nil v))))))))
theorem t182 : Sat v c182 := rupSound (a:=c182) (hs:=[c41,c91,c64]) (by decide +kernel) (parents_cons (t41 v h) (parents_cons (t91 v h) (parents_cons (t64 v h) (parents_nil v))))
theorem t183 : Sat v c183 := rupSound (a:=c183) (hs:=[c75,c2,c85,c83,c144]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t2 v h) (parents_cons (t85 v h) (parents_cons (t83 v h) (parents_cons (t144 v h) (parents_nil v))))))
theorem t184 : Sat v c184 := rupSound (a:=c184) (hs:=[c28,c75,c98,c183,c80,c88,c49,c17,c106]) (by decide +kernel) (parents_cons (t28 v h) (parents_cons (t75 v h) (parents_cons (t98 v h) (parents_cons (t183 v h) (parents_cons (t80 v h) (parents_cons (t88 v h) (parents_cons (t49 v h) (parents_cons (t17 v h) (parents_cons (t106 v h) (parents_nil v))))))))))
theorem t185 : Sat v c185 := rupSound (a:=c185) (hs:=[c175,c178,c180,c181,c12,c182,c184,c176]) (by decide +kernel) (parents_cons (t175 v h) (parents_cons (t178 v h) (parents_cons (t180 v h) (parents_cons (t181 v h) (parents_cons (t12 v h) (parents_cons (t182 v h) (parents_cons (t184 v h) (parents_cons (t176 v h) (parents_nil v)))))))))
theorem t186 : Sat v c186 := rupSound (a:=c186) (hs:=[c181,c12,c176,c182,c184]) (by decide +kernel) (parents_cons (t181 v h) (parents_cons (t12 v h) (parents_cons (t176 v h) (parents_cons (t182 v h) (parents_cons (t184 v h) (parents_nil v))))))
theorem t187 : Sat v c187 := rupSound (a:=c187) (hs:=[c25,c37,c75,c24]) (by decide +kernel) (parents_cons (t25 v h) (parents_cons (t37 v h) (parents_cons (t75 v h) (parents_cons (t24 v h) (parents_nil v)))))
theorem t188 : Sat v c188 := rupSound (a:=c188) (hs:=[c25,c187,c22,c1,c24,c147,c39,c14]) (by decide +kernel) (parents_cons (t25 v h) (parents_cons (t187 v h) (parents_cons (t22 v h) (parents_cons (t1 v h) (parents_cons (t24 v h) (parents_cons (t147 v h) (parents_cons (t39 v h) (parents_cons (t14 v h) (parents_nil v)))))))))
theorem t189 : Sat v c189 := rupSound (a:=c189) (hs:=[c179,c187,c28,c41,c64,c3,c188,c44,c53,c62,c116,c59]) (by decide +kernel) (parents_cons (t179 v h) (parents_cons (t187 v h) (parents_cons (t28 v h) (parents_cons (t41 v h) (parents_cons (t64 v h) (parents_cons (t3 v h) (parents_cons (t188 v h) (parents_cons (t44 v h) (parents_cons (t53 v h) (parents_cons (t62 v h) (parents_cons (t116 v h) (parents_cons (t59 v h) (parents_nil v)))))))))))))
theorem t190 : Sat v c190 := rupSound (a:=c190) (hs:=[c186,c189]) (by decide +kernel) (parents_cons (t186 v h) (parents_cons (t189 v h) (parents_nil v)))
theorem t191 : Sat v c191 := rupSound (a:=c191) (hs:=[c11,c143,c157,c156,c153]) (by decide +kernel) (parents_cons (t11 v h) (parents_cons (t143 v h) (parents_cons (t157 v h) (parents_cons (t156 v h) (parents_cons (t153 v h) (parents_nil v))))))
theorem t192 : Sat v c192 := rupSound (a:=c192) (hs:=[c185,c190,c66,c146,c191,c176,c158,c184,c91,c98,c81,c56,c116,c13]) (by decide +kernel) (parents_cons (t185 v h) (parents_cons (t190 v h) (parents_cons (t66 v h) (parents_cons (t146 v h) (parents_cons (t191 v h) (parents_cons (t176 v h) (parents_cons (t158 v h) (parents_cons (t184 v h) (parents_cons (t91 v h) (parents_cons (t98 v h) (parents_cons (t81 v h) (parents_cons (t56 v h) (parents_cons (t116 v h) (parents_cons (t13 v h) (parents_nil v)))))))))))))))
theorem t193 : Sat v c193 := rupSound (a:=c193) (hs:=[c66,c146,c178,c191,c176,c158,c28,c91,c98,c81,c56,c116,c13]) (by decide +kernel) (parents_cons (t66 v h) (parents_cons (t146 v h) (parents_cons (t178 v h) (parents_cons (t191 v h) (parents_cons (t176 v h) (parents_cons (t158 v h) (parents_cons (t28 v h) (parents_cons (t91 v h) (parents_cons (t98 v h) (parents_cons (t81 v h) (parents_cons (t56 v h) (parents_cons (t116 v h) (parents_cons (t13 v h) (parents_nil v))))))))))))))
theorem t194 : Sat v c194 := rupSound (a:=c194) (hs:=[c192,c193,c189,c181,c12,c182,c176,c28,c75,c183,c98,c80,c95]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t193 v h) (parents_cons (t189 v h) (parents_cons (t181 v h) (parents_cons (t12 v h) (parents_cons (t182 v h) (parents_cons (t176 v h) (parents_cons (t28 v h) (parents_cons (t75 v h) (parents_cons (t183 v h) (parents_cons (t98 v h) (parents_cons (t80 v h) (parents_cons (t95 v h) (parents_nil v))))))))))))))
theorem t195 : Sat v c195 := rupSound (a:=c195) (hs:=[c145,c189,c181,c12,c182,c176,c28,c88,c183]) (by decide +kernel) (parents_cons (t145 v h) (parents_cons (t189 v h) (parents_cons (t181 v h) (parents_cons (t12 v h) (parents_cons (t182 v h) (parents_cons (t176 v h) (parents_cons (t28 v h) (parents_cons (t88 v h) (parents_cons (t183 v h) (parents_nil v))))))))))
theorem t196 : Sat v c196 := rupSound (a:=c196) (hs:=[c66,c42,c28,c45,c183,c114]) (by decide +kernel) (parents_cons (t66 v h) (parents_cons (t42 v h) (parents_cons (t28 v h) (parents_cons (t45 v h) (parents_cons (t183 v h) (parents_cons (t114 v h) (parents_nil v)))))))
theorem t197 : Sat v c197 := rupSound (a:=c197) (hs:=[c59,c13,c62,c53,c81,c100]) (by decide +kernel) (parents_cons (t59 v h) (parents_cons (t13 v h) (parents_cons (t62 v h) (parents_cons (t53 v h) (parents_cons (t81 v h) (parents_cons (t100 v h) (parents_nil v)))))))
theorem t198 : Sat v c198 := rupSound (a:=c198) (hs:=[c195,c66,c176,c196,c91,c98,c75,c38,c197,c148,c94,c39]) (by decide +kernel) (parents_cons (t195 v h) (parents_cons (t66 v h) (parents_cons (t176 v h) (parents_cons (t196 v h) (parents_cons (t91 v h) (parents_cons (t98 v h) (parents_cons (t75 v h) (parents_cons (t38 v h) (parents_cons (t197 v h) (parents_cons (t148 v h) (parents_cons (t94 v h) (parents_cons (t39 v h) (parents_nil v)))))))))))))
theorem t199 : Sat v c199 := rupSound (a:=c199) (hs:=[c195,c66,c198,c11,c191,c156,c8,c42,c3,c45,c18]) (by decide +kernel) (parents_cons (t195 v h) (parents_cons (t66 v h) (parents_cons (t198 v h) (parents_cons (t11 v h) (parents_cons (t191 v h) (parents_cons (t156 v h) (parents_cons (t8 v h) (parents_cons (t42 v h) (parents_cons (t3 v h) (parents_cons (t45 v h) (parents_cons (t18 v h) (parents_nil v))))))))))))
theorem t200 : Sat v c200 := rupSound (a:=c200) (hs:=[c194,c193,c189,c181,c12,c182,c176,c28,c75,c183,c98,c88,c90,c17,c16,c109,c48,c49,c95,c106]) (by decide +kernel) (parents_cons (t194 v h) (parents_cons (t193 v h) (parents_cons (t189 v h) (parents_cons (t181 v h) (parents_cons (t12 v h) (parents_cons (t182 v h) (parents_cons (t176 v h) (parents_cons (t28 v h) (parents_cons (t75 v h) (parents_cons (t183 v h) (parents_cons (t98 v h) (parents_cons (t88 v h) (parents_cons (t90 v h) (parents_cons (t17 v h) (parents_cons (t16 v h) (parents_cons (t109 v h) (parents_cons (t48 v h) (parents_cons (t49 v h) (parents_cons (t95 v h) (parents_cons (t106 v h) (parents_nil v)))))))))))))))))))))
theorem t201 : Sat v c201 := rupSound (a:=c201) (hs:=[c199,c200]) (by decide +kernel) (parents_cons (t199 v h) (parents_cons (t200 v h) (parents_nil v)))
theorem t202 : Sat v c202 := rupSound (a:=c202) (hs:=[c36,c111,c8,c4,c162]) (by decide +kernel) (parents_cons (t36 v h) (parents_cons (t111 v h) (parents_cons (t8 v h) (parents_cons (t4 v h) (parents_cons (t162 v h) (parents_nil v))))))
theorem t203 : Sat v c203 := rupSound (a:=c203) (hs:=[c201,c41,c90,c113,c16,c46,c5,c91,c98]) (by decide +kernel) (parents_cons (t201 v h) (parents_cons (t41 v h) (parents_cons (t90 v h) (parents_cons (t113 v h) (parents_cons (t16 v h) (parents_cons (t46 v h) (parents_cons (t5 v h) (parents_cons (t91 v h) (parents_cons (t98 v h) (parents_nil v))))))))))
theorem t204 : Sat v c204 := rupSound (a:=c204) (hs:=[c201,c203,c28,c202,c37,c187,c130,c142,c3,c191,c88,c18,c113]) (by decide +kernel) (parents_cons (t201 v h) (parents_cons (t203 v h) (parents_cons (t28 v h) (parents_cons (t202 v h) (parents_cons (t37 v h) (parents_cons (t187 v h) (parents_cons (t130 v h) (parents_cons (t142 v h) (parents_cons (t3 v h) (parents_cons (t191 v h) (parents_cons (t88 v h) (parents_cons (t18 v h) (parents_cons (t113 v h) (parents_nil v))))))))))))))
theorem t205 : Sat v c205 := rupSound (a:=c205) (hs:=[c204,c146,c201,c191,c142,c25,c187,c22,c120,c1,c57,c6]) (by decide +kernel) (parents_cons (t204 v h) (parents_cons (t146 v h) (parents_cons (t201 v h) (parents_cons (t191 v h) (parents_cons (t142 v h) (parents_cons (t25 v h) (parents_cons (t187 v h) (parents_cons (t22 v h) (parents_cons (t120 v h) (parents_cons (t1 v h) (parents_cons (t57 v h) (parents_cons (t6 v h) (parents_nil v)))))))))))))
theorem t206 : Sat v c206 := rupSound (a:=c206) (hs:=[c142,c176]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t176 v h) (parents_nil v)))
theorem t207 : Sat v c207 := rupSound (a:=c207) (hs:=[c17,c57,c16]) (by decide +kernel) (parents_cons (t17 v h) (parents_cons (t57 v h) (parents_cons (t16 v h) (parents_nil v))))
theorem t208 : Sat v c208 := rupSound (a:=c208) (hs:=[c98,c75,c38,c148,c94,c39]) (by decide +kernel) (parents_cons (t98 v h) (parents_cons (t75 v h) (parents_cons (t38 v h) (parents_cons (t148 v h) (parents_cons (t94 v h) (parents_cons (t39 v h) (parents_nil v)))))))
theorem t209 : Sat v c209 := rupSound (a:=c209) (hs:=[c201,c204,c146,c205,c206,c207,c98,c75,c28,c208,c59,c13,c56,c53,c81,c100]) (by decide +kernel) (parents_cons (t201 v h) (parents_cons (t204 v h) (parents_cons (t146 v h) (parents_cons (t205 v h) (parents_cons (t206 v h) (parents_cons (t207 v h) (parents_cons (t98 v h) (parents_cons (t75 v h) (parents_cons (t28 v h) (parents_cons (t208 v h) (parents_cons (t59 v h) (parents_cons (t13 v h) (parents_cons (t56 v h) (parents_cons (t53 v h) (parents_cons (t81 v h) (parents_cons (t100 v h) (parents_nil v)))))))))))))))))
theorem t210 : Sat v c210 := rupSound (a:=c210) (hs:=[c206,c201,c98,c4,c208,c75,c13,c28,c38,c59,c111,c56,c53,c81,c100]) (by decide +kernel) (parents_cons (t206 v h) (parents_cons (t201 v h) (parents_cons (t98 v h) (parents_cons (t4 v h) (parents_cons (t208 v h) (parents_cons (t75 v h) (parents_cons (t13 v h) (parents_cons (t28 v h) (parents_cons (t38 v h) (parents_cons (t59 v h) (parents_cons (t111 v h) (parents_cons (t56 v h) (parents_cons (t53 v h) (parents_cons (t81 v h) (parents_cons (t100 v h) (parents_nil v))))))))))))))))
theorem t211 : Sat v c211 := rupSound (a:=c211) (hs:=[c28,c34,c91,c9,c12]) (by decide +kernel) (parents_cons (t28 v h) (parents_cons (t34 v h) (parents_cons (t91 v h) (parents_cons (t9 v h) (parents_cons (t12 v h) (parents_nil v))))))
theorem t212 : Sat v c212 := rupSound (a:=c212) (hs:=[c201,c206,c210,c57,c211,c75,c70,c6,c2,c111,c21,c24]) (by decide +kernel) (parents_cons (t201 v h) (parents_cons (t206 v h) (parents_cons (t210 v h) (parents_cons (t57 v h) (parents_cons (t211 v h) (parents_cons (t75 v h) (parents_cons (t70 v h) (parents_cons (t6 v h) (parents_cons (t2 v h) (parents_cons (t111 v h) (parents_cons (t21 v h) (parents_cons (t24 v h) (parents_nil v)))))))))))))
theorem t213 : Sat v c213 := rupSound (a:=c213) (hs:=[c37,c187,c130]) (by decide +kernel) (parents_cons (t37 v h) (parents_cons (t187 v h) (parents_cons (t130 v h) (parents_nil v))))
theorem t214 : Sat v c214 := rupSound (a:=c214) (hs:=[c212,c201,c3,c213,c28,c29,c91,c118,c142,c1,c57,c6,c102,c41]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t201 v h) (parents_cons (t3 v h) (parents_cons (t213 v h) (parents_cons (t28 v h) (parents_cons (t29 v h) (parents_cons (t91 v h) (parents_cons (t118 v h) (parents_cons (t142 v h) (parents_cons (t1 v h) (parents_cons (t57 v h) (parents_cons (t6 v h) (parents_cons (t102 v h) (parents_cons (t41 v h) (parents_nil v)))))))))))))))
theorem t215 : Sat v c215 := rupSound (a:=c215) (hs:=[c212,c214,c98,c1,c140,c22,c25]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t214 v h) (parents_cons (t98 v h) (parents_cons (t1 v h) (parents_cons (t140 v h) (parents_cons (t22 v h) (parents_cons (t25 v h) (parents_nil v))))))))
theorem t216 : Sat v c216 := rupSound (a:=c216) (hs:=[c201,c209,c212,c214,c98,c1,c215,c187,c142,c138,c191,c29,c18,c88,c45,c113,c42]) (by decide +kernel) (parents_cons (t201 v h) (parents_cons (t209 v h) (parents_cons (t212 v h) (parents_cons (t214 v h) (parents_cons (t98 v h) (parents_cons (t1 v h) (parents_cons (t215 v h) (parents_cons (t187 v h) (parents_cons (t142 v h) (parents_cons (t138 v h) (parents_cons (t191 v h) (parents_cons (t29 v h) (parents_cons (t18 v h) (parents_cons (t88 v h) (parents_cons (t45 v h) (parents_cons (t113 v h) (parents_cons (t42 v h) (parents_nil v))))))))))))))))))
theorem t217 : Sat v c217 := rupSound (a:=c217) (hs:=[c27,c33,c92,c10,c11]) (by decide +kernel) (parents_cons (t27 v h) (parents_cons (t33 v h) (parents_cons (t92 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_nil v))))))
theorem t218 : Sat v c218 := rupSound (a:=c218) (hs:=[c216,c98,c1,c217,c140,c22,c25]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t98 v h) (parents_cons (t1 v h) (parents_cons (t217 v h) (parents_cons (t140 v h) (parents_cons (t22 v h) (parents_cons (t25 v h) (parents_nil v))))))))
theorem t219 : Sat v c219 := rupSound (a:=c219) (hs:=[c218,c3,c213,c216,c22,c1,c24,c35,c124,c8,c11]) (by decide +kernel) (parents_cons (t218 v h) (parents_cons (t3 v h) (parents_cons (t213 v h) (parents_cons (t216 v h) (parents_cons (t22 v h) (parents_cons (t1 v h) (parents_cons (t24 v h) (parents_cons (t35 v h) (parents_cons (t124 v h) (parents_cons (t8 v h) (parents_cons (t11 v h) (parents_nil v))))))))))))
theorem t220 : Sat v c220 := rupSound (a:=c220) (hs:=[c213,c219,c25,c130,c76,c23]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t219 v h) (parents_cons (t25 v h) (parents_cons (t130 v h) (parents_cons (t76 v h) (parents_cons (t23 v h) (parents_nil v)))))))
theorem t221 : Sat v c221 := rupSound (a:=c221) (hs:=[c218,c3,c220]) (by decide +kernel) (parents_cons (t218 v h) (parents_cons (t3 v h) (parents_cons (t220 v h) (parents_nil v))))
theorem t222 : Sat v c222 := rupSound (a:=c222) (hs:=[c221,c216,c38,c23,c26,c22,c131,c137,c30]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t216 v h) (parents_cons (t38 v h) (parents_cons (t23 v h) (parents_cons (t26 v h) (parents_cons (t22 v h) (parents_cons (t131 v h) (parents_cons (t137 v h) (parents_cons (t30 v h) (parents_nil v))))))))))
theorem t223 : Sat v c223 := rupSound (a:=c223) (hs:=[c221,c216,c4,c70,c222,c27,c30,c8,c9]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t216 v h) (parents_cons (t4 v h) (parents_cons (t70 v h) (parents_cons (t222 v h) (parents_cons (t27 v h) (parents_cons (t30 v h) (parents_cons (t8 v h) (parents_cons (t9 v h) (parents_nil v))))))))))
theorem t224 : Sat v c224 := rupSound (a:=c224) (hs:=[c221,c216,c27,c30,c119,c9,c12]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t216 v h) (parents_cons (t27 v h) (parents_cons (t30 v h) (parents_cons (t119 v h) (parents_cons (t9 v h) (parents_cons (t12 v h) (parents_nil v))))))))
theorem t225 : Sat v c225 := rupSound (a:=c225) (hs:=[c221,c224,c98,c72,c75,c21,c26]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t224 v h) (parents_cons (t98 v h) (parents_cons (t72 v h) (parents_cons (t75 v h) (parents_cons (t21 v h) (parents_cons (t26 v h) (parents_nil v))))))))
theorem t226 : Sat v c226 := rupSound (a:=c226) (hs:=[c216,c221,c223,c225,c38,c222,c121,c12,c124,c7]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t221 v h) (parents_cons (t223 v h) (parents_cons (t225 v h) (parents_cons (t38 v h) (parents_cons (t222 v h) (parents_cons (t121 v h) (parents_cons (t12 v h) (parents_cons (t124 v h) (parents_cons (t7 v h) (parents_nil v)))))))))))
theorem t227 : Sat v c227 := rupSound (a:=c227) (hs:=[c2,c76,c144,c84,c85]) (by decide +kernel) (parents_cons (t2 v h) (parents_cons (t76 v h) (parents_cons (t144 v h) (parents_cons (t84 v h) (parents_cons (t85 v h) (parents_nil v))))))
theorem t228 : Sat v c228 := rupSound (a:=c228) (hs:=[c226,c17,c141,c97,c63,c57,c6,c145,c46]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t17 v h) (parents_cons (t141 v h) (parents_cons (t97 v h) (parents_cons (t63 v h) (parents_cons (t57 v h) (parents_cons (t6 v h) (parents_cons (t145 v h) (parents_cons (t46 v h) (parents_nil v))))))))))
theorem t229 : Sat v c229 := rupSound (a:=c229) (hs:=[c226,c97,c211,c76,c2,c141,c137,c30,c227,c17,c87,c228,c114,c41,c145,c46]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t97 v h) (parents_cons (t211 v h) (parents_cons (t76 v h) (parents_cons (t2 v h) (parents_cons (t141 v h) (parents_cons (t137 v h) (parents_cons (t30 v h) (parents_cons (t227 v h) (parents_cons (t17 v h) (parents_cons (t87 v h) (parents_cons (t228 v h) (parents_cons (t114 v h) (parents_cons (t41 v h) (parents_cons (t145 v h) (parents_cons (t46 v h) (parents_nil v)))))))))))))))))
theorem t230 : Sat v c230 := rupSound (a:=c230) (hs:=[c226,c38,c229,c4,c129,c26,c76,c23]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t38 v h) (parents_cons (t229 v h) (parents_cons (t4 v h) (parents_cons (t129 v h) (parents_cons (t26 v h) (parents_cons (t76 v h) (parents_cons (t23 v h) (parents_nil v)))))))))
theorem t231 : Sat v c231 := rupSound (a:=c231) (hs:=[c27,c65,c92]) (by decide +kernel) (parents_cons (t27 v h) (parents_cons (t65 v h) (parents_cons (t92 v h) (parents_nil v))))
theorem t232 : Sat v c232 := rupSound (a:=c232) (hs:=[c226,c7,c123,c12]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t7 v h) (parents_cons (t123 v h) (parents_cons (t12 v h) (parents_nil v)))))
theorem t233 : Sat v c233 := rupSound (a:=c233) (hs:=[c75,c5,c231,c58]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t5 v h) (parents_cons (t231 v h) (parents_cons (t58 v h) (parents_nil v)))))
theorem t234 : Sat v c234 := rupSound (a:=c234) (hs:=[c67,c115,c54]) (by decide +kernel) (parents_cons (t67 v h) (parents_cons (t115 v h) (parents_cons (t54 v h) (parents_nil v))))
theorem t235 : Sat v c235 := rupSound (a:=c235) (hs:=[c226,c4,c230,c75,c26,c23,c232,c36,c92,c233,c42,c101,c58,c234,c148,c60,c43,c61,c54]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t4 v h) (parents_cons (t230 v h) (parents_cons (t75 v h) (parents_cons (t26 v h) (parents_cons (t23 v h) (parents_cons (t232 v h) (parents_cons (t36 v h) (parents_cons (t92 v h) (parents_cons (t233 v h) (parents_cons (t42 v h) (parents_cons (t101 v h) (parents_cons (t58 v h) (parents_cons (t234 v h) (parents_cons (t148 v h) (parents_cons (t60 v h) (parents_cons (t43 v h) (parents_cons (t61 v h) (parents_cons (t54 v h) (parents_nil v))))))))))))))))))))
theorem t236 : Sat v c236 := rupSound (a:=c236) (hs:=[c226,c230,c4,c235,c2,c21,c26,c24,c129]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t230 v h) (parents_cons (t4 v h) (parents_cons (t235 v h) (parents_cons (t2 v h) (parents_cons (t21 v h) (parents_cons (t26 v h) (parents_cons (t24 v h) (parents_cons (t129 v h) (parents_nil v))))))))))
theorem t237 : Sat v c237 := rupSound (a:=c237) (hs:=[c226,c230,c236,c97,c139,c2,c26,c21]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t230 v h) (parents_cons (t236 v h) (parents_cons (t97 v h) (parents_cons (t139 v h) (parents_cons (t2 v h) (parents_cons (t26 v h) (parents_cons (t21 v h) (parents_nil v)))))))))
theorem t238 : Sat v c238 := rupSound (a:=c238) (hs:=[c27,c234,c60,c14,c61,c82,c54,c99]) (by decide +kernel) (parents_cons (t27 v h) (parents_cons (t234 v h) (parents_cons (t60 v h) (parents_cons (t14 v h) (parents_cons (t61 v h) (parents_cons (t82 v h) (parents_cons (t54 v h) (parents_cons (t99 v h) (parents_nil v)))))))))
theorem t239 : Sat v c239 := rupSound (a:=c239) (hs:=[c226,c60,c14,c55,c82,c54,c99]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t60 v h) (parents_cons (t14 v h) (parents_cons (t55 v h) (parents_cons (t82 v h) (parents_cons (t54 v h) (parents_cons (t99 v h) (parents_nil v))))))))
theorem t240 : Sat v c240 := rupSound (a:=c240) (hs:=[c237,c226,c97,c76,c37,c147,c93,c40]) (by decide +kernel) (parents_cons (t237 v h) (parents_cons (t226 v h) (parents_cons (t97 v h) (parents_cons (t76 v h) (parents_cons (t37 v h) (parents_cons (t147 v h) (parents_cons (t93 v h) (parents_cons (t40 v h) (parents_nil v)))))))))
theorem t241 : Sat v c241 := rupSound (a:=c241) (hs:=[c226,c237,c240,c97,c76,c37,c3,c132,c239,c238,c112]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t237 v h) (parents_cons (t240 v h) (parents_cons (t97 v h) (parents_cons (t76 v h) (parents_cons (t37 v h) (parents_cons (t3 v h) (parents_cons (t132 v h) (parents_cons (t239 v h) (parents_cons (t238 v h) (parents_cons (t112 v h) (parents_nil v))))))))))))
theorem t242 : Sat v c242 := rupSound (a:=c242) (hs:=[c226,c237,c97,c71,c76,c241,c27,c29,c138]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t237 v h) (parents_cons (t97 v h) (parents_cons (t71 v h) (parents_cons (t76 v h) (parents_cons (t241 v h) (parents_cons (t27 v h) (parents_cons (t29 v h) (parents_cons (t138 v h) (parents_nil v))))))))))
theorem t243 : Sat v c243 := rupSound (a:=c243) (hs:=[c226,c237,c71,c242,c25,c187,c22]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t237 v h) (parents_cons (t71 v h) (parents_cons (t242 v h) (parents_cons (t25 v h) (parents_cons (t187 v h) (parents_cons (t22 v h) (parents_nil v))))))))
theorem t244 : Sat v c244 := rupSound (a:=c244) (hs:=[c243,c237,c29,c10,c11,c25,c187,c24,c120,c35]) (by decide +kernel) (parents_cons (t243 v h) (parents_cons (t237 v h) (parents_cons (t29 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t25 v h) (parents_cons (t187 v h) (parents_cons (t24 v h) (parents_cons (t120 v h) (parents_cons (t35 v h) (parents_nil v)))))))))))
theorem t245 : Sat v c245 := rupSound (a:=c245) (hs:=[c243,c237,c29,c10,c11,c7,c244,c76,c37,c217,c122]) (by decide +kernel) (parents_cons (t243 v h) (parents_cons (t237 v h) (parents_cons (t29 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t7 v h) (parents_cons (t244 v h) (parents_cons (t76 v h) (parents_cons (t37 v h) (parents_cons (t217 v h) (parents_cons (t122 v h) (parents_nil v))))))))))))
theorem t246 : Sat v c246 := rupSound (a:=c246) (hs:=[c243,c237,c245,c76,c132,c217]) (by decide +kernel) (parents_cons (t243 v h) (parents_cons (t237 v h) (parents_cons (t245 v h) (parents_cons (t76 v h) (parents_cons (t132 v h) (parents_cons (t217 v h) (parents_nil v)))))))
theorem t247 : Sat v c247 := rupSound (a:=c247) (hs:=[c243,c237,c226,c245,c92,c11,c8,c246,c25,c129,c24]) (by decide +kernel) (parents_cons (t243 v h) (parents_cons (t237 v h) (parents_cons (t226 v h) (parents_cons (t245 v h) (parents_cons (t92 v h) (parents_cons (t11 v h) (parents_cons (t8 v h) (parents_cons (t246 v h) (parents_cons (t25 v h) (parents_cons (t129 v h) (parents_cons (t24 v h) (parents_nil v))))))))))))
theorem t248 : Sat v c248 := rupSound (a:=c248) (hs:=[c247,c237,c226,c69]) (by decide +kernel) (parents_cons (t247 v h) (parents_cons (t237 v h) (parents_cons (t226 v h) (parents_cons (t69 v h) (parents_nil v)))))
theorem t249 : Sat v c249 := rupSound (a:=c249) (hs:=[c247,c237,c1]) (by decide +kernel) (parents_cons (t247 v h) (parents_cons (t237 v h) (parents_cons (t1 v h) (parents_nil v))))
theorem t250 : Sat v c250 := rupSound (a:=c250) (hs:=[c243,c248,c237,c92,c8,c11]) (by decide +kernel) (parents_cons (t243 v h) (parents_cons (t248 v h) (parents_cons (t237 v h) (parents_cons (t92 v h) (parents_cons (t8 v h) (parents_cons (t11 v h) (parents_nil v)))))))
theorem t251 : Sat v c251 := rupSound (a:=c251) (hs:=[c250,c237,c29]) (by decide +kernel) (parents_cons (t250 v h) (parents_cons (t237 v h) (parents_cons (t29 v h) (parents_nil v))))
theorem t252 : Sat v c252 := rupSound (a:=c252) (hs:=[c250,c247,c226,c123]) (by decide +kernel) (parents_cons (t250 v h) (parents_cons (t247 v h) (parents_cons (t226 v h) (parents_cons (t123 v h) (parents_nil v)))))
theorem t254 : Sat v c254 := rupSound (a:=c254) (hs:=[c237,c249,c25,c187,c22]) (by decide +kernel) (parents_cons (t237 v h) (parents_cons (t249 v h) (parents_cons (t25 v h) (parents_cons (t187 v h) (parents_cons (t22 v h) (parents_nil v))))))
theorem t255 : Sat v c255 := rupSound (a:=c255) (hs:=[c254,c251,c249,c138]) (by decide +kernel) (parents_cons (t254 v h) (parents_cons (t251 v h) (parents_cons (t249 v h) (parents_cons (t138 v h) (parents_nil v)))))
theorem t256 : Sat v c256 := rupSound (a:=c256) (hs:=[c255,c250,c27]) (by decide +kernel) (parents_cons (t255 v h) (parents_cons (t250 v h) (parents_cons (t27 v h) (parents_nil v))))
theorem t260 : Sat v c260 := rupSound (a:=c260) (hs:=[c243,c251,c252,c237,c18,c32,c143]) (by decide +kernel) (parents_cons (t243 v h) (parents_cons (t251 v h) (parents_cons (t252 v h) (parents_cons (t237 v h) (parents_cons (t18 v h) (parents_cons (t32 v h) (parents_cons (t143 v h) (parents_nil v))))))))
theorem t261 : Sat v c261 := rupSound (a:=c261) (hs:=[c260,c247,c226,c73]) (by decide +kernel) (parents_cons (t260 v h) (parents_cons (t247 v h) (parents_cons (t226 v h) (parents_cons (t73 v h) (parents_nil v)))))
theorem t262 : Sat v c262 := rupSound (a:=c262) (hs:=[c261,c256,c84]) (by decide +kernel) (parents_cons (t261 v h) (parents_cons (t256 v h) (parents_cons (t84 v h) (parents_nil v))))
theorem t263 : Sat v c263 := rupSound (a:=c263) (hs:=[c256,c243,c260,c262,c50,c96,c105]) (by decide +kernel) (parents_cons (t256 v h) (parents_cons (t243 v h) (parents_cons (t260 v h) (parents_cons (t262 v h) (parents_cons (t50 v h) (parents_cons (t96 v h) (parents_cons (t105 v h) (parents_nil v))))))))
theorem t264 : Sat v c264 := rupSound (a:=c264) (hs:=[c263,c262,c255,c79]) (by decide +kernel) (parents_cons (t263 v h) (parents_cons (t262 v h) (parents_cons (t255 v h) (parents_cons (t79 v h) (parents_nil v)))))
theorem t266 : Sat v c266 := rupSound (a:=c266) (hs:=[c263,c260,c226,c47]) (by decide +kernel) (parents_cons (t263 v h) (parents_cons (t260 v h) (parents_cons (t226 v h) (parents_cons (t47 v h) (parents_nil v)))))
theorem t267 : Sat v c267 := rupSound (a:=c267) (hs:=[c226,c260,c255,c262,c264,c266,c15,c89,c110]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t260 v h) (parents_cons (t255 v h) (parents_cons (t262 v h) (parents_cons (t264 v h) (parents_cons (t266 v h) (parents_cons (t15 v h) (parents_cons (t89 v h) (parents_cons (t110 v h) (parents_nil v))))))))))
theorem t270 : Sat v c270 := rupSound (a:=c270) (hs:=[c267,c261,c146]) (by decide +kernel) (parents_cons (t267 v h) (parents_cons (t261 v h) (parents_cons (t146 v h) (parents_nil v))))
theorem t271 : Sat v c271 := rupSound (a:=c271) (hs:=[c270,c247,c5]) (by decide +kernel) (parents_cons (t270 v h) (parents_cons (t247 v h) (parents_cons (t5 v h) (parents_nil v))))
theorem t273 : Sat v c273 := rupSound (a:=c273) (hs:=[c270,c260,c262,c113]) (by decide +kernel) (parents_cons (t270 v h) (parents_cons (t260 v h) (parents_cons (t262 v h) (parents_cons (t113 v h) (parents_nil v)))))
theorem t274 : Sat v c274 := rupSound (a:=c274) (hs:=[c271,c273,c243,c254,c58]) (by decide +kernel) (parents_cons (t271 v h) (parents_cons (t273 v h) (parents_cons (t243 v h) (parents_cons (t254 v h) (parents_cons (t58 v h) (parents_nil v))))))
theorem no_assignment : False := by simpa [Sat,c274] using t274 v h
#print axioms no_assignment
end Case03
end PrimeCover
