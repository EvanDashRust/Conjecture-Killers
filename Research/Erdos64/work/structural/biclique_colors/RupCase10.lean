import UnitProof

namespace PrimeCover
namespace Case10
set_option maxRecDepth 8192

def c1 : Clause := [(2,true),(22,true),(41,true)]
def c2 : Clause := [(41,false),(22,false),(2,false)]
def c3 : Clause := [(3,true),(12,true),(35,true)]
def c4 : Clause := [(35,false),(12,false),(3,false)]
def c5 : Clause := [(4,true),(26,true),(37,true)]
def c6 : Clause := [(37,false),(26,false),(4,false)]
def c7 : Clause := [(3,true),(4,true),(50,true),(55,true)]
def c8 : Clause := [(55,false),(50,false),(4,false),(3,false)]
def c9 : Clause := [(5,true),(19,true),(29,true)]
def c10 : Clause := [(29,false),(19,false),(5,false)]
def c11 : Clause := [(2,true),(5,true),(52,true),(53,true)]
def c12 : Clause := [(53,false),(52,false),(5,false),(2,false)]
def c13 : Clause := [(30,true),(31,true),(56,true),(57,true)]
def c14 : Clause := [(57,false),(56,false),(31,false),(30,false)]
def c15 : Clause := [(8,true),(25,true),(41,true)]
def c16 : Clause := [(41,false),(25,false),(8,false)]
def c17 : Clause := [(0,true),(9,true),(47,true)]
def c18 : Clause := [(47,false),(9,false),(0,false)]
def c19 : Clause := [(6,true),(9,true),(54,true)]
def c20 : Clause := [(54,false),(9,false),(6,false)]
def c21 : Clause := [(0,true),(10,true),(48,true)]
def c22 : Clause := [(48,false),(10,false),(0,false)]
def c23 : Clause := [(1,true),(10,true),(51,true)]
def c24 : Clause := [(51,false),(10,false),(1,false)]
def c25 : Clause := [(9,true),(10,true),(59,true)]
def c26 : Clause := [(59,false),(10,false),(9,false)]
def c27 : Clause := [(0,true),(11,true),(35,true)]
def c28 : Clause := [(35,false),(11,false),(0,false)]
def c29 : Clause := [(30,true),(37,true),(43,true),(49,true)]
def c30 : Clause := [(49,false),(43,false),(37,false),(30,false)]
def c31 : Clause := [(9,true),(13,true),(30,true)]
def c32 : Clause := [(30,false),(13,false),(9,false)]
def c33 : Clause := [(10,true),(13,true),(35,true),(54,true)]
def c34 : Clause := [(54,false),(35,false),(13,false),(10,false)]
def c35 : Clause := [(10,true),(13,true),(30,true),(59,true)]
def c36 : Clause := [(59,false),(30,false),(13,false),(10,false)]
def c37 : Clause := [(10,true),(14,true),(29,true)]
def c38 : Clause := [(29,false),(14,false),(10,false)]
def c39 : Clause := [(15,true),(26,true),(44,true)]
def c40 : Clause := [(44,false),(26,false),(15,false)]
def c41 : Clause := [(2,true),(15,true),(32,true),(50,true)]
def c42 : Clause := [(50,false),(32,false),(15,false),(2,false)]
def c43 : Clause := [(10,true),(15,true),(31,true)]
def c44 : Clause := [(31,false),(15,false),(10,false)]
def c45 : Clause := [(31,true),(40,true),(44,true)]
def c46 : Clause := [(44,false),(40,false),(31,false)]
def c47 : Clause := [(10,true),(16,true),(32,true)]
def c48 : Clause := [(32,false),(16,false),(10,false)]
def c49 : Clause := [(16,true),(27,true),(44,true)]
def c50 : Clause := [(44,false),(27,false),(16,false)]
def c51 : Clause := [(11,true),(16,true),(48,true),(58,true)]
def c52 : Clause := [(58,false),(48,false),(16,false),(11,false)]
def c53 : Clause := [(13,true),(16,true),(54,true),(58,true)]
def c54 : Clause := [(58,false),(54,false),(16,false),(13,false)]
def c55 : Clause := [(9,true),(17,true),(35,true)]
def c56 : Clause := [(35,false),(17,false),(9,false)]
def c57 : Clause := [(23,true),(27,true),(53,true),(59,true)]
def c58 : Clause := [(59,false),(53,false),(27,false),(23,false)]
def c59 : Clause := [(14,true),(17,true),(55,true),(59,true)]
def c60 : Clause := [(59,false),(55,false),(17,false),(14,false)]
def c61 : Clause := [(16,true),(17,true),(58,true),(59,true)]
def c62 : Clause := [(59,false),(58,false),(17,false),(16,false)]
def c63 : Clause := [(24,true),(27,true),(58,true),(59,true)]
def c64 : Clause := [(59,false),(58,false),(27,false),(24,false)]
def c65 : Clause := [(0,true),(18,true),(28,true)]
def c66 : Clause := [(28,false),(18,false),(0,false)]
def c67 : Clause := [(28,true),(35,true),(48,true),(60,true)]
def c68 : Clause := [(60,false),(48,false),(35,false),(28,false)]
def c69 : Clause := [(7,true),(19,true),(35,true),(57,true)]
def c70 : Clause := [(57,false),(35,false),(19,false),(7,false)]
def c71 : Clause := [(9,true),(19,true),(33,true)]
def c72 : Clause := [(33,false),(19,false),(9,false)]
def c73 : Clause := [(12,true),(19,true),(52,true)]
def c74 : Clause := [(52,false),(19,false),(12,false)]
def c75 : Clause := [(15,true),(19,true),(57,true)]
def c76 : Clause := [(57,false),(19,false),(15,false)]
def c77 : Clause := [(25,true),(26,true),(57,true)]
def c78 : Clause := [(57,false),(26,false),(25,false)]
def c79 : Clause := [(44,true),(45,true),(57,true)]
def c80 : Clause := [(57,false),(45,false),(44,false)]
def c81 : Clause := [(0,true),(20,true),(41,true)]
def c82 : Clause := [(41,false),(20,false),(0,false)]
def c83 : Clause := [(9,true),(20,true),(41,true),(47,true)]
def c84 : Clause := [(47,false),(41,false),(20,false),(9,false)]
def c85 : Clause := [(9,true),(21,true),(41,true),(49,true)]
def c86 : Clause := [(49,false),(41,false),(21,false),(9,false)]
def c87 : Clause := [(1,true),(26,true),(41,true),(49,true)]
def c88 : Clause := [(49,false),(41,false),(26,false),(1,false)]
def c89 : Clause := [(10,true),(21,true),(36,true)]
def c90 : Clause := [(36,false),(21,false),(10,false)]
def c91 : Clause := [(17,true),(21,true),(46,true),(49,true)]
def c92 : Clause := [(49,false),(46,false),(21,false),(17,false)]
def c93 : Clause := [(5,true),(22,true),(37,true),(52,true)]
def c94 : Clause := [(52,false),(37,false),(22,false),(5,false)]
def c95 : Clause := [(9,true),(23,true),(37,true)]
def c96 : Clause := [(37,false),(23,false),(9,false)]
def c97 : Clause := [(5,true),(24,true),(38,true),(55,true)]
def c98 : Clause := [(55,false),(38,false),(24,false),(5,false)]
def c99 : Clause := [(9,true),(24,true),(39,true)]
def c100 : Clause := [(39,false),(24,false),(9,false)]
def c101 : Clause := [(17,true),(24,true),(44,true)]
def c102 : Clause := [(44,false),(24,false),(17,false)]
def c103 : Clause := [(6,true),(24,true),(38,true),(56,true)]
def c104 : Clause := [(56,false),(38,false),(24,false),(6,false)]
def c105 : Clause := [(8,true),(24,true),(38,true),(58,true)]
def c106 : Clause := [(58,false),(38,false),(24,false),(8,false)]
def c107 : Clause := [(19,true),(25,true),(44,true)]
def c108 : Clause := [(44,false),(25,false),(19,false)]
def c109 : Clause := [(3,true),(25,true),(39,true),(52,true)]
def c110 : Clause := [(52,false),(39,false),(25,false),(3,false)]
def c111 : Clause := [(9,true),(25,true),(38,true)]
def c112 : Clause := [(38,false),(25,false),(9,false)]
def c113 : Clause := [(8,true),(26,true),(41,true),(57,true)]
def c114 : Clause := [(57,false),(41,false),(26,false),(8,false)]
def c115 : Clause := [(10,true),(26,true),(40,true)]
def c116 : Clause := [(40,false),(26,false),(10,false)]
def c117 : Clause := [(19,true),(26,true),(45,true)]
def c118 : Clause := [(45,false),(26,false),(19,false)]
def c119 : Clause := [(22,true),(26,true),(50,true)]
def c120 : Clause := [(50,false),(26,false),(22,false)]
def c121 : Clause := [(10,true),(27,true),(41,true)]
def c122 : Clause := [(41,false),(27,false),(10,false)]
def c123 : Clause := [(4,true),(27,true),(40,true),(53,true)]
def c124 : Clause := [(53,false),(40,false),(27,false),(4,false)]
def c125 : Clause := [(11,true),(27,true),(46,true),(48,true)]
def c126 : Clause := [(48,false),(46,false),(27,false),(11,false)]
def c127 : Clause := [(17,true),(27,true),(46,true),(59,true)]
def c128 : Clause := [(59,false),(46,false),(27,false),(17,false)]
def c129 : Clause := [(6,true),(16,true),(30,true),(58,true)]
def c130 : Clause := [(58,false),(30,false),(16,false),(6,false)]
def c131 : Clause := [(0,true),(15,true),(31,true),(48,true)]
def c132 : Clause := [(48,false),(31,false),(15,false),(0,false)]
def c133 : Clause := [(5,true),(14,true),(31,true),(57,true)]
def c134 : Clause := [(57,false),(31,false),(14,false),(5,false)]
def c135 : Clause := [(7,true),(13,true),(31,true),(54,true)]
def c136 : Clause := [(54,false),(31,false),(13,false),(7,false)]
def c137 : Clause := [(7,true),(24,true),(40,true),(59,true)]
def c138 : Clause := [(59,false),(40,false),(24,false),(7,false)]
def c139 : Clause := [(10,true),(19,true),(31,true),(57,true)]
def c140 : Clause := [(57,false),(31,false),(19,false),(10,false)]
def c141 : Clause := [(32,true),(41,true),(44,true)]
def c142 : Clause := [(44,false),(41,false),(32,false)]
def c143 : Clause := [(9,true),(17,true),(32,true),(58,true)]
def c144 : Clause := [(58,false),(32,false),(17,false),(9,false)]
def c145 : Clause := [(9,true),(24,true),(41,true),(58,true)]
def c146 : Clause := [(58,false),(41,false),(24,false),(9,false)]
def c147 : Clause := [(7,true),(17,true),(33,true),(57,true)]
def c148 : Clause := [(57,false),(33,false),(17,false),(7,false)]
def c149 : Clause := [(5,true),(14,true),(33,true),(59,true)]
def c150 : Clause := [(59,false),(33,false),(14,false),(5,false)]
def c151 : Clause := [(9,true),(26,true),(38,true),(57,true)]
def c152 : Clause := [(57,false),(38,false),(26,false),(9,false)]
def c153 : Clause := [(8,true),(27,true),(38,true),(59,true)]
def c154 : Clause := [(59,false),(38,false),(27,false),(8,false)]
def c155 : Clause := [(38,true),(40,true),(57,true),(59,true)]
def c156 : Clause := [(59,false),(57,false),(40,false),(38,false)]
def c157 : Clause := [(10,true),(18,true),(35,true),(60,true)]
def c158 : Clause := [(60,false),(35,false),(18,false),(10,false)]
def c159 : Clause := [(10,true),(27,true),(37,true),(53,true)]
def c160 : Clause := [(53,false),(37,false),(27,false),(10,false)]
def c161 : Clause := [(10,true),(16,true),(35,true),(58,true)]
def c162 : Clause := [(58,false),(35,false),(16,false),(10,false)]
def c163 : Clause := [(10,true),(27,true),(39,true),(58,true)]
def c164 : Clause := [(58,false),(39,false),(27,false),(10,false)]
def c165 : Clause := [(29,true),(35,true),(55,true)]
def c166 : Clause := [(55,false),(35,false),(29,false)]
def c167 : Clause := [(32,true),(35,true),(58,true)]
def c168 : Clause := [(58,false),(35,false),(32,false)]
def c169 : Clause := [(39,true),(41,true),(58,true)]
def c170 : Clause := [(58,false),(41,false),(39,false)]
def c171 : Clause := [(44,true),(46,true),(58,true)]
def c172 : Clause := [(58,false),(46,false),(44,false)]
def c173 : Clause := [(9,true),(27,true),(36,true),(49,true)]
def c174 : Clause := [(49,false),(36,false),(27,false),(9,false)]
def c175 : Clause := [(9,true),(26,true),(36,true),(51,true)]
def c176 : Clause := [(51,false),(36,false),(26,false),(9,false)]
def c177 : Clause := [(42,true),(43,true),(47,true),(52,true)]
def c178 : Clause := [(52,false),(47,false),(43,false),(42,false)]
def c179 : Clause := [(0,true),(25,true),(38,true),(47,true)]
def c180 : Clause := [(47,false),(38,false),(25,false),(0,false)]
def c181 : Clause := [(8,true),(20,true),(38,true),(47,true)]
def c182 : Clause := [(47,false),(38,false),(20,false),(8,false)]
def c183 : Clause := [(35,true),(39,true),(44,true)]
def c184 : Clause := [(44,false),(39,false),(35,false)]
def c185 : Clause := [(6,true),(25,true),(39,true),(56,true)]
def c186 : Clause := [(56,false),(39,false),(25,false),(6,false)]
def c187 : Clause := [(8,true),(27,true),(40,true),(57,true)]
def c188 : Clause := [(57,false),(40,false),(27,false),(8,false)]
def c189 : Clause := [(30,true),(40,true),(45,true),(56,true)]
def c190 : Clause := [(56,false),(45,false),(40,false),(30,false)]
def c191 : Clause := [(33,true),(40,true),(45,true),(59,true)]
def c192 : Clause := [(59,false),(45,false),(40,false),(33,false)]
def c193 : Clause := [(7,true),(26,true),(41,true),(58,true)]
def c194 : Clause := [(58,false),(41,false),(26,false),(7,false)]
def c195 : Clause := [(35,true),(41,true),(46,true)]
def c196 : Clause := [(46,false),(41,false),(35,false)]
def c197 : Clause := [(37,true),(41,true),(53,true)]
def c198 : Clause := [(53,false),(41,false),(37,false)]
def c199 : Clause := [(34,true),(40,true),(45,true),(60,true)]
def c200 : Clause := [(60,false),(45,false),(40,false),(34,false)]
def c201 : Clause := [(14,true),(27,true),(46,true),(55,true)]
def c202 : Clause := [(55,false),(46,false),(27,false),(14,false)]
def c203 : Clause := [(17,true),(23,true),(46,true),(53,true)]
def c204 : Clause := [(53,false),(46,false),(23,false),(17,false)]
def c205 : Clause := [(20,true),(25,true),(33,true),(38,true),(42,true)]
def c206 : Clause := [(42,false),(38,false),(33,false),(25,false),(20,false)]
def c207 : Clause := [(19,true),(30,true),(34,true),(35,true),(38,true),(47,true),(48,true),(49,true),(54,true),(58,true)]
def c208 : Clause := [(58,false),(54,false),(49,false),(48,false),(47,false),(38,false),(35,false),(34,false),(30,false),(19,false)]
def c209 : Clause := [(41,false),(46,false),(58,false)]
def c211 : Clause := [(27,true),(41,true),(44,true)]
def c212 : Clause := [(46,false),(58,false),(59,false)]
def c213 : Clause := [(41,true),(44,true),(46,true),(58,false)]
def c214 : Clause := [(44,true),(24,true),(46,true),(58,false)]
def c215 : Clause := [(41,false),(44,false),(27,false)]
def c216 : Clause := [(27,false),(58,false),(59,false)]
def c217 : Clause := [(41,true),(48,false),(27,true),(46,true),(60,false)]
def c218 : Clause := [(35,false),(10,false),(48,false),(60,false)]
def c219 : Clause := [(10,false),(39,true),(48,false),(59,false),(60,false)]
def c220 : Clause := [(35,true),(47,false),(10,true),(41,false),(48,false),(58,false),(59,false)]
def c221 : Clause := [(26,true),(44,false),(10,true),(57,false)]
def c222 : Clause := [(44,false),(13,true),(10,true),(41,false),(49,false),(51,false),(56,false),(57,false)]
def c223 : Clause := [(35,false),(10,true),(41,false),(49,false),(51,false),(54,false),(55,false),(56,false),(57,false),(58,false),(59,false)]
def c224 : Clause := [(48,false),(49,false),(51,false),(54,false),(55,false),(56,false),(57,false),(58,false),(59,false),(60,false)]
def c225 : Clause := [(10,true),(41,false),(59,false),(49,false),(51,false),(54,false),(55,false),(56,false),(57,false),(58,false)]
def c226 : Clause := [(10,true),(49,false),(51,false),(54,false),(55,false),(56,false),(57,false),(58,false),(59,false)]
def c227 : Clause := [(44,false),(24,false),(9,true),(10,false),(11,false),(48,true),(54,false),(56,false),(57,false)]
def c228 : Clause := [(39,true),(9,true),(10,false),(11,false),(48,true),(54,false),(56,false),(57,false),(27,true),(58,false)]
def c229 : Clause := [(39,false),(27,true),(46,true),(58,false)]
def c230 : Clause := [(10,false),(54,false),(56,false),(57,false),(58,false),(59,false),(60,false)]
def c231 : Clause := [(48,true),(10,true),(57,false),(58,false),(59,false)]
def c232 : Clause := [(35,true),(11,true),(38,true),(8,true),(48,false),(10,true),(58,false),(59,false)]
def c233 : Clause := [(0,false),(38,true),(8,true),(9,false),(41,false)]
def c234 : Clause := [(9,false),(49,true),(52,false),(37,true),(10,true),(55,false),(56,false),(57,false),(58,false),(59,false)]
def c235 : Clause := [(35,false),(5,true),(9,true),(10,true),(54,false),(55,false),(56,false),(57,false),(58,false)]
def c236 : Clause := [(35,true),(9,true),(39,true)]
def c237 : Clause := [(9,true),(10,true),(54,false),(55,false),(56,false),(57,false),(58,false),(59,false)]
def c238 : Clause := [(49,false),(54,false),(55,false),(56,false),(57,false),(58,false),(59,false),(60,false)]
def c239 : Clause := [(22,false),(15,true),(26,false),(32,true),(41,false)]
def c240 : Clause := [(37,true),(49,true),(9,false),(10,true),(55,false),(56,false),(57,false),(58,false),(59,false)]
def c241 : Clause := [(54,false),(55,false),(56,false),(57,false),(58,false),(59,false),(60,false)]
def c242 : Clause := [(9,false),(37,false),(10,true),(58,false),(59,false)]
def c243 : Clause := [(9,true),(10,true),(54,true),(55,false),(56,false),(57,false),(39,true),(59,false)]
def c244 : Clause := [(10,true),(54,true),(55,false),(56,false),(57,false),(58,false),(59,false)]
def c245 : Clause := [(55,false),(56,false),(57,false),(58,false),(59,false),(60,false)]
def c246 : Clause := [(10,false),(56,false),(57,false),(58,false),(59,false),(60,false)]
def c247 : Clause := [(44,false),(16,false),(24,false),(9,true),(10,true),(56,false),(57,false),(58,false)]
def c248 : Clause := [(30,false),(44,true),(10,true),(56,false),(57,false)]
def c249 : Clause := [(9,true),(10,true),(56,false),(57,false),(58,false),(59,false)]
def c250 : Clause := [(56,false),(57,false),(58,false),(59,false),(60,false)]
def c251 : Clause := [(44,false),(41,false),(10,true),(56,true),(57,false),(39,true),(58,false)]
def c252 : Clause := [(26,false),(10,true),(56,true),(57,false),(58,false),(59,false)]
def c253 : Clause := [(10,true),(56,true),(57,false),(58,false),(59,false)]
def c254 : Clause := [(19,false),(0,true),(48,true),(10,false),(57,false)]
def c255 : Clause := [(14,false),(31,false),(19,true),(10,false),(57,false)]
def c256 : Clause := [(57,false),(58,false),(59,false),(60,false)]
def c257 : Clause := [(19,true),(10,false),(57,true),(58,false),(59,false)]
def c258 : Clause := [(10,false),(57,true),(58,false),(59,false)]
def c259 : Clause := [(26,false),(19,false),(57,true),(58,false),(59,false)]
def c260 : Clause := [(19,false),(57,true),(58,false),(59,false)]
def c261 : Clause := [(26,true),(31,false),(19,true),(10,true),(58,false),(59,false)]
def c262 : Clause := [(58,false),(59,false),(60,false)]
def c263 : Clause := [(40,false),(24,false),(45,false),(19,true),(57,true),(59,false)]
def c264 : Clause := [(39,true),(44,true),(58,true)]
def c265 : Clause := [(55,false),(27,false),(35,false),(46,false),(10,true)]
def c266 : Clause := [(37,true),(27,false),(41,true),(9,true),(59,false)]
def c267 : Clause := [(50,false),(41,true),(26,false),(15,false)]
def c268 : Clause := [(35,false),(9,true),(39,false),(46,false),(26,false),(15,false),(19,true),(10,true),(59,false)]
def c269 : Clause := [(24,false),(39,false),(46,false),(26,false),(19,true),(57,true),(10,true),(59,false)]
def c270 : Clause := [(26,false),(19,true),(57,true),(10,true),(58,true),(59,false)]
def c271 : Clause := [(19,true),(57,true),(10,true),(58,true),(59,false)]
def c273 : Clause := [(52,false),(25,false),(39,false),(35,true),(19,false)]
def c274 : Clause := [(53,false),(9,true),(17,false),(41,false),(46,false)]
def c275 : Clause := [(2,false),(26,true),(32,false),(41,false)]
def c276 : Clause := [(24,true),(2,true),(25,false),(41,false),(46,false),(19,false),(10,true),(58,true),(59,false)]
def c277 : Clause := [(41,false),(46,false),(57,true),(10,true),(58,true),(59,false)]
def c279 : Clause := [(26,true),(46,false),(57,true),(10,true),(58,true),(59,false)]
def c280 : Clause := [(46,false),(57,true),(10,true),(58,true),(59,false)]
def c281 : Clause := [(41,true),(46,true),(58,true)]
def c282 : Clause := [(46,true),(10,true),(58,true)]
def c283 : Clause := [(24,true),(26,false),(27,true),(41,false),(10,true),(58,true),(59,false)]
def c284 : Clause := [(26,false),(27,true),(41,false),(10,true),(58,true),(59,false)]
def c285 : Clause := [(26,true),(41,false),(10,true),(58,true),(59,false)]
def c286 : Clause := [(41,false),(10,true),(58,true),(59,false)]
def c287 : Clause := [(44,false),(27,false),(39,false),(10,true),(58,true)]
def c288 : Clause := [(25,true),(9,true),(27,false),(41,true),(59,false)]
def c289 : Clause := [(46,false),(10,true),(59,false),(58,true)]
def c290 : Clause := [(10,true),(58,true),(59,false)]
def c291 : Clause := [(26,true),(44,true),(41,true),(58,true),(59,false)]
def c292 : Clause := [(27,false),(41,true),(46,false),(58,true),(59,false)]
def c293 : Clause := [(41,true),(46,false),(58,true),(59,false)]
def c294 : Clause := [(46,false),(58,true),(59,false)]
def c295 : Clause := [(58,true),(59,false)]
def c296 : Clause := [(59,false),(60,false)]
def c297 : Clause := [(44,false),(41,false),(58,true),(59,true)]
def c298 : Clause := [(17,true),(35,true),(39,false),(44,true)]
def c299 : Clause := [(10,false),(32,false),(44,true),(41,false)]
def c300 : Clause := [(57,true),(15,true),(26,false),(44,true)]
def c301 : Clause := [(57,false),(26,false),(24,true),(9,false),(41,false),(58,true)]
def c302 : Clause := [(25,false),(24,true),(9,false),(41,false),(58,true)]
def c303 : Clause := [(26,false),(9,false),(44,true),(41,false),(58,true)]
def c304 : Clause := [(41,false),(58,true),(59,true)]
def c305 : Clause := [(29,true),(10,true),(35,true),(27,false),(46,false)]
def c306 : Clause := [(26,true),(8,false),(25,true),(10,true),(27,false)]
def c307 : Clause := [(19,false),(10,true),(9,false),(44,true),(58,true),(59,true)]
def c308 : Clause := [(49,false),(10,true),(17,false),(9,false),(27,false),(46,false)]
def c309 : Clause := [(48,true),(54,true),(34,true),(49,true),(38,true),(19,true),(10,true),(35,true),(9,false),(58,true)]
def c310 : Clause := [(48,false),(31,false),(15,false),(35,true),(27,false),(46,false)]
def c311 : Clause := [(26,false),(10,true),(9,false),(44,true),(58,true),(60,false)]
def c312 : Clause := [(10,true),(9,false),(44,true),(58,true),(60,false)]
def c313 : Clause := [(26,true),(30,false),(56,false),(19,true),(10,false),(44,true)]
def c314 : Clause := [(26,false),(25,false),(38,true),(10,false),(59,true)]
def c315 : Clause := [(30,false),(26,true),(19,true),(38,true),(16,true),(10,false),(24,true),(9,false),(44,true),(58,true)]
def c316 : Clause := [(19,true),(38,true),(10,false),(9,false),(44,true),(58,true),(59,true)]
def c317 : Clause := [(30,true),(25,false),(57,true),(31,true),(16,true),(39,false),(58,true)]
def c318 : Clause := [(26,true),(19,false),(38,true),(16,true),(10,false),(9,false),(44,true),(39,false),(58,true)]
def c319 : Clause := [(38,true),(10,false),(9,false),(44,true),(58,true),(59,true)]
def c320 : Clause := [(26,false),(33,true),(19,false),(10,false),(59,true)]
def c321 : Clause := [(10,false),(9,false),(59,true),(44,true),(58,true)]
def c322 : Clause := [(9,false),(44,true),(58,true),(60,false)]
def c323 : Clause := [(49,true),(26,true),(10,false),(9,true),(41,true)]
def c324 : Clause := [(14,false),(35,true),(10,false),(27,false),(46,false)]
def c326 : Clause := [(0,true),(8,false),(38,false),(9,true),(41,true)]
def c327 : Clause := [(26,true),(19,false),(10,false),(9,true),(44,true),(41,true),(58,true)]
def c328 : Clause := [(19,false),(10,false),(58,true),(9,true),(44,true),(41,true)]
def c329 : Clause := [(57,false),(33,false),(25,false),(17,false),(41,true),(58,true)]
def c330 : Clause := [(22,true),(26,true),(15,false),(32,false),(41,true)]
def c331 : Clause := [(37,false),(22,false),(5,false),(42,true),(47,true),(49,false),(30,false)]
def c332 : Clause := [(44,true),(58,true),(60,false)]
def c333 : Clause := [(10,false),(26,true),(57,true),(44,false),(58,true),(59,true)]
def c334 : Clause := [(10,true),(44,false),(41,true),(58,true)]
def c335 : Clause := [(57,true),(44,false),(58,true),(59,true)]
def c336 : Clause := [(40,true),(45,true),(57,false),(24,true),(17,false),(59,true)]
def c337 : Clause := [(58,true),(60,false)]
def c338 : Clause := [(35,false),(17,false),(44,false)]
def c339 : Clause := [(3,true),(39,true),(35,true),(25,true),(19,false)]
def c340 : Clause := [(50,true),(32,true),(41,false),(15,true),(26,true)]
def c341 : Clause := [(37,false),(9,false),(27,true),(41,false),(59,true)]
def c342 : Clause := [(35,true),(15,true),(19,false),(44,false),(10,false),(26,true),(60,false)]
def c343 : Clause := [(44,false),(10,false),(26,true),(57,false),(60,false)]
def c344 : Clause := [(41,true),(44,true),(10,false),(58,false)]
def c345 : Clause := [(44,true),(10,false),(58,false)]
def c346 : Clause := [(10,false),(26,true),(57,false),(60,false)]
def c347 : Clause := [(41,false),(44,true),(9,false),(58,false)]
def c348 : Clause := [(44,true),(9,false),(58,false)]
def c349 : Clause := [(26,true),(57,false),(60,false)]
def c350 : Clause := [(44,true),(60,false)]
def c351 : Clause := [(41,true),(9,true),(25,true),(60,false)]
def c352 : Clause := [(9,true),(25,true),(60,false)]
def c353 : Clause := [(41,false),(57,false),(60,false)]
def c354 : Clause := [(52,true),(19,true),(39,true),(35,false),(25,true)]
def c356 : Clause := [(2,true),(32,true),(41,true),(15,true),(26,false)]
def c357 : Clause := [(53,true),(17,true),(41,true),(9,false),(46,true)]
def c358 : Clause := [(57,false),(60,false)]
def c359 : Clause := [(26,false),(9,false),(10,false),(60,false)]
def c360 : Clause := [(9,false),(53,false),(35,false),(60,false)]
def c361 : Clause := [(5,true),(19,true),(10,false),(57,true)]
def c362 : Clause := [(9,true),(41,true),(60,false)]
def c363 : Clause := [(41,true),(60,false)]
def c364 : Clause := [(25,false),(60,false)]
def c365 : Clause := [(60,false)]
def c366 : Clause := [(59,true),(8,true),(38,true),(41,false),(9,false)]
def c367 : Clause := [(57,true),(44,false),(59,false),(25,true)]
def c368 : Clause := [(14,true),(35,false),(27,true),(46,true),(10,true)]
def c369 : Clause := [(8,true),(38,true),(25,true),(41,false),(9,false)]
def c370 : Clause := [(59,false),(8,false),(25,true),(41,false),(9,false)]
def c371 : Clause := [(57,false),(35,true),(37,true),(46,true),(39,true),(44,false),(8,false),(25,true),(41,false)]
def c372 : Clause := [(38,true),(25,true),(9,false),(41,false)]
def c373 : Clause := [(26,false),(24,true),(44,false),(59,true),(41,false)]
def c374 : Clause := [(59,true),(25,true),(41,false),(9,false)]
def c375 : Clause := [(25,true),(41,false),(9,false)]
def c376 : Clause := [(57,false),(44,false),(10,true),(25,false)]
def c377 : Clause := [(41,false),(9,false)]
def c378 : Clause := [(59,false),(9,false)]
def c379 : Clause := [(25,false),(57,true),(58,false),(9,false)]
def c380 : Clause := [(57,true),(58,false),(9,false)]
def c381 : Clause := [(29,false),(10,false),(17,true),(35,false),(59,true)]
def c382 : Clause := [(19,true),(29,true),(57,false),(53,false),(32,true),(35,false),(44,false),(41,true)]
def c383 : Clause := [(58,false),(9,false)]
def c384 : Clause := [(10,false),(9,false)]
def c385 : Clause := [(57,false),(9,false)]
def c386 : Clause := [(9,false)]
def c387 : Clause := [(57,true),(10,true)]
def c388 : Clause := [(57,false),(59,false),(10,true),(58,false)]
def c389 : Clause := [(10,true)]
def c390 : Clause := [(25,false),(44,false),(57,false)]
def c391 : Clause := [(29,false),(59,false)]
def c392 : Clause := [(0,false),(59,false)]
def c393 : Clause := [(49,true),(59,false)]
def c394 : Clause := [(19,true),(38,false),(59,false)]
def c395 : Clause := [(54,false),(48,false),(19,false),(49,false),(47,false),(34,false),(38,false),(35,false),(58,false)]
def c396 : Clause := [(59,false),(57,false)]
def c397 : Clause := [(58,false),(35,false),(57,false)]
def c398 : Clause := [(35,false),(57,false)]
def c399 : Clause := [(58,true),(57,false)]
def c400 : Clause := [(57,false)]
def c401 : Clause := [(17,false),(26,false),(58,false),(59,true)]
def c402 : Clause := [(25,true),(58,false),(59,true)]
def c403 : Clause := [(27,false),(26,true),(58,false)]
def c404 : Clause := [(58,false),(59,true)]
def c405 : Clause := [(58,true),(59,true)]
def c406 : Clause := [(59,true)]
def c407 : Clause := [(58,true)]
def c408 : Clause := []

def root (i : Nat) : Clause := (if i < 105 then (if i < 53 then (if i < 27 then (if i < 14 then (if i < 7 then (if i < 4 then (if i < 2 then c1 else (if i < 3 then c2 else c3)) else (if i < 5 then c4 else (if i < 6 then c5 else c6))) else (if i < 10 then (if i < 8 then c7 else (if i < 9 then c8 else c9)) else (if i < 12 then (if i < 11 then c10 else c11) else (if i < 13 then c12 else c13)))) else (if i < 20 then (if i < 17 then (if i < 15 then c14 else (if i < 16 then c15 else c16)) else (if i < 18 then c17 else (if i < 19 then c18 else c19))) else (if i < 23 then (if i < 21 then c20 else (if i < 22 then c21 else c22)) else (if i < 25 then (if i < 24 then c23 else c24) else (if i < 26 then c25 else c26))))) else (if i < 40 then (if i < 33 then (if i < 30 then (if i < 28 then c27 else (if i < 29 then c28 else c29)) else (if i < 31 then c30 else (if i < 32 then c31 else c32))) else (if i < 36 then (if i < 34 then c33 else (if i < 35 then c34 else c35)) else (if i < 38 then (if i < 37 then c36 else c37) else (if i < 39 then c38 else c39)))) else (if i < 46 then (if i < 43 then (if i < 41 then c40 else (if i < 42 then c41 else c42)) else (if i < 44 then c43 else (if i < 45 then c44 else c45))) else (if i < 49 then (if i < 47 then c46 else (if i < 48 then c47 else c48)) else (if i < 51 then (if i < 50 then c49 else c50) else (if i < 52 then c51 else c52)))))) else (if i < 79 then (if i < 66 then (if i < 59 then (if i < 56 then (if i < 54 then c53 else (if i < 55 then c54 else c55)) else (if i < 57 then c56 else (if i < 58 then c57 else c58))) else (if i < 62 then (if i < 60 then c59 else (if i < 61 then c60 else c61)) else (if i < 64 then (if i < 63 then c62 else c63) else (if i < 65 then c64 else c65)))) else (if i < 72 then (if i < 69 then (if i < 67 then c66 else (if i < 68 then c67 else c68)) else (if i < 70 then c69 else (if i < 71 then c70 else c71))) else (if i < 75 then (if i < 73 then c72 else (if i < 74 then c73 else c74)) else (if i < 77 then (if i < 76 then c75 else c76) else (if i < 78 then c77 else c78))))) else (if i < 92 then (if i < 85 then (if i < 82 then (if i < 80 then c79 else (if i < 81 then c80 else c81)) else (if i < 83 then c82 else (if i < 84 then c83 else c84))) else (if i < 88 then (if i < 86 then c85 else (if i < 87 then c86 else c87)) else (if i < 90 then (if i < 89 then c88 else c89) else (if i < 91 then c90 else c91)))) else (if i < 98 then (if i < 95 then (if i < 93 then c92 else (if i < 94 then c93 else c94)) else (if i < 96 then c95 else (if i < 97 then c96 else c97))) else (if i < 101 then (if i < 99 then c98 else (if i < 100 then c99 else c100)) else (if i < 103 then (if i < 102 then c101 else c102) else (if i < 104 then c103 else c104))))))) else (if i < 157 then (if i < 131 then (if i < 118 then (if i < 111 then (if i < 108 then (if i < 106 then c105 else (if i < 107 then c106 else c107)) else (if i < 109 then c108 else (if i < 110 then c109 else c110))) else (if i < 114 then (if i < 112 then c111 else (if i < 113 then c112 else c113)) else (if i < 116 then (if i < 115 then c114 else c115) else (if i < 117 then c116 else c117)))) else (if i < 124 then (if i < 121 then (if i < 119 then c118 else (if i < 120 then c119 else c120)) else (if i < 122 then c121 else (if i < 123 then c122 else c123))) else (if i < 127 then (if i < 125 then c124 else (if i < 126 then c125 else c126)) else (if i < 129 then (if i < 128 then c127 else c128) else (if i < 130 then c129 else c130))))) else (if i < 144 then (if i < 137 then (if i < 134 then (if i < 132 then c131 else (if i < 133 then c132 else c133)) else (if i < 135 then c134 else (if i < 136 then c135 else c136))) else (if i < 140 then (if i < 138 then c137 else (if i < 139 then c138 else c139)) else (if i < 142 then (if i < 141 then c140 else c141) else (if i < 143 then c142 else c143)))) else (if i < 150 then (if i < 147 then (if i < 145 then c144 else (if i < 146 then c145 else c146)) else (if i < 148 then c147 else (if i < 149 then c148 else c149))) else (if i < 153 then (if i < 151 then c150 else (if i < 152 then c151 else c152)) else (if i < 155 then (if i < 154 then c153 else c154) else (if i < 156 then c155 else c156)))))) else (if i < 183 then (if i < 170 then (if i < 163 then (if i < 160 then (if i < 158 then c157 else (if i < 159 then c158 else c159)) else (if i < 161 then c160 else (if i < 162 then c161 else c162))) else (if i < 166 then (if i < 164 then c163 else (if i < 165 then c164 else c165)) else (if i < 168 then (if i < 167 then c166 else c167) else (if i < 169 then c168 else c169)))) else (if i < 176 then (if i < 173 then (if i < 171 then c170 else (if i < 172 then c171 else c172)) else (if i < 174 then c173 else (if i < 175 then c174 else c175))) else (if i < 179 then (if i < 177 then c176 else (if i < 178 then c177 else c178)) else (if i < 181 then (if i < 180 then c179 else c180) else (if i < 182 then c181 else c182))))) else (if i < 196 then (if i < 189 then (if i < 186 then (if i < 184 then c183 else (if i < 185 then c184 else c185)) else (if i < 187 then c186 else (if i < 188 then c187 else c188))) else (if i < 192 then (if i < 190 then c189 else (if i < 191 then c190 else c191)) else (if i < 194 then (if i < 193 then c192 else c193) else (if i < 195 then c194 else c195)))) else (if i < 202 then (if i < 199 then (if i < 197 then c196 else (if i < 198 then c197 else c198)) else (if i < 200 then c199 else (if i < 201 then c200 else c201))) else (if i < 205 then (if i < 203 then c202 else (if i < 204 then c203 else c204)) else (if i < 207 then (if i < 206 then c205 else c206) else (if i < 208 then c207 else c208))))))))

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
theorem t144 : Sat v c144 := h 144
theorem t145 : Sat v c145 := h 145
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
theorem t177 : Sat v c177 := h 177
theorem t178 : Sat v c178 := h 178
theorem t179 : Sat v c179 := h 179
theorem t180 : Sat v c180 := h 180
theorem t181 : Sat v c181 := h 181
theorem t182 : Sat v c182 := h 182
theorem t183 : Sat v c183 := h 183
theorem t184 : Sat v c184 := h 184
theorem t185 : Sat v c185 := h 185
theorem t186 : Sat v c186 := h 186
theorem t187 : Sat v c187 := h 187
theorem t188 : Sat v c188 := h 188
theorem t189 : Sat v c189 := h 189
theorem t190 : Sat v c190 := h 190
theorem t191 : Sat v c191 := h 191
theorem t192 : Sat v c192 := h 192
theorem t193 : Sat v c193 := h 193
theorem t194 : Sat v c194 := h 194
theorem t195 : Sat v c195 := h 195
theorem t196 : Sat v c196 := h 196
theorem t197 : Sat v c197 := h 197
theorem t198 : Sat v c198 := h 198
theorem t199 : Sat v c199 := h 199
theorem t200 : Sat v c200 := h 200
theorem t201 : Sat v c201 := h 201
theorem t202 : Sat v c202 := h 202
theorem t203 : Sat v c203 := h 203
theorem t204 : Sat v c204 := h 204
theorem t205 : Sat v c205 := h 205
theorem t206 : Sat v c206 := h 206
theorem t207 : Sat v c207 := h 207
theorem t208 : Sat v c208 := h 208
theorem t209 : Sat v c209 := rupSound (a:=c209) (hs:=[c172,c170,c196,c183]) (by decide +kernel) (parents_cons (t172 v h) (parents_cons (t170 v h) (parents_cons (t196 v h) (parents_cons (t183 v h) (parents_nil v)))))
theorem t211 : Sat v c211 := rupSound (a:=c211) (hs:=[c141,c49,c121,c48]) (by decide +kernel) (parents_cons (t141 v h) (parents_cons (t49 v h) (parents_cons (t121 v h) (parents_cons (t48 v h) (parents_nil v)))))
theorem t212 : Sat v c212 := rupSound (a:=c212) (hs:=[c172,c209,c211,c64,c128,c101]) (by decide +kernel) (parents_cons (t172 v h) (parents_cons (t209 v h) (parents_cons (t211 v h) (parents_cons (t64 v h) (parents_cons (t128 v h) (parents_cons (t101 v h) (parents_nil v)))))))
theorem t213 : Sat v c213 := rupSound (a:=c213) (hs:=[c141,c195,c168]) (by decide +kernel) (parents_cons (t141 v h) (parents_cons (t195 v h) (parents_cons (t168 v h) (parents_nil v))))
theorem t214 : Sat v c214 := rupSound (a:=c214) (hs:=[c101,c213,c170,c183,c99,c56]) (by decide +kernel) (parents_cons (t101 v h) (parents_cons (t213 v h) (parents_cons (t170 v h) (parents_cons (t183 v h) (parents_cons (t99 v h) (parents_cons (t56 v h) (parents_nil v)))))))
theorem t215 : Sat v c215 := rupSound (a:=c215) (hs:=[c50,c142,c122,c47]) (by decide +kernel) (parents_cons (t50 v h) (parents_cons (t142 v h) (parents_cons (t122 v h) (parents_cons (t47 v h) (parents_nil v)))))
theorem t216 : Sat v c216 := rupSound (a:=c216) (hs:=[c212,c64,c214,c50,c215,c195,c184,c168,c99,c47,c26]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t64 v h) (parents_cons (t214 v h) (parents_cons (t50 v h) (parents_cons (t215 v h) (parents_cons (t195 v h) (parents_cons (t184 v h) (parents_cons (t168 v h) (parents_cons (t99 v h) (parents_cons (t47 v h) (parents_cons (t26 v h) (parents_nil v))))))))))))
theorem t217 : Sat v c217 := rupSound (a:=c217) (hs:=[c195,c121,c68,c22,c158,c65]) (by decide +kernel) (parents_cons (t195 v h) (parents_cons (t121 v h) (parents_cons (t68 v h) (parents_cons (t22 v h) (parents_cons (t158 v h) (parents_cons (t65 v h) (parents_nil v)))))))
theorem t218 : Sat v c218 := rupSound (a:=c218) (hs:=[c22,c68,c158,c65]) (by decide +kernel) (parents_cons (t22 v h) (parents_cons (t68 v h) (parents_cons (t158 v h) (parents_cons (t65 v h) (parents_nil v)))))
theorem t219 : Sat v c219 := rupSound (a:=c219) (hs:=[c26,c99,c218,c183,c55,c102]) (by decide +kernel) (parents_cons (t26 v h) (parents_cons (t99 v h) (parents_cons (t218 v h) (parents_cons (t183 v h) (parents_cons (t55 v h) (parents_cons (t102 v h) (parents_nil v)))))))
theorem t220 : Sat v c220 := rupSound (a:=c220) (hs:=[c170,c183,c142,c47,c52,c62,c27,c55,c18]) (by decide +kernel) (parents_cons (t170 v h) (parents_cons (t183 v h) (parents_cons (t142 v h) (parents_cons (t47 v h) (parents_cons (t52 v h) (parents_cons (t62 v h) (parents_cons (t27 v h) (parents_cons (t55 v h) (parents_cons (t18 v h) (parents_nil v))))))))))
theorem t221 : Sat v c221 := rupSound (a:=c221) (hs:=[c80,c115,c117,c46,c76,c43]) (by decide +kernel) (parents_cons (t80 v h) (parents_cons (t115 v h) (parents_cons (t117 v h) (parents_cons (t46 v h) (parents_cons (t76 v h) (parents_cons (t43 v h) (parents_nil v)))))))
theorem t222 : Sat v c222 := rupSound (a:=c222) (hs:=[c221,c40,c43,c14,c31,c86,c176,c89]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t40 v h) (parents_cons (t43 v h) (parents_cons (t14 v h) (parents_cons (t31 v h) (parents_cons (t86 v h) (parents_cons (t176 v h) (parents_cons (t89 v h) (parents_nil v)))))))))
theorem t223 : Sat v c223 := rupSound (a:=c223) (hs:=[c168,c166,c47,c37,c54,c62,c222,c101,c146,c31,c14,c43,c76,c9,c71,c150]) (by decide +kernel) (parents_cons (t168 v h) (parents_cons (t166 v h) (parents_cons (t47 v h) (parents_cons (t37 v h) (parents_cons (t54 v h) (parents_cons (t62 v h) (parents_cons (t222 v h) (parents_cons (t101 v h) (parents_cons (t146 v h) (parents_cons (t31 v h) (parents_cons (t14 v h) (parents_cons (t43 v h) (parents_cons (t76 v h) (parents_cons (t9 v h) (parents_cons (t71 v h) (parents_cons (t150 v h) (parents_nil v)))))))))))))))))
theorem t224 : Sat v c224 := rupSound (a:=c224) (hs:=[c216,c212,c217,c170,c219,c223,c183,c142,c222,c47,c54]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t212 v h) (parents_cons (t217 v h) (parents_cons (t170 v h) (parents_cons (t219 v h) (parents_cons (t223 v h) (parents_cons (t183 v h) (parents_cons (t142 v h) (parents_cons (t222 v h) (parents_cons (t47 v h) (parents_cons (t54 v h) (parents_nil v))))))))))))
theorem t225 : Sat v c225 := rupSound (a:=c225) (hs:=[c223,c170,c183,c142,c222,c47,c54]) (by decide +kernel) (parents_cons (t223 v h) (parents_cons (t170 v h) (parents_cons (t183 v h) (parents_cons (t142 v h) (parents_cons (t222 v h) (parents_cons (t47 v h) (parents_cons (t54 v h) (parents_nil v))))))))
theorem t226 : Sat v c226 := rupSound (a:=c226) (hs:=[c216,c121,c225]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_cons (t225 v h) (parents_nil v))))
theorem t227 : Sat v c227 := rupSound (a:=c227) (hs:=[c80,c102,c55,c34,c28,c31,c14,c131,c40,c76,c117]) (by decide +kernel) (parents_cons (t80 v h) (parents_cons (t102 v h) (parents_cons (t55 v h) (parents_cons (t34 v h) (parents_cons (t28 v h) (parents_cons (t31 v h) (parents_cons (t14 v h) (parents_cons (t131 v h) (parents_cons (t40 v h) (parents_cons (t76 v h) (parents_cons (t117 v h) (parents_nil v))))))))))))
theorem t228 : Sat v c228 := rupSound (a:=c228) (hs:=[c99,c227,c49,c183,c162]) (by decide +kernel) (parents_cons (t99 v h) (parents_cons (t227 v h) (parents_cons (t49 v h) (parents_cons (t183 v h) (parents_cons (t162 v h) (parents_nil v))))))
theorem t229 : Sat v c229 := rupSound (a:=c229) (hs:=[c170,c195,c211,c184]) (by decide +kernel) (parents_cons (t170 v h) (parents_cons (t195 v h) (parents_cons (t211 v h) (parents_cons (t184 v h) (parents_nil v)))))
theorem t230 : Sat v c230 := rupSound (a:=c230) (hs:=[c212,c216,c229,c26,c219,c228,c125]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t26 v h) (parents_cons (t219 v h) (parents_cons (t228 v h) (parents_cons (t125 v h) (parents_nil v))))))))
theorem t231 : Sat v c231 := rupSound (a:=c231) (hs:=[c216,c121,c212,c229,c125,c21,c82,c28,c183,c142,c221,c47,c114,c62,c55,c18,c152,c181]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_cons (t212 v h) (parents_cons (t229 v h) (parents_cons (t125 v h) (parents_cons (t21 v h) (parents_cons (t82 v h) (parents_cons (t28 v h) (parents_cons (t183 v h) (parents_cons (t142 v h) (parents_cons (t221 v h) (parents_cons (t47 v h) (parents_cons (t114 v h) (parents_cons (t62 v h) (parents_cons (t55 v h) (parents_cons (t18 v h) (parents_cons (t152 v h) (parents_cons (t181 v h) (parents_nil v)))))))))))))))))))
theorem t232 : Sat v c232 := rupSound (a:=c232) (hs:=[c216,c121,c220,c27,c181,c82]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_cons (t220 v h) (parents_cons (t27 v h) (parents_cons (t181 v h) (parents_cons (t82 v h) (parents_nil v)))))))
theorem t233 : Sat v c233 := rupSound (a:=c233) (hs:=[c82,c18,c181]) (by decide +kernel) (parents_cons (t82 v h) (parents_cons (t18 v h) (parents_cons (t181 v h) (parents_nil v))))
theorem t234 : Sat v c234 := rupSound (a:=c234) (hs:=[c231,c216,c121,c212,c146,c214,c142,c221,c47,c40,c78,c114,c152,c52,c43,c14,c29,c232,c166,c37,c134,c9,c72,c233,c179,c84,c178,c205]) (by decide +kernel) (parents_cons (t231 v h) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_cons (t212 v h) (parents_cons (t146 v h) (parents_cons (t214 v h) (parents_cons (t142 v h) (parents_cons (t221 v h) (parents_cons (t47 v h) (parents_cons (t40 v h) (parents_cons (t78 v h) (parents_cons (t114 v h) (parents_cons (t152 v h) (parents_cons (t52 v h) (parents_cons (t43 v h) (parents_cons (t14 v h) (parents_cons (t29 v h) (parents_cons (t232 v h) (parents_cons (t166 v h) (parents_cons (t37 v h) (parents_cons (t134 v h) (parents_cons (t9 v h) (parents_cons (t72 v h) (parents_cons (t233 v h) (parents_cons (t179 v h) (parents_cons (t84 v h) (parents_cons (t178 v h) (parents_cons (t205 v h) (parents_nil v)))))))))))))))))))))))))))))
theorem t235 : Sat v c235 := rupSound (a:=c235) (hs:=[c168,c166,c47,c9,c54,c76,c31,c43,c14]) (by decide +kernel) (parents_cons (t168 v h) (parents_cons (t166 v h) (parents_cons (t47 v h) (parents_cons (t9 v h) (parents_cons (t54 v h) (parents_cons (t76 v h) (parents_cons (t31 v h) (parents_cons (t43 v h) (parents_cons (t14 v h) (parents_nil v))))))))))
theorem t236 : Sat v c236 := rupSound (a:=c236) (hs:=[c99,c183,c55,c102]) (by decide +kernel) (parents_cons (t99 v h) (parents_cons (t183 v h) (parents_cons (t55 v h) (parents_cons (t102 v h) (parents_nil v)))))
theorem t237 : Sat v c237 := rupSound (a:=c237) (hs:=[c212,c216,c229,c236,c166,c235,c37,c150,c134,c71,c43,c76]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t236 v h) (parents_cons (t166 v h) (parents_cons (t235 v h) (parents_cons (t37 v h) (parents_cons (t150 v h) (parents_cons (t134 v h) (parents_cons (t71 v h) (parents_cons (t43 v h) (parents_cons (t76 v h) (parents_nil v)))))))))))))
theorem t238 : Sat v c238 := rupSound (a:=c238) (hs:=[c230,c212,c216,c121,c237,c146,c214,c221,c231,c224,c23,c88]) (by decide +kernel) (parents_cons (t230 v h) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_cons (t237 v h) (parents_cons (t146 v h) (parents_cons (t214 v h) (parents_cons (t221 v h) (parents_cons (t231 v h) (parents_cons (t224 v h) (parents_cons (t23 v h) (parents_cons (t88 v h) (parents_nil v)))))))))))))
theorem t239 : Sat v c239 := rupSound (a:=c239) (hs:=[c120,c2,c41]) (by decide +kernel) (parents_cons (t120 v h) (parents_cons (t2 v h) (parents_cons (t41 v h) (parents_nil v))))
theorem t240 : Sat v c240 := rupSound (a:=c240) (hs:=[c216,c121,c212,c146,c214,c142,c221,c40,c239,c43,c231,c114,c152,c47,c52,c232,c166,c37,c134,c234,c93]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_cons (t212 v h) (parents_cons (t146 v h) (parents_cons (t214 v h) (parents_cons (t142 v h) (parents_cons (t221 v h) (parents_cons (t40 v h) (parents_cons (t239 v h) (parents_cons (t43 v h) (parents_cons (t231 v h) (parents_cons (t114 v h) (parents_cons (t152 v h) (parents_cons (t47 v h) (parents_cons (t52 v h) (parents_cons (t232 v h) (parents_cons (t166 v h) (parents_cons (t37 v h) (parents_cons (t134 v h) (parents_cons (t234 v h) (parents_cons (t93 v h) (parents_nil v))))))))))))))))))))))
theorem t241 : Sat v c241 := rupSound (a:=c241) (hs:=[c216,c212,c230,c121,c237,c146,c214,c221,c40,c238,c43,c46,c240,c6,c198,c123]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t212 v h) (parents_cons (t230 v h) (parents_cons (t121 v h) (parents_cons (t237 v h) (parents_cons (t146 v h) (parents_cons (t214 v h) (parents_cons (t221 v h) (parents_cons (t40 v h) (parents_cons (t238 v h) (parents_cons (t43 v h) (parents_cons (t46 v h) (parents_cons (t240 v h) (parents_cons (t6 v h) (parents_cons (t198 v h) (parents_cons (t123 v h) (parents_nil v)))))))))))))))))
theorem t242 : Sat v c242 := rupSound (a:=c242) (hs:=[c216,c121,c198,c212,c146,c96,c214,c203,c142,c62,c47]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_cons (t198 v h) (parents_cons (t212 v h) (parents_cons (t146 v h) (parents_cons (t96 v h) (parents_cons (t214 v h) (parents_cons (t203 v h) (parents_cons (t142 v h) (parents_cons (t62 v h) (parents_cons (t47 v h) (parents_nil v))))))))))))
theorem t243 : Sat v c243 := rupSound (a:=c243) (hs:=[c19,c99,c236,c104,c166,c111,c37,c78,c221,c39,c76,c9,c71,c150]) (by decide +kernel) (parents_cons (t19 v h) (parents_cons (t99 v h) (parents_cons (t236 v h) (parents_cons (t104 v h) (parents_cons (t166 v h) (parents_cons (t111 v h) (parents_cons (t37 v h) (parents_cons (t78 v h) (parents_cons (t221 v h) (parents_cons (t39 v h) (parents_cons (t76 v h) (parents_cons (t9 v h) (parents_cons (t71 v h) (parents_cons (t150 v h) (parents_nil v)))))))))))))))
theorem t244 : Sat v c244 := rupSound (a:=c244) (hs:=[c212,c216,c229,c121,c243,c146,c242,c214,c240,c221,c86,c88,c89,c23,c176]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t121 v h) (parents_cons (t243 v h) (parents_cons (t146 v h) (parents_cons (t242 v h) (parents_cons (t214 v h) (parents_cons (t240 v h) (parents_cons (t221 v h) (parents_cons (t86 v h) (parents_cons (t88 v h) (parents_cons (t89 v h) (parents_cons (t23 v h) (parents_cons (t176 v h) (parents_nil v))))))))))))))))
theorem t245 : Sat v c245 := rupSound (a:=c245) (hs:=[c212,c216,c229,c241,c244,c26,c19,c99,c236,c104,c162,c111,c49,c78,c108,c80,c117]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t241 v h) (parents_cons (t244 v h) (parents_cons (t26 v h) (parents_cons (t19 v h) (parents_cons (t99 v h) (parents_cons (t236 v h) (parents_cons (t104 v h) (parents_cons (t162 v h) (parents_cons (t111 v h) (parents_cons (t49 v h) (parents_cons (t78 v h) (parents_cons (t108 v h) (parents_cons (t80 v h) (parents_cons (t117 v h) (parents_nil v))))))))))))))))))
theorem t246 : Sat v c246 := rupSound (a:=c246) (hs:=[c212,c216,c229,c26,c230,c19,c99,c236,c104,c162,c111,c49,c78,c108,c80,c117]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t26 v h) (parents_cons (t230 v h) (parents_cons (t19 v h) (parents_cons (t99 v h) (parents_cons (t236 v h) (parents_cons (t104 v h) (parents_cons (t162 v h) (parents_cons (t111 v h) (parents_cons (t49 v h) (parents_cons (t78 v h) (parents_cons (t108 v h) (parents_cons (t80 v h) (parents_cons (t117 v h) (parents_nil v)))))))))))))))))
theorem t247 : Sat v c247 := rupSound (a:=c247) (hs:=[c221,c40,c78,c43,c111,c14,c104,c31,c19,c54]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t40 v h) (parents_cons (t78 v h) (parents_cons (t43 v h) (parents_cons (t111 v h) (parents_cons (t14 v h) (parents_cons (t104 v h) (parents_cons (t31 v h) (parents_cons (t19 v h) (parents_cons (t54 v h) (parents_nil v)))))))))))
theorem t248 : Sat v c248 := rupSound (a:=c248) (hs:=[c14,c43,c45,c76,c190,c107,c117,c78]) (by decide +kernel) (parents_cons (t14 v h) (parents_cons (t43 v h) (parents_cons (t45 v h) (parents_cons (t76 v h) (parents_cons (t190 v h) (parents_cons (t107 v h) (parents_cons (t117 v h) (parents_cons (t78 v h) (parents_nil v)))))))))
theorem t249 : Sat v c249 := rupSound (a:=c249) (hs:=[c212,c216,c229,c99,c236,c168,c47,c247,c248,c31,c54,c19,c104,c111,c78,c115,c39,c76,c71,c117,c192]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t99 v h) (parents_cons (t236 v h) (parents_cons (t168 v h) (parents_cons (t47 v h) (parents_cons (t247 v h) (parents_cons (t248 v h) (parents_cons (t31 v h) (parents_cons (t54 v h) (parents_cons (t19 v h) (parents_cons (t104 v h) (parents_cons (t111 v h) (parents_cons (t78 v h) (parents_cons (t115 v h) (parents_cons (t39 v h) (parents_cons (t76 v h) (parents_cons (t71 v h) (parents_cons (t117 v h) (parents_cons (t192 v h) (parents_nil v))))))))))))))))))))))
theorem t250 : Sat v c250 := rupSound (a:=c250) (hs:=[c216,c212,c245,c201,c246,c121,c249,c146,c214,c221,c40,c152,c43,c97,c134]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t212 v h) (parents_cons (t245 v h) (parents_cons (t201 v h) (parents_cons (t246 v h) (parents_cons (t121 v h) (parents_cons (t249 v h) (parents_cons (t146 v h) (parents_cons (t214 v h) (parents_cons (t221 v h) (parents_cons (t40 v h) (parents_cons (t152 v h) (parents_cons (t43 v h) (parents_cons (t97 v h) (parents_cons (t134 v h) (parents_nil v))))))))))))))))
theorem t251 : Sat v c251 := rupSound (a:=c251) (hs:=[c80,c142,c221,c40,c47,c78,c43,c185,c46,c130,c189]) (by decide +kernel) (parents_cons (t80 v h) (parents_cons (t142 v h) (parents_cons (t221 v h) (parents_cons (t40 v h) (parents_cons (t47 v h) (parents_cons (t78 v h) (parents_cons (t43 v h) (parents_cons (t185 v h) (parents_cons (t46 v h) (parents_cons (t130 v h) (parents_cons (t189 v h) (parents_nil v))))))))))))
theorem t252 : Sat v c252 := rupSound (a:=c252) (hs:=[c216,c121,c212,c229,c251,c214,c146,c49,c78,c185,c111,c107,c130,c156,c118,c189]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_cons (t212 v h) (parents_cons (t229 v h) (parents_cons (t251 v h) (parents_cons (t214 v h) (parents_cons (t146 v h) (parents_cons (t49 v h) (parents_cons (t78 v h) (parents_cons (t185 v h) (parents_cons (t111 v h) (parents_cons (t107 v h) (parents_cons (t130 v h) (parents_cons (t156 v h) (parents_cons (t118 v h) (parents_cons (t189 v h) (parents_nil v)))))))))))))))))
theorem t253 : Sat v c253 := rupSound (a:=c253) (hs:=[c212,c216,c229,c121,c251,c214,c146,c252,c115,c39,c76,c71,c117,c192]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t121 v h) (parents_cons (t251 v h) (parents_cons (t214 v h) (parents_cons (t146 v h) (parents_cons (t252 v h) (parents_cons (t115 v h) (parents_cons (t39 v h) (parents_cons (t76 v h) (parents_cons (t71 v h) (parents_cons (t117 v h) (parents_cons (t192 v h) (parents_nil v)))))))))))))))
theorem t254 : Sat v c254 := rupSound (a:=c254) (hs:=[c76,c140,c131]) (by decide +kernel) (parents_cons (t76 v h) (parents_cons (t140 v h) (parents_cons (t131 v h) (parents_nil v))))
theorem t255 : Sat v c255 := rupSound (a:=c255) (hs:=[c134,c38,c9]) (by decide +kernel) (parents_cons (t134 v h) (parents_cons (t38 v h) (parents_cons (t9 v h) (parents_nil v))))
theorem t256 : Sat v c256 := rupSound (a:=c256) (hs:=[c212,c216,c229,c250,c253,c26,c219,c99,c236,c125,c162,c28,c49,c80,c254,c117,c78,c40,c111,c131,c255,c201,c166,c98,c9]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t250 v h) (parents_cons (t253 v h) (parents_cons (t26 v h) (parents_cons (t219 v h) (parents_cons (t99 v h) (parents_cons (t236 v h) (parents_cons (t125 v h) (parents_cons (t162 v h) (parents_cons (t28 v h) (parents_cons (t49 v h) (parents_cons (t80 v h) (parents_cons (t254 v h) (parents_cons (t117 v h) (parents_cons (t78 v h) (parents_cons (t40 v h) (parents_cons (t111 v h) (parents_cons (t131 v h) (parents_cons (t255 v h) (parents_cons (t201 v h) (parents_cons (t166 v h) (parents_cons (t98 v h) (parents_cons (t9 v h) (parents_nil v))))))))))))))))))))))))))
theorem t257 : Sat v c257 := rupSound (a:=c257) (hs:=[c216,c212,c229,c26,c236,c162,c49,c99,c71,c75,c40,c151,c117,c106,c192,c187]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t212 v h) (parents_cons (t229 v h) (parents_cons (t26 v h) (parents_cons (t236 v h) (parents_cons (t162 v h) (parents_cons (t49 v h) (parents_cons (t99 v h) (parents_cons (t71 v h) (parents_cons (t75 v h) (parents_cons (t40 v h) (parents_cons (t151 v h) (parents_cons (t117 v h) (parents_cons (t106 v h) (parents_cons (t192 v h) (parents_cons (t187 v h) (parents_nil v)))))))))))))))))
theorem t258 : Sat v c258 := rupSound (a:=c258) (hs:=[c212,c216,c229,c26,c99,c236,c162,c49,c257,c108,c77,c111,c116,c106,c187]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t26 v h) (parents_cons (t99 v h) (parents_cons (t236 v h) (parents_cons (t162 v h) (parents_cons (t49 v h) (parents_cons (t257 v h) (parents_cons (t108 v h) (parents_cons (t77 v h) (parents_cons (t111 v h) (parents_cons (t116 v h) (parents_cons (t106 v h) (parents_cons (t187 v h) (parents_nil v))))))))))))))))
theorem t259 : Sat v c259 := rupSound (a:=c259) (hs:=[c216,c258,c121,c212,c229,c118,c194,c79,c142,c108,c40,c47,c43,c62,c46,c147,c187,c72,c99,c111,c106]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t258 v h) (parents_cons (t121 v h) (parents_cons (t212 v h) (parents_cons (t229 v h) (parents_cons (t118 v h) (parents_cons (t194 v h) (parents_cons (t79 v h) (parents_cons (t142 v h) (parents_cons (t108 v h) (parents_cons (t40 v h) (parents_cons (t47 v h) (parents_cons (t43 v h) (parents_cons (t62 v h) (parents_cons (t46 v h) (parents_cons (t147 v h) (parents_cons (t187 v h) (parents_cons (t72 v h) (parents_cons (t99 v h) (parents_cons (t111 v h) (parents_cons (t106 v h) (parents_nil v))))))))))))))))))))))
theorem t260 : Sat v c260 := rupSound (a:=c260) (hs:=[c258,c216,c212,c259,c77,c115,c108,c79,c214,c49,c192,c138,c62,c147]) (by decide +kernel) (parents_cons (t258 v h) (parents_cons (t216 v h) (parents_cons (t212 v h) (parents_cons (t259 v h) (parents_cons (t77 v h) (parents_cons (t115 v h) (parents_cons (t108 v h) (parents_cons (t79 v h) (parents_cons (t214 v h) (parents_cons (t49 v h) (parents_cons (t192 v h) (parents_cons (t138 v h) (parents_cons (t62 v h) (parents_cons (t147 v h) (parents_nil v)))))))))))))))
theorem t261 : Sat v c261 := rupSound (a:=c261) (hs:=[c216,c121,c212,c115,c117,c46,c192,c214,c71,c146]) (by decide +kernel) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_cons (t212 v h) (parents_cons (t115 v h) (parents_cons (t117 v h) (parents_cons (t46 v h) (parents_cons (t192 v h) (parents_cons (t214 v h) (parents_cons (t71 v h) (parents_cons (t146 v h) (parents_nil v)))))))))))
theorem t262 : Sat v c262 := rupSound (a:=c262) (hs:=[c212,c216,c256,c258,c121,c260,c75,c139,c261,c40,c79,c214,c107,c146,c16,c71,c187,c192]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t256 v h) (parents_cons (t258 v h) (parents_cons (t121 v h) (parents_cons (t260 v h) (parents_cons (t75 v h) (parents_cons (t139 v h) (parents_cons (t261 v h) (parents_cons (t40 v h) (parents_cons (t79 v h) (parents_cons (t214 v h) (parents_cons (t107 v h) (parents_cons (t146 v h) (parents_cons (t16 v h) (parents_cons (t71 v h) (parents_cons (t187 v h) (parents_cons (t192 v h) (parents_nil v)))))))))))))))))))
theorem t263 : Sat v c263 := rupSound (a:=c263) (hs:=[c192,c138,c71,c147,c69,c56]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t138 v h) (parents_cons (t71 v h) (parents_cons (t147 v h) (parents_cons (t69 v h) (parents_cons (t56 v h) (parents_nil v)))))))
theorem t264 : Sat v c264 := rupSound (a:=c264) (hs:=[c171,c169,c183,c196]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t169 v h) (parents_cons (t183 v h) (parents_cons (t196 v h) (parents_nil v)))))
theorem t265 : Sat v c265 := rupSound (a:=c265) (hs:=[c166,c202,c37]) (by decide +kernel) (parents_cons (t166 v h) (parents_cons (t202 v h) (parents_cons (t37 v h) (parents_nil v))))
theorem t266 : Sat v c266 := rupSound (a:=c266) (hs:=[c197,c95,c58]) (by decide +kernel) (parents_cons (t197 v h) (parents_cons (t95 v h) (parents_cons (t58 v h) (parents_nil v))))
theorem t267 : Sat v c267 := rupSound (a:=c267) (hs:=[c40,c141,c120,c42,c1]) (by decide +kernel) (parents_cons (t40 v h) (parents_cons (t141 v h) (parents_cons (t120 v h) (parents_cons (t42 v h) (parents_cons (t1 v h) (parents_nil v))))))
theorem t268 : Sat v c268 := rupSound (a:=c268) (hs:=[c40,c107,c196,c211,c265,c266,c6,c267,c7,c110,c4,c73]) (by decide +kernel) (parents_cons (t40 v h) (parents_cons (t107 v h) (parents_cons (t196 v h) (parents_cons (t211 v h) (parents_cons (t265 v h) (parents_cons (t266 v h) (parents_cons (t6 v h) (parents_cons (t267 v h) (parents_cons (t7 v h) (parents_cons (t110 v h) (parents_cons (t4 v h) (parents_cons (t73 v h) (parents_nil v)))))))))))))
theorem t269 : Sat v c269 := rupSound (a:=c269) (hs:=[c75,c40,c107,c79,c263,c100,c268,c55,c128,c121,c187,c16]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t40 v h) (parents_cons (t107 v h) (parents_cons (t79 v h) (parents_cons (t263 v h) (parents_cons (t100 v h) (parents_cons (t268 v h) (parents_cons (t55 v h) (parents_cons (t128 v h) (parents_cons (t121 v h) (parents_cons (t187 v h) (parents_cons (t16 v h) (parents_nil v)))))))))))))
theorem t270 : Sat v c270 := rupSound (a:=c270) (hs:=[c75,c40,c79,c171,c107,c264,c269,c101,c128,c121,c16,c187,c105,c192,c112,c71]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t40 v h) (parents_cons (t79 v h) (parents_cons (t171 v h) (parents_cons (t107 v h) (parents_cons (t264 v h) (parents_cons (t269 v h) (parents_cons (t101 v h) (parents_cons (t128 v h) (parents_cons (t121 v h) (parents_cons (t16 v h) (parents_cons (t187 v h) (parents_cons (t105 v h) (parents_cons (t192 v h) (parents_cons (t112 v h) (parents_cons (t71 v h) (parents_nil v)))))))))))))))))
theorem t271 : Sat v c271 := rupSound (a:=c271) (hs:=[c139,c270,c77,c115,c117,c46,c192,c263,c171,c71,c101,c112,c128,c105,c121,c16]) (by decide +kernel) (parents_cons (t139 v h) (parents_cons (t270 v h) (parents_cons (t77 v h) (parents_cons (t115 v h) (parents_cons (t117 v h) (parents_cons (t46 v h) (parents_cons (t192 v h) (parents_cons (t263 v h) (parents_cons (t171 v h) (parents_cons (t71 v h) (parents_cons (t101 v h) (parents_cons (t112 v h) (parents_cons (t128 v h) (parents_cons (t105 v h) (parents_cons (t121 v h) (parents_cons (t16 v h) (parents_nil v)))))))))))))))))
theorem t273 : Sat v c273 := rupSound (a:=c273) (hs:=[c74,c110,c3]) (by decide +kernel) (parents_cons (t74 v h) (parents_cons (t110 v h) (parents_cons (t3 v h) (parents_nil v))))
theorem t274 : Sat v c274 := rupSound (a:=c274) (hs:=[c198,c204,c95]) (by decide +kernel) (parents_cons (t198 v h) (parents_cons (t204 v h) (parents_cons (t95 v h) (parents_nil v))))
theorem t275 : Sat v c275 := rupSound (a:=c275) (hs:=[c142,c39,c2,c42,c119]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t39 v h) (parents_cons (t2 v h) (parents_cons (t42 v h) (parents_cons (t119 v h) (parents_nil v))))))
theorem t276 : Sat v c276 := rupSound (a:=c276) (hs:=[c196,c167,c142,c264,c273,c16,c101,c105,c112,c274,c11,c10,c165,c37,c60]) (by decide +kernel) (parents_cons (t196 v h) (parents_cons (t167 v h) (parents_cons (t142 v h) (parents_cons (t264 v h) (parents_cons (t273 v h) (parents_cons (t16 v h) (parents_cons (t101 v h) (parents_cons (t105 v h) (parents_cons (t112 v h) (parents_cons (t274 v h) (parents_cons (t11 v h) (parents_cons (t10 v h) (parents_cons (t165 v h) (parents_cons (t37 v h) (parents_cons (t60 v h) (parents_nil v))))))))))))))))
theorem t277 : Sat v c277 := rupSound (a:=c277) (hs:=[c271,c196,c167,c142,c79,c264,c118,c77,c115,c192,c273,c275,c276,c138,c100,c147,c151,c274,c11,c10,c98,c165]) (by decide +kernel) (parents_cons (t271 v h) (parents_cons (t196 v h) (parents_cons (t167 v h) (parents_cons (t142 v h) (parents_cons (t79 v h) (parents_cons (t264 v h) (parents_cons (t118 v h) (parents_cons (t77 v h) (parents_cons (t115 v h) (parents_cons (t192 v h) (parents_cons (t273 v h) (parents_cons (t275 v h) (parents_cons (t276 v h) (parents_cons (t138 v h) (parents_cons (t100 v h) (parents_cons (t147 v h) (parents_cons (t151 v h) (parents_cons (t274 v h) (parents_cons (t11 v h) (parents_cons (t10 v h) (parents_cons (t98 v h) (parents_cons (t165 v h) (parents_nil v)))))))))))))))))))))))
theorem t279 : Sat v c279 := rupSound (a:=c279) (hs:=[c277,c121,c128,c271,c77,c115,c193,c108,c138,c101]) (by decide +kernel) (parents_cons (t277 v h) (parents_cons (t121 v h) (parents_cons (t128 v h) (parents_cons (t271 v h) (parents_cons (t77 v h) (parents_cons (t115 v h) (parents_cons (t193 v h) (parents_cons (t108 v h) (parents_cons (t138 v h) (parents_cons (t101 v h) (parents_nil v)))))))))))
theorem t280 : Sat v c280 := rupSound (a:=c280) (hs:=[c271,c277,c169,c121,c279,c118,c79,c50,c184,c161]) (by decide +kernel) (parents_cons (t271 v h) (parents_cons (t277 v h) (parents_cons (t169 v h) (parents_cons (t121 v h) (parents_cons (t279 v h) (parents_cons (t118 v h) (parents_cons (t79 v h) (parents_cons (t50 v h) (parents_cons (t184 v h) (parents_cons (t161 v h) (parents_nil v)))))))))))
theorem t281 : Sat v c281 := rupSound (a:=c281) (hs:=[c171,c169,c195,c184]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t169 v h) (parents_cons (t195 v h) (parents_cons (t184 v h) (parents_nil v)))))
theorem t282 : Sat v c282 := rupSound (a:=c282) (hs:=[c171,c281,c215,c142,c163,c167,c184]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t281 v h) (parents_cons (t215 v h) (parents_cons (t142 v h) (parents_cons (t163 v h) (parents_cons (t167 v h) (parents_cons (t184 v h) (parents_nil v))))))))
theorem t283 : Sat v c283 := rupSound (a:=c283) (hs:=[c282,c280,c114,c196,c167,c142,c101,c105,c152,c156,c274,c159,c123,c6]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t280 v h) (parents_cons (t114 v h) (parents_cons (t196 v h) (parents_cons (t167 v h) (parents_cons (t142 v h) (parents_cons (t101 v h) (parents_cons (t105 v h) (parents_cons (t152 v h) (parents_cons (t156 v h) (parents_cons (t274 v h) (parents_cons (t159 v h) (parents_cons (t123 v h) (parents_cons (t6 v h) (parents_nil v)))))))))))))))
theorem t284 : Sat v c284 := rupSound (a:=c284) (hs:=[c282,c196,c167,c142,c264,c280,c78,c283,c100,c111,c55,c274,c156,c159,c123,c6]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t196 v h) (parents_cons (t167 v h) (parents_cons (t142 v h) (parents_cons (t264 v h) (parents_cons (t280 v h) (parents_cons (t78 v h) (parents_cons (t283 v h) (parents_cons (t100 v h) (parents_cons (t111 v h) (parents_cons (t55 v h) (parents_cons (t274 v h) (parents_cons (t156 v h) (parents_cons (t159 v h) (parents_cons (t123 v h) (parents_cons (t6 v h) (parents_nil v)))))))))))))))))
theorem t285 : Sat v c285 := rupSound (a:=c285) (hs:=[c282,c196,c167,c142,c264,c280,c115,c39,c156,c76,c107,c117,c16,c192,c105,c71,c100]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t196 v h) (parents_cons (t167 v h) (parents_cons (t142 v h) (parents_cons (t264 v h) (parents_cons (t280 v h) (parents_cons (t115 v h) (parents_cons (t39 v h) (parents_cons (t156 v h) (parents_cons (t76 v h) (parents_cons (t107 v h) (parents_cons (t117 v h) (parents_cons (t16 v h) (parents_cons (t192 v h) (parents_cons (t105 v h) (parents_cons (t71 v h) (parents_cons (t100 v h) (parents_nil v))))))))))))))))))
theorem t286 : Sat v c286 := rupSound (a:=c286) (hs:=[c282,c196,c167,c142,c264,c285,c284,c128,c55,c101,c100]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t196 v h) (parents_cons (t167 v h) (parents_cons (t142 v h) (parents_cons (t264 v h) (parents_cons (t285 v h) (parents_cons (t284 v h) (parents_cons (t128 v h) (parents_cons (t55 v h) (parents_cons (t101 v h) (parents_cons (t100 v h) (parents_nil v))))))))))))
theorem t287 : Sat v c287 := rupSound (a:=c287) (hs:=[c184,c50,c161]) (by decide +kernel) (parents_cons (t184 v h) (parents_cons (t50 v h) (parents_cons (t161 v h) (parents_nil v))))
theorem t288 : Sat v c288 := rupSound (a:=c288) (hs:=[c15,c111,c154]) (by decide +kernel) (parents_cons (t15 v h) (parents_cons (t111 v h) (parents_cons (t154 v h) (parents_nil v))))
theorem t289 : Sat v c289 := rupSound (a:=c289) (hs:=[c280,c286,c169,c121,c128,c287,c101,c100,c288,c78,c115,c193,c138]) (by decide +kernel) (parents_cons (t280 v h) (parents_cons (t286 v h) (parents_cons (t169 v h) (parents_cons (t121 v h) (parents_cons (t128 v h) (parents_cons (t287 v h) (parents_cons (t101 v h) (parents_cons (t100 v h) (parents_cons (t288 v h) (parents_cons (t78 v h) (parents_cons (t115 v h) (parents_cons (t193 v h) (parents_cons (t138 v h) (parents_nil v))))))))))))))
theorem t290 : Sat v c290 := rupSound (a:=c290) (hs:=[c282,c289]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t289 v h) (parents_nil v)))
theorem t291 : Sat v c291 := rupSound (a:=c291) (hs:=[c290,c26,c145,c193,c39,c138,c44,c45]) (by decide +kernel) (parents_cons (t290 v h) (parents_cons (t26 v h) (parents_cons (t145 v h) (parents_cons (t193 v h) (parents_cons (t39 v h) (parents_cons (t138 v h) (parents_cons (t44 v h) (parents_cons (t45 v h) (parents_nil v)))))))))
theorem t292 : Sat v c292 := rupSound (a:=c292) (hs:=[c169,c290,c26,c128,c288,c55,c184,c291,c78,c116,c79,c45,c118,c44,c75]) (by decide +kernel) (parents_cons (t169 v h) (parents_cons (t290 v h) (parents_cons (t26 v h) (parents_cons (t128 v h) (parents_cons (t288 v h) (parents_cons (t55 v h) (parents_cons (t184 v h) (parents_cons (t291 v h) (parents_cons (t78 v h) (parents_cons (t116 v h) (parents_cons (t79 v h) (parents_cons (t45 v h) (parents_cons (t118 v h) (parents_cons (t44 v h) (parents_cons (t75 v h) (parents_nil v))))))))))))))))
theorem t293 : Sat v c293 := rupSound (a:=c293) (hs:=[c290,c26,c169,c145,c292,c211,c184,c102,c55]) (by decide +kernel) (parents_cons (t290 v h) (parents_cons (t26 v h) (parents_cons (t169 v h) (parents_cons (t145 v h) (parents_cons (t292 v h) (parents_cons (t211 v h) (parents_cons (t184 v h) (parents_cons (t102 v h) (parents_cons (t55 v h) (parents_nil v))))))))))
theorem t294 : Sat v c294 := rupSound (a:=c294) (hs:=[c290,c293,c196,c122,c167,c142,c48,c49]) (by decide +kernel) (parents_cons (t290 v h) (parents_cons (t293 v h) (parents_cons (t196 v h) (parents_cons (t122 v h) (parents_cons (t167 v h) (parents_cons (t142 v h) (parents_cons (t48 v h) (parents_cons (t49 v h) (parents_nil v)))))))))
theorem t295 : Sat v c295 := rupSound (a:=c295) (hs:=[c290,c26,c294,c171,c281,c142,c167,c143,c184,c102,c99]) (by decide +kernel) (parents_cons (t290 v h) (parents_cons (t26 v h) (parents_cons (t294 v h) (parents_cons (t171 v h) (parents_cons (t281 v h) (parents_cons (t142 v h) (parents_cons (t167 v h) (parents_cons (t143 v h) (parents_cons (t184 v h) (parents_cons (t102 v h) (parents_cons (t99 v h) (parents_nil v))))))))))))
theorem t296 : Sat v c296 := rupSound (a:=c296) (hs:=[c262,c295]) (by decide +kernel) (parents_cons (t262 v h) (parents_cons (t295 v h) (parents_nil v)))
theorem t297 : Sat v c297 := rupSound (a:=c297) (hs:=[c215,c142,c63,c167,c102,c196,c127]) (by decide +kernel) (parents_cons (t215 v h) (parents_cons (t142 v h) (parents_cons (t63 v h) (parents_cons (t167 v h) (parents_cons (t102 v h) (parents_cons (t196 v h) (parents_cons (t127 v h) (parents_nil v))))))))
theorem t298 : Sat v c298 := rupSound (a:=c298) (hs:=[c55,c101,c100]) (by decide +kernel) (parents_cons (t55 v h) (parents_cons (t101 v h) (parents_cons (t100 v h) (parents_nil v))))
theorem t299 : Sat v c299 := rupSound (a:=c299) (hs:=[c122,c48,c49]) (by decide +kernel) (parents_cons (t122 v h) (parents_cons (t48 v h) (parents_cons (t49 v h) (parents_nil v))))
theorem t300 : Sat v c300 := rupSound (a:=c300) (hs:=[c79,c75,c118]) (by decide +kernel) (parents_cons (t79 v h) (parents_cons (t75 v h) (parents_cons (t118 v h) (parents_nil v))))
theorem t301 : Sat v c301 := rupSound (a:=c301) (hs:=[c152,c114,c105]) (by decide +kernel) (parents_cons (t152 v h) (parents_cons (t114 v h) (parents_cons (t105 v h) (parents_nil v))))
theorem t302 : Sat v c302 := rupSound (a:=c302) (hs:=[c16,c112,c105]) (by decide +kernel) (parents_cons (t16 v h) (parents_cons (t112 v h) (parents_cons (t105 v h) (parents_nil v))))
theorem t303 : Sat v c303 := rupSound (a:=c303) (hs:=[c264,c100,c302,c107,c301,c118,c79]) (by decide +kernel) (parents_cons (t264 v h) (parents_cons (t100 v h) (parents_cons (t302 v h) (parents_cons (t107 v h) (parents_cons (t301 v h) (parents_cons (t118 v h) (parents_cons (t79 v h) (parents_nil v))))))))
theorem t304 : Sat v c304 := rupSound (a:=c304) (hs:=[c297,c171,c264,c196,c167,c299,c25,c100,c302,c107,c303,c77,c39,c76]) (by decide +kernel) (parents_cons (t297 v h) (parents_cons (t171 v h) (parents_cons (t264 v h) (parents_cons (t196 v h) (parents_cons (t167 v h) (parents_cons (t299 v h) (parents_cons (t25 v h) (parents_cons (t100 v h) (parents_cons (t302 v h) (parents_cons (t107 v h) (parents_cons (t303 v h) (parents_cons (t77 v h) (parents_cons (t39 v h) (parents_cons (t76 v h) (parents_nil v)))))))))))))))
theorem t305 : Sat v c305 := rupSound (a:=c305) (hs:=[c37,c165,c202]) (by decide +kernel) (parents_cons (t37 v h) (parents_cons (t165 v h) (parents_cons (t202 v h) (parents_nil v))))
theorem t306 : Sat v c306 := rupSound (a:=c306) (hs:=[c115,c77,c188]) (by decide +kernel) (parents_cons (t115 v h) (parents_cons (t77 v h) (parents_cons (t188 v h) (parents_nil v))))
theorem t307 : Sat v c307 := rupSound (a:=c307) (hs:=[c304,c281,c211,c169,c100,c101,c56,c305,c72,c10,c149,c202,c97,c112,c15,c306,c118,c152,c79]) (by decide +kernel) (parents_cons (t304 v h) (parents_cons (t281 v h) (parents_cons (t211 v h) (parents_cons (t169 v h) (parents_cons (t100 v h) (parents_cons (t101 v h) (parents_cons (t56 v h) (parents_cons (t305 v h) (parents_cons (t72 v h) (parents_cons (t10 v h) (parents_cons (t149 v h) (parents_cons (t202 v h) (parents_cons (t97 v h) (parents_cons (t112 v h) (parents_cons (t15 v h) (parents_cons (t306 v h) (parents_cons (t118 v h) (parents_cons (t152 v h) (parents_cons (t79 v h) (parents_nil v))))))))))))))))))))
theorem t308 : Sat v c308 := rupSound (a:=c308) (hs:=[c92,c174,c89]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t174 v h) (parents_cons (t89 v h) (parents_nil v))))
theorem t309 : Sat v c309 := rupSound (a:=c309) (hs:=[c33,c32,c21,c207,c18]) (by decide +kernel) (parents_cons (t33 v h) (parents_cons (t32 v h) (parents_cons (t21 v h) (parents_cons (t207 v h) (parents_cons (t18 v h) (parents_nil v))))))
theorem t310 : Sat v c310 := rupSound (a:=c310) (hs:=[c132,c126,c27]) (by decide +kernel) (parents_cons (t132 v h) (parents_cons (t126 v h) (parents_cons (t27 v h) (parents_nil v))))
theorem t311 : Sat v c311 := rupSound (a:=c311) (hs:=[c296,c304,c281,c211,c169,c100,c101,c308,c307,c107,c112,c56,c78,c79,c300,c155,c139,c69,c200,c310,c309,c20,c136,c103,c35,c190]) (by decide +kernel) (parents_cons (t296 v h) (parents_cons (t304 v h) (parents_cons (t281 v h) (parents_cons (t211 v h) (parents_cons (t169 v h) (parents_cons (t100 v h) (parents_cons (t101 v h) (parents_cons (t308 v h) (parents_cons (t307 v h) (parents_cons (t107 v h) (parents_cons (t112 v h) (parents_cons (t56 v h) (parents_cons (t78 v h) (parents_cons (t79 v h) (parents_cons (t300 v h) (parents_cons (t155 v h) (parents_cons (t139 v h) (parents_cons (t69 v h) (parents_cons (t200 v h) (parents_cons (t310 v h) (parents_cons (t309 v h) (parents_cons (t20 v h) (parents_cons (t136 v h) (parents_cons (t103 v h) (parents_cons (t35 v h) (parents_cons (t190 v h) (parents_nil v)))))))))))))))))))))))))))
theorem t312 : Sat v c312 := rupSound (a:=c312) (hs:=[c296,c304,c169,c100,c101,c56,c211,c281,c307,c107,c112,c105,c308,c311,c115,c193,c39,c117,c188,c200,c139,c310,c309,c20,c136,c103,c35,c190]) (by decide +kernel) (parents_cons (t296 v h) (parents_cons (t304 v h) (parents_cons (t169 v h) (parents_cons (t100 v h) (parents_cons (t101 v h) (parents_cons (t56 v h) (parents_cons (t211 v h) (parents_cons (t281 v h) (parents_cons (t307 v h) (parents_cons (t107 v h) (parents_cons (t112 v h) (parents_cons (t105 v h) (parents_cons (t308 v h) (parents_cons (t311 v h) (parents_cons (t115 v h) (parents_cons (t193 v h) (parents_cons (t39 v h) (parents_cons (t117 v h) (parents_cons (t188 v h) (parents_cons (t200 v h) (parents_cons (t139 v h) (parents_cons (t310 v h) (parents_cons (t309 v h) (parents_cons (t20 v h) (parents_cons (t136 v h) (parents_cons (t103 v h) (parents_cons (t35 v h) (parents_cons (t190 v h) (parents_nil v)))))))))))))))))))))))))))))
theorem t313 : Sat v c313 := rupSound (a:=c313) (hs:=[c39,c117,c44,c190,c45]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t117 v h) (parents_cons (t44 v h) (parents_cons (t190 v h) (parents_cons (t45 v h) (parents_nil v))))))
theorem t314 : Sat v c314 := rupSound (a:=c314) (hs:=[c116,c78,c155]) (by decide +kernel) (parents_cons (t116 v h) (parents_cons (t78 v h) (parents_cons (t155 v h) (parents_nil v))))
theorem t315 : Sat v c315 := rupSound (a:=c315) (hs:=[c32,c313,c53,c103,c20]) (by decide +kernel) (parents_cons (t32 v h) (parents_cons (t313 v h) (parents_cons (t53 v h) (parents_cons (t103 v h) (parents_cons (t20 v h) (parents_nil v))))))
theorem t316 : Sat v c316 := rupSound (a:=c316) (hs:=[c304,c169,c100,c105,c141,c48,c211,c107,c314,c39,c44,c45,c188,c315,c13,c129,c186]) (by decide +kernel) (parents_cons (t304 v h) (parents_cons (t169 v h) (parents_cons (t100 v h) (parents_cons (t105 v h) (parents_cons (t141 v h) (parents_cons (t48 v h) (parents_cons (t211 v h) (parents_cons (t107 v h) (parents_cons (t314 v h) (parents_cons (t39 v h) (parents_cons (t44 v h) (parents_cons (t45 v h) (parents_cons (t188 v h) (parents_cons (t315 v h) (parents_cons (t13 v h) (parents_cons (t129 v h) (parents_cons (t186 v h) (parents_nil v))))))))))))))))))
theorem t317 : Sat v c317 := rupSound (a:=c317) (hs:=[c13,c129,c186]) (by decide +kernel) (parents_cons (t13 v h) (parents_cons (t129 v h) (parents_cons (t186 v h) (parents_nil v))))
theorem t318 : Sat v c318 := rupSound (a:=c318) (hs:=[c100,c39,c44,c76,c45,c79,c77,c317,c32,c190,c53,c103,c20]) (by decide +kernel) (parents_cons (t100 v h) (parents_cons (t39 v h) (parents_cons (t44 v h) (parents_cons (t76 v h) (parents_cons (t45 v h) (parents_cons (t79 v h) (parents_cons (t77 v h) (parents_cons (t317 v h) (parents_cons (t32 v h) (parents_cons (t190 v h) (parents_cons (t53 v h) (parents_cons (t103 v h) (parents_cons (t20 v h) (parents_nil v))))))))))))))
theorem t319 : Sat v c319 := rupSound (a:=c319) (hs:=[c304,c141,c48,c169,c316,c72,c318,c116,c118,c191]) (by decide +kernel) (parents_cons (t304 v h) (parents_cons (t141 v h) (parents_cons (t48 v h) (parents_cons (t169 v h) (parents_cons (t316 v h) (parents_cons (t72 v h) (parents_cons (t318 v h) (parents_cons (t116 v h) (parents_cons (t118 v h) (parents_cons (t191 v h) (parents_nil v)))))))))))
theorem t320 : Sat v c320 := rupSound (a:=c320) (hs:=[c116,c118,c191]) (by decide +kernel) (parents_cons (t116 v h) (parents_cons (t118 v h) (parents_cons (t191 v h) (parents_nil v))))
theorem t321 : Sat v c321 := rupSound (a:=c321) (hs:=[c319,c112,c107,c72,c320,c39,c77,c76]) (by decide +kernel) (parents_cons (t319 v h) (parents_cons (t112 v h) (parents_cons (t107 v h) (parents_cons (t72 v h) (parents_cons (t320 v h) (parents_cons (t39 v h) (parents_cons (t77 v h) (parents_cons (t76 v h) (parents_nil v)))))))))
theorem t322 : Sat v c322 := rupSound (a:=c322) (hs:=[c296,c312,c321]) (by decide +kernel) (parents_cons (t296 v h) (parents_cons (t312 v h) (parents_cons (t321 v h) (parents_nil v))))
theorem t323 : Sat v c323 := rupSound (a:=c323) (hs:=[c85,c87,c90,c24,c175]) (by decide +kernel) (parents_cons (t85 v h) (parents_cons (t87 v h) (parents_cons (t90 v h) (parents_cons (t24 v h) (parents_cons (t175 v h) (parents_nil v))))))
theorem t324 : Sat v c324 := rupSound (a:=c324) (hs:=[c202,c38,c165]) (by decide +kernel) (parents_cons (t202 v h) (parents_cons (t38 v h) (parents_cons (t165 v h) (parents_nil v))))
theorem t326 : Sat v c326 := rupSound (a:=c326) (hs:=[c17,c81,c182]) (by decide +kernel) (parents_cons (t17 v h) (parents_cons (t81 v h) (parents_cons (t182 v h) (parents_nil v))))
theorem t327 : Sat v c327 := rupSound (a:=c327) (hs:=[c141,c48,c145,c211,c281,c39,c44,c76,c151,c113,c326,c22,c51,c28,c324,c133,c10,c98,c165]) (by decide +kernel) (parents_cons (t141 v h) (parents_cons (t48 v h) (parents_cons (t145 v h) (parents_cons (t211 v h) (parents_cons (t281 v h) (parents_cons (t39 v h) (parents_cons (t44 v h) (parents_cons (t76 v h) (parents_cons (t151 v h) (parents_cons (t113 v h) (parents_cons (t326 v h) (parents_cons (t22 v h) (parents_cons (t51 v h) (parents_cons (t28 v h) (parents_cons (t324 v h) (parents_cons (t133 v h) (parents_cons (t10 v h) (parents_cons (t98 v h) (parents_cons (t165 v h) (parents_nil v))))))))))))))))))))
theorem t328 : Sat v c328 := rupSound (a:=c328) (hs:=[c327,c116,c118,c45,c79,c140]) (by decide +kernel) (parents_cons (t327 v h) (parents_cons (t116 v h) (parents_cons (t118 v h) (parents_cons (t45 v h) (parents_cons (t79 v h) (parents_cons (t140 v h) (parents_nil v)))))))
theorem t329 : Sat v c329 := rupSound (a:=c329) (hs:=[c78,c148,c193]) (by decide +kernel) (parents_cons (t78 v h) (parents_cons (t148 v h) (parents_cons (t193 v h) (parents_nil v))))
theorem t330 : Sat v c330 := rupSound (a:=c330) (hs:=[c1,c119,c42]) (by decide +kernel) (parents_cons (t1 v h) (parents_cons (t119 v h) (parents_cons (t42 v h) (parents_nil v))))
theorem t331 : Sat v c331 := rupSound (a:=c331) (hs:=[c30,c94,c177]) (by decide +kernel) (parents_cons (t30 v h) (parents_cons (t94 v h) (parents_cons (t177 v h) (parents_nil v))))
theorem t332 : Sat v c332 := rupSound (a:=c332) (hs:=[c296,c304,c281,c169,c211,c141,c322,c25,c48,c61,c328,c107,c71,c329,c75,c44,c45,c317,c116,c323,c151,c113,c326,c22,c180,c51,c83,c28,c206,c324,c133,c330,c331,c197,c95,c204]) (by decide +kernel) (parents_cons (t296 v h) (parents_cons (t304 v h) (parents_cons (t281 v h) (parents_cons (t169 v h) (parents_cons (t211 v h) (parents_cons (t141 v h) (parents_cons (t322 v h) (parents_cons (t25 v h) (parents_cons (t48 v h) (parents_cons (t61 v h) (parents_cons (t328 v h) (parents_cons (t107 v h) (parents_cons (t71 v h) (parents_cons (t329 v h) (parents_cons (t75 v h) (parents_cons (t44 v h) (parents_cons (t45 v h) (parents_cons (t317 v h) (parents_cons (t116 v h) (parents_cons (t323 v h) (parents_cons (t151 v h) (parents_cons (t113 v h) (parents_cons (t326 v h) (parents_cons (t22 v h) (parents_cons (t180 v h) (parents_cons (t51 v h) (parents_cons (t83 v h) (parents_cons (t28 v h) (parents_cons (t206 v h) (parents_cons (t324 v h) (parents_cons (t133 v h) (parents_cons (t330 v h) (parents_cons (t331 v h) (parents_cons (t197 v h) (parents_cons (t95 v h) (parents_cons (t204 v h) (parents_nil v)))))))))))))))))))))))))))))))))))))
theorem t333 : Sat v c333 := rupSound (a:=c333) (hs:=[c77,c108,c117,c75,c304,c169,c184,c167,c48,c44,c61,c317,c102,c145,c112,c32,c155,c53,c190,c20,c103]) (by decide +kernel) (parents_cons (t77 v h) (parents_cons (t108 v h) (parents_cons (t117 v h) (parents_cons (t75 v h) (parents_cons (t304 v h) (parents_cons (t169 v h) (parents_cons (t184 v h) (parents_cons (t167 v h) (parents_cons (t48 v h) (parents_cons (t44 v h) (parents_cons (t61 v h) (parents_cons (t317 v h) (parents_cons (t102 v h) (parents_cons (t145 v h) (parents_cons (t112 v h) (parents_cons (t32 v h) (parents_cons (t155 v h) (parents_cons (t53 v h) (parents_cons (t190 v h) (parents_cons (t20 v h) (parents_cons (t103 v h) (parents_nil v))))))))))))))))))))))
theorem t334 : Sat v c334 := rupSound (a:=c334) (hs:=[c169,c121,c287]) (by decide +kernel) (parents_cons (t169 v h) (parents_cons (t121 v h) (parents_cons (t287 v h) (parents_nil v))))
theorem t335 : Sat v c335 := rupSound (a:=c335) (hs:=[c304,c169,c184,c167,c334,c48,c61,c102,c145,c333,c40,c75,c72,c320]) (by decide +kernel) (parents_cons (t304 v h) (parents_cons (t169 v h) (parents_cons (t184 v h) (parents_cons (t167 v h) (parents_cons (t334 v h) (parents_cons (t48 v h) (parents_cons (t61 v h) (parents_cons (t102 v h) (parents_cons (t145 v h) (parents_cons (t333 v h) (parents_cons (t40 v h) (parents_cons (t75 v h) (parents_cons (t72 v h) (parents_cons (t320 v h) (parents_nil v)))))))))))))))
theorem t336 : Sat v c336 := rupSound (a:=c336) (hs:=[c137,c191,c148]) (by decide +kernel) (parents_cons (t137 v h) (parents_cons (t191 v h) (parents_cons (t148 v h) (parents_nil v))))
theorem t337 : Sat v c337 := rupSound (a:=c337) (hs:=[c296,c304,c169,c332,c184,c167,c334,c48,c61,c102,c63,c335,c80,c336,c116,c188,c117,c15,c108]) (by decide +kernel) (parents_cons (t296 v h) (parents_cons (t304 v h) (parents_cons (t169 v h) (parents_cons (t332 v h) (parents_cons (t184 v h) (parents_cons (t167 v h) (parents_cons (t334 v h) (parents_cons (t48 v h) (parents_cons (t61 v h) (parents_cons (t102 v h) (parents_cons (t63 v h) (parents_cons (t335 v h) (parents_cons (t80 v h) (parents_cons (t336 v h) (parents_cons (t116 v h) (parents_cons (t188 v h) (parents_cons (t117 v h) (parents_cons (t15 v h) (parents_cons (t108 v h) (parents_nil v))))))))))))))))))))
theorem t338 : Sat v c338 := rupSound (a:=c338) (hs:=[c102,c184,c56,c99]) (by decide +kernel) (parents_cons (t102 v h) (parents_cons (t184 v h) (parents_cons (t56 v h) (parents_cons (t99 v h) (parents_nil v)))))
theorem t339 : Sat v c339 := rupSound (a:=c339) (hs:=[c3,c109,c74]) (by decide +kernel) (parents_cons (t3 v h) (parents_cons (t109 v h) (parents_cons (t74 v h) (parents_nil v))))
theorem t340 : Sat v c340 := rupSound (a:=c340) (hs:=[c119,c41,c2]) (by decide +kernel) (parents_cons (t119 v h) (parents_cons (t41 v h) (parents_cons (t2 v h) (parents_nil v))))
theorem t341 : Sat v c341 := rupSound (a:=c341) (hs:=[c198,c96,c57]) (by decide +kernel) (parents_cons (t198 v h) (parents_cons (t96 v h) (parents_cons (t57 v h) (parents_nil v))))
theorem t342 : Sat v c342 := rupSound (a:=c342) (hs:=[c108,c337,c172,c296,c195,c170,c122,c142,c236,c339,c340,c341,c5,c8,c201,c165,c38]) (by decide +kernel) (parents_cons (t108 v h) (parents_cons (t337 v h) (parents_cons (t172 v h) (parents_cons (t296 v h) (parents_cons (t195 v h) (parents_cons (t170 v h) (parents_cons (t122 v h) (parents_cons (t142 v h) (parents_cons (t236 v h) (parents_cons (t339 v h) (parents_cons (t340 v h) (parents_cons (t341 v h) (parents_cons (t5 v h) (parents_cons (t8 v h) (parents_cons (t201 v h) (parents_cons (t165 v h) (parents_cons (t38 v h) (parents_nil v))))))))))))))))))
theorem t343 : Sat v c343 := rupSound (a:=c343) (hs:=[c337,c296,c172,c80,c117,c108,c76,c342,c70,c338,c127,c215,c15,c188,c137,c191,c106,c72,c111]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t296 v h) (parents_cons (t172 v h) (parents_cons (t80 v h) (parents_cons (t117 v h) (parents_cons (t108 v h) (parents_cons (t76 v h) (parents_cons (t342 v h) (parents_cons (t70 v h) (parents_cons (t338 v h) (parents_cons (t127 v h) (parents_cons (t215 v h) (parents_cons (t15 v h) (parents_cons (t188 v h) (parents_cons (t137 v h) (parents_cons (t191 v h) (parents_cons (t106 v h) (parents_cons (t72 v h) (parents_cons (t111 v h) (parents_nil v))))))))))))))))))))
theorem t344 : Sat v c344 := rupSound (a:=c344) (hs:=[c211,c141,c164,c168,c183]) (by decide +kernel) (parents_cons (t211 v h) (parents_cons (t141 v h) (parents_cons (t164 v h) (parents_cons (t168 v h) (parents_cons (t183 v h) (parents_nil v))))))
theorem t345 : Sat v c345 := rupSound (a:=c345) (hs:=[c344,c170,c122,c183,c49,c162]) (by decide +kernel) (parents_cons (t344 v h) (parents_cons (t170 v h) (parents_cons (t122 v h) (parents_cons (t183 v h) (parents_cons (t49 v h) (parents_cons (t162 v h) (parents_nil v)))))))
theorem t346 : Sat v c346 := rupSound (a:=c346) (hs:=[c337,c343,c345]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t343 v h) (parents_cons (t345 v h) (parents_nil v))))
theorem t347 : Sat v c347 := rupSound (a:=c347) (hs:=[c209,c146,c214]) (by decide +kernel) (parents_cons (t209 v h) (parents_cons (t146 v h) (parents_cons (t214 v h) (parents_nil v))))
theorem t348 : Sat v c348 := rupSound (a:=c348) (hs:=[c347,c141,c168,c144,c183,c298]) (by decide +kernel) (parents_cons (t347 v h) (parents_cons (t141 v h) (parents_cons (t168 v h) (parents_cons (t144 v h) (parents_cons (t183 v h) (parents_cons (t298 v h) (parents_nil v)))))))
theorem t349 : Sat v c349 := rupSound (a:=c349) (hs:=[c337,c296,c346,c25,c221,c348]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t296 v h) (parents_cons (t346 v h) (parents_cons (t25 v h) (parents_cons (t221 v h) (parents_cons (t348 v h) (parents_nil v)))))))
theorem t350 : Sat v c350 := rupSound (a:=c350) (hs:=[c337,c296,c345,c348,c25]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t296 v h) (parents_cons (t345 v h) (parents_cons (t348 v h) (parents_cons (t25 v h) (parents_nil v))))))
theorem t351 : Sat v c351 := rupSound (a:=c351) (hs:=[c111,c337,c350,c172,c15,c195,c106,c184,c99]) (by decide +kernel) (parents_cons (t111 v h) (parents_cons (t337 v h) (parents_cons (t350 v h) (parents_cons (t172 v h) (parents_cons (t15 v h) (parents_cons (t195 v h) (parents_cons (t106 v h) (parents_cons (t184 v h) (parents_cons (t99 v h) (parents_nil v))))))))))
theorem t352 : Sat v c352 := rupSound (a:=c352) (hs:=[c337,c350,c172,c296,c25,c351,c170,c122,c236,c127,c338]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t350 v h) (parents_cons (t172 v h) (parents_cons (t296 v h) (parents_cons (t25 v h) (parents_cons (t351 v h) (parents_cons (t170 v h) (parents_cons (t122 v h) (parents_cons (t236 v h) (parents_cons (t127 v h) (parents_cons (t338 v h) (parents_nil v))))))))))))
theorem t353 : Sat v c353 := rupSound (a:=c353) (hs:=[c349,c78,c352,c152,c350,c296,c114,c215,c153]) (by decide +kernel) (parents_cons (t349 v h) (parents_cons (t78 v h) (parents_cons (t352 v h) (parents_cons (t152 v h) (parents_cons (t350 v h) (parents_cons (t296 v h) (parents_cons (t114 v h) (parents_cons (t215 v h) (parents_cons (t153 v h) (parents_nil v))))))))))
theorem t354 : Sat v c354 := rupSound (a:=c354) (hs:=[c73,c109,c4]) (by decide +kernel) (parents_cons (t73 v h) (parents_cons (t109 v h) (parents_cons (t4 v h) (parents_nil v))))
theorem t356 : Sat v c356 := rupSound (a:=c356) (hs:=[c1,c41,c120]) (by decide +kernel) (parents_cons (t1 v h) (parents_cons (t41 v h) (parents_cons (t120 v h) (parents_nil v))))
theorem t357 : Sat v c357 := rupSound (a:=c357) (hs:=[c203,c197,c96]) (by decide +kernel) (parents_cons (t203 v h) (parents_cons (t197 v h) (parents_cons (t96 v h) (parents_nil v))))
theorem t358 : Sat v c358 := rupSound (a:=c358) (hs:=[c337,c350,c172,c296,c349,c78,c80,c40,c352,c353,c15,c195,c184,c168,c338,c127,c50,c188,c47,c191,c72,c354,c356,c357,c12,c9,c166,c38,c59]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t350 v h) (parents_cons (t172 v h) (parents_cons (t296 v h) (parents_cons (t349 v h) (parents_cons (t78 v h) (parents_cons (t80 v h) (parents_cons (t40 v h) (parents_cons (t352 v h) (parents_cons (t353 v h) (parents_cons (t15 v h) (parents_cons (t195 v h) (parents_cons (t184 v h) (parents_cons (t168 v h) (parents_cons (t338 v h) (parents_cons (t127 v h) (parents_cons (t50 v h) (parents_cons (t188 v h) (parents_cons (t47 v h) (parents_cons (t191 v h) (parents_cons (t72 v h) (parents_cons (t354 v h) (parents_cons (t356 v h) (parents_cons (t357 v h) (parents_cons (t12 v h) (parents_cons (t9 v h) (parents_cons (t166 v h) (parents_cons (t38 v h) (parents_cons (t59 v h) (parents_nil v))))))))))))))))))))))))))))))
theorem t359 : Sat v c359 := rupSound (a:=c359) (hs:=[c358,c350,c296,c40,c75,c320,c72]) (by decide +kernel) (parents_cons (t358 v h) (parents_cons (t350 v h) (parents_cons (t296 v h) (parents_cons (t40 v h) (parents_cons (t75 v h) (parents_cons (t320 v h) (parents_cons (t72 v h) (parents_nil v))))))))
theorem t360 : Sat v c360 := rupSound (a:=c360) (hs:=[c337,c168,c350,c296,c172,c338,c127,c50,c47,c160,c358,c359,c77,c5,c112,c124,c155]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t168 v h) (parents_cons (t350 v h) (parents_cons (t296 v h) (parents_cons (t172 v h) (parents_cons (t338 v h) (parents_cons (t127 v h) (parents_cons (t50 v h) (parents_cons (t47 v h) (parents_cons (t160 v h) (parents_cons (t358 v h) (parents_cons (t359 v h) (parents_cons (t77 v h) (parents_cons (t5 v h) (parents_cons (t112 v h) (parents_cons (t124 v h) (parents_cons (t155 v h) (parents_nil v))))))))))))))))))
theorem t361 : Sat v c361 := rupSound (a:=c361) (hs:=[c75,c44,c9,c38,c133]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t44 v h) (parents_cons (t9 v h) (parents_cons (t38 v h) (parents_cons (t133 v h) (parents_nil v))))))
theorem t362 : Sat v c362 := rupSound (a:=c362) (hs:=[c350,c337,c172,c195,c184,c358,c352,c99,c108,c75,c40,c113,c151,c106]) (by decide +kernel) (parents_cons (t350 v h) (parents_cons (t337 v h) (parents_cons (t172 v h) (parents_cons (t195 v h) (parents_cons (t184 v h) (parents_cons (t358 v h) (parents_cons (t352 v h) (parents_cons (t99 v h) (parents_cons (t108 v h) (parents_cons (t75 v h) (parents_cons (t40 v h) (parents_cons (t113 v h) (parents_cons (t151 v h) (parents_cons (t106 v h) (parents_nil v)))))))))))))))
theorem t363 : Sat v c363 := rupSound (a:=c363) (hs:=[c337,c350,c172,c195,c338,c362,c357,c360]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t350 v h) (parents_cons (t172 v h) (parents_cons (t195 v h) (parents_cons (t338 v h) (parents_cons (t362 v h) (parents_cons (t357 v h) (parents_cons (t360 v h) (parents_nil v)))))))))
theorem t364 : Sat v c364 := rupSound (a:=c364) (hs:=[c337,c363,c170,c350,c296,c172,c215,c127,c102,c99,c112,c16,c153]) (by decide +kernel) (parents_cons (t337 v h) (parents_cons (t363 v h) (parents_cons (t170 v h) (parents_cons (t350 v h) (parents_cons (t296 v h) (parents_cons (t172 v h) (parents_cons (t215 v h) (parents_cons (t127 v h) (parents_cons (t102 v h) (parents_cons (t99 v h) (parents_cons (t112 v h) (parents_cons (t16 v h) (parents_cons (t153 v h) (parents_nil v))))))))))))))
theorem t365 : Sat v c365 := rupSound (a:=c365) (hs:=[c296,c337,c350,c172,c358,c363,c170,c215,c127,c102,c99,c364,c77,c40,c359,c194,c43,c137,c46]) (by decide +kernel) (parents_cons (t296 v h) (parents_cons (t337 v h) (parents_cons (t350 v h) (parents_cons (t172 v h) (parents_cons (t358 v h) (parents_cons (t363 v h) (parents_cons (t170 v h) (parents_cons (t215 v h) (parents_cons (t127 v h) (parents_cons (t102 v h) (parents_cons (t99 v h) (parents_cons (t364 v h) (parents_cons (t77 v h) (parents_cons (t40 v h) (parents_cons (t359 v h) (parents_cons (t194 v h) (parents_cons (t43 v h) (parents_cons (t137 v h) (parents_cons (t46 v h) (parents_nil v))))))))))))))))))))
theorem t366 : Sat v c366 := rupSound (a:=c366) (hs:=[c304,c153,c348,c215]) (by decide +kernel) (parents_cons (t304 v h) (parents_cons (t153 v h) (parents_cons (t348 v h) (parents_cons (t215 v h) (parents_nil v)))))
theorem t367 : Sat v c367 := rupSound (a:=c367) (hs:=[c295,c260,c77,c75,c40]) (by decide +kernel) (parents_cons (t295 v h) (parents_cons (t260 v h) (parents_cons (t77 v h) (parents_cons (t75 v h) (parents_cons (t40 v h) (parents_nil v))))))
theorem t368 : Sat v c368 := rupSound (a:=c368) (hs:=[c201,c37,c166]) (by decide +kernel) (parents_cons (t201 v h) (parents_cons (t37 v h) (parents_cons (t166 v h) (parents_nil v))))
theorem t369 : Sat v c369 := rupSound (a:=c369) (hs:=[c233,c179,c366,c295,c26,c242,c212,c216,c348,c146,c21,c220,c367,c253,c221,c40,c43,c368,c134,c97,c240,c244,c88,c226,c23]) (by decide +kernel) (parents_cons (t233 v h) (parents_cons (t179 v h) (parents_cons (t366 v h) (parents_cons (t295 v h) (parents_cons (t26 v h) (parents_cons (t242 v h) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t348 v h) (parents_cons (t146 v h) (parents_cons (t21 v h) (parents_cons (t220 v h) (parents_cons (t367 v h) (parents_cons (t253 v h) (parents_cons (t221 v h) (parents_cons (t40 v h) (parents_cons (t43 v h) (parents_cons (t368 v h) (parents_cons (t134 v h) (parents_cons (t97 v h) (parents_cons (t240 v h) (parents_cons (t244 v h) (parents_cons (t88 v h) (parents_cons (t226 v h) (parents_cons (t23 v h) (parents_nil v))))))))))))))))))))))))))
theorem t370 : Sat v c370 := rupSound (a:=c370) (hs:=[c295,c26,c348,c367,c221,c114]) (by decide +kernel) (parents_cons (t295 v h) (parents_cons (t26 v h) (parents_cons (t348 v h) (parents_cons (t367 v h) (parents_cons (t221 v h) (parents_cons (t114 v h) (parents_nil v)))))))
theorem t371 : Sat v c371 := rupSound (a:=c371) (hs:=[c142,c215,c80,c114,c221,c5,c117,c76,c339,c340,c8,c201,c165,c38]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t215 v h) (parents_cons (t80 v h) (parents_cons (t114 v h) (parents_cons (t221 v h) (parents_cons (t5 v h) (parents_cons (t117 v h) (parents_cons (t76 v h) (parents_cons (t339 v h) (parents_cons (t340 v h) (parents_cons (t8 v h) (parents_cons (t201 v h) (parents_cons (t165 v h) (parents_cons (t38 v h) (parents_nil v)))))))))))))))
theorem t372 : Sat v c372 := rupSound (a:=c372) (hs:=[c369,c370,c304,c348,c170,c209,c215,c127,c341,c338,c371,c77,c155,c40,c46,c116,c43]) (by decide +kernel) (parents_cons (t369 v h) (parents_cons (t370 v h) (parents_cons (t304 v h) (parents_cons (t348 v h) (parents_cons (t170 v h) (parents_cons (t209 v h) (parents_cons (t215 v h) (parents_cons (t127 v h) (parents_cons (t341 v h) (parents_cons (t338 v h) (parents_cons (t371 v h) (parents_cons (t77 v h) (parents_cons (t155 v h) (parents_cons (t40 v h) (parents_cons (t46 v h) (parents_cons (t116 v h) (parents_cons (t43 v h) (parents_nil v))))))))))))))))))
theorem t373 : Sat v c373 := rupSound (a:=c373) (hs:=[c304,c40,c194,c137,c46,c116,c43]) (by decide +kernel) (parents_cons (t304 v h) (parents_cons (t40 v h) (parents_cons (t194 v h) (parents_cons (t137 v h) (parents_cons (t46 v h) (parents_cons (t116 v h) (parents_cons (t43 v h) (parents_nil v))))))))
theorem t374 : Sat v c374 := rupSound (a:=c374) (hs:=[c304,c348,c170,c209,c146,c215,c142,c127,c341,c338,c373,c77,c221,c5,c80,c117,c76,c339,c340,c8,c201,c165,c38]) (by decide +kernel) (parents_cons (t304 v h) (parents_cons (t348 v h) (parents_cons (t170 v h) (parents_cons (t209 v h) (parents_cons (t146 v h) (parents_cons (t215 v h) (parents_cons (t142 v h) (parents_cons (t127 v h) (parents_cons (t341 v h) (parents_cons (t338 v h) (parents_cons (t373 v h) (parents_cons (t77 v h) (parents_cons (t221 v h) (parents_cons (t5 v h) (parents_cons (t80 v h) (parents_cons (t117 v h) (parents_cons (t76 v h) (parents_cons (t339 v h) (parents_cons (t340 v h) (parents_cons (t8 v h) (parents_cons (t201 v h) (parents_cons (t165 v h) (parents_cons (t38 v h) (parents_nil v))))))))))))))))))))))))
theorem t375 : Sat v c375 := rupSound (a:=c375) (hs:=[c372,c374,c295,c26,c348,c367,c152,c221]) (by decide +kernel) (parents_cons (t372 v h) (parents_cons (t374 v h) (parents_cons (t295 v h) (parents_cons (t26 v h) (parents_cons (t348 v h) (parents_cons (t367 v h) (parents_cons (t152 v h) (parents_cons (t221 v h) (parents_nil v)))))))))
theorem t376 : Sat v c376 := rupSound (a:=c376) (hs:=[c221,c78]) (by decide +kernel) (parents_cons (t221 v h) (parents_cons (t78 v h) (parents_nil v)))
theorem t377 : Sat v c377 := rupSound (a:=c377) (hs:=[c375,c112,c16,c366,c295,c26,c216,c348,c108,c376,c187,c139,c46]) (by decide +kernel) (parents_cons (t375 v h) (parents_cons (t112 v h) (parents_cons (t16 v h) (parents_cons (t366 v h) (parents_cons (t295 v h) (parents_cons (t26 v h) (parents_cons (t216 v h) (parents_cons (t348 v h) (parents_cons (t108 v h) (parents_cons (t376 v h) (parents_cons (t187 v h) (parents_cons (t139 v h) (parents_cons (t46 v h) (parents_nil v))))))))))))))
theorem t378 : Sat v c378 := rupSound (a:=c378) (hs:=[c377,c295,c26,c216,c121]) (by decide +kernel) (parents_cons (t377 v h) (parents_cons (t295 v h) (parents_cons (t26 v h) (parents_cons (t216 v h) (parents_cons (t121 v h) (parents_nil v))))))
theorem t379 : Sat v c379 := rupSound (a:=c379) (hs:=[c348,c172,c377,c195,c338,c357,c378,c127,c168,c50,c47,c160,c112,c314,c155,c5,c124]) (by decide +kernel) (parents_cons (t348 v h) (parents_cons (t172 v h) (parents_cons (t377 v h) (parents_cons (t195 v h) (parents_cons (t338 v h) (parents_cons (t357 v h) (parents_cons (t378 v h) (parents_cons (t127 v h) (parents_cons (t168 v h) (parents_cons (t50 v h) (parents_cons (t47 v h) (parents_cons (t160 v h) (parents_cons (t112 v h) (parents_cons (t314 v h) (parents_cons (t155 v h) (parents_cons (t5 v h) (parents_cons (t124 v h) (parents_nil v))))))))))))))))))
theorem t380 : Sat v c380 := rupSound (a:=c380) (hs:=[c377,c348,c172,c195,c168,c378,c338,c127,c50,c47,c379,c77,c40,c75,c72,c320]) (by decide +kernel) (parents_cons (t377 v h) (parents_cons (t348 v h) (parents_cons (t172 v h) (parents_cons (t195 v h) (parents_cons (t168 v h) (parents_cons (t378 v h) (parents_cons (t338 v h) (parents_cons (t127 v h) (parents_cons (t50 v h) (parents_cons (t47 v h) (parents_cons (t379 v h) (parents_cons (t77 v h) (parents_cons (t40 v h) (parents_cons (t75 v h) (parents_cons (t72 v h) (parents_cons (t320 v h) (parents_nil v)))))))))))))))))
theorem t381 : Sat v c381 := rupSound (a:=c381) (hs:=[c166,c38,c59]) (by decide +kernel) (parents_cons (t166 v h) (parents_cons (t38 v h) (parents_cons (t59 v h) (parents_nil v))))
theorem t382 : Sat v c382 := rupSound (a:=c382) (hs:=[c80,c184,c117,c9,c78,c40,c354,c356,c12]) (by decide +kernel) (parents_cons (t80 v h) (parents_cons (t184 v h) (parents_cons (t117 v h) (parents_cons (t9 v h) (parents_cons (t78 v h) (parents_cons (t40 v h) (parents_cons (t354 v h) (parents_cons (t356 v h) (parents_cons (t12 v h) (parents_nil v))))))))))
theorem t383 : Sat v c383 := rupSound (a:=c383) (hs:=[c378,c377,c348,c172,c195,c168,c338,c127,c357,c50,c47,c380,c80,c381,c382,c108,c72,c15,c191,c188]) (by decide +kernel) (parents_cons (t378 v h) (parents_cons (t377 v h) (parents_cons (t348 v h) (parents_cons (t172 v h) (parents_cons (t195 v h) (parents_cons (t168 v h) (parents_cons (t338 v h) (parents_cons (t127 v h) (parents_cons (t357 v h) (parents_cons (t50 v h) (parents_cons (t47 v h) (parents_cons (t380 v h) (parents_cons (t80 v h) (parents_cons (t381 v h) (parents_cons (t382 v h) (parents_cons (t108 v h) (parents_cons (t72 v h) (parents_cons (t15 v h) (parents_cons (t191 v h) (parents_cons (t188 v h) (parents_nil v)))))))))))))))))))))
theorem t384 : Sat v c384 := rupSound (a:=c384) (hs:=[c378,c383,c377,c169,c100,c63,c321,c335,c50,c80,c61,c336,c116,c188,c117,c15,c108]) (by decide +kernel) (parents_cons (t378 v h) (parents_cons (t383 v h) (parents_cons (t377 v h) (parents_cons (t169 v h) (parents_cons (t100 v h) (parents_cons (t63 v h) (parents_cons (t321 v h) (parents_cons (t335 v h) (parents_cons (t50 v h) (parents_cons (t80 v h) (parents_cons (t61 v h) (parents_cons (t336 v h) (parents_cons (t116 v h) (parents_cons (t188 v h) (parents_cons (t117 v h) (parents_cons (t15 v h) (parents_cons (t108 v h) (parents_nil v))))))))))))))))))
theorem t385 : Sat v c385 := rupSound (a:=c385) (hs:=[c383,c377,c169,c100,c384,c334,c378,c307,c107,c112,c105,c63,c78,c188,c115]) (by decide +kernel) (parents_cons (t383 v h) (parents_cons (t377 v h) (parents_cons (t169 v h) (parents_cons (t100 v h) (parents_cons (t384 v h) (parents_cons (t334 v h) (parents_cons (t378 v h) (parents_cons (t307 v h) (parents_cons (t107 v h) (parents_cons (t112 v h) (parents_cons (t105 v h) (parents_cons (t63 v h) (parents_cons (t78 v h) (parents_cons (t188 v h) (parents_cons (t115 v h) (parents_nil v))))))))))))))))
theorem t386 : Sat v c386 := rupSound (a:=c386) (hs:=[c365,c377,c378,c383,c169,c281,c100,c63,c384,c334,c307,c101,c56,c157,c385,c75,c139,c310,c21,c67,c66]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t377 v h) (parents_cons (t378 v h) (parents_cons (t383 v h) (parents_cons (t169 v h) (parents_cons (t281 v h) (parents_cons (t100 v h) (parents_cons (t63 v h) (parents_cons (t384 v h) (parents_cons (t334 v h) (parents_cons (t307 v h) (parents_cons (t101 v h) (parents_cons (t56 v h) (parents_cons (t157 v h) (parents_cons (t385 v h) (parents_cons (t75 v h) (parents_cons (t139 v h) (parents_cons (t310 v h) (parents_cons (t21 v h) (parents_cons (t67 v h) (parents_cons (t66 v h) (parents_nil v))))))))))))))))))))))
theorem t387 : Sat v c387 := rupSound (a:=c387) (hs:=[c386,c25,c295,c212,c216,c229,c99,c121,c260,c75,c139,c261,c40,c79,c107,c263,c16,c187]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t25 v h) (parents_cons (t295 v h) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t99 v h) (parents_cons (t121 v h) (parents_cons (t260 v h) (parents_cons (t75 v h) (parents_cons (t139 v h) (parents_cons (t261 v h) (parents_cons (t40 v h) (parents_cons (t79 v h) (parents_cons (t107 v h) (parents_cons (t263 v h) (parents_cons (t16 v h) (parents_cons (t187 v h) (parents_nil v)))))))))))))))))))
theorem t388 : Sat v c388 := rupSound (a:=c388) (hs:=[c386,c253,c249]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t253 v h) (parents_cons (t249 v h) (parents_nil v))))
theorem t389 : Sat v c389 := rupSound (a:=c389) (hs:=[c386,c25,c295,c387,c388]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t25 v h) (parents_cons (t295 v h) (parents_cons (t387 v h) (parents_cons (t388 v h) (parents_nil v))))))
theorem t390 : Sat v c390 := rupSound (a:=c390) (hs:=[c80,c108,c78,c117]) (by decide +kernel) (parents_cons (t80 v h) (parents_cons (t108 v h) (parents_cons (t78 v h) (parents_cons (t117 v h) (parents_nil v)))))
theorem t391 : Sat v c391 := rupSound (a:=c391) (hs:=[c386,c389,c295,c212,c216,c229,c236,c166,c38,c201]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t389 v h) (parents_cons (t295 v h) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t236 v h) (parents_cons (t166 v h) (parents_cons (t38 v h) (parents_cons (t201 v h) (parents_nil v)))))))))))
theorem t392 : Sat v c392 := rupSound (a:=c392) (hs:=[c386,c389,c295,c212,c216,c229,c236,c22,c28,c125]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t389 v h) (parents_cons (t295 v h) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t236 v h) (parents_cons (t22 v h) (parents_cons (t28 v h) (parents_cons (t125 v h) (parents_nil v)))))))))))
theorem t393 : Sat v c393 := rupSound (a:=c393) (hs:=[c386,c389,c295,c345,c212,c216,c229,c99,c102,c173,c91,c90]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t389 v h) (parents_cons (t295 v h) (parents_cons (t345 v h) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t99 v h) (parents_cons (t102 v h) (parents_cons (t173 v h) (parents_cons (t91 v h) (parents_cons (t90 v h) (parents_nil v)))))))))))))
theorem t394 : Sat v c394 := rupSound (a:=c394) (hs:=[c386,c391,c295,c212,c216,c229,c99,c71,c9,c98,c150,c201]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t391 v h) (parents_cons (t295 v h) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t229 v h) (parents_cons (t99 v h) (parents_cons (t71 v h) (parents_cons (t9 v h) (parents_cons (t98 v h) (parents_cons (t150 v h) (parents_cons (t201 v h) (parents_nil v)))))))))))))
theorem t395 : Sat v c395 := rupSound (a:=c395) (hs:=[c389,c386,c34,c31,c208]) (by decide +kernel) (parents_cons (t389 v h) (parents_cons (t386 v h) (parents_cons (t34 v h) (parents_cons (t31 v h) (parents_cons (t208 v h) (parents_nil v))))))
theorem t396 : Sat v c396 := rupSound (a:=c396) (hs:=[c365,c386,c389,c295,c212,c216,c345,c229,c80,c99,c236,c390,c111,c156,c199,c392,c17,c393,c394,c70,c254,c395,c140,c19,c135,c104,c36,c189]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t386 v h) (parents_cons (t389 v h) (parents_cons (t295 v h) (parents_cons (t212 v h) (parents_cons (t216 v h) (parents_cons (t345 v h) (parents_cons (t229 v h) (parents_cons (t80 v h) (parents_cons (t99 v h) (parents_cons (t236 v h) (parents_cons (t390 v h) (parents_cons (t111 v h) (parents_cons (t156 v h) (parents_cons (t199 v h) (parents_cons (t392 v h) (parents_cons (t17 v h) (parents_cons (t393 v h) (parents_cons (t394 v h) (parents_cons (t70 v h) (parents_cons (t254 v h) (parents_cons (t395 v h) (parents_cons (t140 v h) (parents_cons (t19 v h) (parents_cons (t135 v h) (parents_cons (t104 v h) (parents_cons (t36 v h) (parents_cons (t189 v h) (parents_nil v)))))))))))))))))))))))))))))
theorem t397 : Sat v c397 := rupSound (a:=c397) (hs:=[c389,c386,c396,c345,c172,c184,c390,c338,c99,c111,c127,c106,c215,c15]) (by decide +kernel) (parents_cons (t389 v h) (parents_cons (t386 v h) (parents_cons (t396 v h) (parents_cons (t345 v h) (parents_cons (t172 v h) (parents_cons (t184 v h) (parents_cons (t390 v h) (parents_cons (t338 v h) (parents_cons (t99 v h) (parents_cons (t111 v h) (parents_cons (t127 v h) (parents_cons (t106 v h) (parents_cons (t215 v h) (parents_cons (t15 v h) (parents_nil v)))))))))))))))
theorem t398 : Sat v c398 := rupSound (a:=c398) (hs:=[c389,c386,c396,c397,c304,c169,c184,c141,c328,c107,c48,c71,c61,c329]) (by decide +kernel) (parents_cons (t389 v h) (parents_cons (t386 v h) (parents_cons (t396 v h) (parents_cons (t397 v h) (parents_cons (t304 v h) (parents_cons (t169 v h) (parents_cons (t184 v h) (parents_cons (t141 v h) (parents_cons (t328 v h) (parents_cons (t107 v h) (parents_cons (t48 v h) (parents_cons (t71 v h) (parents_cons (t61 v h) (parents_cons (t329 v h) (parents_nil v)))))))))))))))
theorem t399 : Sat v c399 := rupSound (a:=c399) (hs:=[c389,c386,c398,c55,c396,c304,c145,c102,c328,c107,c71,c329]) (by decide +kernel) (parents_cons (t389 v h) (parents_cons (t386 v h) (parents_cons (t398 v h) (parents_cons (t55 v h) (parents_cons (t396 v h) (parents_cons (t304 v h) (parents_cons (t145 v h) (parents_cons (t102 v h) (parents_cons (t328 v h) (parents_cons (t107 v h) (parents_cons (t71 v h) (parents_cons (t329 v h) (parents_nil v)))))))))))))
theorem t400 : Sat v c400 := rupSound (a:=c400) (hs:=[c386,c389,c398,c236,c399,c345,c170,c172,c195]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t389 v h) (parents_cons (t398 v h) (parents_cons (t236 v h) (parents_cons (t399 v h) (parents_cons (t345 v h) (parents_cons (t170 v h) (parents_cons (t172 v h) (parents_cons (t195 v h) (parents_nil v))))))))))
theorem t401 : Sat v c401 := rupSound (a:=c401) (hs:=[c389,c345,c172,c338,c102,c195,c373]) (by decide +kernel) (parents_cons (t389 v h) (parents_cons (t345 v h) (parents_cons (t172 v h) (parents_cons (t338 v h) (parents_cons (t102 v h) (parents_cons (t195 v h) (parents_cons (t373 v h) (parents_nil v))))))))
theorem t402 : Sat v c402 := rupSound (a:=c402) (hs:=[c400,c389,c386,c345,c172,c111,c77,c401,c127,c215,c164,c15,c99,c106]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t389 v h) (parents_cons (t386 v h) (parents_cons (t345 v h) (parents_cons (t172 v h) (parents_cons (t111 v h) (parents_cons (t77 v h) (parents_cons (t401 v h) (parents_cons (t127 v h) (parents_cons (t215 v h) (parents_cons (t164 v h) (parents_cons (t15 v h) (parents_cons (t99 v h) (parents_cons (t106 v h) (parents_nil v)))))))))))))))
theorem t403 : Sat v c403 := rupSound (a:=c403) (hs:=[c389,c400,c386,c151,c345,c215,c164,c113,c99,c106]) (by decide +kernel) (parents_cons (t389 v h) (parents_cons (t400 v h) (parents_cons (t386 v h) (parents_cons (t151 v h) (parents_cons (t345 v h) (parents_cons (t215 v h) (parents_cons (t164 v h) (parents_cons (t113 v h) (parents_cons (t99 v h) (parents_cons (t106 v h) (parents_nil v)))))))))))
theorem t404 : Sat v c404 := rupSound (a:=c404) (hs:=[c389,c400,c386,c345,c172,c402,c108,c75,c40,c403,c229,c127,c236,c338]) (by decide +kernel) (parents_cons (t389 v h) (parents_cons (t400 v h) (parents_cons (t386 v h) (parents_cons (t345 v h) (parents_cons (t172 v h) (parents_cons (t402 v h) (parents_cons (t108 v h) (parents_cons (t75 v h) (parents_cons (t40 v h) (parents_cons (t403 v h) (parents_cons (t229 v h) (parents_cons (t127 v h) (parents_cons (t236 v h) (parents_cons (t338 v h) (parents_nil v)))))))))))))))
theorem t405 : Sat v c405 := rupSound (a:=c405) (hs:=[c386,c400,c389,c304,c169,c281,c335,c141,c328,c107,c48,c71,c361,c75,c61,c44,c45,c317,c116,c151,c323,c113,c330,c326,c180,c83,c206,c331,c197,c95,c204]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t400 v h) (parents_cons (t389 v h) (parents_cons (t304 v h) (parents_cons (t169 v h) (parents_cons (t281 v h) (parents_cons (t335 v h) (parents_cons (t141 v h) (parents_cons (t328 v h) (parents_cons (t107 v h) (parents_cons (t48 v h) (parents_cons (t71 v h) (parents_cons (t361 v h) (parents_cons (t75 v h) (parents_cons (t61 v h) (parents_cons (t44 v h) (parents_cons (t45 v h) (parents_cons (t317 v h) (parents_cons (t116 v h) (parents_cons (t151 v h) (parents_cons (t323 v h) (parents_cons (t113 v h) (parents_cons (t330 v h) (parents_cons (t326 v h) (parents_cons (t180 v h) (parents_cons (t83 v h) (parents_cons (t206 v h) (parents_cons (t331 v h) (parents_cons (t197 v h) (parents_cons (t95 v h) (parents_cons (t204 v h) (parents_nil v))))))))))))))))))))))))))))))))
theorem t406 : Sat v c406 := rupSound (a:=c406) (hs:=[c404,c405]) (by decide +kernel) (parents_cons (t404 v h) (parents_cons (t405 v h) (parents_nil v)))
theorem t407 : Sat v c407 := rupSound (a:=c407) (hs:=[c406,c295]) (by decide +kernel) (parents_cons (t406 v h) (parents_cons (t295 v h) (parents_nil v)))
theorem t408 : Sat v c408 := rupSound (a:=c408) (hs:=[c406,c407,c400,c389,c258]) (by decide +kernel) (parents_cons (t406 v h) (parents_cons (t407 v h) (parents_cons (t400 v h) (parents_cons (t389 v h) (parents_cons (t258 v h) (parents_nil v))))))
theorem no_assignment : False := by simpa [Sat,c408] using t408 v h
#print axioms no_assignment
end Case10
end PrimeCover
