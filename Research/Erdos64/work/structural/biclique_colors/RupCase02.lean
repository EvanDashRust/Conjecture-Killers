import UnitProof

namespace PrimeCover
namespace Case02
set_option maxRecDepth 8192

def c1 : Clause := [(4,true),(14,true),(20,true)]
def c2 : Clause := [(20,false),(14,false),(4,false)]
def c3 : Clause := [(5,true),(16,true),(20,true)]
def c4 : Clause := [(20,false),(16,false),(5,false)]
def c5 : Clause := [(12,true),(14,true),(29,true),(35,true)]
def c6 : Clause := [(35,false),(29,false),(14,false),(12,false)]
def c7 : Clause := [(6,true),(14,true),(23,true)]
def c8 : Clause := [(23,false),(14,false),(6,false)]
def c9 : Clause := [(0,true),(6,true),(24,true)]
def c10 : Clause := [(24,false),(6,false),(0,false)]
def c11 : Clause := [(10,true),(14,true),(24,true)]
def c12 : Clause := [(24,false),(14,false),(10,false)]
def c13 : Clause := [(7,true),(16,true),(22,true)]
def c14 : Clause := [(22,false),(16,false),(7,false)]
def c15 : Clause := [(0,true),(7,true),(25,true)]
def c16 : Clause := [(25,false),(7,false),(0,false)]
def c17 : Clause := [(9,true),(16,true),(25,true)]
def c18 : Clause := [(25,false),(16,false),(9,false)]
def c19 : Clause := [(6,true),(7,true),(34,true),(35,true)]
def c20 : Clause := [(35,false),(34,false),(7,false),(6,false)]
def c21 : Clause := [(0,true),(8,true),(26,true)]
def c22 : Clause := [(26,false),(8,false),(0,false)]
def c23 : Clause := [(1,true),(8,true),(28,true)]
def c24 : Clause := [(28,false),(8,false),(1,false)]
def c25 : Clause := [(11,true),(15,true),(28,true)]
def c26 : Clause := [(28,false),(15,false),(11,false)]
def c27 : Clause := [(3,true),(8,true),(30,true)]
def c28 : Clause := [(30,false),(8,false),(3,false)]
def c29 : Clause := [(4,true),(8,true),(31,true)]
def c30 : Clause := [(31,false),(8,false),(4,false)]
def c31 : Clause := [(13,true),(14,true),(31,true)]
def c32 : Clause := [(31,false),(14,false),(13,false)]
def c33 : Clause := [(20,true),(21,true),(31,true)]
def c34 : Clause := [(31,false),(21,false),(20,false)]
def c35 : Clause := [(0,true),(9,true),(22,true)]
def c36 : Clause := [(22,false),(9,false),(0,false)]
def c37 : Clause := [(6,true),(9,true),(17,true),(35,true)]
def c38 : Clause := [(35,false),(17,false),(9,false),(6,false)]
def c39 : Clause := [(0,true),(15,true),(22,true),(26,true)]
def c40 : Clause := [(26,false),(22,false),(15,false),(0,false)]
def c41 : Clause := [(0,true),(10,true),(23,true)]
def c42 : Clause := [(23,false),(10,false),(0,false)]
def c43 : Clause := [(8,true),(10,true),(23,true),(26,true)]
def c44 : Clause := [(26,false),(23,false),(10,false),(8,false)]
def c46 : Clause := [(27,false),(20,false),(11,false),(4,false)]
def c47 : Clause := [(2,true),(14,true),(23,true),(27,true)]
def c49 : Clause := [(8,true),(11,true),(18,true)]
def c50 : Clause := [(18,false),(11,false),(8,false)]
def c51 : Clause := [(3,true),(12,true),(23,true)]
def c52 : Clause := [(23,false),(12,false),(3,false)]
def c53 : Clause := [(7,true),(12,true),(19,true),(35,true)]
def c54 : Clause := [(35,false),(19,false),(12,false),(7,false)]
def c55 : Clause := [(3,true),(14,true),(22,true),(29,true)]
def c57 : Clause := [(8,true),(13,true),(20,true)]
def c58 : Clause := [(20,false),(13,false),(8,false)]
def c59 : Clause := [(6,true),(13,true),(21,true),(33,true)]
def c60 : Clause := [(33,false),(21,false),(13,false),(6,false)]
def c63 : Clause := [(12,true),(13,true),(30,true),(33,true)]
def c64 : Clause := [(33,false),(30,false),(13,false),(12,false)]
def c65 : Clause := [(0,true),(14,true),(17,true)]
def c66 : Clause := [(17,false),(14,false),(0,false)]
def c69 : Clause := [(4,true),(16,true),(20,true),(34,true)]
def c70 : Clause := [(34,false),(20,false),(16,false),(4,false)]
def c71 : Clause := [(8,true),(14,true),(21,true)]
def c72 : Clause := [(21,false),(14,false),(8,false)]
def c73 : Clause := [(11,true),(14,true),(27,true)]
def c74 : Clause := [(27,false),(14,false),(11,false)]
def c75 : Clause := [(8,true),(15,true),(22,true)]
def c76 : Clause := [(22,false),(15,false),(8,false)]
def c77 : Clause := [(4,true),(15,true),(21,true),(32,true)]
def c78 : Clause := [(32,false),(21,false),(15,false),(4,false)]
def c79 : Clause := [(6,true),(15,true),(21,true),(35,true)]
def c80 : Clause := [(35,false),(21,false),(15,false),(6,false)]
def c81 : Clause := [(10,true),(15,true),(26,true),(35,true)]
def c82 : Clause := [(35,false),(26,false),(15,false),(10,false)]
def c84 : Clause := [(35,false),(30,false),(15,false),(12,false)]
def c85 : Clause := [(3,true),(16,true),(19,true)]
def c86 : Clause := [(19,false),(16,false),(3,false)]
def c87 : Clause := [(14,true),(16,true),(34,true)]
def c88 : Clause := [(34,false),(16,false),(14,false)]
def c89 : Clause := [(4,true),(13,true),(17,true),(26,true)]
def c90 : Clause := [(26,false),(17,false),(13,false),(4,false)]
def c93 : Clause := [(4,true),(13,true),(18,true),(27,true)]
def c94 : Clause := [(27,false),(18,false),(13,false),(4,false)]
def c95 : Clause := [(7,true),(14,true),(19,true),(29,true)]
def c96 : Clause := [(29,false),(19,false),(14,false),(7,false)]
def c99 : Clause := [(3,true),(15,true),(21,true),(29,true)]
def c100 : Clause := [(29,false),(21,false),(15,false),(3,false)]
def c101 : Clause := [(6,true),(12,true),(21,true),(30,true)]
def c102 : Clause := [(30,false),(21,false),(12,false),(6,false)]
def c103 : Clause := [(6,true),(14,true),(20,true),(33,true)]
def c104 : Clause := [(33,false),(20,false),(14,false),(6,false)]
def c105 : Clause := [(4,true),(14,true),(23,true),(33,true)]
def c106 : Clause := [(33,false),(23,false),(14,false),(4,false)]
def c107 : Clause := [(0,true),(9,true),(20,true),(32,true)]
def c108 : Clause := [(32,false),(20,false),(9,false),(0,false)]
def c109 : Clause := [(0,true),(10,true),(20,true),(33,true)]
def c110 : Clause := [(33,false),(20,false),(10,false),(0,false)]
def c111 : Clause := [(8,true),(15,true),(20,true),(32,true)]
def c112 : Clause := [(32,false),(20,false),(15,false),(8,false)]
def c113 : Clause := [(8,true),(13,true),(22,true),(32,true)]
def c114 : Clause := [(32,false),(22,false),(13,false),(8,false)]
def c115 : Clause := [(19,true),(21,true),(30,true),(34,true)]
def c116 : Clause := [(34,false),(30,false),(21,false),(19,false)]
def c117 : Clause := [(5,true),(13,true),(21,true),(34,true)]
def c118 : Clause := [(34,false),(21,false),(13,false),(5,false)]
def c119 : Clause := [(7,true),(15,true),(21,true),(34,true)]
def c120 : Clause := [(34,false),(21,false),(15,false),(7,false)]
def c122 : Clause := [(35,false),(22,false),(11,false),(2,false)]
def c123 : Clause := [(1,true),(11,true),(23,true),(35,true)]
def c124 : Clause := [(35,false),(23,false),(11,false),(1,false)]
def c125 : Clause := [(4,true),(14,true),(22,true),(32,true)]
def c126 : Clause := [(32,false),(22,false),(14,false),(4,false)]
def c127 : Clause := [(6,true),(14,true),(22,true),(35,true)]
def c128 : Clause := [(35,false),(22,false),(14,false),(6,false)]
def c129 : Clause := [(0,true),(10,true),(22,true),(35,true)]
def c130 : Clause := [(35,false),(22,false),(10,false),(0,false)]
def c131 : Clause := [(20,true),(22,true),(32,true)]
def c132 : Clause := [(32,false),(22,false),(20,false)]
def c133 : Clause := [(7,true),(16,true),(23,true),(35,true)]
def c134 : Clause := [(35,false),(23,false),(16,false),(7,false)]
def c135 : Clause := [(8,true),(13,true),(23,true),(33,true)]
def c136 : Clause := [(33,false),(23,false),(13,false),(8,false)]
def c137 : Clause := [(8,true),(15,true),(23,true),(35,true)]
def c138 : Clause := [(35,false),(23,false),(15,false),(8,false)]
def c139 : Clause := [(20,true),(23,true),(33,true)]
def c140 : Clause := [(33,false),(23,false),(20,false)]
def c141 : Clause := [(22,true),(23,true),(35,true)]
def c142 : Clause := [(35,false),(23,false),(22,false)]
def c143 : Clause := [(16,false),(21,false),(20,true),(22,true),(25,false),(26,false),(32,false),(34,false)]
def c144 : Clause := [(21,false),(20,true),(22,true),(25,false),(26,false),(30,false),(32,false),(34,false)]
def c145 : Clause := [(8,true),(21,true),(20,true),(31,false)]
def c146 : Clause := [(16,true),(14,false),(3,true),(22,true),(29,false)]
def c147 : Clause := [(23,false),(25,false),(26,false),(29,false),(30,false),(31,false),(32,false),(33,false),(34,false),(35,false)]
def c148 : Clause := [(20,true),(22,true),(24,false),(23,true),(25,false),(26,false),(30,false),(31,false),(32,false),(34,false)]
def c149 : Clause := [(0,true),(22,true),(24,false),(23,true),(25,false),(34,false),(35,false)]
def c150 : Clause := [(22,true),(24,false),(23,true),(25,false),(26,false),(30,false),(31,false),(32,false),(34,false),(35,false)]
def c151 : Clause := [(8,true),(20,true),(23,true),(31,false),(33,false)]
def c152 : Clause := [(24,false),(23,true),(25,false),(26,false),(30,false),(31,false),(32,false),(33,false),(34,false),(35,false)]
def c153 : Clause := [(22,false),(24,true),(23,true),(26,false),(31,false),(32,false),(33,false),(35,false)]
def c154 : Clause := [(0,true),(22,true),(24,true),(25,false),(34,false),(35,false)]
def c155 : Clause := [(23,true),(25,false),(35,false),(26,false),(30,false),(31,false),(32,false),(33,false),(34,false)]
def c156 : Clause := [(25,false),(26,false),(35,false),(29,false),(30,false),(31,false),(32,false),(33,false),(34,false)]
def c157 : Clause := [(8,true),(22,true),(23,true),(25,true),(26,false),(31,false),(32,false),(33,false),(34,false),(35,false)]
def c158 : Clause := [(8,false),(23,true),(25,true),(26,false),(29,false),(30,false),(34,false),(35,false)]
def c159 : Clause := [(23,true),(26,false),(29,false),(30,false),(31,false),(32,false),(33,false),(34,false),(35,false)]
def c160 : Clause := [(8,true),(20,true),(22,true),(31,false),(32,false)]
def c161 : Clause := [(26,false),(29,false),(35,false),(34,false),(30,false),(31,false),(32,false),(33,false)]
def c162 : Clause := [(23,false),(26,true),(31,false),(32,false),(33,false),(35,false)]
def c163 : Clause := [(8,false),(22,true),(23,true),(26,true),(29,false),(30,false),(31,false),(33,false),(35,false)]
def c164 : Clause := [(8,true),(23,true),(26,true),(31,false),(33,false)]
def c165 : Clause := [(29,false),(30,false),(35,false),(34,false),(33,false),(31,false),(32,false)]
def c166 : Clause := [(22,false),(23,true),(29,true),(30,false),(31,false),(32,false),(33,false)]
def c167 : Clause := [(8,false),(22,true),(23,true),(29,true),(30,false),(35,false)]
def c168 : Clause := [(23,true),(30,false),(31,false),(32,false),(33,false),(34,false),(35,false)]
def c169 : Clause := [(30,false),(31,false),(35,false),(34,false),(33,false),(32,false)]
def c170 : Clause := [(23,false),(31,false),(32,false),(33,false),(34,false),(35,false)]
def c171 : Clause := [(0,true),(6,true),(14,false),(23,true)]
def c172 : Clause := [(14,false),(8,false),(22,true),(23,true),(31,false),(34,false),(35,false)]
def c173 : Clause := [(0,false),(6,false),(20,false),(14,true),(33,false)]
def c174 : Clause := [(8,false),(22,true),(23,true),(31,false),(33,false),(34,false),(35,false)]
def c175 : Clause := [(22,true),(31,false),(32,false),(33,false),(34,false),(35,false)]
def c176 : Clause := [(31,false),(32,false),(35,false),(33,false),(34,false)]
def c177 : Clause := [(14,false),(8,false),(23,true),(31,true),(32,false),(33,false),(34,false)]
def c178 : Clause := [(8,false),(23,true),(34,false),(31,true),(32,false),(33,false)]
def c179 : Clause := [(14,true),(8,true),(23,true),(31,true),(33,false)]
def c180 : Clause := [(23,true),(31,true),(34,false),(33,false),(32,false)]
def c181 : Clause := [(8,true),(21,false),(22,true),(31,true),(32,false)]
def c182 : Clause := [(32,false),(33,false),(35,false),(34,false)]
def c183 : Clause := [(23,false),(32,true),(33,false),(35,false)]
def c184 : Clause := [(14,true),(21,false),(31,true),(23,true),(33,false)]
def c185 : Clause := [(31,true),(20,true),(23,true),(33,false),(34,false)]
def c186 : Clause := [(20,true),(23,true),(32,true),(33,false),(34,false)]
def c187 : Clause := [(8,false),(31,false),(33,false),(34,false),(35,false)]
def c188 : Clause := [(31,false),(33,false),(34,false),(35,false)]
def c189 : Clause := [(8,true),(31,true),(20,false),(23,true),(33,false)]
def c190 : Clause := [(31,true),(33,false),(20,false),(23,true)]
def c191 : Clause := [(33,false),(34,false),(35,false)]
def c192 : Clause := [(8,false),(31,true),(20,false),(34,false),(35,false)]
def c193 : Clause := [(0,false),(22,false),(6,false),(14,true),(35,false)]
def c194 : Clause := [(31,true),(23,true),(34,false),(35,false)]
def c195 : Clause := [(14,true),(31,false),(23,true),(33,true)]
def c196 : Clause := [(23,true),(34,false),(35,false)]
def c197 : Clause := [(31,false),(6,true),(14,false),(22,true),(33,true)]
def c198 : Clause := [(8,true),(31,true),(14,false),(22,true),(34,false)]
def c199 : Clause := [(14,false),(34,false),(35,false)]
def c200 : Clause := [(0,true),(6,false),(34,false),(35,false)]
def c201 : Clause := [(6,false),(34,false),(35,false)]
def c202 : Clause := [(31,true),(34,false),(35,false)]
def c203 : Clause := [(34,false),(35,false)]
def c204 : Clause := [(21,true),(20,false),(14,true),(34,true)]
def c205 : Clause := [(3,false),(15,false),(7,true),(21,false),(16,false),(14,true)]
def c206 : Clause := [(11,true),(4,false),(8,true),(13,false),(14,true)]
def c207 : Clause := [(23,false),(11,false),(8,true),(35,false)]
def c208 : Clause := [(20,false),(14,true),(35,false)]
def c209 : Clause := [(8,true),(14,true),(35,false)]
def c210 : Clause := [(23,true),(31,true),(20,true),(14,true)]
def c212 : Clause := [(0,false),(6,false),(23,false),(14,true)]
def c213 : Clause := [(14,true),(35,false)]
def c214 : Clause := [(22,true),(8,true),(31,true),(20,true)]
def c215 : Clause := [(31,true),(20,true),(35,false)]
def c216 : Clause := [(22,false),(16,false),(21,true),(8,false),(34,true)]
def c217 : Clause := [(0,false),(4,true),(8,false),(13,true),(14,false)]
def c218 : Clause := [(19,false),(23,true),(20,true),(35,false)]
def c219 : Clause := [(23,true),(20,true),(35,false)]
def c220 : Clause := [(20,true),(35,false)]
def c221 : Clause := [(23,false),(35,false)]
def c222 : Clause := [(30,false),(16,true),(8,false),(35,false)]
def c223 : Clause := [(8,false),(21,true),(35,false)]
def c224 : Clause := [(22,true),(0,false),(16,true),(13,true),(8,true),(20,false)]
def c225 : Clause := [(21,true),(35,false)]
def c226 : Clause := [(35,false)]
def c227 : Clause := [(8,true),(14,false),(23,true),(20,false)]
def c228 : Clause := [(14,false),(23,true),(20,false)]
def c229 : Clause := [(8,false),(23,true),(20,false)]
def c230 : Clause := [(0,true),(4,false),(13,false),(8,true),(14,true)]
def c231 : Clause := [(16,true),(21,false),(15,false),(14,true),(23,true)]
def c232 : Clause := [(23,true),(20,false)]
def c233 : Clause := [(16,false),(22,false),(6,true),(4,false),(20,false)]
def c234 : Clause := [(19,true),(7,true),(16,true),(23,false)]
def c235 : Clause := [(8,true),(14,true),(20,false)]
def c236 : Clause := [(22,false),(14,true),(20,false)]
def c237 : Clause := [(14,true),(20,false)]
def c238 : Clause := [(8,false),(20,false)]
def c239 : Clause := [(23,false),(20,false)]
def c240 : Clause := [(20,false)]
def c241 : Clause := [(6,true),(0,true),(21,true),(14,false)]
def c242 : Clause := [(11,false),(21,true),(4,true)]
def c243 : Clause := [(21,true),(4,true)]
def c244 : Clause := [(4,true)]
def c245 : Clause := [(6,false),(14,false),(21,false)]
def c246 : Clause := [(0,false),(6,true),(22,false),(14,false)]
def c247 : Clause := [(0,true),(6,true),(14,false)]
def c248 : Clause := [(6,true),(14,false),(22,false)]
def c249 : Clause := [(14,false),(21,false)]
def c250 : Clause := [(16,true),(13,false),(21,false)]
def c251 : Clause := [(8,true),(6,true),(21,false)]
def c252 : Clause := [(6,true),(21,false)]
def c253 : Clause := [(22,false),(0,true),(16,false),(13,false),(8,false)]
def c254 : Clause := [(8,false),(21,false)]
def c255 : Clause := [(21,false)]
def c256 : Clause := [(31,true)]
def c257 : Clause := [(8,true)]
def c258 : Clause := []

def root (i : Nat) : Clause := (if i < 72 then (if i < 33 then (if i < 17 then (if i < 9 then (if i < 5 then (if i < 3 then (if i < 2 then c1 else c2) else (if i < 4 then c3 else c4)) else (if i < 7 then (if i < 6 then c5 else c6) else (if i < 8 then c7 else c8))) else (if i < 13 then (if i < 11 then (if i < 10 then c9 else c10) else (if i < 12 then c11 else c12)) else (if i < 15 then (if i < 14 then c13 else c14) else (if i < 16 then c15 else c16)))) else (if i < 25 then (if i < 21 then (if i < 19 then (if i < 18 then c17 else c18) else (if i < 20 then c19 else c20)) else (if i < 23 then (if i < 22 then c21 else c22) else (if i < 24 then c23 else c24))) else (if i < 29 then (if i < 27 then (if i < 26 then c25 else c26) else (if i < 28 then c27 else c28)) else (if i < 31 then (if i < 30 then c29 else c30) else (if i < 32 then c31 else c32))))) else (if i < 51 then (if i < 41 then (if i < 37 then (if i < 35 then (if i < 34 then c33 else c34) else (if i < 36 then c35 else c36)) else (if i < 39 then (if i < 38 then c37 else c38) else (if i < 40 then c39 else c40))) else (if i < 46 then (if i < 43 then (if i < 42 then c41 else c42) else (if i < 44 then c43 else c44)) else (if i < 49 then (if i < 47 then c46 else c47) else (if i < 50 then c49 else c50)))) else (if i < 60 then (if i < 55 then (if i < 53 then (if i < 52 then c51 else c52) else (if i < 54 then c53 else c54)) else (if i < 58 then (if i < 57 then c55 else c57) else (if i < 59 then c58 else c59))) else (if i < 66 then (if i < 64 then (if i < 63 then c60 else c63) else (if i < 65 then c64 else c65)) else (if i < 70 then (if i < 69 then c66 else c69) else (if i < 71 then c70 else c71)))))) else (if i < 109 then (if i < 89 then (if i < 80 then (if i < 76 then (if i < 74 then (if i < 73 then c72 else c73) else (if i < 75 then c74 else c75)) else (if i < 78 then (if i < 77 then c76 else c77) else (if i < 79 then c78 else c79))) else (if i < 85 then (if i < 82 then (if i < 81 then c80 else c81) else (if i < 84 then c82 else c84)) else (if i < 87 then (if i < 86 then c85 else c86) else (if i < 88 then c87 else c88)))) else (if i < 101 then (if i < 95 then (if i < 93 then (if i < 90 then c89 else c90) else (if i < 94 then c93 else c94)) else (if i < 99 then (if i < 96 then c95 else c96) else (if i < 100 then c99 else c100))) else (if i < 105 then (if i < 103 then (if i < 102 then c101 else c102) else (if i < 104 then c103 else c104)) else (if i < 107 then (if i < 106 then c105 else c106) else (if i < 108 then c107 else c108))))) else (if i < 126 then (if i < 117 then (if i < 113 then (if i < 111 then (if i < 110 then c109 else c110) else (if i < 112 then c111 else c112)) else (if i < 115 then (if i < 114 then c113 else c114) else (if i < 116 then c115 else c116))) else (if i < 122 then (if i < 119 then (if i < 118 then c117 else c118) else (if i < 120 then c119 else c120)) else (if i < 124 then (if i < 123 then c122 else c123) else (if i < 125 then c124 else c125)))) else (if i < 134 then (if i < 130 then (if i < 128 then (if i < 127 then c126 else c127) else (if i < 129 then c128 else c129)) else (if i < 132 then (if i < 131 then c130 else c131) else (if i < 133 then c132 else c133))) else (if i < 138 then (if i < 136 then (if i < 135 then c134 else c135) else (if i < 137 then c136 else c137)) else (if i < 140 then (if i < 139 then c138 else c139) else (if i < 141 then c140 else (if i < 142 then c141 else c142))))))))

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
theorem t46 : Sat v c46 := h 46
theorem t47 : Sat v c47 := h 47
theorem t49 : Sat v c49 := h 49
theorem t50 : Sat v c50 := h 50
theorem t51 : Sat v c51 := h 51
theorem t52 : Sat v c52 := h 52
theorem t53 : Sat v c53 := h 53
theorem t54 : Sat v c54 := h 54
theorem t55 : Sat v c55 := h 55
theorem t57 : Sat v c57 := h 57
theorem t58 : Sat v c58 := h 58
theorem t59 : Sat v c59 := h 59
theorem t60 : Sat v c60 := h 60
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
theorem t84 : Sat v c84 := h 84
theorem t85 : Sat v c85 := h 85
theorem t86 : Sat v c86 := h 86
theorem t87 : Sat v c87 := h 87
theorem t88 : Sat v c88 := h 88
theorem t89 : Sat v c89 := h 89
theorem t90 : Sat v c90 := h 90
theorem t93 : Sat v c93 := h 93
theorem t94 : Sat v c94 := h 94
theorem t95 : Sat v c95 := h 95
theorem t96 : Sat v c96 := h 96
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
theorem t117 : Sat v c117 := h 117
theorem t118 : Sat v c118 := h 118
theorem t119 : Sat v c119 := h 119
theorem t120 : Sat v c120 := h 120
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
theorem t138 : Sat v c138 := h 138
theorem t139 : Sat v c139 := h 139
theorem t140 : Sat v c140 := h 140
theorem t141 : Sat v c141 := h 141
theorem t142 : Sat v c142 := h 142
theorem t143 : Sat v c143 := rupSound (a:=c143) (hs:=[c18,c88,c35,c1,c22,c78,c75]) (by decide +kernel) (parents_cons (t18 v h) (parents_cons (t88 v h) (parents_cons (t35 v h) (parents_cons (t1 v h) (parents_cons (t22 v h) (parents_cons (t78 v h) (parents_cons (t75 v h) (parents_nil v))))))))
theorem t144 : Sat v c144 := rupSound (a:=c144) (hs:=[c116,c143,c3,c85,c118,c28,c57]) (by decide +kernel) (parents_cons (t116 v h) (parents_cons (t143 v h) (parents_cons (t3 v h) (parents_cons (t85 v h) (parents_cons (t118 v h) (parents_cons (t28 v h) (parents_cons (t57 v h) (parents_nil v))))))))
theorem t145 : Sat v c145 := rupSound (a:=c145) (hs:=[c71,c57,c32]) (by decide +kernel) (parents_cons (t71 v h) (parents_cons (t57 v h) (parents_cons (t32 v h) (parents_nil v))))
theorem t146 : Sat v c146 := rupSound (a:=c146) (hs:=[c13,c85,c96]) (by decide +kernel) (parents_cons (t13 v h) (parents_cons (t85 v h) (parents_cons (t96 v h) (parents_nil v))))
theorem t147 : Sat v c147 := rupSound (a:=c147) (hs:=[c142,c140,c144,c145,c28,c30,c1,c146,c88]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t140 v h) (parents_cons (t144 v h) (parents_cons (t145 v h) (parents_cons (t28 v h) (parents_cons (t30 v h) (parents_cons (t1 v h) (parents_cons (t146 v h) (parents_cons (t88 v h) (parents_nil v))))))))))
theorem t148 : Sat v c148 := rupSound (a:=c148) (hs:=[c144,c145,c22,c30,c41,c1,c12]) (by decide +kernel) (parents_cons (t144 v h) (parents_cons (t145 v h) (parents_cons (t22 v h) (parents_cons (t30 v h) (parents_cons (t41 v h) (parents_cons (t1 v h) (parents_cons (t12 v h) (parents_nil v))))))))
theorem t149 : Sat v c149 := rupSound (a:=c149) (hs:=[c41,c35,c12,c18,c7,c13,c20]) (by decide +kernel) (parents_cons (t41 v h) (parents_cons (t35 v h) (parents_cons (t12 v h) (parents_cons (t18 v h) (parents_cons (t7 v h) (parents_cons (t13 v h) (parents_cons (t20 v h) (parents_nil v))))))))
theorem t150 : Sat v c150 := rupSound (a:=c150) (hs:=[c148,c34,c149,c22,c16,c71,c13,c88]) (by decide +kernel) (parents_cons (t148 v h) (parents_cons (t34 v h) (parents_cons (t149 v h) (parents_cons (t22 v h) (parents_cons (t16 v h) (parents_cons (t71 v h) (parents_cons (t13 v h) (parents_cons (t88 v h) (parents_nil v)))))))))
theorem t151 : Sat v c151 := rupSound (a:=c151) (hs:=[c57,c145,c60,c32,c7]) (by decide +kernel) (parents_cons (t57 v h) (parents_cons (t145 v h) (parents_cons (t60 v h) (parents_cons (t32 v h) (parents_cons (t7 v h) (parents_nil v))))))
theorem t152 : Sat v c152 := rupSound (a:=c152) (hs:=[c150,c132,c151,c22,c30,c41,c1,c12]) (by decide +kernel) (parents_cons (t150 v h) (parents_cons (t132 v h) (parents_cons (t151 v h) (parents_cons (t22 v h) (parents_cons (t30 v h) (parents_cons (t41 v h) (parents_cons (t1 v h) (parents_cons (t12 v h) (parents_nil v)))))))))
theorem t153 : Sat v c153 := rupSound (a:=c153) (hs:=[c132,c151,c22,c30,c9,c1,c128]) (by decide +kernel) (parents_cons (t132 v h) (parents_cons (t151 v h) (parents_cons (t22 v h) (parents_cons (t30 v h) (parents_cons (t9 v h) (parents_cons (t1 v h) (parents_cons (t128 v h) (parents_nil v))))))))
theorem t154 : Sat v c154 := rupSound (a:=c154) (hs:=[c9,c35,c20,c18,c13]) (by decide +kernel) (parents_cons (t9 v h) (parents_cons (t35 v h) (parents_cons (t20 v h) (parents_cons (t18 v h) (parents_cons (t13 v h) (parents_nil v))))))
theorem t155 : Sat v c155 := rupSound (a:=c155) (hs:=[c152,c153,c154,c22,c16,c75,c13,c82,c88,c11]) (by decide +kernel) (parents_cons (t152 v h) (parents_cons (t153 v h) (parents_cons (t154 v h) (parents_cons (t22 v h) (parents_cons (t16 v h) (parents_cons (t75 v h) (parents_cons (t13 v h) (parents_cons (t82 v h) (parents_cons (t88 v h) (parents_cons (t11 v h) (parents_nil v)))))))))))
theorem t156 : Sat v c156 := rupSound (a:=c156) (hs:=[c147,c155]) (by decide +kernel) (parents_cons (t147 v h) (parents_cons (t155 v h) (parents_nil v)))
theorem t157 : Sat v c157 := rupSound (a:=c157) (hs:=[c75,c151,c82,c34,c41,c71,c108,c88,c17]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t151 v h) (parents_cons (t82 v h) (parents_cons (t34 v h) (parents_cons (t41 v h) (parents_cons (t71 v h) (parents_cons (t108 v h) (parents_cons (t88 v h) (parents_cons (t17 v h) (parents_nil v))))))))))
theorem t158 : Sat v c158 := rupSound (a:=c158) (hs:=[c22,c28,c15,c51,c20,c6,c7]) (by decide +kernel) (parents_cons (t22 v h) (parents_cons (t28 v h) (parents_cons (t15 v h) (parents_cons (t51 v h) (parents_cons (t20 v h) (parents_cons (t6 v h) (parents_cons (t7 v h) (parents_nil v))))))))
theorem t159 : Sat v c159 := rupSound (a:=c159) (hs:=[c156,c158,c151,c157,c132]) (by decide +kernel) (parents_cons (t156 v h) (parents_cons (t158 v h) (parents_cons (t151 v h) (parents_cons (t157 v h) (parents_cons (t132 v h) (parents_nil v))))))
theorem t160 : Sat v c160 := rupSound (a:=c160) (hs:=[c75,c57,c145,c32,c78,c1]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t57 v h) (parents_cons (t145 v h) (parents_cons (t32 v h) (parents_cons (t78 v h) (parents_cons (t1 v h) (parents_nil v)))))))
theorem t161 : Sat v c161 := rupSound (a:=c161) (hs:=[c156,c159,c142,c140,c160,c22,c28,c30,c15,c1,c134,c146]) (by decide +kernel) (parents_cons (t156 v h) (parents_cons (t159 v h) (parents_cons (t142 v h) (parents_cons (t140 v h) (parents_cons (t160 v h) (parents_cons (t22 v h) (parents_cons (t28 v h) (parents_cons (t30 v h) (parents_cons (t15 v h) (parents_cons (t1 v h) (parents_cons (t134 v h) (parents_cons (t146 v h) (parents_nil v)))))))))))))
theorem t162 : Sat v c162 := rupSound (a:=c162) (hs:=[c142,c140,c160,c30,c138,c136,c1,c39,c89,c66]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t140 v h) (parents_cons (t160 v h) (parents_cons (t30 v h) (parents_cons (t138 v h) (parents_cons (t136 v h) (parents_cons (t1 v h) (parents_cons (t39 v h) (parents_cons (t89 v h) (parents_cons (t66 v h) (parents_nil v)))))))))))
theorem t163 : Sat v c163 := rupSound (a:=c163) (hs:=[c28,c30,c51,c84,c6,c39,c1,c7,c110,c10,c11]) (by decide +kernel) (parents_cons (t28 v h) (parents_cons (t30 v h) (parents_cons (t51 v h) (parents_cons (t84 v h) (parents_cons (t6 v h) (parents_cons (t39 v h) (parents_cons (t1 v h) (parents_cons (t7 v h) (parents_cons (t110 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_nil v))))))))))))
theorem t164 : Sat v c164 := rupSound (a:=c164) (hs:=[c21,c43,c151,c110]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t43 v h) (parents_cons (t151 v h) (parents_cons (t110 v h) (parents_nil v)))))
theorem t165 : Sat v c165 := rupSound (a:=c165) (hs:=[c161,c162,c164,c28,c30,c163,c51,c132,c6,c1]) (by decide +kernel) (parents_cons (t161 v h) (parents_cons (t162 v h) (parents_cons (t164 v h) (parents_cons (t28 v h) (parents_cons (t30 v h) (parents_cons (t163 v h) (parents_cons (t51 v h) (parents_cons (t132 v h) (parents_cons (t6 v h) (parents_cons (t1 v h) (parents_nil v)))))))))))
theorem t166 : Sat v c166 := rupSound (a:=c166) (hs:=[c132,c151,c28,c30,c76,c1,c99,c72]) (by decide +kernel) (parents_cons (t132 v h) (parents_cons (t151 v h) (parents_cons (t28 v h) (parents_cons (t30 v h) (parents_cons (t76 v h) (parents_cons (t1 v h) (parents_cons (t99 v h) (parents_cons (t72 v h) (parents_nil v)))))))))
theorem t167 : Sat v c167 := rupSound (a:=c167) (hs:=[c28,c51,c55,c84,c72,c99]) (by decide +kernel) (parents_cons (t28 v h) (parents_cons (t51 v h) (parents_cons (t55 v h) (parents_cons (t84 v h) (parents_cons (t72 v h) (parents_cons (t99 v h) (parents_nil v)))))))
theorem t168 : Sat v c168 := rupSound (a:=c168) (hs:=[c165,c166,c167,c164,c155,c157]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t166 v h) (parents_cons (t167 v h) (parents_cons (t164 v h) (parents_cons (t155 v h) (parents_cons (t157 v h) (parents_nil v)))))))
theorem t169 : Sat v c169 := rupSound (a:=c169) (hs:=[c165,c168,c142,c140,c160,c28,c138,c55,c99,c72]) (by decide +kernel) (parents_cons (t165 v h) (parents_cons (t168 v h) (parents_cons (t142 v h) (parents_cons (t140 v h) (parents_cons (t160 v h) (parents_cons (t28 v h) (parents_cons (t138 v h) (parents_cons (t55 v h) (parents_cons (t99 v h) (parents_cons (t72 v h) (parents_nil v)))))))))))
theorem t170 : Sat v c170 := rupSound (a:=c170) (hs:=[c169,c142,c140,c160,c30,c1,c88,c8,c72,c13,c101,c54,c52,c85]) (by decide +kernel) (parents_cons (t169 v h) (parents_cons (t142 v h) (parents_cons (t140 v h) (parents_cons (t160 v h) (parents_cons (t30 v h) (parents_cons (t1 v h) (parents_cons (t88 v h) (parents_cons (t8 v h) (parents_cons (t72 v h) (parents_cons (t13 v h) (parents_cons (t101 v h) (parents_cons (t54 v h) (parents_cons (t52 v h) (parents_cons (t85 v h) (parents_nil v)))))))))))))))
theorem t171 : Sat v c171 := rupSound (a:=c171) (hs:=[c41,c9,c12]) (by decide +kernel) (parents_cons (t41 v h) (parents_cons (t9 v h) (parents_cons (t12 v h) (parents_nil v))))
theorem t172 : Sat v c172 := rupSound (a:=c172) (hs:=[c30,c88,c32,c13,c20,c171,c22,c66,c89]) (by decide +kernel) (parents_cons (t30 v h) (parents_cons (t88 v h) (parents_cons (t32 v h) (parents_cons (t13 v h) (parents_cons (t20 v h) (parents_cons (t171 v h) (parents_cons (t22 v h) (parents_cons (t66 v h) (parents_cons (t89 v h) (parents_nil v))))))))))
theorem t173 : Sat v c173 := rupSound (a:=c173) (hs:=[c110,c10,c11]) (by decide +kernel) (parents_cons (t110 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_nil v))))
theorem t174 : Sat v c174 := rupSound (a:=c174) (hs:=[c30,c172,c1,c7,c173,c35,c65,c38]) (by decide +kernel) (parents_cons (t30 v h) (parents_cons (t172 v h) (parents_cons (t1 v h) (parents_cons (t7 v h) (parents_cons (t173 v h) (parents_cons (t35 v h) (parents_cons (t65 v h) (parents_cons (t38 v h) (parents_nil v)))))))))
theorem t175 : Sat v c175 := rupSound (a:=c175) (hs:=[c170,c174,c151,c75,c164,c34,c82,c157,c71,c41,c88,c16,c13]) (by decide +kernel) (parents_cons (t170 v h) (parents_cons (t174 v h) (parents_cons (t151 v h) (parents_cons (t75 v h) (parents_cons (t164 v h) (parents_cons (t34 v h) (parents_cons (t82 v h) (parents_cons (t157 v h) (parents_cons (t71 v h) (parents_cons (t41 v h) (parents_cons (t88 v h) (parents_cons (t16 v h) (parents_cons (t13 v h) (parents_nil v))))))))))))))
theorem t176 : Sat v c176 := rupSound (a:=c176) (hs:=[c170,c175,c132,c151,c30,c114,c1,c128,c171,c22,c66,c89]) (by decide +kernel) (parents_cons (t170 v h) (parents_cons (t175 v h) (parents_cons (t132 v h) (parents_cons (t151 v h) (parents_cons (t30 v h) (parents_cons (t114 v h) (parents_cons (t1 v h) (parents_cons (t128 v h) (parents_cons (t171 v h) (parents_cons (t22 v h) (parents_cons (t66 v h) (parents_cons (t89 v h) (parents_nil v)))))))))))))
theorem t177 : Sat v c177 := rupSound (a:=c177) (hs:=[c88,c72,c33,c132,c104,c13,c171,c16,c108,c17]) (by decide +kernel) (parents_cons (t88 v h) (parents_cons (t72 v h) (parents_cons (t33 v h) (parents_cons (t132 v h) (parents_cons (t104 v h) (parents_cons (t13 v h) (parents_cons (t171 v h) (parents_cons (t16 v h) (parents_cons (t108 v h) (parents_cons (t17 v h) (parents_nil v)))))))))))
theorem t178 : Sat v c178 := rupSound (a:=c178) (hs:=[c177,c7,c31,c60,c58,c33]) (by decide +kernel) (parents_cons (t177 v h) (parents_cons (t7 v h) (parents_cons (t31 v h) (parents_cons (t60 v h) (parents_cons (t58 v h) (parents_cons (t33 v h) (parents_nil v)))))))
theorem t179 : Sat v c179 := rupSound (a:=c179) (hs:=[c7,c31,c71,c60]) (by decide +kernel) (parents_cons (t7 v h) (parents_cons (t31 v h) (parents_cons (t71 v h) (parents_cons (t60 v h) (parents_nil v)))))
theorem t180 : Sat v c180 := rupSound (a:=c180) (hs:=[c178,c29,c179,c2,c126,c33,c75,c78]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t29 v h) (parents_cons (t179 v h) (parents_cons (t2 v h) (parents_cons (t126 v h) (parents_cons (t33 v h) (parents_cons (t75 v h) (parents_cons (t78 v h) (parents_nil v)))))))))
theorem t181 : Sat v c181 := rupSound (a:=c181) (hs:=[c29,c75,c78]) (by decide +kernel) (parents_cons (t29 v h) (parents_cons (t75 v h) (parents_cons (t78 v h) (parents_nil v))))
theorem t182 : Sat v c182 := rupSound (a:=c182) (hs:=[c176,c180,c142,c140,c33,c181,c136,c72,c31]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t180 v h) (parents_cons (t142 v h) (parents_cons (t140 v h) (parents_cons (t33 v h) (parents_cons (t181 v h) (parents_cons (t136 v h) (parents_cons (t72 v h) (parents_cons (t31 v h) (parents_nil v))))))))))
theorem t183 : Sat v c183 := rupSound (a:=c183) (hs:=[c142,c140,c131]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t140 v h) (parents_cons (t131 v h) (parents_nil v))))
theorem t184 : Sat v c184 := rupSound (a:=c184) (hs:=[c7,c31,c60]) (by decide +kernel) (parents_cons (t7 v h) (parents_cons (t31 v h) (parents_cons (t60 v h) (parents_nil v))))
theorem t185 : Sat v c185 := rupSound (a:=c185) (hs:=[c33,c184,c88,c72,c3,c57,c118]) (by decide +kernel) (parents_cons (t33 v h) (parents_cons (t184 v h) (parents_cons (t88 v h) (parents_cons (t72 v h) (parents_cons (t3 v h) (parents_cons (t57 v h) (parents_cons (t118 v h) (parents_nil v))))))))
theorem t186 : Sat v c186 := rupSound (a:=c186) (hs:=[c131,c185,c151,c30,c76,c1,c77,c72]) (by decide +kernel) (parents_cons (t131 v h) (parents_cons (t185 v h) (parents_cons (t151 v h) (parents_cons (t30 v h) (parents_cons (t76 v h) (parents_cons (t1 v h) (parents_cons (t77 v h) (parents_cons (t72 v h) (parents_nil v)))))))))
theorem t187 : Sat v c187 := rupSound (a:=c187) (hs:=[c182,c183,c186,c34,c30,c174,c76,c77]) (by decide +kernel) (parents_cons (t182 v h) (parents_cons (t183 v h) (parents_cons (t186 v h) (parents_cons (t34 v h) (parents_cons (t30 v h) (parents_cons (t174 v h) (parents_cons (t76 v h) (parents_cons (t77 v h) (parents_nil v)))))))))
theorem t188 : Sat v c188 := rupSound (a:=c188) (hs:=[c182,c183,c186,c34,c187,c164,c71,c32,c2,c104,c113,c77,c171,c40]) (by decide +kernel) (parents_cons (t182 v h) (parents_cons (t183 v h) (parents_cons (t186 v h) (parents_cons (t34 v h) (parents_cons (t187 v h) (parents_cons (t164 v h) (parents_cons (t71 v h) (parents_cons (t32 v h) (parents_cons (t2 v h) (parents_cons (t104 v h) (parents_cons (t113 v h) (parents_cons (t77 v h) (parents_cons (t171 v h) (parents_cons (t40 v h) (parents_nil v)))))))))))))))
theorem t189 : Sat v c189 := rupSound (a:=c189) (hs:=[c29,c179,c2]) (by decide +kernel) (parents_cons (t29 v h) (parents_cons (t179 v h) (parents_cons (t2 v h) (parents_nil v))))
theorem t190 : Sat v c190 := rupSound (a:=c190) (hs:=[c189,c58,c31,c2,c104,c171,c22,c66,c89]) (by decide +kernel) (parents_cons (t189 v h) (parents_cons (t58 v h) (parents_cons (t31 v h) (parents_cons (t2 v h) (parents_cons (t104 v h) (parents_cons (t171 v h) (parents_cons (t22 v h) (parents_cons (t66 v h) (parents_cons (t89 v h) (parents_nil v))))))))))
theorem t191 : Sat v c191 := rupSound (a:=c191) (hs:=[c182,c183,c186,c188,c190]) (by decide +kernel) (parents_cons (t182 v h) (parents_cons (t183 v h) (parents_cons (t186 v h) (parents_cons (t188 v h) (parents_cons (t190 v h) (parents_nil v))))))
theorem t192 : Sat v c192 := rupSound (a:=c192) (hs:=[c191,c58,c31,c88,c72,c59,c20,c128,c13]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t58 v h) (parents_cons (t31 v h) (parents_cons (t88 v h) (parents_cons (t72 v h) (parents_cons (t59 v h) (parents_cons (t20 v h) (parents_cons (t128 v h) (parents_cons (t13 v h) (parents_nil v))))))))))
theorem t193 : Sat v c193 := rupSound (a:=c193) (hs:=[c130,c10,c11]) (by decide +kernel) (parents_cons (t130 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_nil v))))
theorem t194 : Sat v c194 := rupSound (a:=c194) (hs:=[c191,c139,c192,c29,c135,c2,c70,c7,c20,c13,c193,c21,c65,c90]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t139 v h) (parents_cons (t192 v h) (parents_cons (t29 v h) (parents_cons (t135 v h) (parents_cons (t2 v h) (parents_cons (t70 v h) (parents_cons (t7 v h) (parents_cons (t20 v h) (parents_cons (t13 v h) (parents_cons (t193 v h) (parents_cons (t21 v h) (parents_cons (t65 v h) (parents_cons (t90 v h) (parents_nil v)))))))))))))))
theorem t195 : Sat v c195 := rupSound (a:=c195) (hs:=[c139,c34,c71,c105,c30]) (by decide +kernel) (parents_cons (t139 v h) (parents_cons (t34 v h) (parents_cons (t71 v h) (parents_cons (t105 v h) (parents_cons (t30 v h) (parents_nil v))))))
theorem t196 : Sat v c196 := rupSound (a:=c196) (hs:=[c191,c139,c194,c34,c195,c32,c135,c59,c172,c128]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t139 v h) (parents_cons (t194 v h) (parents_cons (t34 v h) (parents_cons (t195 v h) (parents_cons (t32 v h) (parents_cons (t135 v h) (parents_cons (t59 v h) (parents_cons (t172 v h) (parents_cons (t128 v h) (parents_nil v)))))))))))
theorem t197 : Sat v c197 := rupSound (a:=c197) (hs:=[c32,c59,c34,c72,c131,c160]) (by decide +kernel) (parents_cons (t32 v h) (parents_cons (t59 v h) (parents_cons (t34 v h) (parents_cons (t72 v h) (parents_cons (t131 v h) (parents_cons (t160 v h) (parents_nil v)))))))
theorem t198 : Sat v c198 := rupSound (a:=c198) (hs:=[c88,c13,c29,c75,c2,c120,c33]) (by decide +kernel) (parents_cons (t88 v h) (parents_cons (t13 v h) (parents_cons (t29 v h) (parents_cons (t75 v h) (parents_cons (t2 v h) (parents_cons (t120 v h) (parents_cons (t33 v h) (parents_nil v))))))))
theorem t199 : Sat v c199 := rupSound (a:=c199) (hs:=[c196,c142,c191,c8,c197,c198,c192,c72,c33]) (by decide +kernel) (parents_cons (t196 v h) (parents_cons (t142 v h) (parents_cons (t191 v h) (parents_cons (t8 v h) (parents_cons (t197 v h) (parents_cons (t198 v h) (parents_cons (t192 v h) (parents_cons (t72 v h) (parents_cons (t33 v h) (parents_nil v))))))))))
theorem t200 : Sat v c200 := rupSound (a:=c200) (hs:=[c199,c196,c142,c35,c65,c38]) (by decide +kernel) (parents_cons (t199 v h) (parents_cons (t196 v h) (parents_cons (t142 v h) (parents_cons (t35 v h) (parents_cons (t65 v h) (parents_cons (t38 v h) (parents_nil v)))))))
theorem t201 : Sat v c201 := rupSound (a:=c201) (hs:=[c199,c196,c200,c42,c10,c11]) (by decide +kernel) (parents_cons (t199 v h) (parents_cons (t196 v h) (parents_cons (t200 v h) (parents_cons (t42 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_nil v)))))))
theorem t202 : Sat v c202 := rupSound (a:=c202) (hs:=[c191,c199,c201,c103,c196,c142,c192,c29,c71,c75,c70,c120,c13]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t199 v h) (parents_cons (t201 v h) (parents_cons (t103 v h) (parents_cons (t196 v h) (parents_cons (t142 v h) (parents_cons (t192 v h) (parents_cons (t29 v h) (parents_cons (t71 v h) (parents_cons (t75 v h) (parents_cons (t70 v h) (parents_cons (t120 v h) (parents_cons (t13 v h) (parents_nil v))))))))))))))
theorem t203 : Sat v c203 := rupSound (a:=c203) (hs:=[c191,c199,c201,c103,c202,c34,c59,c71,c58]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t199 v h) (parents_cons (t201 v h) (parents_cons (t103 v h) (parents_cons (t202 v h) (parents_cons (t34 v h) (parents_cons (t59 v h) (parents_cons (t71 v h) (parents_cons (t58 v h) (parents_nil v))))))))))
theorem t204 : Sat v c204 := rupSound (a:=c204) (hs:=[c87,c4,c71,c117,c58]) (by decide +kernel) (parents_cons (t87 v h) (parents_cons (t4 v h) (parents_cons (t71 v h) (parents_cons (t117 v h) (parents_cons (t58 v h) (parents_nil v))))))
theorem t205 : Sat v c205 := rupSound (a:=c205) (hs:=[c100,c86,c95]) (by decide +kernel) (parents_cons (t100 v h) (parents_cons (t86 v h) (parents_cons (t95 v h) (parents_nil v))))
theorem t206 : Sat v c206 := rupSound (a:=c206) (hs:=[c49,c73,c94]) (by decide +kernel) (parents_cons (t49 v h) (parents_cons (t73 v h) (parents_cons (t94 v h) (parents_nil v))))
theorem t207 : Sat v c207 := rupSound (a:=c207) (hs:=[c142,c75,c26,c124,c23]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t75 v h) (parents_cons (t26 v h) (parents_cons (t124 v h) (parents_cons (t23 v h) (parents_nil v))))))
theorem t208 : Sat v c208 := rupSound (a:=c208) (hs:=[c203,c204,c34,c31,c58,c29,c206,c46,c207,c47,c7,c122,c80,c75]) (by decide +kernel) (parents_cons (t203 v h) (parents_cons (t204 v h) (parents_cons (t34 v h) (parents_cons (t31 v h) (parents_cons (t58 v h) (parents_cons (t29 v h) (parents_cons (t206 v h) (parents_cons (t46 v h) (parents_cons (t207 v h) (parents_cons (t47 v h) (parents_cons (t7 v h) (parents_cons (t122 v h) (parents_cons (t80 v h) (parents_cons (t75 v h) (parents_nil v)))))))))))))))
theorem t209 : Sat v c209 := rupSound (a:=c209) (hs:=[c208,c1,c71,c57,c206,c207,c139,c7,c60]) (by decide +kernel) (parents_cons (t208 v h) (parents_cons (t1 v h) (parents_cons (t71 v h) (parents_cons (t57 v h) (parents_cons (t206 v h) (parents_cons (t207 v h) (parents_cons (t139 v h) (parents_cons (t7 v h) (parents_cons (t60 v h) (parents_nil v))))))))))
theorem t210 : Sat v c210 := rupSound (a:=c210) (hs:=[c33,c139,c184]) (by decide +kernel) (parents_cons (t33 v h) (parents_cons (t139 v h) (parents_cons (t184 v h) (parents_nil v))))
theorem t212 : Sat v c212 := rupSound (a:=c212) (hs:=[c42,c10,c11]) (by decide +kernel) (parents_cons (t42 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_nil v))))
theorem t213 : Sat v c213 := rupSound (a:=c213) (hs:=[c208,c1,c209,c30,c31,c210,c142,c136,c103,c212,c35,c65,c38]) (by decide +kernel) (parents_cons (t208 v h) (parents_cons (t1 v h) (parents_cons (t209 v h) (parents_cons (t30 v h) (parents_cons (t31 v h) (parents_cons (t210 v h) (parents_cons (t142 v h) (parents_cons (t136 v h) (parents_cons (t103 v h) (parents_cons (t212 v h) (parents_cons (t35 v h) (parents_cons (t65 v h) (parents_cons (t38 v h) (parents_nil v))))))))))))))
theorem t214 : Sat v c214 := rupSound (a:=c214) (hs:=[c33,c181,c131]) (by decide +kernel) (parents_cons (t33 v h) (parents_cons (t181 v h) (parents_cons (t131 v h) (parents_nil v))))
theorem t215 : Sat v c215 := rupSound (a:=c215) (hs:=[c213,c33,c72,c29,c214,c142,c128,c126,c171,c111,c130,c40,c43]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t33 v h) (parents_cons (t72 v h) (parents_cons (t29 v h) (parents_cons (t214 v h) (parents_cons (t142 v h) (parents_cons (t128 v h) (parents_cons (t126 v h) (parents_cons (t171 v h) (parents_cons (t111 v h) (parents_cons (t130 v h) (parents_cons (t40 v h) (parents_cons (t43 v h) (parents_nil v))))))))))))))
theorem t216 : Sat v c216 := rupSound (a:=c216) (hs:=[c76,c14,c119]) (by decide +kernel) (parents_cons (t76 v h) (parents_cons (t14 v h) (parents_cons (t119 v h) (parents_nil v))))
theorem t217 : Sat v c217 := rupSound (a:=c217) (hs:=[c22,c66,c89]) (by decide +kernel) (parents_cons (t22 v h) (parents_cons (t66 v h) (parents_cons (t89 v h) (parents_nil v))))
theorem t218 : Sat v c218 := rupSound (a:=c218) (hs:=[c213,c215,c32,c57,c30,c217,c203,c69,c72,c216,c35,c18,c15,c54,c86,c51]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t215 v h) (parents_cons (t32 v h) (parents_cons (t57 v h) (parents_cons (t30 v h) (parents_cons (t217 v h) (parents_cons (t203 v h) (parents_cons (t69 v h) (parents_cons (t72 v h) (parents_cons (t216 v h) (parents_cons (t35 v h) (parents_cons (t18 v h) (parents_cons (t15 v h) (parents_cons (t54 v h) (parents_cons (t86 v h) (parents_cons (t51 v h) (parents_nil v)))))))))))))))))
theorem t219 : Sat v c219 := rupSound (a:=c219) (hs:=[c203,c213,c215,c32,c57,c72,c30,c69,c216,c218,c115,c28,c167,c51,c6]) (by decide +kernel) (parents_cons (t203 v h) (parents_cons (t213 v h) (parents_cons (t215 v h) (parents_cons (t32 v h) (parents_cons (t57 v h) (parents_cons (t72 v h) (parents_cons (t30 v h) (parents_cons (t69 v h) (parents_cons (t216 v h) (parents_cons (t218 v h) (parents_cons (t115 v h) (parents_cons (t28 v h) (parents_cons (t167 v h) (parents_cons (t51 v h) (parents_cons (t6 v h) (parents_nil v))))))))))))))))
theorem t220 : Sat v c220 := rupSound (a:=c220) (hs:=[c213,c203,c215,c32,c57,c30,c72,c69,c216,c217,c35,c18,c15,c219,c134]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t203 v h) (parents_cons (t215 v h) (parents_cons (t32 v h) (parents_cons (t57 v h) (parents_cons (t30 v h) (parents_cons (t72 v h) (parents_cons (t69 v h) (parents_cons (t216 v h) (parents_cons (t217 v h) (parents_cons (t35 v h) (parents_cons (t18 v h) (parents_cons (t15 v h) (parents_cons (t219 v h) (parents_cons (t134 v h) (parents_nil v))))))))))))))))
theorem t221 : Sat v c221 := rupSound (a:=c221) (hs:=[c213,c220,c2,c142,c140,c8,c197,c29,c72,c58,c59]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t220 v h) (parents_cons (t2 v h) (parents_cons (t142 v h) (parents_cons (t140 v h) (parents_cons (t8 v h) (parents_cons (t197 v h) (parents_cons (t29 v h) (parents_cons (t72 v h) (parents_cons (t58 v h) (parents_cons (t59 v h) (parents_nil v))))))))))))
theorem t222 : Sat v c222 := rupSound (a:=c222) (hs:=[c213,c221,c220,c58,c2,c217,c171,c128,c28,c167,c146]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t221 v h) (parents_cons (t220 v h) (parents_cons (t58 v h) (parents_cons (t2 v h) (parents_cons (t217 v h) (parents_cons (t171 v h) (parents_cons (t128 v h) (parents_cons (t28 v h) (parents_cons (t167 v h) (parents_cons (t146 v h) (parents_nil v))))))))))))
theorem t223 : Sat v c223 := rupSound (a:=c223) (hs:=[c221,c213,c220,c2,c203,c58,c217,c117,c171,c4,c128,c104,c13,c222,c63,c115,c54]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t213 v h) (parents_cons (t220 v h) (parents_cons (t2 v h) (parents_cons (t203 v h) (parents_cons (t58 v h) (parents_cons (t217 v h) (parents_cons (t117 v h) (parents_cons (t171 v h) (parents_cons (t4 v h) (parents_cons (t128 v h) (parents_cons (t104 v h) (parents_cons (t13 v h) (parents_cons (t222 v h) (parents_cons (t63 v h) (parents_cons (t115 v h) (parents_cons (t54 v h) (parents_nil v))))))))))))))))))
theorem t224 : Sat v c224 := rupSound (a:=c224) (hs:=[c113,c13,c108,c16,c17]) (by decide +kernel) (parents_cons (t113 v h) (parents_cons (t13 v h) (parents_cons (t108 v h) (parents_cons (t16 v h) (parents_cons (t17 v h) (parents_nil v))))))
theorem t225 : Sat v c225 := rupSound (a:=c225) (hs:=[c221,c213,c220,c2,c203,c223,c29,c32,c135,c117,c104,c164,c4,c171,c224,c132,c40,c77]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t213 v h) (parents_cons (t220 v h) (parents_cons (t2 v h) (parents_cons (t203 v h) (parents_cons (t223 v h) (parents_cons (t29 v h) (parents_cons (t32 v h) (parents_cons (t135 v h) (parents_cons (t117 v h) (parents_cons (t104 v h) (parents_cons (t164 v h) (parents_cons (t4 v h) (parents_cons (t171 v h) (parents_cons (t224 v h) (parents_cons (t132 v h) (parents_cons (t40 v h) (parents_cons (t77 v h) (parents_nil v)))))))))))))))))))
theorem t226 : Sat v c226 := rupSound (a:=c226) (hs:=[c213,c220,c2,c225,c34,c72,c29]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t220 v h) (parents_cons (t2 v h) (parents_cons (t225 v h) (parents_cons (t34 v h) (parents_cons (t72 v h) (parents_cons (t29 v h) (parents_nil v))))))))
theorem t227 : Sat v c227 := rupSound (a:=c227) (hs:=[c226,c2,c141,c29,c137,c32,c135,c104,c164,c171,c40]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t2 v h) (parents_cons (t141 v h) (parents_cons (t29 v h) (parents_cons (t137 v h) (parents_cons (t32 v h) (parents_cons (t135 v h) (parents_cons (t104 v h) (parents_cons (t164 v h) (parents_cons (t171 v h) (parents_cons (t40 v h) (parents_nil v))))))))))))
theorem t228 : Sat v c228 := rupSound (a:=c228) (hs:=[c226,c141,c132,c2,c227,c72,c76,c77]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t141 v h) (parents_cons (t132 v h) (parents_cons (t2 v h) (parents_cons (t227 v h) (parents_cons (t72 v h) (parents_cons (t76 v h) (parents_cons (t77 v h) (parents_nil v)))))))))
theorem t229 : Sat v c229 := rupSound (a:=c229) (hs:=[c226,c228,c141,c132,c58,c76,c31,c34,c30,c77]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t228 v h) (parents_cons (t141 v h) (parents_cons (t132 v h) (parents_cons (t58 v h) (parents_cons (t76 v h) (parents_cons (t31 v h) (parents_cons (t34 v h) (parents_cons (t30 v h) (parents_cons (t77 v h) (parents_nil v)))))))))))
theorem t230 : Sat v c230 := rupSound (a:=c230) (hs:=[c21,c65,c90]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t65 v h) (parents_cons (t90 v h) (parents_nil v))))
theorem t231 : Sat v c231 := rupSound (a:=c231) (hs:=[c226,c87,c133,c120]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t87 v h) (parents_cons (t133 v h) (parents_cons (t120 v h) (parents_nil v)))))
theorem t232 : Sat v c232 := rupSound (a:=c232) (hs:=[c226,c141,c228,c7,c229,c137,c71,c231,c14,c205,c27,c51,c102]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t141 v h) (parents_cons (t228 v h) (parents_cons (t7 v h) (parents_cons (t229 v h) (parents_cons (t137 v h) (parents_cons (t71 v h) (parents_cons (t231 v h) (parents_cons (t14 v h) (parents_cons (t205 v h) (parents_cons (t27 v h) (parents_cons (t51 v h) (parents_cons (t102 v h) (parents_nil v))))))))))))))
theorem t233 : Sat v c233 := rupSound (a:=c233) (hs:=[c226,c14,c70,c19]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t14 v h) (parents_cons (t70 v h) (parents_cons (t19 v h) (parents_nil v)))))
theorem t234 : Sat v c234 := rupSound (a:=c234) (hs:=[c226,c85,c53,c52]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t85 v h) (parents_cons (t53 v h) (parents_cons (t52 v h) (parents_nil v)))))
theorem t235 : Sat v c235 := rupSound (a:=c235) (hs:=[c226,c232,c71,c34,c31,c29,c230,c42,c212,c127,c36,c37,c90,c81,c233,c87,c120,c234,c116,c27,c52,c100,c5]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t232 v h) (parents_cons (t71 v h) (parents_cons (t34 v h) (parents_cons (t31 v h) (parents_cons (t29 v h) (parents_cons (t230 v h) (parents_cons (t42 v h) (parents_cons (t212 v h) (parents_cons (t127 v h) (parents_cons (t36 v h) (parents_cons (t37 v h) (parents_cons (t90 v h) (parents_cons (t81 v h) (parents_cons (t233 v h) (parents_cons (t87 v h) (parents_cons (t120 v h) (parents_cons (t234 v h) (parents_cons (t116 v h) (parents_cons (t27 v h) (parents_cons (t52 v h) (parents_cons (t100 v h) (parents_cons (t5 v h) (parents_nil v))))))))))))))))))))))))
theorem t236 : Sat v c236 := rupSound (a:=c236) (hs:=[c235,c58,c31,c30,c34,c132,c76,c77]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t58 v h) (parents_cons (t31 v h) (parents_cons (t30 v h) (parents_cons (t34 v h) (parents_cons (t132 v h) (parents_cons (t76 v h) (parents_cons (t77 v h) (parents_nil v)))))))))
theorem t237 : Sat v c237 := rupSound (a:=c237) (hs:=[c226,c232,c140,c235,c58,c31,c34,c30,c59,c212,c236,c125,c129,c112,c44,c39]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t232 v h) (parents_cons (t140 v h) (parents_cons (t235 v h) (parents_cons (t58 v h) (parents_cons (t31 v h) (parents_cons (t34 v h) (parents_cons (t30 v h) (parents_cons (t59 v h) (parents_cons (t212 v h) (parents_cons (t236 v h) (parents_cons (t125 v h) (parents_cons (t129 v h) (parents_cons (t112 v h) (parents_cons (t44 v h) (parents_cons (t39 v h) (parents_nil v)))))))))))))))))
theorem t238 : Sat v c238 := rupSound (a:=c238) (hs:=[c232,c237,c8,c140,c72,c58,c59]) (by decide +kernel) (parents_cons (t232 v h) (parents_cons (t237 v h) (parents_cons (t8 v h) (parents_cons (t140 v h) (parents_cons (t72 v h) (parents_cons (t58 v h) (parents_cons (t59 v h) (parents_nil v))))))))
theorem t239 : Sat v c239 := rupSound (a:=c239) (hs:=[c140,c237,c2,c8,c238,c29,c32,c34,c59]) (by decide +kernel) (parents_cons (t140 v h) (parents_cons (t237 v h) (parents_cons (t2 v h) (parents_cons (t8 v h) (parents_cons (t238 v h) (parents_cons (t29 v h) (parents_cons (t32 v h) (parents_cons (t34 v h) (parents_cons (t59 v h) (parents_nil v))))))))))
theorem t240 : Sat v c240 := rupSound (a:=c240) (hs:=[c232,c239]) (by decide +kernel) (parents_cons (t232 v h) (parents_cons (t239 v h) (parents_nil v)))
theorem t241 : Sat v c241 := rupSound (a:=c241) (hs:=[c240,c226,c33,c145,c79,c9,c76,c12,c129]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t226 v h) (parents_cons (t33 v h) (parents_cons (t145 v h) (parents_cons (t79 v h) (parents_cons (t9 v h) (parents_cons (t76 v h) (parents_cons (t12 v h) (parents_cons (t129 v h) (parents_nil v))))))))))
theorem t242 : Sat v c242 := rupSound (a:=c242) (hs:=[c240,c1,c33,c32,c145,c50,c74,c93]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t1 v h) (parents_cons (t33 v h) (parents_cons (t32 v h) (parents_cons (t145 v h) (parents_cons (t50 v h) (parents_cons (t74 v h) (parents_cons (t93 v h) (parents_nil v)))))))))
theorem t243 : Sat v c243 := rupSound (a:=c243) (hs:=[c240,c226,c1,c33,c145,c32,c217,c241,c8,c141,c76,c242,c25,c123,c24]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t226 v h) (parents_cons (t1 v h) (parents_cons (t33 v h) (parents_cons (t145 v h) (parents_cons (t32 v h) (parents_cons (t217 v h) (parents_cons (t241 v h) (parents_cons (t8 v h) (parents_cons (t141 v h) (parents_cons (t76 v h) (parents_cons (t242 v h) (parents_cons (t25 v h) (parents_cons (t123 v h) (parents_cons (t24 v h) (parents_nil v))))))))))))))))
theorem t244 : Sat v c244 := rupSound (a:=c244) (hs:=[c240,c1,c243,c72,c57,c29,c32]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t1 v h) (parents_cons (t243 v h) (parents_cons (t72 v h) (parents_cons (t57 v h) (parents_cons (t29 v h) (parents_cons (t32 v h) (parents_nil v))))))))
theorem t245 : Sat v c245 := rupSound (a:=c245) (hs:=[c240,c72,c57,c8,c60,c139]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t72 v h) (parents_cons (t57 v h) (parents_cons (t8 v h) (parents_cons (t60 v h) (parents_cons (t139 v h) (parents_nil v)))))))
theorem t246 : Sat v c246 := rupSound (a:=c246) (hs:=[c226,c66,c36,c37]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t66 v h) (parents_cons (t36 v h) (parents_cons (t37 v h) (parents_nil v)))))
theorem t247 : Sat v c247 := rupSound (a:=c247) (hs:=[c240,c244,c171,c9,c106,c12,c109]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t244 v h) (parents_cons (t171 v h) (parents_cons (t9 v h) (parents_cons (t106 v h) (parents_cons (t12 v h) (parents_cons (t109 v h) (parents_nil v))))))))
theorem t248 : Sat v c248 := rupSound (a:=c248) (hs:=[c246,c247]) (by decide +kernel) (parents_cons (t246 v h) (parents_cons (t247 v h) (parents_nil v)))
theorem t249 : Sat v c249 := rupSound (a:=c249) (hs:=[c240,c72,c57,c32,c214,c245,c248]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t72 v h) (parents_cons (t57 v h) (parents_cons (t32 v h) (parents_cons (t214 v h) (parents_cons (t245 v h) (parents_cons (t248 v h) (parents_nil v))))))))
theorem t250 : Sat v c250 := rupSound (a:=c250) (hs:=[c240,c249,c87,c3,c118]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t249 v h) (parents_cons (t87 v h) (parents_cons (t3 v h) (parents_cons (t118 v h) (parents_nil v))))))
theorem t251 : Sat v c251 := rupSound (a:=c251) (hs:=[c240,c244,c226,c249,c103,c127,c7,c57,c230,c42,c36,c37,c90,c81,c250,c14,c19,c205,c27,c64,c116,c53]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t244 v h) (parents_cons (t226 v h) (parents_cons (t249 v h) (parents_cons (t103 v h) (parents_cons (t127 v h) (parents_cons (t7 v h) (parents_cons (t57 v h) (parents_cons (t230 v h) (parents_cons (t42 v h) (parents_cons (t36 v h) (parents_cons (t37 v h) (parents_cons (t90 v h) (parents_cons (t81 v h) (parents_cons (t250 v h) (parents_cons (t14 v h) (parents_cons (t19 v h) (parents_cons (t205 v h) (parents_cons (t27 v h) (parents_cons (t64 v h) (parents_cons (t116 v h) (parents_cons (t53 v h) (parents_nil v)))))))))))))))))))))))
theorem t252 : Sat v c252 := rupSound (a:=c252) (hs:=[c240,c244,c249,c7,c103,c251,c30,c136,c31]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t244 v h) (parents_cons (t249 v h) (parents_cons (t7 v h) (parents_cons (t103 v h) (parents_cons (t251 v h) (parents_cons (t30 v h) (parents_cons (t136 v h) (parents_cons (t31 v h) (parents_nil v))))))))))
theorem t253 : Sat v c253 := rupSound (a:=c253) (hs:=[c240,c114,c14,c107,c15,c18]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t114 v h) (parents_cons (t14 v h) (parents_cons (t107 v h) (parents_cons (t15 v h) (parents_cons (t18 v h) (parents_nil v)))))))
theorem t254 : Sat v c254 := rupSound (a:=c254) (hs:=[c240,c244,c252,c249,c30,c31,c210,c136,c250,c212,c109,c44,c253,c131,c39,c78]) (by decide +kernel) (parents_cons (t240 v h) (parents_cons (t244 v h) (parents_cons (t252 v h) (parents_cons (t249 v h) (parents_cons (t30 v h) (parents_cons (t31 v h) (parents_cons (t210 v h) (parents_cons (t136 v h) (parents_cons (t250 v h) (parents_cons (t212 v h) (parents_cons (t109 v h) (parents_cons (t44 v h) (parents_cons (t253 v h) (parents_cons (t131 v h) (parents_cons (t39 v h) (parents_cons (t78 v h) (parents_nil v)))))))))))))))))
theorem t255 : Sat v c255 := rupSound (a:=c255) (hs:=[c244,c240,c249,c252,c254,c57,c230,c60,c212,c139]) (by decide +kernel) (parents_cons (t244 v h) (parents_cons (t240 v h) (parents_cons (t249 v h) (parents_cons (t252 v h) (parents_cons (t254 v h) (parents_cons (t57 v h) (parents_cons (t230 v h) (parents_cons (t60 v h) (parents_cons (t212 v h) (parents_cons (t139 v h) (parents_nil v)))))))))))
theorem t256 : Sat v c256 := rupSound (a:=c256) (hs:=[c255,c240,c33]) (by decide +kernel) (parents_cons (t255 v h) (parents_cons (t240 v h) (parents_cons (t33 v h) (parents_nil v))))
theorem t257 : Sat v c257 := rupSound (a:=c257) (hs:=[c255,c240,c256,c145]) (by decide +kernel) (parents_cons (t255 v h) (parents_cons (t240 v h) (parents_cons (t256 v h) (parents_cons (t145 v h) (parents_nil v)))))
theorem t258 : Sat v c258 := rupSound (a:=c258) (hs:=[c256,c257,c244,c30]) (by decide +kernel) (parents_cons (t256 v h) (parents_cons (t257 v h) (parents_cons (t244 v h) (parents_cons (t30 v h) (parents_nil v)))))
theorem no_assignment : False := by simpa [Sat,c258] using t258 v h
#print axioms no_assignment
end Case02
end PrimeCover
