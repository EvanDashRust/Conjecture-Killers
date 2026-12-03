import UnitProof

namespace PrimeCover
namespace Case06
set_option maxRecDepth 8192

def c1 : Clause := [(7,true),(10,true),(37,true),(43,true)]
def c2 : Clause := [(43,false),(37,false),(10,false),(7,false)]
def c3 : Clause := [(4,true),(10,true),(24,true)]
def c4 : Clause := [(24,false),(10,false),(4,false)]
def c5 : Clause := [(6,true),(10,true),(35,true)]
def c6 : Clause := [(35,false),(10,false),(6,false)]
def c7 : Clause := [(17,true),(24,true),(35,true)]
def c8 : Clause := [(35,false),(24,false),(17,false)]
def c9 : Clause := [(26,true),(29,true),(39,true),(43,true)]
def c10 : Clause := [(43,false),(39,false),(29,false),(26,false)]
def c11 : Clause := [(0,true),(5,true),(36,true)]
def c12 : Clause := [(36,false),(5,false),(0,false)]
def c13 : Clause := [(3,true),(5,true),(41,true)]
def c14 : Clause := [(41,false),(5,false),(3,false)]
def c15 : Clause := [(0,true),(6,true),(24,true)]
def c16 : Clause := [(24,false),(6,false),(0,false)]
def c17 : Clause := [(1,true),(7,true),(24,true)]
def c18 : Clause := [(24,false),(7,false),(1,false)]
def c19 : Clause := [(1,true),(10,true),(23,true),(37,true)]
def c20 : Clause := [(37,false),(23,false),(10,false),(1,false)]
def c21 : Clause := [(8,true),(16,true),(31,true)]
def c22 : Clause := [(31,false),(16,false),(8,false)]
def c23 : Clause := [(3,true),(8,true),(20,true)]
def c24 : Clause := [(20,false),(8,false),(3,false)]
def c25 : Clause := [(20,true),(28,true),(31,true)]
def c26 : Clause := [(31,false),(28,false),(20,false)]
def c27 : Clause := [(22,true),(27,true),(32,true),(40,true)]
def c28 : Clause := [(40,false),(32,false),(27,false),(22,false)]
def c29 : Clause := [(24,true),(26,true),(34,true),(39,true)]
def c32 : Clause := [(40,false),(34,false),(26,false),(22,false)]
def c33 : Clause := [(3,true),(9,true),(24,true)]
def c34 : Clause := [(24,false),(9,false),(3,false)]
def c35 : Clause := [(8,true),(9,true),(40,true),(41,true)]
def c36 : Clause := [(41,false),(40,false),(9,false),(8,false)]
def c37 : Clause := [(12,true),(16,true),(40,true),(41,true)]
def c38 : Clause := [(41,false),(40,false),(16,false),(12,false)]
def c39 : Clause := [(20,true),(24,true),(40,true),(41,true)]
def c40 : Clause := [(41,false),(40,false),(24,false),(20,false)]
def c41 : Clause := [(27,true),(28,true),(40,true),(41,true)]
def c42 : Clause := [(41,false),(40,false),(28,false),(27,false)]
def c43 : Clause := [(0,true),(10,true),(17,true)]
def c44 : Clause := [(17,false),(10,false),(0,false)]
def c45 : Clause := [(2,true),(10,true),(23,true),(39,true)]
def c46 : Clause := [(39,false),(23,false),(10,false),(2,false)]
def c47 : Clause := [(5,true),(10,true),(22,true)]
def c48 : Clause := [(22,false),(10,false),(5,false)]
def c49 : Clause := [(8,true),(10,true),(39,true)]
def c50 : Clause := [(39,false),(10,false),(8,false)]
def c51 : Clause := [(13,true),(16,true),(39,true)]
def c52 : Clause := [(39,false),(16,false),(13,false)]
def c53 : Clause := [(31,true),(32,true),(39,true)]
def c54 : Clause := [(39,false),(32,false),(31,false)]
def c55 : Clause := [(5,true),(11,true),(23,true)]
def c56 : Clause := [(23,false),(11,false),(5,false)]
def c59 : Clause := [(9,true),(11,true),(41,true),(43,true)]
def c60 : Clause := [(43,false),(41,false),(11,false),(9,false)]
def c61 : Clause := [(6,true),(16,true),(34,true),(36,true)]
def c62 : Clause := [(36,false),(34,false),(16,false),(6,false)]
def c63 : Clause := [(3,true),(12,true),(27,true)]
def c64 : Clause := [(27,false),(12,false),(3,false)]
def c65 : Clause := [(9,true),(12,true),(31,true)]
def c66 : Clause := [(31,false),(12,false),(9,false)]
def c67 : Clause := [(10,true),(13,true),(31,true)]
def c68 : Clause := [(31,false),(13,false),(10,false)]
def c69 : Clause := [(5,true),(13,true),(26,true)]
def c70 : Clause := [(26,false),(13,false),(5,false)]
def c71 : Clause := [(22,true),(26,true),(31,true)]
def c72 : Clause := [(31,false),(26,false),(22,false)]
def c73 : Clause := [(11,true),(14,true),(31,true)]
def c74 : Clause := [(31,false),(14,false),(11,false)]
def c75 : Clause := [(9,true),(16,true),(34,true),(41,true)]
def c76 : Clause := [(41,false),(34,false),(16,false),(9,false)]
def c77 : Clause := [(24,true),(28,true),(34,true),(41,true)]
def c78 : Clause := [(41,false),(34,false),(28,false),(24,false)]
def c79 : Clause := [(10,true),(15,true),(34,true)]
def c80 : Clause := [(34,false),(15,false),(10,false)]
def c81 : Clause := [(17,true),(25,true),(34,true)]
def c82 : Clause := [(34,false),(25,false),(17,false)]
def c83 : Clause := [(24,true),(25,true),(34,true),(35,true)]
def c84 : Clause := [(35,false),(34,false),(25,false),(24,false)]
def c85 : Clause := [(8,true),(15,true),(32,true),(40,true)]
def c86 : Clause := [(40,false),(32,false),(15,false),(8,false)]
def c87 : Clause := [(11,true),(15,true),(32,true),(43,true)]
def c88 : Clause := [(43,false),(32,false),(15,false),(11,false)]
def c89 : Clause := [(22,true),(29,true),(33,true),(42,true)]
def c90 : Clause := [(42,false),(33,false),(29,false),(22,false)]
def c93 : Clause := [(3,true),(16,true),(28,true)]
def c94 : Clause := [(28,false),(16,false),(3,false)]
def c95 : Clause := [(10,true),(16,true),(32,true)]
def c96 : Clause := [(32,false),(16,false),(10,false)]
def c97 : Clause := [(1,true),(10,true),(18,true),(42,true)]
def c98 : Clause := [(42,false),(18,false),(10,false),(1,false)]
def c99 : Clause := [(3,true),(11,true),(19,true),(37,true)]
def c100 : Clause := [(37,false),(19,false),(11,false),(3,false)]
def c101 : Clause := [(1,true),(11,true),(22,true),(37,true)]
def c102 : Clause := [(37,false),(22,false),(11,false),(1,false)]
def c103 : Clause := [(4,true),(9,true),(20,true),(39,true)]
def c104 : Clause := [(39,false),(20,false),(9,false),(4,false)]
def c105 : Clause := [(5,true),(8,true),(20,true),(41,true)]
def c106 : Clause := [(41,false),(20,false),(8,false),(5,false)]
def c107 : Clause := [(3,true),(10,true),(20,true),(39,true)]
def c108 : Clause := [(39,false),(20,false),(10,false),(3,false)]
def c109 : Clause := [(3,true),(13,true),(28,true),(39,true)]
def c110 : Clause := [(39,false),(28,false),(13,false),(3,false)]
def c111 : Clause := [(19,true),(20,true),(38,true),(39,true)]
def c112 : Clause := [(39,false),(38,false),(20,false),(19,false)]
def c113 : Clause := [(21,true),(30,true),(31,true)]
def c114 : Clause := [(31,false),(30,false),(21,false)]
def c115 : Clause := [(2,true),(8,true),(24,true),(43,true)]
def c116 : Clause := [(43,false),(24,false),(8,false),(2,false)]
def c117 : Clause := [(8,true),(14,true),(34,true),(43,true)]
def c118 : Clause := [(43,false),(34,false),(14,false),(8,false)]
def c119 : Clause := [(5,true),(8,true),(24,true),(40,true)]
def c120 : Clause := [(40,false),(24,false),(8,false),(5,false)]
def c121 : Clause := [(5,true),(16,true),(27,true),(40,true)]
def c122 : Clause := [(40,false),(27,false),(16,false),(5,false)]
def c123 : Clause := [(3,true),(10,true),(22,true),(41,true)]
def c124 : Clause := [(41,false),(22,false),(10,false),(3,false)]
def c125 : Clause := [(5,true),(8,true),(22,true),(39,true)]
def c126 : Clause := [(39,false),(22,false),(8,false),(5,false)]
def c127 : Clause := [(5,true),(16,true),(26,true),(39,true)]
def c128 : Clause := [(39,false),(26,false),(16,false),(5,false)]
def c129 : Clause := [(20,true),(22,true),(39,true),(41,true)]
def c130 : Clause := [(41,false),(39,false),(22,false),(20,false)]
def c131 : Clause := [(26,true),(28,true),(39,true),(41,true)]
def c132 : Clause := [(41,false),(39,false),(28,false),(26,false)]
def c133 : Clause := [(23,true),(24,true),(43,true)]
def c134 : Clause := [(43,false),(24,false),(23,false)]
def c135 : Clause := [(3,true),(13,true),(26,true),(41,true)]
def c136 : Clause := [(41,false),(26,false),(13,false),(3,false)]
def c137 : Clause := [(25,true),(26,true),(35,true),(39,true)]
def c138 : Clause := [(39,false),(35,false),(26,false),(25,false)]
def c139 : Clause := [(23,true),(27,true),(31,true),(43,true)]
def c140 : Clause := [(43,false),(31,false),(27,false),(23,false)]
def c141 : Clause := [(24,true),(27,true),(31,true)]
def c142 : Clause := [(31,false),(27,false),(24,false)]
def c143 : Clause := [(5,true),(16,true),(28,true),(41,true)]
def c145 : Clause := [(22,true),(28,true),(32,true),(41,true)]
def c146 : Clause := [(41,false),(32,false),(28,false),(22,false)]
def c147 : Clause := [(23,true),(29,true),(34,true)]
def c148 : Clause := [(34,false),(29,false),(23,false)]
def c149 : Clause := [(5,true),(16,true),(29,true),(43,true)]
def c150 : Clause := [(43,false),(29,false),(16,false),(5,false)]
def c151 : Clause := [(24,true),(29,true),(34,true),(43,true)]
def c153 : Clause := [(23,true),(30,true),(33,true)]
def c154 : Clause := [(33,false),(30,false),(23,false)]
def c155 : Clause := [(10,true),(15,true),(31,true),(40,true)]
def c156 : Clause := [(40,false),(31,false),(15,false),(10,false)]
def c157 : Clause := [(10,true),(13,true),(34,true),(40,true)]
def c158 : Clause := [(40,false),(34,false),(13,false),(10,false)]
def c159 : Clause := [(17,true),(25,true),(31,true),(40,true)]
def c160 : Clause := [(40,false),(31,false),(25,false),(17,false)]
def c162 : Clause := [(40,false),(31,false),(29,false),(23,false)]
def c163 : Clause := [(18,true),(29,true),(33,true),(38,true)]
def c164 : Clause := [(38,false),(33,false),(29,false),(18,false)]
def c165 : Clause := [(21,true),(27,true),(33,true),(43,true)]
def c166 : Clause := [(43,false),(33,false),(27,false),(21,false)]
def c167 : Clause := [(8,true),(16,true),(34,true),(40,true)]
def c168 : Clause := [(40,false),(34,false),(16,false),(8,false)]
def c171 : Clause := [(31,true),(34,true),(40,true)]
def c172 : Clause := [(40,false),(34,false),(31,false)]
def c174 : Clause := [(22,false),(32,false),(31,true),(39,false),(41,false)]
def c175 : Clause := [(16,false),(32,false),(31,true),(39,false)]
def c176 : Clause := [(32,false),(31,true),(41,false),(39,false)]
def c177 : Clause := [(16,true),(32,true),(31,true),(39,false)]
def c178 : Clause := [(34,false),(39,false),(40,false),(41,false)]
def c179 : Clause := [(23,false),(10,false),(37,false),(43,false)]
def c180 : Clause := [(31,true),(32,true),(37,false),(39,false),(40,false),(41,false),(43,false)]
def c181 : Clause := [(10,false),(31,false),(35,false),(36,false),(37,false),(39,false),(40,false),(41,false),(43,false)]
def c182 : Clause := [(29,false),(16,false),(39,false),(43,false)]
def c183 : Clause := [(32,true),(35,false),(36,false),(37,false),(39,false),(40,false),(41,false),(43,false)]
def c184 : Clause := [(32,false),(39,false),(41,false)]
def c185 : Clause := [(24,true),(35,true),(31,false),(34,true),(40,false)]
def c186 : Clause := [(24,false),(31,false),(39,false),(40,false),(41,false),(43,false)]
def c187 : Clause := [(16,true),(36,true),(35,false),(32,true),(34,true)]
def c188 : Clause := [(37,false),(39,false),(40,false),(41,false),(43,false)]
def c189 : Clause := [(10,true),(31,false),(39,false),(40,false),(41,false),(43,false)]
def c190 : Clause := [(31,false),(39,false),(40,false),(41,false),(43,false)]
def c191 : Clause := [(39,false),(40,false),(41,false),(42,false),(43,false)]
def c192 : Clause := [(3,true),(13,true),(31,false),(39,true)]
def c193 : Clause := [(10,false),(31,false),(39,true),(41,false)]
def c194 : Clause := [(32,true),(39,true),(41,false)]
def c195 : Clause := [(31,false),(39,true),(40,false),(41,false)]
def c196 : Clause := [(3,false),(16,true),(13,false),(39,true),(41,false)]
def c197 : Clause := [(10,true),(39,true),(40,false),(41,false)]
def c198 : Clause := [(40,false),(41,false),(43,false),(42,false)]
def c199 : Clause := [(16,true),(34,false),(31,true),(39,true),(41,false),(43,false)]
def c200 : Clause := [(31,true),(39,true),(40,true),(41,false),(43,false)]
def c201 : Clause := [(31,false),(39,true),(41,false)]
def c202 : Clause := [(39,true),(40,true),(43,false),(41,false)]
def c203 : Clause := [(3,true),(10,true),(31,false),(39,false),(40,true),(41,false)]
def c204 : Clause := [(10,true),(31,false),(39,false),(40,true),(41,false)]
def c205 : Clause := [(31,false),(40,true),(41,false),(43,false)]
def c206 : Clause := [(40,true),(41,false),(43,false)]
def c207 : Clause := [(41,false),(42,false),(43,false)]
def c208 : Clause := [(10,false),(31,true),(39,false),(40,true)]
def c209 : Clause := [(31,true),(39,false),(40,true),(43,false)]
def c210 : Clause := [(24,true),(9,false),(10,true),(39,false),(40,true),(41,true)]
def c211 : Clause := [(10,true),(31,false),(39,false),(40,true),(41,true)]
def c212 : Clause := [(39,false),(40,true),(41,true),(43,false)]
def c213 : Clause := [(31,false),(22,true),(20,false),(10,false),(39,true),(41,true)]
def c214 : Clause := [(31,true),(8,true),(10,false),(39,true)]
def c215 : Clause := [(8,true),(10,false),(39,true),(40,true),(41,true)]
def c216 : Clause := [(31,false),(8,false),(10,false),(39,true)]
def c217 : Clause := [(5,false),(13,false),(31,true),(10,false)]
def c218 : Clause := [(10,false),(39,true),(41,true),(40,true)]
def c219 : Clause := [(31,true),(10,true),(39,true),(40,true),(43,false)]
def c220 : Clause := [(24,false),(10,true),(39,true),(43,false)]
def c221 : Clause := [(40,true),(41,true),(43,false)]
def c222 : Clause := [(31,false),(22,false),(24,true),(39,true),(40,false)]
def c223 : Clause := [(22,false),(24,true),(40,false),(39,true)]
def c224 : Clause := [(10,true),(39,true),(41,true),(43,false)]
def c225 : Clause := [(22,true),(20,false),(41,true),(10,false),(39,true)]
def c226 : Clause := [(22,true),(10,false),(39,true),(41,true)]
def c227 : Clause := [(39,true),(41,true),(43,false)]
def c228 : Clause := [(5,true),(10,false),(39,false),(41,true)]
def c229 : Clause := [(31,false),(20,false),(22,true),(39,false),(41,true)]
def c230 : Clause := [(31,true),(22,true),(5,false),(8,true),(39,false)]
def c231 : Clause := [(10,false),(39,false),(40,false),(41,true)]
def c232 : Clause := [(32,true),(22,true),(10,true),(41,true)]
def c233 : Clause := [(22,true),(10,true),(39,false),(41,true)]
def c234 : Clause := [(31,true),(10,true),(39,false),(41,true)]
def c235 : Clause := [(41,true),(43,false)]
def c236 : Clause := [(39,false),(43,false)]
def c237 : Clause := [(41,false),(43,false)]
def c238 : Clause := [(43,false)]
def c239 : Clause := [(40,false),(41,false),(39,true)]
def c240 : Clause := [(16,true),(41,false),(39,true)]
def c241 : Clause := [(24,true),(9,true),(31,true)]
def c242 : Clause := [(35,false),(24,false),(40,true),(31,true)]
def c243 : Clause := [(41,false),(39,true)]
def c244 : Clause := [(40,true),(12,false),(34,false),(24,false),(31,true),(39,true)]
def c245 : Clause := [(16,true),(40,false),(34,false),(24,false),(31,true),(39,true)]
def c246 : Clause := [(40,false),(34,false),(24,false),(31,true),(39,true)]
def c247 : Clause := [(34,false),(24,false),(31,true),(39,true)]
def c248 : Clause := [(10,true),(40,false),(34,true),(32,false),(39,true)]
def c249 : Clause := [(24,false),(31,true),(39,true)]
def c250 : Clause := [(34,true),(31,true),(39,true)]
def c251 : Clause := [(22,true),(31,true),(39,true)]
def c252 : Clause := [(31,true),(39,true)]
def c253 : Clause := [(40,true),(24,true),(39,true)]
def c254 : Clause := [(24,true),(39,true)]
def c255 : Clause := [(22,true),(40,false),(39,true)]
def c256 : Clause := [(10,true),(40,false),(39,true)]
def c257 : Clause := [(40,false),(39,true)]
def c259 : Clause := [(37,true),(39,true)]
def c260 : Clause := [(33,true),(39,true)]
def c261 : Clause := [(39,true)]
def c262 : Clause := [(22,true),(10,true),(31,false),(24,false)]
def c263 : Clause := [(41,false),(5,false),(22,false),(8,true)]
def c266 : Clause := [(22,false),(10,false),(31,false)]
def c267 : Clause := [(10,false),(27,true),(31,false)]
def c268 : Clause := [(31,false),(24,false)]
def c269 : Clause := [(10,true),(31,true)]
def c270 : Clause := [(23,true)]
def c271 : Clause := [(31,true)]
def c273 : Clause := [(24,false)]
def c274 : Clause := [(10,false)]
def c280 : Clause := [(40,false)]
def c281 : Clause := [(41,true)]
def c283 : Clause := []

def root (i : Nat) : Clause := (if i < 85 then (if i < 43 then (if i < 21 then (if i < 11 then (if i < 6 then (if i < 3 then (if i < 2 then c1 else c2) else (if i < 4 then c3 else (if i < 5 then c4 else c5))) else (if i < 8 then (if i < 7 then c6 else c7) else (if i < 9 then c8 else (if i < 10 then c9 else c10)))) else (if i < 16 then (if i < 13 then (if i < 12 then c11 else c12) else (if i < 14 then c13 else (if i < 15 then c14 else c15))) else (if i < 18 then (if i < 17 then c16 else c17) else (if i < 19 then c18 else (if i < 20 then c19 else c20))))) else (if i < 33 then (if i < 26 then (if i < 23 then (if i < 22 then c21 else c22) else (if i < 24 then c23 else (if i < 25 then c24 else c25))) else (if i < 28 then (if i < 27 then c26 else c27) else (if i < 29 then c28 else (if i < 32 then c29 else c32)))) else (if i < 38 then (if i < 35 then (if i < 34 then c33 else c34) else (if i < 36 then c35 else (if i < 37 then c36 else c37))) else (if i < 40 then (if i < 39 then c38 else c39) else (if i < 41 then c40 else (if i < 42 then c41 else c42)))))) else (if i < 65 then (if i < 53 then (if i < 48 then (if i < 45 then (if i < 44 then c43 else c44) else (if i < 46 then c45 else (if i < 47 then c46 else c47))) else (if i < 50 then (if i < 49 then c48 else c49) else (if i < 51 then c50 else (if i < 52 then c51 else c52)))) else (if i < 60 then (if i < 55 then (if i < 54 then c53 else c54) else (if i < 56 then c55 else (if i < 59 then c56 else c59))) else (if i < 62 then (if i < 61 then c60 else c61) else (if i < 63 then c62 else (if i < 64 then c63 else c64))))) else (if i < 75 then (if i < 70 then (if i < 67 then (if i < 66 then c65 else c66) else (if i < 68 then c67 else (if i < 69 then c68 else c69))) else (if i < 72 then (if i < 71 then c70 else c71) else (if i < 73 then c72 else (if i < 74 then c73 else c74)))) else (if i < 80 then (if i < 77 then (if i < 76 then c75 else c76) else (if i < 78 then c77 else (if i < 79 then c78 else c79))) else (if i < 82 then (if i < 81 then c80 else c81) else (if i < 83 then c82 else (if i < 84 then c83 else c84))))))) else (if i < 127 then (if i < 107 then (if i < 97 then (if i < 90 then (if i < 87 then (if i < 86 then c85 else c86) else (if i < 88 then c87 else (if i < 89 then c88 else c89))) else (if i < 94 then (if i < 93 then c90 else c93) else (if i < 95 then c94 else (if i < 96 then c95 else c96)))) else (if i < 102 then (if i < 99 then (if i < 98 then c97 else c98) else (if i < 100 then c99 else (if i < 101 then c100 else c101))) else (if i < 104 then (if i < 103 then c102 else c103) else (if i < 105 then c104 else (if i < 106 then c105 else c106))))) else (if i < 117 then (if i < 112 then (if i < 109 then (if i < 108 then c107 else c108) else (if i < 110 then c109 else (if i < 111 then c110 else c111))) else (if i < 114 then (if i < 113 then c112 else c113) else (if i < 115 then c114 else (if i < 116 then c115 else c116)))) else (if i < 122 then (if i < 119 then (if i < 118 then c117 else c118) else (if i < 120 then c119 else (if i < 121 then c120 else c121))) else (if i < 124 then (if i < 123 then c122 else c123) else (if i < 125 then c124 else (if i < 126 then c125 else c126)))))) else (if i < 148 then (if i < 137 then (if i < 132 then (if i < 129 then (if i < 128 then c127 else c128) else (if i < 130 then c129 else (if i < 131 then c130 else c131))) else (if i < 134 then (if i < 133 then c132 else c133) else (if i < 135 then c134 else (if i < 136 then c135 else c136)))) else (if i < 142 then (if i < 139 then (if i < 138 then c137 else c138) else (if i < 140 then c139 else (if i < 141 then c140 else c141))) else (if i < 145 then (if i < 143 then c142 else c143) else (if i < 146 then c145 else (if i < 147 then c146 else c147))))) else (if i < 159 then (if i < 154 then (if i < 150 then (if i < 149 then c148 else c149) else (if i < 151 then c150 else (if i < 153 then c151 else c153))) else (if i < 156 then (if i < 155 then c154 else c155) else (if i < 157 then c156 else (if i < 158 then c157 else c158)))) else (if i < 165 then (if i < 162 then (if i < 160 then c159 else c160) else (if i < 163 then c162 else (if i < 164 then c163 else c164))) else (if i < 168 then (if i < 166 then c165 else (if i < 167 then c166 else c167)) else (if i < 171 then c168 else (if i < 172 then c171 else c172))))))))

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
theorem t53 : Sat v c53 := h 53
theorem t54 : Sat v c54 := h 54
theorem t55 : Sat v c55 := h 55
theorem t56 : Sat v c56 := h 56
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
theorem t117 : Sat v c117 := h 117
theorem t118 : Sat v c118 := h 118
theorem t119 : Sat v c119 := h 119
theorem t120 : Sat v c120 := h 120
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
theorem t138 : Sat v c138 := h 138
theorem t139 : Sat v c139 := h 139
theorem t140 : Sat v c140 := h 140
theorem t141 : Sat v c141 := h 141
theorem t142 : Sat v c142 := h 142
theorem t143 : Sat v c143 := h 143
theorem t145 : Sat v c145 := h 145
theorem t146 : Sat v c146 := h 146
theorem t147 : Sat v c147 := h 147
theorem t148 : Sat v c148 := h 148
theorem t149 : Sat v c149 := h 149
theorem t150 : Sat v c150 := h 150
theorem t151 : Sat v c151 := h 151
theorem t153 : Sat v c153 := h 153
theorem t154 : Sat v c154 := h 154
theorem t155 : Sat v c155 := h 155
theorem t156 : Sat v c156 := h 156
theorem t157 : Sat v c157 := h 157
theorem t158 : Sat v c158 := h 158
theorem t159 : Sat v c159 := h 159
theorem t160 : Sat v c160 := h 160
theorem t162 : Sat v c162 := h 162
theorem t163 : Sat v c163 := h 163
theorem t164 : Sat v c164 := h 164
theorem t165 : Sat v c165 := h 165
theorem t166 : Sat v c166 := h 166
theorem t167 : Sat v c167 := h 167
theorem t168 : Sat v c168 := h 168
theorem t171 : Sat v c171 := h 171
theorem t172 : Sat v c172 := h 172
theorem t174 : Sat v c174 := rupSound (a:=c174) (hs:=[c130,c146,c25]) (by decide +kernel) (parents_cons (t130 v h) (parents_cons (t146 v h) (parents_cons (t25 v h) (parents_nil v))))
theorem t175 : Sat v c175 := rupSound (a:=c175) (hs:=[c52,c96,c67]) (by decide +kernel) (parents_cons (t52 v h) (parents_cons (t96 v h) (parents_cons (t67 v h) (parents_nil v))))
theorem t176 : Sat v c176 := rupSound (a:=c176) (hs:=[c174,c71,c132,c25,c175,c21,c93,c24]) (by decide +kernel) (parents_cons (t174 v h) (parents_cons (t71 v h) (parents_cons (t132 v h) (parents_cons (t25 v h) (parents_cons (t175 v h) (parents_cons (t21 v h) (parents_cons (t93 v h) (parents_cons (t24 v h) (parents_nil v)))))))))
theorem t177 : Sat v c177 := rupSound (a:=c177) (hs:=[c21,c95,c50]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t95 v h) (parents_cons (t50 v h) (parents_nil v))))
theorem t178 : Sat v c178 := rupSound (a:=c178) (hs:=[c172,c176,c177,c38,c76,c65]) (by decide +kernel) (parents_cons (t172 v h) (parents_cons (t176 v h) (parents_cons (t177 v h) (parents_cons (t38 v h) (parents_cons (t76 v h) (parents_cons (t65 v h) (parents_nil v)))))))
theorem t179 : Sat v c179 := rupSound (a:=c179) (hs:=[c2,c20,c134,c17]) (by decide +kernel) (parents_cons (t2 v h) (parents_cons (t20 v h) (parents_cons (t134 v h) (parents_cons (t17 v h) (parents_nil v)))))
theorem t180 : Sat v c180 := rupSound (a:=c180) (hs:=[c178,c177,c52,c38,c67,c65,c60,c179,c147,c55,c150]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t177 v h) (parents_cons (t52 v h) (parents_cons (t38 v h) (parents_cons (t67 v h) (parents_cons (t65 v h) (parents_cons (t60 v h) (parents_cons (t179 v h) (parents_cons (t147 v h) (parents_cons (t55 v h) (parents_cons (t150 v h) (parents_nil v))))))))))))
theorem t181 : Sat v c181 := rupSound (a:=c181) (hs:=[c178,c50,c6,c179,c68,c147,c10,c69,c12,c14,c15,c23,c40]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t50 v h) (parents_cons (t6 v h) (parents_cons (t179 v h) (parents_cons (t68 v h) (parents_cons (t147 v h) (parents_cons (t10 v h) (parents_cons (t69 v h) (parents_cons (t12 v h) (parents_cons (t14 v h) (parents_cons (t15 v h) (parents_cons (t23 v h) (parents_cons (t40 v h) (parents_nil v))))))))))))))
theorem t182 : Sat v c182 := rupSound (a:=c182) (hs:=[c52,c10,c150,c69]) (by decide +kernel) (parents_cons (t52 v h) (parents_cons (t10 v h) (parents_cons (t150 v h) (parents_cons (t69 v h) (parents_nil v)))))
theorem t183 : Sat v c183 := rupSound (a:=c183) (hs:=[c178,c180,c181,c95,c52,c38,c182,c147,c140,c63,c14,c69,c47,c72]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t180 v h) (parents_cons (t181 v h) (parents_cons (t95 v h) (parents_cons (t52 v h) (parents_cons (t38 v h) (parents_cons (t182 v h) (parents_cons (t147 v h) (parents_cons (t140 v h) (parents_cons (t63 v h) (parents_cons (t14 v h) (parents_cons (t69 v h) (parents_cons (t47 v h) (parents_cons (t72 v h) (parents_nil v)))))))))))))))
theorem t184 : Sat v c184 := rupSound (a:=c184) (hs:=[c54,c176]) (by decide +kernel) (parents_cons (t54 v h) (parents_cons (t176 v h) (parents_nil v)))
theorem t185 : Sat v c185 := rupSound (a:=c185) (hs:=[c7,c83,c160]) (by decide +kernel) (parents_cons (t7 v h) (parents_cons (t83 v h) (parents_cons (t160 v h) (parents_nil v))))
theorem t186 : Sat v c186 := rupSound (a:=c186) (hs:=[c184,c178,c134,c40,c147,c10,c182,c95,c50,c68,c23,c69,c14]) (by decide +kernel) (parents_cons (t184 v h) (parents_cons (t178 v h) (parents_cons (t134 v h) (parents_cons (t40 v h) (parents_cons (t147 v h) (parents_cons (t10 v h) (parents_cons (t182 v h) (parents_cons (t95 v h) (parents_cons (t50 v h) (parents_cons (t68 v h) (parents_cons (t23 v h) (parents_cons (t69 v h) (parents_cons (t14 v h) (parents_nil v))))))))))))))
theorem t187 : Sat v c187 := rupSound (a:=c187) (hs:=[c61,c95,c6]) (by decide +kernel) (parents_cons (t61 v h) (parents_cons (t95 v h) (parents_cons (t6 v h) (parents_nil v))))
theorem t188 : Sat v c188 := rupSound (a:=c188) (hs:=[c184,c178,c180,c186,c185,c183,c187,c52,c38,c182,c147,c179,c140,c63,c14,c69,c47,c72]) (by decide +kernel) (parents_cons (t184 v h) (parents_cons (t178 v h) (parents_cons (t180 v h) (parents_cons (t186 v h) (parents_cons (t185 v h) (parents_cons (t183 v h) (parents_cons (t187 v h) (parents_cons (t52 v h) (parents_cons (t38 v h) (parents_cons (t182 v h) (parents_cons (t147 v h) (parents_cons (t179 v h) (parents_cons (t140 v h) (parents_cons (t63 v h) (parents_cons (t14 v h) (parents_cons (t69 v h) (parents_cons (t47 v h) (parents_cons (t72 v h) (parents_nil v)))))))))))))))))))
theorem t189 : Sat v c189 := rupSound (a:=c189) (hs:=[c184,c178,c95,c52,c38,c182,c147,c140,c63,c14,c69,c47,c72]) (by decide +kernel) (parents_cons (t184 v h) (parents_cons (t178 v h) (parents_cons (t95 v h) (parents_cons (t52 v h) (parents_cons (t38 v h) (parents_cons (t182 v h) (parents_cons (t147 v h) (parents_cons (t140 v h) (parents_cons (t63 v h) (parents_cons (t14 v h) (parents_cons (t69 v h) (parents_cons (t47 v h) (parents_cons (t72 v h) (parents_nil v))))))))))))))
theorem t190 : Sat v c190 := rupSound (a:=c190) (hs:=[c184,c178,c186,c185,c189,c6,c68,c15,c44,c81,c138,c69,c12,c14,c187,c38,c122,c63]) (by decide +kernel) (parents_cons (t184 v h) (parents_cons (t178 v h) (parents_cons (t186 v h) (parents_cons (t185 v h) (parents_cons (t189 v h) (parents_cons (t6 v h) (parents_cons (t68 v h) (parents_cons (t15 v h) (parents_cons (t44 v h) (parents_cons (t81 v h) (parents_cons (t138 v h) (parents_cons (t69 v h) (parents_cons (t12 v h) (parents_cons (t14 v h) (parents_cons (t187 v h) (parents_cons (t38 v h) (parents_cons (t122 v h) (parents_cons (t63 v h) (parents_nil v)))))))))))))))))))
theorem t191 : Sat v c191 := rupSound (a:=c191) (hs:=[c178,c184,c188,c190,c177,c52,c38,c182,c67,c65,c147,c60,c134,c141,c42,c25,c130,c108,c99,c101,c112,c98,c163,c154,c166,c113]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t184 v h) (parents_cons (t188 v h) (parents_cons (t190 v h) (parents_cons (t177 v h) (parents_cons (t52 v h) (parents_cons (t38 v h) (parents_cons (t182 v h) (parents_cons (t67 v h) (parents_cons (t65 v h) (parents_cons (t147 v h) (parents_cons (t60 v h) (parents_cons (t134 v h) (parents_cons (t141 v h) (parents_cons (t42 v h) (parents_cons (t25 v h) (parents_cons (t130 v h) (parents_cons (t108 v h) (parents_cons (t99 v h) (parents_cons (t101 v h) (parents_cons (t112 v h) (parents_cons (t98 v h) (parents_cons (t163 v h) (parents_cons (t154 v h) (parents_cons (t166 v h) (parents_cons (t113 v h) (parents_nil v)))))))))))))))))))))))))))
theorem t192 : Sat v c192 := rupSound (a:=c192) (hs:=[c51,c22,c23,c109,c26]) (by decide +kernel) (parents_cons (t51 v h) (parents_cons (t22 v h) (parents_cons (t23 v h) (parents_cons (t109 v h) (parents_cons (t26 v h) (parents_nil v))))))
theorem t193 : Sat v c193 := rupSound (a:=c193) (hs:=[c68,c51,c22,c192,c14,c124,c125]) (by decide +kernel) (parents_cons (t68 v h) (parents_cons (t51 v h) (parents_cons (t22 v h) (parents_cons (t192 v h) (parents_cons (t14 v h) (parents_cons (t124 v h) (parents_cons (t125 v h) (parents_nil v))))))))
theorem t194 : Sat v c194 := rupSound (a:=c194) (hs:=[c53,c193,c49,c95,c22]) (by decide +kernel) (parents_cons (t53 v h) (parents_cons (t193 v h) (parents_cons (t49 v h) (parents_cons (t95 v h) (parents_cons (t22 v h) (parents_nil v))))))
theorem t195 : Sat v c195 := rupSound (a:=c195) (hs:=[c194,c172,c193,c49,c79,c86]) (by decide +kernel) (parents_cons (t194 v h) (parents_cons (t172 v h) (parents_cons (t193 v h) (parents_cons (t49 v h) (parents_cons (t79 v h) (parents_cons (t86 v h) (parents_nil v)))))))
theorem t196 : Sat v c196 := rupSound (a:=c196) (hs:=[c14,c136,c127]) (by decide +kernel) (parents_cons (t14 v h) (parents_cons (t136 v h) (parents_cons (t127 v h) (parents_nil v))))
theorem t197 : Sat v c197 := rupSound (a:=c197) (hs:=[c195,c49,c67,c36,c65,c38,c196,c107,c33,c40]) (by decide +kernel) (parents_cons (t195 v h) (parents_cons (t49 v h) (parents_cons (t67 v h) (parents_cons (t36 v h) (parents_cons (t65 v h) (parents_cons (t38 v h) (parents_cons (t196 v h) (parents_cons (t107 v h) (parents_cons (t33 v h) (parents_cons (t40 v h) (parents_nil v)))))))))))
theorem t198 : Sat v c198 := rupSound (a:=c198) (hs:=[c191,c194,c195,c197,c96,c21,c51,c196,c36,c33,c40,c4,c103]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t194 v h) (parents_cons (t195 v h) (parents_cons (t197 v h) (parents_cons (t96 v h) (parents_cons (t21 v h) (parents_cons (t51 v h) (parents_cons (t196 v h) (parents_cons (t36 v h) (parents_cons (t33 v h) (parents_cons (t40 v h) (parents_cons (t4 v h) (parents_cons (t103 v h) (parents_nil v))))))))))))))
theorem t199 : Sat v c199 := rupSound (a:=c199) (hs:=[c21,c51,c196,c118,c93,c73,c78,c60,c33]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t51 v h) (parents_cons (t196 v h) (parents_cons (t118 v h) (parents_cons (t93 v h) (parents_cons (t73 v h) (parents_cons (t78 v h) (parents_cons (t60 v h) (parents_cons (t33 v h) (parents_nil v))))))))))
theorem t200 : Sat v c200 := rupSound (a:=c200) (hs:=[c194,c171,c199,c96,c49,c155,c118,c88,c73]) (by decide +kernel) (parents_cons (t194 v h) (parents_cons (t171 v h) (parents_cons (t199 v h) (parents_cons (t96 v h) (parents_cons (t49 v h) (parents_cons (t155 v h) (parents_cons (t118 v h) (parents_cons (t88 v h) (parents_cons (t73 v h) (parents_nil v))))))))))
theorem t201 : Sat v c201 := rupSound (a:=c201) (hs:=[c193,c49,c22,c51,c196,c107,c93,c26]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t49 v h) (parents_cons (t22 v h) (parents_cons (t51 v h) (parents_cons (t196 v h) (parents_cons (t107 v h) (parents_cons (t93 v h) (parents_cons (t26 v h) (parents_nil v)))))))))
theorem t202 : Sat v c202 := rupSound (a:=c202) (hs:=[c200,c201]) (by decide +kernel) (parents_cons (t200 v h) (parents_cons (t201 v h) (parents_nil v)))
theorem t203 : Sat v c203 := rupSound (a:=c203) (hs:=[c184,c95,c52,c157,c76,c22,c23,c33,c130,c142,c27]) (by decide +kernel) (parents_cons (t184 v h) (parents_cons (t95 v h) (parents_cons (t52 v h) (parents_cons (t157 v h) (parents_cons (t76 v h) (parents_cons (t22 v h) (parents_cons (t23 v h) (parents_cons (t33 v h) (parents_cons (t130 v h) (parents_cons (t142 v h) (parents_cons (t27 v h) (parents_nil v))))))))))))
theorem t204 : Sat v c204 := rupSound (a:=c204) (hs:=[c184,c95,c52,c203,c14,c69,c47,c72]) (by decide +kernel) (parents_cons (t184 v h) (parents_cons (t95 v h) (parents_cons (t52 v h) (parents_cons (t203 v h) (parents_cons (t14 v h) (parents_cons (t69 v h) (parents_cons (t47 v h) (parents_cons (t72 v h) (parents_nil v)))))))))
theorem t205 : Sat v c205 := rupSound (a:=c205) (hs:=[c202,c184,c204,c50,c85,c80,c167,c182,c147,c134,c140,c119,c27,c48]) (by decide +kernel) (parents_cons (t202 v h) (parents_cons (t184 v h) (parents_cons (t204 v h) (parents_cons (t50 v h) (parents_cons (t85 v h) (parents_cons (t80 v h) (parents_cons (t167 v h) (parents_cons (t182 v h) (parents_cons (t147 v h) (parents_cons (t134 v h) (parents_cons (t140 v h) (parents_cons (t119 v h) (parents_cons (t27 v h) (parents_cons (t48 v h) (parents_nil v)))))))))))))))
theorem t206 : Sat v c206 := rupSound (a:=c206) (hs:=[c202,c184,c205,c171,c177,c52,c67,c50,c80,c85]) (by decide +kernel) (parents_cons (t202 v h) (parents_cons (t184 v h) (parents_cons (t205 v h) (parents_cons (t171 v h) (parents_cons (t177 v h) (parents_cons (t52 v h) (parents_cons (t67 v h) (parents_cons (t50 v h) (parents_cons (t80 v h) (parents_cons (t85 v h) (parents_nil v)))))))))))
theorem t207 : Sat v c207 := rupSound (a:=c207) (hs:=[c198,c206]) (by decide +kernel) (parents_cons (t198 v h) (parents_cons (t206 v h) (parents_nil v)))
theorem t208 : Sat v c208 := rupSound (a:=c208) (hs:=[c171,c50,c80,c21,c85,c96]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t50 v h) (parents_cons (t80 v h) (parents_cons (t21 v h) (parents_cons (t85 v h) (parents_cons (t96 v h) (parents_nil v)))))))
theorem t209 : Sat v c209 := rupSound (a:=c209) (hs:=[c171,c208,c67,c155,c52,c21,c95,c118,c88,c73]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t208 v h) (parents_cons (t67 v h) (parents_cons (t155 v h) (parents_cons (t52 v h) (parents_cons (t21 v h) (parents_cons (t95 v h) (parents_cons (t118 v h) (parents_cons (t88 v h) (parents_cons (t73 v h) (parents_nil v)))))))))))
theorem t210 : Sat v c210 := rupSound (a:=c210) (hs:=[c39,c3,c104]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t3 v h) (parents_cons (t104 v h) (parents_nil v))))
theorem t211 : Sat v c211 := rupSound (a:=c211) (hs:=[c54,c95,c22,c35,c66,c210,c142,c34,c63]) (by decide +kernel) (parents_cons (t54 v h) (parents_cons (t95 v h) (parents_cons (t22 v h) (parents_cons (t35 v h) (parents_cons (t66 v h) (parents_cons (t210 v h) (parents_cons (t142 v h) (parents_cons (t34 v h) (parents_cons (t63 v h) (parents_nil v))))))))))
theorem t212 : Sat v c212 := rupSound (a:=c212) (hs:=[c209,c54,c211,c50,c35,c85,c66,c80,c37,c182,c147,c134,c39,c77,c26]) (by decide +kernel) (parents_cons (t209 v h) (parents_cons (t54 v h) (parents_cons (t211 v h) (parents_cons (t50 v h) (parents_cons (t35 v h) (parents_cons (t85 v h) (parents_cons (t66 v h) (parents_cons (t80 v h) (parents_cons (t37 v h) (parents_cons (t182 v h) (parents_cons (t147 v h) (parents_cons (t134 v h) (parents_cons (t39 v h) (parents_cons (t77 v h) (parents_cons (t26 v h) (parents_nil v))))))))))))))))
theorem t213 : Sat v c213 := rupSound (a:=c213) (hs:=[c68,c26,c51,c145,c96]) (by decide +kernel) (parents_cons (t68 v h) (parents_cons (t26 v h) (parents_cons (t51 v h) (parents_cons (t145 v h) (parents_cons (t96 v h) (parents_nil v))))))
theorem t214 : Sat v c214 := rupSound (a:=c214) (hs:=[c53,c21,c96]) (by decide +kernel) (parents_cons (t53 v h) (parents_cons (t21 v h) (parents_cons (t96 v h) (parents_nil v))))
theorem t215 : Sat v c215 := rupSound (a:=c215) (hs:=[c35,c214,c68,c51,c192,c96,c94,c34,c85,c77,c80]) (by decide +kernel) (parents_cons (t35 v h) (parents_cons (t214 v h) (parents_cons (t68 v h) (parents_cons (t51 v h) (parents_cons (t192 v h) (parents_cons (t96 v h) (parents_cons (t94 v h) (parents_cons (t34 v h) (parents_cons (t85 v h) (parents_cons (t77 v h) (parents_cons (t80 v h) (parents_nil v))))))))))))
theorem t216 : Sat v c216 := rupSound (a:=c216) (hs:=[c68,c22,c51]) (by decide +kernel) (parents_cons (t68 v h) (parents_cons (t22 v h) (parents_cons (t51 v h) (parents_nil v))))
theorem t217 : Sat v c217 := rupSound (a:=c217) (hs:=[c48,c70,c71]) (by decide +kernel) (parents_cons (t48 v h) (parents_cons (t70 v h) (parents_cons (t71 v h) (parents_nil v))))
theorem t218 : Sat v c218 := rupSound (a:=c218) (hs:=[c215,c216,c53,c96,c37,c51,c217,c13,c121,c64]) (by decide +kernel) (parents_cons (t215 v h) (parents_cons (t216 v h) (parents_cons (t53 v h) (parents_cons (t96 v h) (parents_cons (t37 v h) (parents_cons (t51 v h) (parents_cons (t217 v h) (parents_cons (t13 v h) (parents_cons (t121 v h) (parents_cons (t64 v h) (parents_nil v)))))))))))
theorem t219 : Sat v c219 := rupSound (a:=c219) (hs:=[c49,c53,c171,c155,c118,c88,c73]) (by decide +kernel) (parents_cons (t49 v h) (parents_cons (t53 v h) (parents_cons (t171 v h) (parents_cons (t155 v h) (parents_cons (t118 v h) (parents_cons (t88 v h) (parents_cons (t73 v h) (parents_nil v))))))))
theorem t220 : Sat v c220 := rupSound (a:=c220) (hs:=[c49,c134,c116,c45]) (by decide +kernel) (parents_cons (t49 v h) (parents_cons (t134 v h) (parents_cons (t116 v h) (parents_cons (t45 v h) (parents_nil v)))))
theorem t221 : Sat v c221 := rupSound (a:=c221) (hs:=[c212,c218,c49,c219,c22,c37,c66,c220,c39,c33,c24]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t218 v h) (parents_cons (t49 v h) (parents_cons (t219 v h) (parents_cons (t22 v h) (parents_cons (t37 v h) (parents_cons (t66 v h) (parents_cons (t220 v h) (parents_cons (t39 v h) (parents_cons (t33 v h) (parents_cons (t24 v h) (parents_nil v))))))))))))
theorem t222 : Sat v c222 := rupSound (a:=c222) (hs:=[c172,c72,c29]) (by decide +kernel) (parents_cons (t172 v h) (parents_cons (t72 v h) (parents_cons (t29 v h) (parents_nil v))))
theorem t223 : Sat v c223 := rupSound (a:=c223) (hs:=[c222,c53,c141,c28]) (by decide +kernel) (parents_cons (t222 v h) (parents_cons (t53 v h) (parents_cons (t141 v h) (parents_cons (t28 v h) (parents_nil v)))))
theorem t224 : Sat v c224 := rupSound (a:=c224) (hs:=[c221,c49,c220,c223,c129,c123,c24]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t49 v h) (parents_cons (t220 v h) (parents_cons (t223 v h) (parents_cons (t129 v h) (parents_cons (t123 v h) (parents_cons (t24 v h) (parents_nil v))))))))
theorem t225 : Sat v c225 := rupSound (a:=c225) (hs:=[c213,c53,c214,c96,c24,c51,c13,c217]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t53 v h) (parents_cons (t214 v h) (parents_cons (t96 v h) (parents_cons (t24 v h) (parents_cons (t51 v h) (parents_cons (t13 v h) (parents_cons (t217 v h) (parents_nil v)))))))))
theorem t226 : Sat v c226 := rupSound (a:=c226) (hs:=[c129,c225]) (by decide +kernel) (parents_cons (t129 v h) (parents_cons (t225 v h) (parents_nil v)))
theorem t227 : Sat v c227 := rupSound (a:=c227) (hs:=[c221,c224,c226,c48,c223,c13,c4,c34,c103,c24,c214,c68,c72,c69]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t224 v h) (parents_cons (t226 v h) (parents_cons (t48 v h) (parents_cons (t223 v h) (parents_cons (t13 v h) (parents_cons (t4 v h) (parents_cons (t34 v h) (parents_cons (t103 v h) (parents_cons (t24 v h) (parents_cons (t214 v h) (parents_cons (t68 v h) (parents_cons (t72 v h) (parents_cons (t69 v h) (parents_nil v)))))))))))))))
theorem t228 : Sat v c228 := rupSound (a:=c228) (hs:=[c50,c13,c105,c108]) (by decide +kernel) (parents_cons (t50 v h) (parents_cons (t13 v h) (parents_cons (t105 v h) (parents_cons (t108 v h) (parents_nil v)))))
theorem t229 : Sat v c229 := rupSound (a:=c229) (hs:=[c54,c26,c145]) (by decide +kernel) (parents_cons (t54 v h) (parents_cons (t26 v h) (parents_cons (t145 v h) (parents_nil v))))
theorem t230 : Sat v c230 := rupSound (a:=c230) (hs:=[c71,c21,c128]) (by decide +kernel) (parents_cons (t71 v h) (parents_cons (t21 v h) (parents_cons (t128 v h) (parents_nil v))))
theorem t231 : Sat v c231 := rupSound (a:=c231) (hs:=[c50,c228,c48,c230,c172,c54,c229,c145,c23,c94,c75,c34,c185,c6,c187,c15,c12]) (by decide +kernel) (parents_cons (t50 v h) (parents_cons (t228 v h) (parents_cons (t48 v h) (parents_cons (t230 v h) (parents_cons (t172 v h) (parents_cons (t54 v h) (parents_cons (t229 v h) (parents_cons (t145 v h) (parents_cons (t23 v h) (parents_cons (t94 v h) (parents_cons (t75 v h) (parents_cons (t34 v h) (parents_cons (t185 v h) (parents_cons (t6 v h) (parents_cons (t187 v h) (parents_cons (t15 v h) (parents_cons (t12 v h) (parents_nil v))))))))))))))))))
theorem t232 : Sat v c232 := rupSound (a:=c232) (hs:=[c123,c95,c145,c94]) (by decide +kernel) (parents_cons (t123 v h) (parents_cons (t95 v h) (parents_cons (t145 v h) (parents_cons (t94 v h) (parents_nil v)))))
theorem t233 : Sat v c233 := rupSound (a:=c233) (hs:=[c47,c232,c54,c67,c71,c70]) (by decide +kernel) (parents_cons (t47 v h) (parents_cons (t232 v h) (parents_cons (t54 v h) (parents_cons (t67 v h) (parents_cons (t71 v h) (parents_cons (t70 v h) (parents_nil v)))))))
theorem t234 : Sat v c234 := rupSound (a:=c234) (hs:=[c233,c67,c52,c21,c126,c13,c143,c110]) (by decide +kernel) (parents_cons (t233 v h) (parents_cons (t67 v h) (parents_cons (t52 v h) (parents_cons (t21 v h) (parents_cons (t126 v h) (parents_cons (t13 v h) (parents_cons (t143 v h) (parents_cons (t110 v h) (parents_nil v)))))))))
theorem t235 : Sat v c235 := rupSound (a:=c235) (hs:=[c221,c227,c231,c233,c234,c172,c54,c72,c95,c52,c182,c135,c147,c94,c134,c77]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t227 v h) (parents_cons (t231 v h) (parents_cons (t233 v h) (parents_cons (t234 v h) (parents_cons (t172 v h) (parents_cons (t54 v h) (parents_cons (t72 v h) (parents_cons (t95 v h) (parents_cons (t52 v h) (parents_cons (t182 v h) (parents_cons (t135 v h) (parents_cons (t147 v h) (parents_cons (t94 v h) (parents_cons (t134 v h) (parents_cons (t77 v h) (parents_nil v)))))))))))))))))
theorem t236 : Sat v c236 := rupSound (a:=c236) (hs:=[c235,c206,c207,c178,c184,c190,c177,c182,c147,c134,c141,c42,c25,c130,c89,c154,c166,c113]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t206 v h) (parents_cons (t207 v h) (parents_cons (t178 v h) (parents_cons (t184 v h) (parents_cons (t190 v h) (parents_cons (t177 v h) (parents_cons (t182 v h) (parents_cons (t147 v h) (parents_cons (t134 v h) (parents_cons (t141 v h) (parents_cons (t42 v h) (parents_cons (t25 v h) (parents_cons (t130 v h) (parents_cons (t89 v h) (parents_cons (t154 v h) (parents_cons (t166 v h) (parents_cons (t113 v h) (parents_nil v)))))))))))))))))))
theorem t237 : Sat v c237 := rupSound (a:=c237) (hs:=[c206,c236,c194,c195,c197,c96,c214,c51,c196,c36,c33,c40,c4,c103]) (by decide +kernel) (parents_cons (t206 v h) (parents_cons (t236 v h) (parents_cons (t194 v h) (parents_cons (t195 v h) (parents_cons (t197 v h) (parents_cons (t96 v h) (parents_cons (t214 v h) (parents_cons (t51 v h) (parents_cons (t196 v h) (parents_cons (t36 v h) (parents_cons (t33 v h) (parents_cons (t40 v h) (parents_cons (t4 v h) (parents_cons (t103 v h) (parents_nil v)))))))))))))))
theorem t238 : Sat v c238 := rupSound (a:=c238) (hs:=[c235,c237]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t237 v h) (parents_nil v)))
theorem t239 : Sat v c239 := rupSound (a:=c239) (hs:=[c201,c194,c197,c96,c214,c51,c196,c36,c33,c40,c4,c103]) (by decide +kernel) (parents_cons (t201 v h) (parents_cons (t194 v h) (parents_cons (t197 v h) (parents_cons (t96 v h) (parents_cons (t214 v h) (parents_cons (t51 v h) (parents_cons (t196 v h) (parents_cons (t36 v h) (parents_cons (t33 v h) (parents_cons (t40 v h) (parents_cons (t4 v h) (parents_cons (t103 v h) (parents_nil v)))))))))))))
theorem t240 : Sat v c240 := rupSound (a:=c240) (hs:=[c238,c201,c239,c171,c194,c51,c196,c93,c78,c146,c133,c71,c148,c70,c149]) (by decide +kernel) (parents_cons (t238 v h) (parents_cons (t201 v h) (parents_cons (t239 v h) (parents_cons (t171 v h) (parents_cons (t194 v h) (parents_cons (t51 v h) (parents_cons (t196 v h) (parents_cons (t93 v h) (parents_cons (t78 v h) (parents_cons (t146 v h) (parents_cons (t133 v h) (parents_cons (t71 v h) (parents_cons (t148 v h) (parents_cons (t70 v h) (parents_cons (t149 v h) (parents_nil v))))))))))))))))
theorem t241 : Sat v c241 := rupSound (a:=c241) (hs:=[c65,c33,c141,c64]) (by decide +kernel) (parents_cons (t65 v h) (parents_cons (t33 v h) (parents_cons (t141 v h) (parents_cons (t64 v h) (parents_nil v)))))
theorem t242 : Sat v c242 := rupSound (a:=c242) (hs:=[c171,c8,c84,c159]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t8 v h) (parents_cons (t84 v h) (parents_cons (t159 v h) (parents_nil v)))))
theorem t243 : Sat v c243 := rupSound (a:=c243) (hs:=[c194,c201,c239,c171,c240,c96,c76,c49,c241,c78,c25,c106,c242,c5,c62,c16,c11]) (by decide +kernel) (parents_cons (t194 v h) (parents_cons (t201 v h) (parents_cons (t239 v h) (parents_cons (t171 v h) (parents_cons (t240 v h) (parents_cons (t96 v h) (parents_cons (t76 v h) (parents_cons (t49 v h) (parents_cons (t241 v h) (parents_cons (t78 v h) (parents_cons (t25 v h) (parents_cons (t106 v h) (parents_cons (t242 v h) (parents_cons (t5 v h) (parents_cons (t62 v h) (parents_cons (t16 v h) (parents_cons (t11 v h) (parents_nil v))))))))))))))))))
theorem t244 : Sat v c244 := rupSound (a:=c244) (hs:=[c243,c218,c242,c67,c5,c16,c43,c82,c137,c70,c13,c11,c64,c62,c121]) (by decide +kernel) (parents_cons (t243 v h) (parents_cons (t218 v h) (parents_cons (t242 v h) (parents_cons (t67 v h) (parents_cons (t5 v h) (parents_cons (t16 v h) (parents_cons (t43 v h) (parents_cons (t82 v h) (parents_cons (t137 v h) (parents_cons (t70 v h) (parents_cons (t13 v h) (parents_cons (t11 v h) (parents_cons (t64 v h) (parents_cons (t62 v h) (parents_cons (t121 v h) (parents_nil v))))))))))))))))
theorem t245 : Sat v c245 := rupSound (a:=c245) (hs:=[c21,c51,c120,c158,c47,c127,c32]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t51 v h) (parents_cons (t120 v h) (parents_cons (t158 v h) (parents_cons (t47 v h) (parents_cons (t127 v h) (parents_cons (t32 v h) (parents_nil v))))))))
theorem t246 : Sat v c246 := rupSound (a:=c246) (hs:=[c53,c245,c96,c168,c49]) (by decide +kernel) (parents_cons (t53 v h) (parents_cons (t245 v h) (parents_cons (t96 v h) (parents_cons (t168 v h) (parents_cons (t49 v h) (parents_nil v))))))
theorem t247 : Sat v c247 := rupSound (a:=c247) (hs:=[c243,c246,c218,c242,c244,c67,c5,c37,c16,c62,c43,c11,c82,c70,c137]) (by decide +kernel) (parents_cons (t243 v h) (parents_cons (t246 v h) (parents_cons (t218 v h) (parents_cons (t242 v h) (parents_cons (t244 v h) (parents_cons (t67 v h) (parents_cons (t5 v h) (parents_cons (t37 v h) (parents_cons (t16 v h) (parents_cons (t62 v h) (parents_cons (t43 v h) (parents_cons (t11 v h) (parents_cons (t82 v h) (parents_cons (t70 v h) (parents_cons (t137 v h) (parents_nil v))))))))))))))))
theorem t248 : Sat v c248 := rupSound (a:=c248) (hs:=[c49,c79,c86]) (by decide +kernel) (parents_cons (t49 v h) (parents_cons (t79 v h) (parents_cons (t86 v h) (parents_nil v))))
theorem t249 : Sat v c249 := rupSound (a:=c249) (hs:=[c53,c243,c247,c171,c248,c226,c96,c48,c75,c13,c34]) (by decide +kernel) (parents_cons (t53 v h) (parents_cons (t243 v h) (parents_cons (t247 v h) (parents_cons (t171 v h) (parents_cons (t248 v h) (parents_cons (t226 v h) (parents_cons (t96 v h) (parents_cons (t48 v h) (parents_cons (t75 v h) (parents_cons (t13 v h) (parents_cons (t34 v h) (parents_nil v))))))))))))
theorem t250 : Sat v c250 := rupSound (a:=c250) (hs:=[c249,c53,c243,c171,c248,c223,c226]) (by decide +kernel) (parents_cons (t249 v h) (parents_cons (t53 v h) (parents_cons (t243 v h) (parents_cons (t171 v h) (parents_cons (t248 v h) (parents_cons (t223 v h) (parents_cons (t226 v h) (parents_nil v))))))))
theorem t251 : Sat v c251 := rupSound (a:=c251) (hs:=[c238,c249,c133,c250,c148,c9,c243,c226,c47,c67,c70]) (by decide +kernel) (parents_cons (t238 v h) (parents_cons (t249 v h) (parents_cons (t133 v h) (parents_cons (t250 v h) (parents_cons (t148 v h) (parents_cons (t9 v h) (parents_cons (t243 v h) (parents_cons (t226 v h) (parents_cons (t47 v h) (parents_cons (t67 v h) (parents_cons (t70 v h) (parents_nil v))))))))))))
theorem t252 : Sat v c252 := rupSound (a:=c252) (hs:=[c238,c243,c249,c133,c250,c148,c9,c251,c223,c218,c39,c49,c67,c24,c70,c13]) (by decide +kernel) (parents_cons (t238 v h) (parents_cons (t243 v h) (parents_cons (t249 v h) (parents_cons (t133 v h) (parents_cons (t250 v h) (parents_cons (t148 v h) (parents_cons (t9 v h) (parents_cons (t251 v h) (parents_cons (t223 v h) (parents_cons (t218 v h) (parents_cons (t39 v h) (parents_cons (t49 v h) (parents_cons (t67 v h) (parents_cons (t24 v h) (parents_cons (t70 v h) (parents_cons (t13 v h) (parents_nil v)))))))))))))))))
theorem t253 : Sat v c253 := rupSound (a:=c253) (hs:=[c252,c243,c218,c39,c49,c26,c22,c24,c93]) (by decide +kernel) (parents_cons (t252 v h) (parents_cons (t243 v h) (parents_cons (t218 v h) (parents_cons (t39 v h) (parents_cons (t49 v h) (parents_cons (t26 v h) (parents_cons (t22 v h) (parents_cons (t24 v h) (parents_cons (t93 v h) (parents_nil v))))))))))
theorem t254 : Sat v c254 := rupSound (a:=c254) (hs:=[c238,c252,c133,c253,c172,c162,c151]) (by decide +kernel) (parents_cons (t238 v h) (parents_cons (t252 v h) (parents_cons (t133 v h) (parents_cons (t253 v h) (parents_cons (t172 v h) (parents_cons (t162 v h) (parents_cons (t151 v h) (parents_nil v))))))))
theorem t255 : Sat v c255 := rupSound (a:=c255) (hs:=[c252,c172,c243,c226,c232,c248]) (by decide +kernel) (parents_cons (t252 v h) (parents_cons (t172 v h) (parents_cons (t243 v h) (parents_cons (t226 v h) (parents_cons (t232 v h) (parents_cons (t248 v h) (parents_nil v)))))))
theorem t256 : Sat v c256 := rupSound (a:=c256) (hs:=[c252,c172,c49,c248,c22,c95]) (by decide +kernel) (parents_cons (t252 v h) (parents_cons (t172 v h) (parents_cons (t49 v h) (parents_cons (t248 v h) (parents_cons (t22 v h) (parents_cons (t95 v h) (parents_nil v)))))))
theorem t257 : Sat v c257 := rupSound (a:=c257) (hs:=[c252,c243,c255,c72,c131,c26,c256,c48,c216,c105]) (by decide +kernel) (parents_cons (t252 v h) (parents_cons (t243 v h) (parents_cons (t255 v h) (parents_cons (t72 v h) (parents_cons (t131 v h) (parents_cons (t26 v h) (parents_cons (t256 v h) (parents_cons (t48 v h) (parents_cons (t216 v h) (parents_cons (t105 v h) (parents_nil v)))))))))))
theorem t259 : Sat v c259 := rupSound (a:=c259) (hs:=[c238,c252,c254,c142,c257,c243,c218,c49,c22,c121,c41,c26,c107,c34,c59,c56,c19,c1,c18]) (by decide +kernel) (parents_cons (t238 v h) (parents_cons (t252 v h) (parents_cons (t254 v h) (parents_cons (t142 v h) (parents_cons (t257 v h) (parents_cons (t243 v h) (parents_cons (t218 v h) (parents_cons (t49 v h) (parents_cons (t22 v h) (parents_cons (t121 v h) (parents_cons (t41 v h) (parents_cons (t26 v h) (parents_cons (t107 v h) (parents_cons (t34 v h) (parents_cons (t59 v h) (parents_cons (t56 v h) (parents_cons (t19 v h) (parents_cons (t1 v h) (parents_cons (t18 v h) (parents_nil v))))))))))))))))))))
theorem t260 : Sat v c260 := rupSound (a:=c260) (hs:=[c238,c252,c254,c142,c257,c243,c218,c49,c22,c121,c41,c26,c107,c34,c59,c56,c153,c165,c114]) (by decide +kernel) (parents_cons (t238 v h) (parents_cons (t252 v h) (parents_cons (t254 v h) (parents_cons (t142 v h) (parents_cons (t257 v h) (parents_cons (t243 v h) (parents_cons (t218 v h) (parents_cons (t49 v h) (parents_cons (t22 v h) (parents_cons (t121 v h) (parents_cons (t41 v h) (parents_cons (t26 v h) (parents_cons (t107 v h) (parents_cons (t34 v h) (parents_cons (t59 v h) (parents_cons (t56 v h) (parents_cons (t153 v h) (parents_cons (t165 v h) (parents_cons (t114 v h) (parents_nil v))))))))))))))))))))
theorem t261 : Sat v c261 := rupSound (a:=c261) (hs:=[c238,c243,c252,c254,c142,c257,c218,c41,c26,c129,c107,c72,c34,c9,c59,c259,c100,c102,c111,c260,c90,c164,c97]) (by decide +kernel) (parents_cons (t238 v h) (parents_cons (t243 v h) (parents_cons (t252 v h) (parents_cons (t254 v h) (parents_cons (t142 v h) (parents_cons (t257 v h) (parents_cons (t218 v h) (parents_cons (t41 v h) (parents_cons (t26 v h) (parents_cons (t129 v h) (parents_cons (t107 v h) (parents_cons (t72 v h) (parents_cons (t34 v h) (parents_cons (t9 v h) (parents_cons (t59 v h) (parents_cons (t259 v h) (parents_cons (t100 v h) (parents_cons (t102 v h) (parents_cons (t111 v h) (parents_cons (t260 v h) (parents_cons (t90 v h) (parents_cons (t164 v h) (parents_cons (t97 v h) (parents_nil v))))))))))))))))))))))))
theorem t262 : Sat v c262 := rupSound (a:=c262) (hs:=[c261,c54,c95,c22,c142,c232,c47,c27,c14,c40,c23]) (by decide +kernel) (parents_cons (t261 v h) (parents_cons (t54 v h) (parents_cons (t95 v h) (parents_cons (t22 v h) (parents_cons (t142 v h) (parents_cons (t232 v h) (parents_cons (t47 v h) (parents_cons (t27 v h) (parents_cons (t14 v h) (parents_cons (t40 v h) (parents_cons (t23 v h) (parents_nil v))))))))))))
theorem t263 : Sat v c263 := rupSound (a:=c263) (hs:=[c261,c130,c14,c23]) (by decide +kernel) (parents_cons (t261 v h) (parents_cons (t130 v h) (parents_cons (t14 v h) (parents_cons (t23 v h) (parents_nil v)))))
theorem t266 : Sat v c266 := rupSound (a:=c266) (hs:=[c68,c72,c48,c69]) (by decide +kernel) (parents_cons (t68 v h) (parents_cons (t72 v h) (parents_cons (t48 v h) (parents_cons (t69 v h) (parents_nil v)))))
theorem t267 : Sat v c267 := rupSound (a:=c267) (hs:=[c261,c238,c54,c50,c266,c27,c172,c156,c117,c87,c74]) (by decide +kernel) (parents_cons (t261 v h) (parents_cons (t238 v h) (parents_cons (t54 v h) (parents_cons (t50 v h) (parents_cons (t266 v h) (parents_cons (t27 v h) (parents_cons (t172 v h) (parents_cons (t156 v h) (parents_cons (t117 v h) (parents_cons (t87 v h) (parents_cons (t74 v h) (parents_nil v))))))))))))
theorem t268 : Sat v c268 := rupSound (a:=c268) (hs:=[c261,c238,c54,c142,c267,c95,c262,c22,c52,c72,c69,c263,c211,c135,c172,c34,c117,c59,c74]) (by decide +kernel) (parents_cons (t261 v h) (parents_cons (t238 v h) (parents_cons (t54 v h) (parents_cons (t142 v h) (parents_cons (t267 v h) (parents_cons (t95 v h) (parents_cons (t262 v h) (parents_cons (t22 v h) (parents_cons (t52 v h) (parents_cons (t72 v h) (parents_cons (t69 v h) (parents_cons (t263 v h) (parents_cons (t211 v h) (parents_cons (t135 v h) (parents_cons (t172 v h) (parents_cons (t34 v h) (parents_cons (t117 v h) (parents_cons (t59 v h) (parents_cons (t74 v h) (parents_nil v))))))))))))))))))))
theorem t269 : Sat v c269 := rupSound (a:=c269) (hs:=[c261,c234,c67,c184,c52,c177]) (by decide +kernel) (parents_cons (t261 v h) (parents_cons (t234 v h) (parents_cons (t67 v h) (parents_cons (t184 v h) (parents_cons (t52 v h) (parents_cons (t177 v h) (parents_nil v)))))))
theorem t270 : Sat v c270 := rupSound (a:=c270) (hs:=[c238,c261,c133,c268,c139,c269,c208,c231,c40,c42,c25]) (by decide +kernel) (parents_cons (t238 v h) (parents_cons (t261 v h) (parents_cons (t133 v h) (parents_cons (t268 v h) (parents_cons (t139 v h) (parents_cons (t269 v h) (parents_cons (t208 v h) (parents_cons (t231 v h) (parents_cons (t40 v h) (parents_cons (t42 v h) (parents_cons (t25 v h) (parents_nil v))))))))))))
theorem t271 : Sat v c271 := rupSound (a:=c271) (hs:=[c270,c261,c238,c269,c50,c208,c46,c21,c231,c38,c115,c65,c40,c34,c23]) (by decide +kernel) (parents_cons (t270 v h) (parents_cons (t261 v h) (parents_cons (t238 v h) (parents_cons (t269 v h) (parents_cons (t50 v h) (parents_cons (t208 v h) (parents_cons (t46 v h) (parents_cons (t21 v h) (parents_cons (t231 v h) (parents_cons (t38 v h) (parents_cons (t115 v h) (parents_cons (t65 v h) (parents_cons (t40 v h) (parents_cons (t34 v h) (parents_cons (t23 v h) (parents_nil v))))))))))))))))
theorem t273 : Sat v c273 := rupSound (a:=c273) (hs:=[c271,c268]) (by decide +kernel) (parents_cons (t271 v h) (parents_cons (t268 v h) (parents_nil v)))
theorem t274 : Sat v c274 := rupSound (a:=c274) (hs:=[c270,c261,c238,c273,c50,c46,c115]) (by decide +kernel) (parents_cons (t270 v h) (parents_cons (t261 v h) (parents_cons (t238 v h) (parents_cons (t273 v h) (parents_cons (t50 v h) (parents_cons (t46 v h) (parents_cons (t115 v h) (parents_nil v))))))))
theorem t280 : Sat v c280 := rupSound (a:=c280) (hs:=[c271,c270,c238,c273,c172,c162,c151]) (by decide +kernel) (parents_cons (t271 v h) (parents_cons (t270 v h) (parents_cons (t238 v h) (parents_cons (t273 v h) (parents_cons (t172 v h) (parents_cons (t162 v h) (parents_cons (t151 v h) (parents_nil v))))))))
theorem t281 : Sat v c281 := rupSound (a:=c281) (hs:=[c280,c261,c271,c274,c211]) (by decide +kernel) (parents_cons (t280 v h) (parents_cons (t261 v h) (parents_cons (t271 v h) (parents_cons (t274 v h) (parents_cons (t211 v h) (parents_nil v))))))
theorem t283 : Sat v c283 := rupSound (a:=c283) (hs:=[c281,c280,c261,c274,c271,c204]) (by decide +kernel) (parents_cons (t281 v h) (parents_cons (t280 v h) (parents_cons (t261 v h) (parents_cons (t274 v h) (parents_cons (t271 v h) (parents_cons (t204 v h) (parents_nil v)))))))
theorem no_assignment : False := by simpa [Sat,c283] using t283 v h
#print axioms no_assignment
end Case06
end PrimeCover
