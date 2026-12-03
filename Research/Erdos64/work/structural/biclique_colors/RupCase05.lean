import UnitProof

namespace PrimeCover
namespace Case05
set_option maxRecDepth 8192

def c1 : Clause := [(1,true),(21,true),(34,true)]
def c2 : Clause := [(34,false),(21,false),(1,false)]
def c3 : Clause := [(1,true),(2,true),(54,true)]
def c4 : Clause := [(54,false),(2,false),(1,false)]
def c5 : Clause := [(16,true),(21,true),(54,true)]
def c6 : Clause := [(54,false),(21,false),(16,false)]
def c7 : Clause := [(34,true),(35,true),(54,true)]
def c8 : Clause := [(54,false),(35,false),(34,false)]
def c9 : Clause := [(22,true),(30,true),(50,true)]
def c10 : Clause := [(50,false),(30,false),(22,false)]
def c11 : Clause := [(32,true),(36,true),(52,true),(59,true)]
def c12 : Clause := [(59,false),(52,false),(36,false),(32,false)]
def c13 : Clause := [(43,true),(48,true),(56,true),(58,true)]
def c14 : Clause := [(58,false),(56,false),(48,false),(43,false)]
def c15 : Clause := [(3,true),(13,true),(29,true)]
def c16 : Clause := [(29,false),(13,false),(3,false)]
def c17 : Clause := [(41,true),(48,true),(53,true),(59,true)]
def c18 : Clause := [(59,false),(53,false),(48,false),(41,false)]
def c19 : Clause := [(2,true),(4,true),(57,true)]
def c20 : Clause := [(57,false),(4,false),(2,false)]
def c21 : Clause := [(0,true),(6,true),(29,true)]
def c22 : Clause := [(29,false),(6,false),(0,false)]
def c23 : Clause := [(6,true),(15,true),(47,true)]
def c24 : Clause := [(47,false),(15,false),(6,false)]
def c25 : Clause := [(29,true),(31,true),(47,true),(51,true)]
def c26 : Clause := [(51,false),(47,false),(31,false),(29,false)]
def c27 : Clause := [(24,true),(32,true),(47,true),(59,true)]
def c28 : Clause := [(59,false),(47,false),(32,false),(24,false)]
def c29 : Clause := [(7,true),(15,true),(48,true)]
def c30 : Clause := [(48,false),(15,false),(7,false)]
def c31 : Clause := [(1,true),(7,true),(26,true),(53,true)]
def c32 : Clause := [(53,false),(26,false),(7,false),(1,false)]
def c34 : Clause := [(48,false),(31,false),(23,false)]
def c35 : Clause := [(30,true),(32,true),(48,true),(52,true)]
def c36 : Clause := [(52,false),(48,false),(32,false),(30,false)]
def c37 : Clause := [(30,true),(33,true),(48,true),(53,true)]
def c38 : Clause := [(53,false),(48,false),(33,false),(30,false)]
def c39 : Clause := [(1,true),(10,true),(30,true),(54,true)]
def c40 : Clause := [(54,false),(30,false),(10,false),(1,false)]
def c41 : Clause := [(1,true),(10,true),(27,true),(56,true)]
def c42 : Clause := [(56,false),(27,false),(10,false),(1,false)]
def c43 : Clause := [(27,true),(37,true),(42,true),(56,true)]
def c44 : Clause := [(56,false),(42,false),(37,false),(27,false)]
def c45 : Clause := [(26,true),(37,true),(42,true),(57,true)]
def c46 : Clause := [(57,false),(42,false),(37,false),(26,false)]
def c47 : Clause := [(14,true),(16,true),(49,true),(55,true)]
def c48 : Clause := [(55,false),(49,false),(16,false),(14,false)]
def c49 : Clause := [(1,true),(9,true),(29,true)]
def c50 : Clause := [(29,false),(9,false),(1,false)]
def c51 : Clause := [(9,true),(21,true),(44,true)]
def c52 : Clause := [(44,false),(21,false),(9,false)]
def c53 : Clause := [(2,true),(9,true),(29,true),(54,true)]
def c54 : Clause := [(54,false),(29,false),(9,false),(2,false)]
def c55 : Clause := [(2,true),(10,true),(30,true)]
def c56 : Clause := [(30,false),(10,false),(2,false)]
def c57 : Clause := [(23,true),(36,true),(39,true),(59,true)]
def c59 : Clause := [(30,true),(37,true),(39,true),(51,true)]
def c60 : Clause := [(51,false),(39,false),(37,false),(30,false)]
def c61 : Clause := [(39,true),(47,true),(51,true),(59,true)]
def c62 : Clause := [(59,false),(51,false),(47,false),(39,false)]
def c63 : Clause := [(9,true),(10,true),(55,true),(57,true)]
def c64 : Clause := [(57,false),(55,false),(10,false),(9,false)]
def c65 : Clause := [(9,true),(10,true),(54,true),(59,true)]
def c66 : Clause := [(59,false),(54,false),(10,false),(9,false)]
def c68 : Clause := [(57,false),(55,false),(12,false),(8,false)]
def c69 : Clause := [(0,true),(11,true),(24,true)]
def c70 : Clause := [(24,false),(11,false),(0,false)]
def c71 : Clause := [(24,true),(37,true),(40,true)]
def c72 : Clause := [(40,false),(37,false),(24,false)]
def c73 : Clause := [(1,true),(11,true),(25,true)]
def c75 : Clause := [(25,true),(34,true),(46,true)]
def c76 : Clause := [(46,false),(34,false),(25,false)]
def c77 : Clause := [(7,true),(11,true),(52,true)]
def c78 : Clause := [(52,false),(11,false),(7,false)]
def c79 : Clause := [(15,true),(20,true),(52,true)]
def c80 : Clause := [(52,false),(20,false),(15,false)]
def c81 : Clause := [(40,true),(48,true),(52,true)]
def c82 : Clause := [(52,false),(48,false),(40,false)]
def c83 : Clause := [(4,true),(12,true),(29,true)]
def c85 : Clause := [(2,true),(13,true),(27,true)]
def c86 : Clause := [(27,false),(13,false),(2,false)]
def c87 : Clause := [(5,true),(14,true),(48,true)]
def c88 : Clause := [(48,false),(14,false),(5,false)]
def c89 : Clause := [(22,true),(37,true),(38,true)]
def c90 : Clause := [(38,false),(37,false),(22,false)]
def c91 : Clause := [(26,true),(34,true),(40,true),(52,true)]
def c92 : Clause := [(52,false),(40,false),(34,false),(26,false)]
def c93 : Clause := [(1,true),(15,true),(34,true),(53,true)]
def c94 : Clause := [(53,false),(34,false),(15,false),(1,false)]
def c95 : Clause := [(2,true),(15,true),(31,true)]
def c96 : Clause := [(31,false),(15,false),(2,false)]
def c97 : Clause := [(30,true),(32,true),(40,true)]
def c98 : Clause := [(40,false),(32,false),(30,false)]
def c99 : Clause := [(10,true),(15,true),(39,true)]
def c100 : Clause := [(39,false),(15,false),(10,false)]
def c101 : Clause := [(30,true),(31,true),(39,true)]
def c102 : Clause := [(39,false),(31,false),(30,false)]
def c103 : Clause := [(11,true),(15,true),(40,true)]
def c104 : Clause := [(40,false),(15,false),(11,false)]
def c105 : Clause := [(29,true),(33,true),(41,true)]
def c106 : Clause := [(41,false),(33,false),(29,false)]
def c107 : Clause := [(2,true),(16,true),(34,true)]
def c108 : Clause := [(34,false),(16,false),(2,false)]
def c109 : Clause := [(13,true),(16,true),(42,true)]
def c110 : Clause := [(42,false),(16,false),(13,false)]
def c111 : Clause := [(27,true),(34,true),(42,true)]
def c112 : Clause := [(42,false),(34,false),(27,false)]
def c114 : Clause := [(56,false),(45,false),(32,false),(24,false)]
def c115 : Clause := [(26,true),(32,true),(45,true),(52,true)]
def c117 : Clause := [(13,true),(17,true),(44,true)]
def c121 : Clause := [(10,true),(18,true),(45,true),(57,true)]
def c123 : Clause := [(28,true),(34,true),(43,true)]
def c124 : Clause := [(43,false),(34,false),(28,false)]
def c125 : Clause := [(2,true),(19,true),(37,true)]
def c126 : Clause := [(37,false),(19,false),(2,false)]
def c127 : Clause := [(23,true),(36,true),(47,true),(51,true)]
def c128 : Clause := [(51,false),(47,false),(36,false),(23,false)]
def c129 : Clause := [(27,true),(36,true),(47,true),(57,true)]
def c130 : Clause := [(57,false),(47,false),(36,false),(27,false)]
def c131 : Clause := [(10,true),(21,true),(48,true),(57,true)]
def c132 : Clause := [(57,false),(48,false),(21,false),(10,false)]
def c133 : Clause := [(30,true),(35,true),(48,true),(57,true)]
def c135 : Clause := [(11,true),(20,true),(48,true)]
def c136 : Clause := [(48,false),(20,false),(11,false)]
def c137 : Clause := [(24,true),(37,true),(48,true),(52,true)]
def c138 : Clause := [(52,false),(48,false),(37,false),(24,false)]
def c140 : Clause := [(52,false),(47,false),(36,false),(24,false)]
def c141 : Clause := [(2,true),(21,true),(35,true)]
def c142 : Clause := [(35,false),(21,false),(2,false)]
def c143 : Clause := [(7,true),(21,true),(48,true),(53,true)]
def c144 : Clause := [(53,false),(48,false),(21,false),(7,false)]
def c145 : Clause := [(8,true),(21,true),(48,true),(54,true)]
def c147 : Clause := [(15,true),(21,true),(53,true)]
def c148 : Clause := [(53,false),(21,false),(15,false)]
def c149 : Clause := [(7,true),(21,true),(39,true),(57,true)]
def c150 : Clause := [(57,false),(39,false),(21,false),(7,false)]
def c153 : Clause := [(23,true),(24,true),(51,true),(52,true)]
def c154 : Clause := [(52,false),(51,false),(24,false),(23,false)]
def c155 : Clause := [(26,true),(34,true),(48,true)]
def c156 : Clause := [(48,false),(34,false),(26,false)]
def c157 : Clause := [(1,true),(13,true),(30,true),(56,true)]
def c158 : Clause := [(56,false),(30,false),(13,false),(1,false)]
def c159 : Clause := [(13,true),(21,true),(45,true),(56,true)]
def c160 : Clause := [(56,false),(45,false),(21,false),(13,false)]
def c161 : Clause := [(4,true),(9,true),(30,true),(55,true)]
def c162 : Clause := [(55,false),(30,false),(9,false),(4,false)]
def c163 : Clause := [(1,true),(9,true),(30,true),(59,true)]
def c164 : Clause := [(59,false),(30,false),(9,false),(1,false)]
def c165 : Clause := [(3,true),(5,true),(27,true),(49,true)]
def c166 : Clause := [(49,false),(27,false),(5,false),(3,false)]
def c167 : Clause := [(24,true),(27,true),(52,true),(57,true)]
def c168 : Clause := [(57,false),(52,false),(27,false),(24,false)]
def c169 : Clause := [(2,true),(10,true),(29,true),(59,true)]
def c170 : Clause := [(59,false),(29,false),(10,false),(2,false)]
def c171 : Clause := [(26,true),(29,true),(55,true)]
def c172 : Clause := [(55,false),(29,false),(26,false)]
def c173 : Clause := [(34,true),(36,true),(55,true)]
def c174 : Clause := [(55,false),(36,false),(34,false)]
def c175 : Clause := [(44,true),(48,true),(55,true)]
def c176 : Clause := [(55,false),(48,false),(44,false)]
def c177 : Clause := [(29,true),(30,true),(59,true)]
def c178 : Clause := [(59,false),(30,false),(29,false)]
def c180 : Clause := [(50,false),(38,false),(21,false),(13,false)]
def c181 : Clause := [(1,true),(16,true),(31,true),(53,true)]
def c182 : Clause := [(53,false),(31,false),(16,false),(1,false)]
def c183 : Clause := [(2,true),(21,true),(31,true),(53,true)]
def c185 : Clause := [(23,true),(32,true),(39,true),(52,true)]
def c186 : Clause := [(52,false),(39,false),(32,false),(23,false)]
def c187 : Clause := [(29,true),(32,true),(40,true),(59,true)]
def c188 : Clause := [(59,false),(40,false),(32,false),(29,false)]
def c189 : Clause := [(23,true),(33,true),(39,true),(53,true)]
def c190 : Clause := [(53,false),(39,false),(33,false),(23,false)]
def c191 : Clause := [(24,true),(34,true),(40,true),(56,true)]
def c192 : Clause := [(56,false),(40,false),(34,false),(24,false)]
def c193 : Clause := [(29,true),(34,true),(44,true)]
def c194 : Clause := [(44,false),(34,false),(29,false)]
def c195 : Clause := [(30,true),(34,true),(45,true)]
def c196 : Clause := [(45,false),(34,false),(30,false)]
def c197 : Clause := [(29,true),(36,true),(48,true)]
def c198 : Clause := [(48,false),(36,false),(29,false)]
def c199 : Clause := [(9,true),(21,true),(48,true),(55,true)]
def c200 : Clause := [(55,false),(48,false),(21,false),(9,false)]
def c201 : Clause := [(30,true),(36,true),(48,true),(59,true)]
def c202 : Clause := [(59,false),(48,false),(36,false),(30,false)]
def c203 : Clause := [(1,true),(21,true),(37,true),(56,true)]
def c204 : Clause := [(56,false),(37,false),(21,false),(1,false)]
def c205 : Clause := [(26,true),(37,true),(48,true),(56,true)]
def c206 : Clause := [(56,false),(48,false),(37,false),(26,false)]
def c207 : Clause := [(29,true),(37,true),(47,true)]
def c208 : Clause := [(47,false),(37,false),(29,false)]
def c209 : Clause := [(34,true),(37,true),(56,true)]
def c210 : Clause := [(56,false),(37,false),(34,false)]
def c211 : Clause := [(24,true),(32,true),(38,true),(50,true)]
def c213 : Clause := [(22,true),(32,true),(39,true),(49,true)]
def c214 : Clause := [(49,false),(39,false),(32,false),(22,false)]
def c215 : Clause := [(24,true),(32,true),(39,true),(51,true)]
def c216 : Clause := [(51,false),(39,false),(32,false),(24,false)]
def c217 : Clause := [(25,true),(32,true),(39,true),(54,true)]
def c218 : Clause := [(54,false),(39,false),(32,false),(25,false)]
def c221 : Clause := [(13,true),(15,true),(40,true),(58,true)]
def c222 : Clause := [(58,false),(40,false),(15,false),(13,false)]
def c223 : Clause := [(11,true),(21,true),(40,true),(53,true)]
def c224 : Clause := [(53,false),(40,false),(21,false),(11,false)]
def c225 : Clause := [(10,true),(16,true),(44,true),(59,true)]
def c226 : Clause := [(59,false),(44,false),(16,false),(10,false)]
def c227 : Clause := [(30,true),(34,true),(44,true),(59,true)]
def c228 : Clause := [(59,false),(44,false),(34,false),(30,false)]
def c229 : Clause := [(29,true),(34,true),(45,true),(59,true)]
def c230 : Clause := [(59,false),(45,false),(34,false),(29,false)]
def c231 : Clause := [(29,true),(37,true),(44,true),(56,true)]
def c232 : Clause := [(56,false),(44,false),(37,false),(29,false)]
def c233 : Clause := [(29,true),(34,true),(47,true),(56,true)]
def c234 : Clause := [(56,false),(47,false),(34,false),(29,false)]
def c235 : Clause := [(10,true),(19,true),(45,true),(56,true)]
def c237 : Clause := [(26,true),(36,true),(45,true),(59,true)]
def c238 : Clause := [(59,false),(45,false),(36,false),(26,false)]
def c239 : Clause := [(30,true),(37,true),(45,true),(56,true)]
def c240 : Clause := [(56,false),(45,false),(37,false),(30,false)]
def c241 : Clause := [(28,true),(32,true),(46,true),(52,true)]
def c242 : Clause := [(52,false),(46,false),(32,false),(28,false)]
def c243 : Clause := [(10,true),(19,true),(47,true),(59,true)]
def c244 : Clause := [(59,false),(47,false),(19,false),(10,false)]
def c246 : Clause := [(59,false),(47,false),(17,false),(9,false)]
def c248 : Clause := [(56,false),(47,false),(18,false),(12,false)]
def c249 : Clause := [(26,true),(36,true),(47,true),(56,true)]
def c250 : Clause := [(56,false),(47,false),(36,false),(26,false)]
def c251 : Clause := [(30,true),(37,true),(47,true),(59,true)]
def c252 : Clause := [(59,false),(47,false),(37,false),(30,false)]
def c253 : Clause := [(45,true),(47,true),(56,true),(59,true)]
def c254 : Clause := [(59,false),(56,false),(47,false),(45,false)]
def c256 : Clause := [(30,false),(48,false),(53,false),(59,false)]
def c257 : Clause := [(29,true),(32,false),(44,true),(40,true),(56,false),(59,false)]
def c258 : Clause := [(47,false),(29,false),(30,true),(51,false),(59,false)]
def c259 : Clause := [(21,false),(39,true),(48,false),(53,false),(57,false)]
def c260 : Clause := [(9,false),(29,false),(30,true),(54,false),(55,false),(57,false)]
def c261 : Clause := [(48,false),(51,false),(52,false),(53,false),(54,false),(55,false),(56,false),(57,false),(58,false),(59,false)]
def c262 : Clause := [(29,false),(11,true),(15,true),(48,true),(51,false),(55,false),(56,false),(59,false)]
def c263 : Clause := [(21,false),(48,true),(51,false),(52,false),(53,false),(54,false),(55,false),(56,false),(57,false),(59,false)]
def c264 : Clause := [(29,true),(49,false),(21,true),(48,true),(54,false),(55,false),(56,false),(59,false)]
def c265 : Clause := [(29,false),(21,true),(48,true),(54,false),(55,false),(57,false),(59,false)]
def c266 : Clause := [(48,true),(51,false),(59,false),(52,false),(53,false),(54,false),(55,false),(56,false),(57,false)]
def c267 : Clause := [(51,false),(52,false),(59,false),(53,false),(54,false),(55,false),(56,false),(57,false),(58,false)]
def c268 : Clause := [(21,true),(48,true),(51,true),(53,false),(54,false),(55,false),(56,false),(57,false),(59,false)]
def c269 : Clause := [(29,true),(9,true),(7,false),(48,true),(53,false),(55,false)]
def c270 : Clause := [(48,true),(51,true),(59,false),(53,false),(54,false),(55,false),(56,false),(57,false)]
def c271 : Clause := [(52,false),(53,false),(59,false),(58,false),(54,false),(55,false),(56,false),(57,false)]
def c272 : Clause := [(21,false),(48,false),(52,true),(53,false)]
def c273 : Clause := [(48,false),(53,false),(54,false),(55,false),(56,false),(57,false),(58,false),(59,false)]
def c274 : Clause := [(21,true),(9,false),(48,true),(54,false),(55,false),(57,false),(59,false)]
def c275 : Clause := [(9,false),(48,true),(53,false),(54,false),(55,false),(57,false),(59,false)]
def c276 : Clause := [(21,false),(9,true),(51,false),(40,false),(48,true),(53,false),(55,false),(56,false),(59,false)]
def c277 : Clause := [(53,false),(54,false),(59,false),(58,false),(57,false),(55,false),(56,false)]
def c278 : Clause := [(40,false),(39,true),(37,false),(30,false),(49,true)]
def c279 : Clause := [(21,true),(9,true),(48,true),(53,true),(54,false),(55,false),(56,false),(57,false),(59,false)]
def c280 : Clause := [(29,true),(16,true),(9,true),(48,true),(54,false),(55,false)]
def c281 : Clause := [(52,false),(51,false),(7,false),(29,false),(48,true),(55,false),(56,false),(59,false)]
def c282 : Clause := [(9,true),(48,true),(59,false),(53,true),(54,false),(55,false),(56,false),(57,false)]
def c283 : Clause := [(29,false),(9,false),(54,false),(55,false),(57,false),(59,false)]
def c284 : Clause := [(9,false),(48,true),(59,false),(54,false),(55,false),(57,false)]
def c285 : Clause := [(48,true),(53,true),(59,false),(57,false),(54,false),(55,false),(56,false)]
def c286 : Clause := [(9,false),(48,false),(53,true),(54,false),(55,false),(57,false),(59,false)]
def c287 : Clause := [(29,true),(9,true),(44,true)]
def c288 : Clause := [(53,true),(54,false),(59,false),(57,false),(56,false),(55,false)]
def c289 : Clause := [(54,false),(55,false),(59,false),(58,false),(57,false),(56,false)]
def c290 : Clause := [(9,true),(44,true),(48,false),(54,true),(57,false),(59,false)]
def c291 : Clause := [(29,false),(10,true),(9,false),(54,true),(59,false)]
def c292 : Clause := [(48,false),(53,true),(54,true),(55,false),(57,false),(59,false)]
def c293 : Clause := [(9,false),(48,true),(54,true),(55,false),(57,false),(59,false)]
def c294 : Clause := [(29,true),(9,true),(48,true),(54,true),(55,false),(57,false)]
def c295 : Clause := [(48,true),(54,true),(59,false),(55,false),(57,false)]
def c296 : Clause := [(54,true),(55,false),(59,false),(57,false)]
def c297 : Clause := [(55,false),(56,false),(59,false),(58,false),(57,false)]
def c298 : Clause := [(29,true),(48,false),(55,true),(56,false)]
def c299 : Clause := [(9,false),(29,false),(54,true),(59,false)]
def c300 : Clause := [(48,false),(54,true),(55,true),(56,false),(57,false),(59,false)]
def c301 : Clause := [(29,false),(48,true),(55,true),(59,false)]
def c302 : Clause := [(9,true),(29,true),(48,true),(55,true),(56,false)]
def c303 : Clause := [(48,true),(55,true),(56,false),(59,false)]
def c304 : Clause := [(9,false),(54,false),(29,false),(59,false)]
def c305 : Clause := [(56,false),(57,false),(59,false),(58,false)]
def c306 : Clause := [(29,false),(48,false),(55,true),(56,true),(59,false)]
def c307 : Clause := [(48,false),(55,true),(59,false),(56,true)]
def c308 : Clause := [(9,true),(34,false),(29,true),(48,true),(55,true)]
def c309 : Clause := [(54,false),(27,true),(9,false),(30,true),(56,true),(59,false)]
def c310 : Clause := [(16,false),(34,false),(30,true),(44,false),(59,false)]
def c311 : Clause := [(30,true),(55,true),(56,true),(59,false)]
def c312 : Clause := [(55,true),(56,true),(59,false)]
def c313 : Clause := [(30,false),(48,true),(56,true),(59,false)]
def c314 : Clause := [(34,true),(30,true),(48,true),(55,false),(59,false)]
def c315 : Clause := [(48,true),(56,true),(59,false)]
def c316 : Clause := [(29,false),(34,false),(30,true),(56,true),(59,false)]
def c317 : Clause := [(34,false),(30,true),(56,true),(57,false),(59,false)]
def c318 : Clause := [(34,true),(48,false),(55,false),(56,true)]
def c319 : Clause := [(57,false),(58,false),(59,false)]
def c320 : Clause := [(56,true),(34,false),(30,false),(59,false)]
def c321 : Clause := [(4,true),(47,false),(56,false),(45,true),(29,true),(30,false),(57,true)]
def c322 : Clause := [(34,false),(30,false),(57,true),(59,false)]
def c323 : Clause := [(55,true),(56,false),(29,true),(59,false)]
def c324 : Clause := [(1,false),(56,false),(30,false),(57,true),(59,false)]
def c325 : Clause := [(1,true),(34,true),(29,true)]
def c326 : Clause := [(30,false),(57,true),(59,false)]
def c327 : Clause := [(15,false),(10,false),(21,true),(48,false),(57,true)]
def c328 : Clause := [(10,false),(1,false),(56,true),(57,true),(59,false)]
def c329 : Clause := [(1,false),(56,true),(57,true),(59,false)]
def c330 : Clause := [(10,true),(1,true),(13,false),(56,true),(30,true)]
def c331 : Clause := [(56,true),(57,true),(59,false)]
def c332 : Clause := [(2,false),(1,true),(10,false),(56,false),(59,false)]
def c333 : Clause := [(34,false),(29,false),(54,false),(56,false),(30,true),(57,true)]
def c334 : Clause := [(1,true),(10,false),(57,true),(59,false)]
def c335 : Clause := [(34,true),(2,true),(27,true)]
def c336 : Clause := [(2,true),(10,false),(57,true),(59,false)]
def c337 : Clause := [(34,false),(2,false),(1,false)]
def c338 : Clause := [(10,false),(57,true),(59,false)]
def c339 : Clause := [(29,true),(48,false),(34,true),(56,false),(59,false)]
def c340 : Clause := [(1,false),(57,true),(59,false)]
def c341 : Clause := [(40,true),(37,true),(45,false),(56,false),(30,true)]
def c342 : Clause := [(34,true),(57,true),(59,false)]
def c343 : Clause := [(52,true),(57,true),(59,false)]
def c344 : Clause := [(57,true),(59,false)]
def c345 : Clause := [(39,false),(47,true),(24,false),(36,true),(32,false),(52,false)]
def c346 : Clause := [(10,true),(39,true),(30,true)]
def c347 : Clause := [(48,false),(37,true),(34,false),(32,false),(52,false),(59,false)]
def c348 : Clause := [(56,false),(34,false),(32,false),(52,false),(59,false)]
def c349 : Clause := [(34,false),(32,false),(52,false),(59,false)]
def c350 : Clause := [(56,true),(55,false),(34,true),(59,false)]
def c351 : Clause := [(48,false),(32,false),(52,false),(59,false)]
def c352 : Clause := [(32,false),(52,false),(59,false)]
def c353 : Clause := [(48,true),(56,false),(52,false),(59,false)]
def c354 : Clause := [(56,false),(34,true),(52,false),(59,false)]
def c355 : Clause := [(34,true),(52,false),(59,false)]
def c356 : Clause := [(56,true),(34,false),(59,false)]
def c357 : Clause := [(52,false),(59,false)]
def c358 : Clause := [(30,false),(34,false),(56,false),(59,false)]
def c359 : Clause := [(55,false),(48,false),(34,false),(56,false),(59,false)]
def c360 : Clause := [(48,false),(34,false),(56,false),(59,false)]
def c361 : Clause := [(34,false),(56,false),(59,false)]
def c362 : Clause := [(48,true),(56,false),(59,false)]
def c363 : Clause := [(56,false),(59,false)]
def c364 : Clause := [(56,true),(59,false)]
def c365 : Clause := [(59,false)]
def c366 : Clause := [(57,false),(36,false),(47,false),(26,false),(37,false),(34,true)]
def c367 : Clause := [(54,false),(1,false),(29,true)]
def c368 : Clause := [(10,true),(54,true),(57,true),(44,false),(48,true)]
def c369 : Clause := [(55,false),(34,true),(56,true)]
def c370 : Clause := [(7,true),(48,true),(21,true),(10,false),(57,true)]
def c371 : Clause := [(52,true),(39,true),(48,true),(47,false),(30,false),(36,false),(37,false)]
def c372 : Clause := [(48,true),(21,true),(10,false),(57,true),(47,false),(26,false),(1,false),(30,false),(36,false),(37,false)]
def c373 : Clause := [(10,false),(47,false),(26,false),(29,true),(36,false),(37,false),(34,true)]
def c374 : Clause := [(31,false),(2,false),(10,true),(30,false)]
def c375 : Clause := [(52,false),(48,false),(34,true),(56,true)]
def c376 : Clause := [(15,true),(52,true),(21,true),(48,false),(26,false),(1,false)]
def c377 : Clause := [(29,true),(34,true),(56,true)]
def c379 : Clause := [(9,false),(44,false),(29,false),(34,true)]
def c380 : Clause := [(10,true),(21,false),(9,true),(47,true),(37,false),(34,true)]
def c381 : Clause := [(54,false),(10,false),(21,false),(9,true),(34,true)]
def c382 : Clause := [(53,true),(30,true),(48,true),(29,false)]
def c383 : Clause := [(53,false),(1,false),(21,false),(26,false),(48,true)]
def c384 : Clause := [(40,false),(30,false),(47,true),(37,false)]
def c385 : Clause := [(15,true),(40,true),(48,true)]
def c386 : Clause := [(34,true),(56,true)]
def c387 : Clause := [(29,false),(48,true),(34,false)]
def c389 : Clause := [(2,false),(37,false),(30,false),(56,true)]
def c390 : Clause := [(15,false),(1,false),(10,false),(37,false),(47,false),(48,true),(34,false)]
def c391 : Clause := [(37,false),(48,true),(56,true)]
def c392 : Clause := [(52,false),(37,true),(26,false),(47,false),(36,false),(34,false)]
def c393 : Clause := [(48,true),(56,true)]
def c394 : Clause := [(29,true),(56,true)]
def c395 : Clause := [(21,true),(56,true)]
def c397 : Clause := [(49,true),(56,true)]
def c398 : Clause := [(22,true),(56,true)]
def c399 : Clause := [(32,true),(56,true)]
def c400 : Clause := [(56,true)]
def c401 : Clause := [(48,false),(30,true),(39,true)]
def c402 : Clause := [(30,true),(39,true)]
def c403 : Clause := [(29,false),(36,false),(48,true),(40,true),(39,true)]
def c404 : Clause := [(37,true),(29,true),(36,false),(52,false),(40,true)]
def c405 : Clause := [(36,false),(48,true),(40,true),(39,true)]
def c406 : Clause := [(36,true),(48,true)]
def c407 : Clause := [(48,true),(40,true),(39,true)]
def c408 : Clause := [(34,true),(29,false),(36,true),(52,true),(40,true)]
def c409 : Clause := [(34,false),(36,true),(48,false),(30,false)]
def c410 : Clause := [(36,true),(52,true),(48,false),(40,true),(30,false)]
def c411 : Clause := [(36,false),(48,false)]
def c412 : Clause := [(52,true),(48,false),(30,false),(40,true)]
def c413 : Clause := [(32,false),(39,true)]
def c414 : Clause := [(54,true),(1,false),(9,true),(21,false),(34,true)]
def c415 : Clause := [(54,false),(9,true),(21,false),(44,true),(34,true)]
def c416 : Clause := [(9,true),(21,false),(34,true),(44,true)]
def c417 : Clause := [(21,false),(34,true),(48,false)]
def c418 : Clause := [(48,false),(39,true)]
def c419 : Clause := [(1,false),(34,true),(9,true),(21,false)]
def c420 : Clause := [(54,false),(34,true),(39,true)]
def c421 : Clause := [(34,true),(39,true)]
def c422 : Clause := [(39,true)]
def c423 : Clause := [(30,true),(34,false)]
def c430 : Clause := [(48,false),(34,false)]
def c431 : Clause := [(29,true),(34,false)]
def c432 : Clause := [(34,false)]
def c433 : Clause := [(2,false),(30,false),(55,true),(9,true),(48,true)]
def c434 : Clause := [(29,false),(44,false),(36,false)]
def c435 : Clause := [(29,true),(47,true)]
def c436 : Clause := [(36,false)]
def c437 : Clause := [(48,true)]
def c438 : Clause := [(55,true)]
def c439 : Clause := [(21,false)]
def c440 : Clause := [(44,false)]
def c441 : Clause := [(1,true)]
def c442 : Clause := [(29,true)]
def c444 : Clause := [(9,true)]
def c446 : Clause := []

def root (i : Nat) : Clause := (if i < 127 then (if i < 60 then (if i < 29 then (if i < 15 then (if i < 8 then (if i < 4 then (if i < 2 then c1 else (if i < 3 then c2 else c3)) else (if i < 6 then (if i < 5 then c4 else c5) else (if i < 7 then c6 else c7))) else (if i < 11 then (if i < 9 then c8 else (if i < 10 then c9 else c10)) else (if i < 13 then (if i < 12 then c11 else c12) else (if i < 14 then c13 else c14)))) else (if i < 22 then (if i < 18 then (if i < 16 then c15 else (if i < 17 then c16 else c17)) else (if i < 20 then (if i < 19 then c18 else c19) else (if i < 21 then c20 else c21))) else (if i < 25 then (if i < 23 then c22 else (if i < 24 then c23 else c24)) else (if i < 27 then (if i < 26 then c25 else c26) else (if i < 28 then c27 else c28))))) else (if i < 44 then (if i < 37 then (if i < 32 then (if i < 30 then c29 else (if i < 31 then c30 else c31)) else (if i < 35 then (if i < 34 then c32 else c34) else (if i < 36 then c35 else c36))) else (if i < 40 then (if i < 38 then c37 else (if i < 39 then c38 else c39)) else (if i < 42 then (if i < 41 then c40 else c41) else (if i < 43 then c42 else c43)))) else (if i < 51 then (if i < 47 then (if i < 45 then c44 else (if i < 46 then c45 else c46)) else (if i < 49 then (if i < 48 then c47 else c48) else (if i < 50 then c49 else c50))) else (if i < 55 then (if i < 53 then (if i < 52 then c51 else c52) else (if i < 54 then c53 else c54)) else (if i < 57 then (if i < 56 then c55 else c56) else (if i < 59 then c57 else c59)))))) else (if i < 92 then (if i < 76 then (if i < 68 then (if i < 63 then (if i < 61 then c60 else (if i < 62 then c61 else c62)) else (if i < 65 then (if i < 64 then c63 else c64) else (if i < 66 then c65 else c66))) else (if i < 71 then (if i < 69 then c68 else (if i < 70 then c69 else c70)) else (if i < 73 then (if i < 72 then c71 else c72) else (if i < 75 then c73 else c75)))) else (if i < 83 then (if i < 79 then (if i < 77 then c76 else (if i < 78 then c77 else c78)) else (if i < 81 then (if i < 80 then c79 else c80) else (if i < 82 then c81 else c82))) else (if i < 88 then (if i < 86 then (if i < 85 then c83 else c85) else (if i < 87 then c86 else c87)) else (if i < 90 then (if i < 89 then c88 else c89) else (if i < 91 then c90 else c91))))) else (if i < 106 then (if i < 99 then (if i < 95 then (if i < 93 then c92 else (if i < 94 then c93 else c94)) else (if i < 97 then (if i < 96 then c95 else c96) else (if i < 98 then c97 else c98))) else (if i < 102 then (if i < 100 then c99 else (if i < 101 then c100 else c101)) else (if i < 104 then (if i < 103 then c102 else c103) else (if i < 105 then c104 else c105)))) else (if i < 114 then (if i < 109 then (if i < 107 then c106 else (if i < 108 then c107 else c108)) else (if i < 111 then (if i < 110 then c109 else c110) else (if i < 112 then c111 else c112))) else (if i < 123 then (if i < 117 then (if i < 115 then c114 else c115) else (if i < 121 then c117 else c121)) else (if i < 125 then (if i < 124 then c123 else c124) else (if i < 126 then c125 else c126))))))) else (if i < 191 then (if i < 160 then (if i < 143 then (if i < 135 then (if i < 130 then (if i < 128 then c127 else (if i < 129 then c128 else c129)) else (if i < 132 then (if i < 131 then c130 else c131) else (if i < 133 then c132 else c133))) else (if i < 138 then (if i < 136 then c135 else (if i < 137 then c136 else c137)) else (if i < 141 then (if i < 140 then c138 else c140) else (if i < 142 then c141 else c142)))) else (if i < 153 then (if i < 147 then (if i < 144 then c143 else (if i < 145 then c144 else c145)) else (if i < 149 then (if i < 148 then c147 else c148) else (if i < 150 then c149 else c150))) else (if i < 156 then (if i < 154 then c153 else (if i < 155 then c154 else c155)) else (if i < 158 then (if i < 157 then c156 else c157) else (if i < 159 then c158 else c159))))) else (if i < 174 then (if i < 167 then (if i < 163 then (if i < 161 then c160 else (if i < 162 then c161 else c162)) else (if i < 165 then (if i < 164 then c163 else c164) else (if i < 166 then c165 else c166))) else (if i < 170 then (if i < 168 then c167 else (if i < 169 then c168 else c169)) else (if i < 172 then (if i < 171 then c170 else c171) else (if i < 173 then c172 else c173)))) else (if i < 182 then (if i < 177 then (if i < 175 then c174 else (if i < 176 then c175 else c176)) else (if i < 180 then (if i < 178 then c177 else c178) else (if i < 181 then c180 else c181))) else (if i < 187 then (if i < 185 then (if i < 183 then c182 else c183) else (if i < 186 then c185 else c186)) else (if i < 189 then (if i < 188 then c187 else c188) else (if i < 190 then c189 else c190)))))) else (if i < 223 then (if i < 205 then (if i < 198 then (if i < 194 then (if i < 192 then c191 else (if i < 193 then c192 else c193)) else (if i < 196 then (if i < 195 then c194 else c195) else (if i < 197 then c196 else c197))) else (if i < 201 then (if i < 199 then c198 else (if i < 200 then c199 else c200)) else (if i < 203 then (if i < 202 then c201 else c202) else (if i < 204 then c203 else c204)))) else (if i < 213 then (if i < 208 then (if i < 206 then c205 else (if i < 207 then c206 else c207)) else (if i < 210 then (if i < 209 then c208 else c209) else (if i < 211 then c210 else c211))) else (if i < 217 then (if i < 215 then (if i < 214 then c213 else c214) else (if i < 216 then c215 else c216)) else (if i < 221 then (if i < 218 then c217 else c218) else (if i < 222 then c221 else c222))))) else (if i < 238 then (if i < 230 then (if i < 226 then (if i < 224 then c223 else (if i < 225 then c224 else c225)) else (if i < 228 then (if i < 227 then c226 else c227) else (if i < 229 then c228 else c229))) else (if i < 233 then (if i < 231 then c230 else (if i < 232 then c231 else c232)) else (if i < 235 then (if i < 234 then c233 else c234) else (if i < 237 then c235 else c237)))) else (if i < 246 then (if i < 241 then (if i < 239 then c238 else (if i < 240 then c239 else c240)) else (if i < 243 then (if i < 242 then c241 else c242) else (if i < 244 then c243 else c244))) else (if i < 251 then (if i < 249 then (if i < 248 then c246 else c248) else (if i < 250 then c249 else c250)) else (if i < 253 then (if i < 252 then c251 else c252) else (if i < 254 then c253 else c254))))))))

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
theorem t59 : Sat v c59 := h 59
theorem t60 : Sat v c60 := h 60
theorem t61 : Sat v c61 := h 61
theorem t62 : Sat v c62 := h 62
theorem t63 : Sat v c63 := h 63
theorem t64 : Sat v c64 := h 64
theorem t65 : Sat v c65 := h 65
theorem t66 : Sat v c66 := h 66
theorem t68 : Sat v c68 := h 68
theorem t69 : Sat v c69 := h 69
theorem t70 : Sat v c70 := h 70
theorem t71 : Sat v c71 := h 71
theorem t72 : Sat v c72 := h 72
theorem t73 : Sat v c73 := h 73
theorem t75 : Sat v c75 := h 75
theorem t76 : Sat v c76 := h 76
theorem t77 : Sat v c77 := h 77
theorem t78 : Sat v c78 := h 78
theorem t79 : Sat v c79 := h 79
theorem t80 : Sat v c80 := h 80
theorem t81 : Sat v c81 := h 81
theorem t82 : Sat v c82 := h 82
theorem t83 : Sat v c83 := h 83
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
theorem t114 : Sat v c114 := h 114
theorem t115 : Sat v c115 := h 115
theorem t117 : Sat v c117 := h 117
theorem t121 : Sat v c121 := h 121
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
theorem t135 : Sat v c135 := h 135
theorem t136 : Sat v c136 := h 136
theorem t137 : Sat v c137 := h 137
theorem t138 : Sat v c138 := h 138
theorem t140 : Sat v c140 := h 140
theorem t141 : Sat v c141 := h 141
theorem t142 : Sat v c142 := h 142
theorem t143 : Sat v c143 := h 143
theorem t144 : Sat v c144 := h 144
theorem t145 : Sat v c145 := h 145
theorem t147 : Sat v c147 := h 147
theorem t148 : Sat v c148 := h 148
theorem t149 : Sat v c149 := h 149
theorem t150 : Sat v c150 := h 150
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
theorem t180 : Sat v c180 := h 180
theorem t181 : Sat v c181 := h 181
theorem t182 : Sat v c182 := h 182
theorem t183 : Sat v c183 := h 183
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
theorem t209 : Sat v c209 := h 209
theorem t210 : Sat v c210 := h 210
theorem t211 : Sat v c211 := h 211
theorem t213 : Sat v c213 := h 213
theorem t214 : Sat v c214 := h 214
theorem t215 : Sat v c215 := h 215
theorem t216 : Sat v c216 := h 216
theorem t217 : Sat v c217 := h 217
theorem t218 : Sat v c218 := h 218
theorem t221 : Sat v c221 := h 221
theorem t222 : Sat v c222 := h 222
theorem t223 : Sat v c223 := h 223
theorem t224 : Sat v c224 := h 224
theorem t225 : Sat v c225 := h 225
theorem t226 : Sat v c226 := h 226
theorem t227 : Sat v c227 := h 227
theorem t228 : Sat v c228 := h 228
theorem t229 : Sat v c229 := h 229
theorem t230 : Sat v c230 := h 230
theorem t231 : Sat v c231 := h 231
theorem t232 : Sat v c232 := h 232
theorem t233 : Sat v c233 := h 233
theorem t234 : Sat v c234 := h 234
theorem t235 : Sat v c235 := h 235
theorem t237 : Sat v c237 := h 237
theorem t238 : Sat v c238 := h 238
theorem t239 : Sat v c239 := h 239
theorem t240 : Sat v c240 := h 240
theorem t241 : Sat v c241 := h 241
theorem t242 : Sat v c242 := h 242
theorem t243 : Sat v c243 := h 243
theorem t244 : Sat v c244 := h 244
theorem t246 : Sat v c246 := h 246
theorem t248 : Sat v c248 := h 248
theorem t249 : Sat v c249 := h 249
theorem t250 : Sat v c250 := h 250
theorem t251 : Sat v c251 := h 251
theorem t252 : Sat v c252 := h 252
theorem t253 : Sat v c253 := h 253
theorem t254 : Sat v c254 := h 254
theorem t256 : Sat v c256 := rupSound (a:=c256) (hs:=[c18,c178,c38,c105]) (by decide +kernel) (parents_cons (t18 v h) (parents_cons (t178 v h) (parents_cons (t38 v h) (parents_cons (t105 v h) (parents_nil v)))))
theorem t257 : Sat v c257 := rupSound (a:=c257) (hs:=[c193,c210,c71,c207,c28]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t210 v h) (parents_cons (t71 v h) (parents_cons (t207 v h) (parents_cons (t28 v h) (parents_nil v))))))
theorem t258 : Sat v c258 := rupSound (a:=c258) (hs:=[c62,c26,c101]) (by decide +kernel) (parents_cons (t62 v h) (parents_cons (t26 v h) (parents_cons (t101 v h) (parents_nil v))))
theorem t259 : Sat v c259 := rupSound (a:=c259) (hs:=[c148,c132,c99]) (by decide +kernel) (parents_cons (t148 v h) (parents_cons (t132 v h) (parents_cons (t99 v h) (parents_nil v))))
theorem t260 : Sat v c260 := rupSound (a:=c260) (hs:=[c54,c64,c55]) (by decide +kernel) (parents_cons (t54 v h) (parents_cons (t64 v h) (parents_cons (t55 v h) (parents_nil v))))
theorem t261 : Sat v c261 := rupSound (a:=c261) (hs:=[c82,c14,c176,c256,c97,c257,c260,c51,c259,c216,c218,c71,c210,c75,c123,c242]) (by decide +kernel) (parents_cons (t82 v h) (parents_cons (t14 v h) (parents_cons (t176 v h) (parents_cons (t256 v h) (parents_cons (t97 v h) (parents_cons (t257 v h) (parents_cons (t260 v h) (parents_cons (t51 v h) (parents_cons (t259 v h) (parents_cons (t216 v h) (parents_cons (t218 v h) (parents_cons (t71 v h) (parents_cons (t210 v h) (parents_cons (t75 v h) (parents_cons (t123 v h) (parents_cons (t242 v h) (parents_nil v)))))))))))))))))
theorem t262 : Sat v c262 := rupSound (a:=c262) (hs:=[c103,c178,c172,c258,c155,c23,c192,c22,c69]) (by decide +kernel) (parents_cons (t103 v h) (parents_cons (t178 v h) (parents_cons (t172 v h) (parents_cons (t258 v h) (parents_cons (t155 v h) (parents_cons (t23 v h) (parents_cons (t192 v h) (parents_cons (t22 v h) (parents_cons (t69 v h) (parents_nil v))))))))))
theorem t263 : Sat v c263 := rupSound (a:=c263) (hs:=[c148,c29,c78,c150,c99,c66,c262,c197,c49,c174,c32,c155]) (by decide +kernel) (parents_cons (t148 v h) (parents_cons (t29 v h) (parents_cons (t78 v h) (parents_cons (t150 v h) (parents_cons (t99 v h) (parents_cons (t66 v h) (parents_cons (t262 v h) (parents_cons (t197 v h) (parents_cons (t49 v h) (parents_cons (t174 v h) (parents_cons (t32 v h) (parents_cons (t155 v h) (parents_nil v)))))))))))))
theorem t264 : Sat v c264 := rupSound (a:=c264) (hs:=[c197,c174,c155,c1,c238,c4,c195,c107,c158,c48,c15,c85,c87,c166]) (by decide +kernel) (parents_cons (t197 v h) (parents_cons (t174 v h) (parents_cons (t155 v h) (parents_cons (t1 v h) (parents_cons (t238 v h) (parents_cons (t4 v h) (parents_cons (t195 v h) (parents_cons (t107 v h) (parents_cons (t158 v h) (parents_cons (t48 v h) (parents_cons (t15 v h) (parents_cons (t85 v h) (parents_cons (t87 v h) (parents_cons (t166 v h) (parents_nil v)))))))))))))))
theorem t265 : Sat v c265 := rupSound (a:=c265) (hs:=[c178,c172,c260,c155,c51,c194]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t172 v h) (parents_cons (t260 v h) (parents_cons (t155 v h) (parents_cons (t51 v h) (parents_cons (t194 v h) (parents_nil v)))))))
theorem t266 : Sat v c266 := rupSound (a:=c266) (hs:=[c263,c265,c197,c264,c12,c174,c155,c1,c238,c250,c4,c195,c207,c158,c60,c213,c85,c90,c10,c168,c211]) (by decide +kernel) (parents_cons (t263 v h) (parents_cons (t265 v h) (parents_cons (t197 v h) (parents_cons (t264 v h) (parents_cons (t12 v h) (parents_cons (t174 v h) (parents_cons (t155 v h) (parents_cons (t1 v h) (parents_cons (t238 v h) (parents_cons (t250 v h) (parents_cons (t4 v h) (parents_cons (t195 v h) (parents_cons (t207 v h) (parents_cons (t158 v h) (parents_cons (t60 v h) (parents_cons (t213 v h) (parents_cons (t85 v h) (parents_cons (t90 v h) (parents_cons (t10 v h) (parents_cons (t168 v h) (parents_cons (t211 v h) (parents_nil v))))))))))))))))))))))
theorem t267 : Sat v c267 := rupSound (a:=c267) (hs:=[c261,c266]) (by decide +kernel) (parents_cons (t261 v h) (parents_cons (t266 v h) (parents_nil v)))
theorem t268 : Sat v c268 := rupSound (a:=c268) (hs:=[c265,c197,c174,c155,c1,c250,c4,c25,c107,c182]) (by decide +kernel) (parents_cons (t265 v h) (parents_cons (t197 v h) (parents_cons (t174 v h) (parents_cons (t155 v h) (parents_cons (t1 v h) (parents_cons (t250 v h) (parents_cons (t4 v h) (parents_cons (t25 v h) (parents_cons (t107 v h) (parents_cons (t182 v h) (parents_nil v)))))))))))
theorem t269 : Sat v c269 := rupSound (a:=c269) (hs:=[c197,c49,c174,c32,c155]) (by decide +kernel) (parents_cons (t197 v h) (parents_cons (t49 v h) (parents_cons (t174 v h) (parents_cons (t32 v h) (parents_cons (t155 v h) (parents_nil v))))))
theorem t270 : Sat v c270 := rupSound (a:=c270) (hs:=[c268,c148,c29,c150,c99,c66,c269,c178,c172,c59,c155,c210]) (by decide +kernel) (parents_cons (t268 v h) (parents_cons (t148 v h) (parents_cons (t29 v h) (parents_cons (t150 v h) (parents_cons (t99 v h) (parents_cons (t66 v h) (parents_cons (t269 v h) (parents_cons (t178 v h) (parents_cons (t172 v h) (parents_cons (t59 v h) (parents_cons (t155 v h) (parents_cons (t210 v h) (parents_nil v)))))))))))))
theorem t271 : Sat v c271 := rupSound (a:=c271) (hs:=[c267,c270,c82,c176,c256,c97,c12,c257,c260,c51,c259,c186,c127,c254,c234,c195]) (by decide +kernel) (parents_cons (t267 v h) (parents_cons (t270 v h) (parents_cons (t82 v h) (parents_cons (t176 v h) (parents_cons (t256 v h) (parents_cons (t97 v h) (parents_cons (t12 v h) (parents_cons (t257 v h) (parents_cons (t260 v h) (parents_cons (t51 v h) (parents_cons (t259 v h) (parents_cons (t186 v h) (parents_cons (t127 v h) (parents_cons (t254 v h) (parents_cons (t234 v h) (parents_cons (t195 v h) (parents_nil v)))))))))))))))))
theorem t272 : Sat v c272 := rupSound (a:=c272) (hs:=[c148,c144,c79,c77,c136]) (by decide +kernel) (parents_cons (t148 v h) (parents_cons (t144 v h) (parents_cons (t79 v h) (parents_cons (t77 v h) (parents_cons (t136 v h) (parents_nil v))))))
theorem t273 : Sat v c273 := rupSound (a:=c273) (hs:=[c271,c176,c256,c272,c51,c64,c260,c55,c193,c4,c156,c210,c207,c254,c246,c115,c117,c257,c222,c79,c99,c136,c218,c73]) (by decide +kernel) (parents_cons (t271 v h) (parents_cons (t176 v h) (parents_cons (t256 v h) (parents_cons (t272 v h) (parents_cons (t51 v h) (parents_cons (t64 v h) (parents_cons (t260 v h) (parents_cons (t55 v h) (parents_cons (t193 v h) (parents_cons (t4 v h) (parents_cons (t156 v h) (parents_cons (t210 v h) (parents_cons (t207 v h) (parents_cons (t254 v h) (parents_cons (t246 v h) (parents_cons (t115 v h) (parents_cons (t117 v h) (parents_cons (t257 v h) (parents_cons (t222 v h) (parents_cons (t79 v h) (parents_cons (t99 v h) (parents_cons (t136 v h) (parents_cons (t218 v h) (parents_cons (t73 v h) (parents_nil v)))))))))))))))))))))))))
theorem t274 : Sat v c274 := rupSound (a:=c274) (hs:=[c265,c197,c174,c155,c1,c238,c164,c195]) (by decide +kernel) (parents_cons (t265 v h) (parents_cons (t197 v h) (parents_cons (t174 v h) (parents_cons (t155 v h) (parents_cons (t1 v h) (parents_cons (t238 v h) (parents_cons (t164 v h) (parents_cons (t195 v h) (parents_nil v)))))))))
theorem t275 : Sat v c275 := rupSound (a:=c275) (hs:=[c64,c274,c148,c29,c99,c150]) (by decide +kernel) (parents_cons (t64 v h) (parents_cons (t274 v h) (parents_cons (t148 v h) (parents_cons (t29 v h) (parents_cons (t99 v h) (parents_cons (t150 v h) (parents_nil v)))))))
theorem t276 : Sat v c276 := rupSound (a:=c276) (hs:=[c148,c224,c29,c262,c269]) (by decide +kernel) (parents_cons (t148 v h) (parents_cons (t224 v h) (parents_cons (t29 v h) (parents_cons (t262 v h) (parents_cons (t269 v h) (parents_nil v))))))
theorem t277 : Sat v c277 := rupSound (a:=c277) (hs:=[c271,c273,c81,c270,c275,c276,c265,c269,c77,c29,c104]) (by decide +kernel) (parents_cons (t271 v h) (parents_cons (t273 v h) (parents_cons (t81 v h) (parents_cons (t270 v h) (parents_cons (t275 v h) (parents_cons (t276 v h) (parents_cons (t265 v h) (parents_cons (t269 v h) (parents_cons (t77 v h) (parents_cons (t29 v h) (parents_cons (t104 v h) (parents_nil v))))))))))))
theorem t278 : Sat v c278 := rupSound (a:=c278) (hs:=[c98,c72,c213,c90,c10,c211]) (by decide +kernel) (parents_cons (t98 v h) (parents_cons (t72 v h) (parents_cons (t213 v h) (parents_cons (t90 v h) (parents_cons (t10 v h) (parents_cons (t211 v h) (parents_nil v)))))))
theorem t279 : Sat v c279 := rupSound (a:=c279) (hs:=[c143,c265,c197,c264,c49,c174,c4,c155,c183,c238,c250,c195,c207,c102,c278,c81,c223,c78]) (by decide +kernel) (parents_cons (t143 v h) (parents_cons (t265 v h) (parents_cons (t197 v h) (parents_cons (t264 v h) (parents_cons (t49 v h) (parents_cons (t174 v h) (parents_cons (t4 v h) (parents_cons (t155 v h) (parents_cons (t183 v h) (parents_cons (t238 v h) (parents_cons (t250 v h) (parents_cons (t195 v h) (parents_cons (t207 v h) (parents_cons (t102 v h) (parents_cons (t278 v h) (parents_cons (t81 v h) (parents_cons (t223 v h) (parents_cons (t78 v h) (parents_nil v)))))))))))))))))))
theorem t280 : Sat v c280 := rupSound (a:=c280) (hs:=[c197,c49,c174,c4,c107]) (by decide +kernel) (parents_cons (t197 v h) (parents_cons (t49 v h) (parents_cons (t174 v h) (parents_cons (t4 v h) (parents_cons (t107 v h) (parents_nil v))))))
theorem t281 : Sat v c281 := rupSound (a:=c281) (hs:=[c78,c135,c262,c80]) (by decide +kernel) (parents_cons (t78 v h) (parents_cons (t135 v h) (parents_cons (t262 v h) (parents_cons (t80 v h) (parents_nil v)))))
theorem t282 : Sat v c282 := rupSound (a:=c282) (hs:=[c279,c6,c280,c178,c172,c155,c210,c2,c31,c150,c59,c281,c81,c35,c188]) (by decide +kernel) (parents_cons (t279 v h) (parents_cons (t6 v h) (parents_cons (t280 v h) (parents_cons (t178 v h) (parents_cons (t172 v h) (parents_cons (t155 v h) (parents_cons (t210 v h) (parents_cons (t2 v h) (parents_cons (t31 v h) (parents_cons (t150 v h) (parents_cons (t59 v h) (parents_cons (t281 v h) (parents_cons (t81 v h) (parents_cons (t35 v h) (parents_cons (t188 v h) (parents_nil v))))))))))))))))
theorem t283 : Sat v c283 := rupSound (a:=c283) (hs:=[c178,c260]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t260 v h) (parents_nil v)))
theorem t284 : Sat v c284 := rupSound (a:=c284) (hs:=[c274,c52,c283,c197,c193,c174]) (by decide +kernel) (parents_cons (t274 v h) (parents_cons (t52 v h) (parents_cons (t283 v h) (parents_cons (t197 v h) (parents_cons (t193 v h) (parents_cons (t174 v h) (parents_nil v)))))))
theorem t285 : Sat v c285 := rupSound (a:=c285) (hs:=[c282,c284]) (by decide +kernel) (parents_cons (t282 v h) (parents_cons (t284 v h) (parents_nil v)))
theorem t286 : Sat v c286 := rupSound (a:=c286) (hs:=[c176,c200,c283,c147,c193,c30,c156,c8,c31,c141,c4]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t200 v h) (parents_cons (t283 v h) (parents_cons (t147 v h) (parents_cons (t193 v h) (parents_cons (t30 v h) (parents_cons (t156 v h) (parents_cons (t8 v h) (parents_cons (t31 v h) (parents_cons (t141 v h) (parents_cons (t4 v h) (parents_nil v))))))))))))
theorem t287 : Sat v c287 := rupSound (a:=c287) (hs:=[c51,c49,c193,c2]) (by decide +kernel) (parents_cons (t51 v h) (parents_cons (t49 v h) (parents_cons (t193 v h) (parents_cons (t2 v h) (parents_nil v)))))
theorem t288 : Sat v c288 := rupSound (a:=c288) (hs:=[c285,c176,c286,c51,c6,c132,c287,c178,c172,c55,c4,c181,c31,c96,c150,c99]) (by decide +kernel) (parents_cons (t285 v h) (parents_cons (t176 v h) (parents_cons (t286 v h) (parents_cons (t51 v h) (parents_cons (t6 v h) (parents_cons (t132 v h) (parents_cons (t287 v h) (parents_cons (t178 v h) (parents_cons (t172 v h) (parents_cons (t55 v h) (parents_cons (t4 v h) (parents_cons (t181 v h) (parents_cons (t31 v h) (parents_cons (t96 v h) (parents_cons (t150 v h) (parents_cons (t99 v h) (parents_nil v)))))))))))))))))
theorem t289 : Sat v c289 := rupSound (a:=c289) (hs:=[c277,c288]) (by decide +kernel) (parents_cons (t277 v h) (parents_cons (t288 v h) (parents_nil v)))
theorem t290 : Sat v c290 := rupSound (a:=c290) (hs:=[c51,c287,c132,c178,c39,c55,c2,c142,c7]) (by decide +kernel) (parents_cons (t51 v h) (parents_cons (t287 v h) (parents_cons (t132 v h) (parents_cons (t178 v h) (parents_cons (t39 v h) (parents_cons (t55 v h) (parents_cons (t2 v h) (parents_cons (t142 v h) (parents_cons (t7 v h) (parents_nil v))))))))))
theorem t291 : Sat v c291 := rupSound (a:=c291) (hs:=[c178,c50,c39]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t50 v h) (parents_cons (t39 v h) (parents_nil v))))
theorem t292 : Sat v c292 := rupSound (a:=c292) (hs:=[c176,c290,c64,c200,c5,c147,c30,c291,c193,c156,c108,c31,c55,c164]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t290 v h) (parents_cons (t64 v h) (parents_cons (t200 v h) (parents_cons (t5 v h) (parents_cons (t147 v h) (parents_cons (t30 v h) (parents_cons (t291 v h) (parents_cons (t193 v h) (parents_cons (t156 v h) (parents_cons (t108 v h) (parents_cons (t31 v h) (parents_cons (t55 v h) (parents_cons (t164 v h) (parents_nil v)))))))))))))))
theorem t293 : Sat v c293 := rupSound (a:=c293) (hs:=[c64,c291,c197,c174,c155,c193,c238,c52,c195,c1,c164]) (by decide +kernel) (parents_cons (t64 v h) (parents_cons (t291 v h) (parents_cons (t197 v h) (parents_cons (t174 v h) (parents_cons (t155 v h) (parents_cons (t193 v h) (parents_cons (t238 v h) (parents_cons (t52 v h) (parents_cons (t195 v h) (parents_cons (t1 v h) (parents_cons (t164 v h) (parents_nil v))))))))))))
theorem t294 : Sat v c294 := rupSound (a:=c294) (hs:=[c197,c53,c174,c20,c7,c83,c142,c68,c145]) (by decide +kernel) (parents_cons (t197 v h) (parents_cons (t53 v h) (parents_cons (t174 v h) (parents_cons (t20 v h) (parents_cons (t7 v h) (parents_cons (t83 v h) (parents_cons (t142 v h) (parents_cons (t68 v h) (parents_cons (t145 v h) (parents_nil v))))))))))
theorem t295 : Sat v c295 := rupSound (a:=c295) (hs:=[c293,c294,c178,c172,c155,c194,c51,c2,c3,c39,c170]) (by decide +kernel) (parents_cons (t293 v h) (parents_cons (t294 v h) (parents_cons (t178 v h) (parents_cons (t172 v h) (parents_cons (t155 v h) (parents_cons (t194 v h) (parents_cons (t51 v h) (parents_cons (t2 v h) (parents_cons (t3 v h) (parents_cons (t39 v h) (parents_cons (t170 v h) (parents_nil v))))))))))))
theorem t296 : Sat v c296 := rupSound (a:=c296) (hs:=[c295,c176,c292,c290,c256,c64,c200,c291,c55,c5,c193,c108]) (by decide +kernel) (parents_cons (t295 v h) (parents_cons (t176 v h) (parents_cons (t292 v h) (parents_cons (t290 v h) (parents_cons (t256 v h) (parents_cons (t64 v h) (parents_cons (t200 v h) (parents_cons (t291 v h) (parents_cons (t55 v h) (parents_cons (t5 v h) (parents_cons (t193 v h) (parents_cons (t108 v h) (parents_nil v)))))))))))))
theorem t297 : Sat v c297 := rupSound (a:=c297) (hs:=[c289,c296]) (by decide +kernel) (parents_cons (t289 v h) (parents_cons (t296 v h) (parents_nil v)))
theorem t298 : Sat v c298 := rupSound (a:=c298) (hs:=[c171,c156,c206,c173,c207,c250]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t156 v h) (parents_cons (t206 v h) (parents_cons (t173 v h) (parents_cons (t207 v h) (parents_cons (t250 v h) (parents_nil v)))))))
theorem t299 : Sat v c299 := rupSound (a:=c299) (hs:=[c50,c291,c3,c170]) (by decide +kernel) (parents_cons (t50 v h) (parents_cons (t291 v h) (parents_cons (t3 v h) (parents_cons (t170 v h) (parents_nil v)))))
theorem t300 : Sat v c300 := rupSound (a:=c300) (hs:=[c298,c198,c173,c299,c194,c290]) (by decide +kernel) (parents_cons (t298 v h) (parents_cons (t198 v h) (parents_cons (t173 v h) (parents_cons (t299 v h) (parents_cons (t194 v h) (parents_cons (t290 v h) (parents_nil v)))))))
theorem t301 : Sat v c301 := rupSound (a:=c301) (hs:=[c175,c178,c194,c155,c173,c195,c238]) (by decide +kernel) (parents_cons (t175 v h) (parents_cons (t178 v h) (parents_cons (t194 v h) (parents_cons (t155 v h) (parents_cons (t173 v h) (parents_cons (t195 v h) (parents_cons (t238 v h) (parents_nil v))))))))
theorem t302 : Sat v c302 := rupSound (a:=c302) (hs:=[c171,c197,c250,c207,c199,c49,c204]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t197 v h) (parents_cons (t250 v h) (parents_cons (t207 v h) (parents_cons (t199 v h) (parents_cons (t49 v h) (parents_cons (t204 v h) (parents_nil v))))))))
theorem t303 : Sat v c303 := rupSound (a:=c303) (hs:=[c175,c301,c171,c197,c238,c250,c207,c210,c195,c302,c52,c164,c1]) (by decide +kernel) (parents_cons (t175 v h) (parents_cons (t301 v h) (parents_cons (t171 v h) (parents_cons (t197 v h) (parents_cons (t238 v h) (parents_cons (t250 v h) (parents_cons (t207 v h) (parents_cons (t210 v h) (parents_cons (t195 v h) (parents_cons (t302 v h) (parents_cons (t52 v h) (parents_cons (t164 v h) (parents_cons (t1 v h) (parents_nil v))))))))))))))
theorem t304 : Sat v c304 := rupSound (a:=c304) (hs:=[c178,c66,c54,c55]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t66 v h) (parents_cons (t54 v h) (parents_cons (t55 v h) (parents_nil v)))))
theorem t305 : Sat v c305 := rupSound (a:=c305) (hs:=[c297,c303,c298,c300,c178,c198,c173,c194,c304,c161,c51,c20,c132,c55]) (by decide +kernel) (parents_cons (t297 v h) (parents_cons (t303 v h) (parents_cons (t298 v h) (parents_cons (t300 v h) (parents_cons (t178 v h) (parents_cons (t198 v h) (parents_cons (t173 v h) (parents_cons (t194 v h) (parents_cons (t304 v h) (parents_cons (t161 v h) (parents_cons (t51 v h) (parents_cons (t20 v h) (parents_cons (t132 v h) (parents_cons (t55 v h) (parents_nil v)))))))))))))))
theorem t306 : Sat v c306 := rupSound (a:=c306) (hs:=[c178,c198,c173,c156,c230,c249,c239,c208]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t198 v h) (parents_cons (t173 v h) (parents_cons (t156 v h) (parents_cons (t230 v h) (parents_cons (t249 v h) (parents_cons (t239 v h) (parents_cons (t208 v h) (parents_nil v)))))))))
theorem t307 : Sat v c307 := rupSound (a:=c307) (hs:=[c306,c171,c156,c173,c202,c238,c195]) (by decide +kernel) (parents_cons (t306 v h) (parents_cons (t171 v h) (parents_cons (t156 v h) (parents_cons (t173 v h) (parents_cons (t202 v h) (parents_cons (t238 v h) (parents_cons (t195 v h) (parents_nil v))))))))
theorem t308 : Sat v c308 := rupSound (a:=c308) (hs:=[c199,c49,c2]) (by decide +kernel) (parents_cons (t199 v h) (parents_cons (t49 v h) (parents_cons (t2 v h) (parents_nil v))))
theorem t309 : Sat v c309 := rupSound (a:=c309) (hs:=[c66,c41,c55,c4]) (by decide +kernel) (parents_cons (t66 v h) (parents_cons (t41 v h) (parents_cons (t55 v h) (parents_cons (t4 v h) (parents_nil v)))))
theorem t310 : Sat v c310 := rupSound (a:=c310) (hs:=[c226,c108,c55]) (by decide +kernel) (parents_cons (t226 v h) (parents_cons (t108 v h) (parents_cons (t55 v h) (parents_nil v))))
theorem t311 : Sat v c311 := rupSound (a:=c311) (hs:=[c307,c301,c171,c197,c238,c175,c195,c308,c52,c159,c310,c5,c8,c309,c141,c86]) (by decide +kernel) (parents_cons (t307 v h) (parents_cons (t301 v h) (parents_cons (t171 v h) (parents_cons (t197 v h) (parents_cons (t238 v h) (parents_cons (t175 v h) (parents_cons (t195 v h) (parents_cons (t308 v h) (parents_cons (t52 v h) (parents_cons (t159 v h) (parents_cons (t310 v h) (parents_cons (t5 v h) (parents_cons (t8 v h) (parents_cons (t309 v h) (parents_cons (t141 v h) (parents_cons (t86 v h) (parents_nil v)))))))))))))))))
theorem t312 : Sat v c312 := rupSound (a:=c312) (hs:=[c307,c175,c301,c311,c228,c209,c233,c252]) (by decide +kernel) (parents_cons (t307 v h) (parents_cons (t175 v h) (parents_cons (t301 v h) (parents_cons (t311 v h) (parents_cons (t228 v h) (parents_cons (t209 v h) (parents_cons (t233 v h) (parents_cons (t252 v h) (parents_nil v)))))))))
theorem t313 : Sat v c313 := rupSound (a:=c313) (hs:=[c312,c178,c197,c174,c209,c233,c252]) (by decide +kernel) (parents_cons (t312 v h) (parents_cons (t178 v h) (parents_cons (t197 v h) (parents_cons (t174 v h) (parents_cons (t209 v h) (parents_cons (t233 v h) (parents_cons (t252 v h) (parents_nil v))))))))
theorem t314 : Sat v c314 := rupSound (a:=c314) (hs:=[c155,c195,c172,c238,c197]) (by decide +kernel) (parents_cons (t155 v h) (parents_cons (t195 v h) (parents_cons (t172 v h) (parents_cons (t238 v h) (parents_cons (t197 v h) (parents_nil v))))))
theorem t315 : Sat v c315 := rupSound (a:=c315) (hs:=[c312,c313,c314,c174,c197,c172,c205,c249,c208]) (by decide +kernel) (parents_cons (t312 v h) (parents_cons (t313 v h) (parents_cons (t314 v h) (parents_cons (t174 v h) (parents_cons (t197 v h) (parents_cons (t172 v h) (parents_cons (t205 v h) (parents_cons (t249 v h) (parents_cons (t208 v h) (parents_nil v))))))))))
theorem t316 : Sat v c316 := rupSound (a:=c316) (hs:=[c312,c174,c315,c156,c249,c230,c208,c239]) (by decide +kernel) (parents_cons (t312 v h) (parents_cons (t174 v h) (parents_cons (t315 v h) (parents_cons (t156 v h) (parents_cons (t249 v h) (parents_cons (t230 v h) (parents_cons (t208 v h) (parents_cons (t239 v h) (parents_nil v)))))))))
theorem t317 : Sat v c317 := rupSound (a:=c317) (hs:=[c312,c315,c176,c296,c156,c174,c249,c316,c287,c64,c309,c246,c55,c117,c86]) (by decide +kernel) (parents_cons (t312 v h) (parents_cons (t315 v h) (parents_cons (t176 v h) (parents_cons (t296 v h) (parents_cons (t156 v h) (parents_cons (t174 v h) (parents_cons (t249 v h) (parents_cons (t316 v h) (parents_cons (t287 v h) (parents_cons (t64 v h) (parents_cons (t309 v h) (parents_cons (t246 v h) (parents_cons (t55 v h) (parents_cons (t117 v h) (parents_cons (t86 v h) (parents_nil v))))))))))))))))
theorem t318 : Sat v c318 := rupSound (a:=c318) (hs:=[c176,c209,c193,c172,c198,c208,c249]) (by decide +kernel) (parents_cons (t176 v h) (parents_cons (t209 v h) (parents_cons (t193 v h) (parents_cons (t172 v h) (parents_cons (t198 v h) (parents_cons (t208 v h) (parents_cons (t249 v h) (parents_nil v))))))))
theorem t319 : Sat v c319 := rupSound (a:=c319) (hs:=[c305,c312,c315,c176,c318,c156,c174,c317,c249,c178,c252,c231]) (by decide +kernel) (parents_cons (t305 v h) (parents_cons (t312 v h) (parents_cons (t315 v h) (parents_cons (t176 v h) (parents_cons (t318 v h) (parents_cons (t156 v h) (parents_cons (t174 v h) (parents_cons (t317 v h) (parents_cons (t249 v h) (parents_cons (t178 v h) (parents_cons (t252 v h) (parents_cons (t231 v h) (parents_nil v)))))))))))))
theorem t320 : Sat v c320 := rupSound (a:=c320) (hs:=[c228,c178,c312,c315,c231,c174,c156,c252,c249]) (by decide +kernel) (parents_cons (t228 v h) (parents_cons (t178 v h) (parents_cons (t312 v h) (parents_cons (t315 v h) (parents_cons (t231 v h) (parents_cons (t174 v h) (parents_cons (t156 v h) (parents_cons (t252 v h) (parents_cons (t249 v h) (parents_nil v))))))))))
theorem t321 : Sat v c321 := rupSound (a:=c321) (hs:=[c19,c83,c56,c248,c121]) (by decide +kernel) (parents_cons (t19 v h) (parents_cons (t83 v h) (parents_cons (t56 v h) (parents_cons (t248 v h) (parents_cons (t121 v h) (parents_nil v))))))
theorem t322 : Sat v c322 := rupSound (a:=c322) (hs:=[c178,c228,c196,c287,c320,c210,c207,c321,c162,c303,c298]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t228 v h) (parents_cons (t196 v h) (parents_cons (t287 v h) (parents_cons (t320 v h) (parents_cons (t210 v h) (parents_cons (t207 v h) (parents_cons (t321 v h) (parents_cons (t162 v h) (parents_cons (t303 v h) (parents_cons (t298 v h) (parents_nil v))))))))))))
theorem t323 : Sat v c323 := rupSound (a:=c323) (hs:=[c303,c298]) (by decide +kernel) (parents_cons (t303 v h) (parents_cons (t298 v h) (parents_nil v)))
theorem t324 : Sat v c324 := rupSound (a:=c324) (hs:=[c178,c322,c193,c323,c176,c197,c155,c250,c207,c204,c131,c40,c226,c5]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t322 v h) (parents_cons (t193 v h) (parents_cons (t323 v h) (parents_cons (t176 v h) (parents_cons (t197 v h) (parents_cons (t155 v h) (parents_cons (t250 v h) (parents_cons (t207 v h) (parents_cons (t204 v h) (parents_cons (t131 v h) (parents_cons (t40 v h) (parents_cons (t226 v h) (parents_cons (t5 v h) (parents_nil v)))))))))))))))
theorem t325 : Sat v c325 := rupSound (a:=c325) (hs:=[c193,c49,c1,c52]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t49 v h) (parents_cons (t1 v h) (parents_cons (t52 v h) (parents_nil v)))))
theorem t326 : Sat v c326 := rupSound (a:=c326) (hs:=[c178,c322,c325,c324,c312,c315,c318]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t322 v h) (parents_cons (t325 v h) (parents_cons (t324 v h) (parents_cons (t312 v h) (parents_cons (t315 v h) (parents_cons (t318 v h) (parents_nil v))))))))
theorem t327 : Sat v c327 := rupSound (a:=c327) (hs:=[c30,c100,c149]) (by decide +kernel) (parents_cons (t30 v h) (parents_cons (t100 v h) (parents_cons (t149 v h) (parents_nil v))))
theorem t328 : Sat v c328 := rupSound (a:=c328) (hs:=[c315,c312,c176,c326,c318,c316,c287,c200,c66,c5,c108,c327,c147,c95,c182]) (by decide +kernel) (parents_cons (t315 v h) (parents_cons (t312 v h) (parents_cons (t176 v h) (parents_cons (t326 v h) (parents_cons (t318 v h) (parents_cons (t316 v h) (parents_cons (t287 v h) (parents_cons (t200 v h) (parents_cons (t66 v h) (parents_cons (t5 v h) (parents_cons (t108 v h) (parents_cons (t327 v h) (parents_cons (t147 v h) (parents_cons (t95 v h) (parents_cons (t182 v h) (parents_nil v))))))))))))))))
theorem t329 : Sat v c329 := rupSound (a:=c329) (hs:=[c315,c312,c176,c326,c318,c316,c287,c200,c328,c55,c4,c108,c5]) (by decide +kernel) (parents_cons (t315 v h) (parents_cons (t312 v h) (parents_cons (t176 v h) (parents_cons (t326 v h) (parents_cons (t318 v h) (parents_cons (t316 v h) (parents_cons (t287 v h) (parents_cons (t200 v h) (parents_cons (t328 v h) (parents_cons (t55 v h) (parents_cons (t4 v h) (parents_cons (t108 v h) (parents_cons (t5 v h) (parents_nil v))))))))))))))
theorem t330 : Sat v c330 := rupSound (a:=c330) (hs:=[c41,c55,c86]) (by decide +kernel) (parents_cons (t41 v h) (parents_cons (t55 v h) (parents_cons (t86 v h) (parents_nil v))))
theorem t331 : Sat v c331 := rupSound (a:=c331) (hs:=[c326,c312,c315,c176,c318,c156,c316,c174,c249,c287,c246,c200,c117,c329,c330,c66,c5,c3,c108]) (by decide +kernel) (parents_cons (t326 v h) (parents_cons (t312 v h) (parents_cons (t315 v h) (parents_cons (t176 v h) (parents_cons (t318 v h) (parents_cons (t156 v h) (parents_cons (t316 v h) (parents_cons (t174 v h) (parents_cons (t249 v h) (parents_cons (t287 v h) (parents_cons (t246 v h) (parents_cons (t200 v h) (parents_cons (t117 v h) (parents_cons (t329 v h) (parents_cons (t330 v h) (parents_cons (t66 v h) (parents_cons (t5 v h) (parents_cons (t3 v h) (parents_cons (t108 v h) (parents_nil v))))))))))))))))))))
theorem t332 : Sat v c332 := rupSound (a:=c332) (hs:=[c170,c323,c49,c325,c66,c174,c108,c197,c5,c200]) (by decide +kernel) (parents_cons (t170 v h) (parents_cons (t323 v h) (parents_cons (t49 v h) (parents_cons (t325 v h) (parents_cons (t66 v h) (parents_cons (t174 v h) (parents_cons (t108 v h) (parents_cons (t197 v h) (parents_cons (t5 v h) (parents_cons (t200 v h) (parents_nil v)))))))))))
theorem t333 : Sat v c333 := rupSound (a:=c333) (hs:=[c210,c8,c234,c133,c156,c198,c45,c129,c112]) (by decide +kernel) (parents_cons (t210 v h) (parents_cons (t8 v h) (parents_cons (t234 v h) (parents_cons (t133 v h) (parents_cons (t156 v h) (parents_cons (t198 v h) (parents_cons (t45 v h) (parents_cons (t129 v h) (parents_cons (t112 v h) (parents_nil v))))))))))
theorem t334 : Sat v c334 := rupSound (a:=c334) (hs:=[c331,c326,c332,c3,c66,c49,c333,c1,c107,c6]) (by decide +kernel) (parents_cons (t331 v h) (parents_cons (t326 v h) (parents_cons (t332 v h) (parents_cons (t3 v h) (parents_cons (t66 v h) (parents_cons (t49 v h) (parents_cons (t333 v h) (parents_cons (t1 v h) (parents_cons (t107 v h) (parents_cons (t6 v h) (parents_nil v)))))))))))
theorem t335 : Sat v c335 := rupSound (a:=c335) (hs:=[c85,c107,c111,c110]) (by decide +kernel) (parents_cons (t85 v h) (parents_cons (t107 v h) (parents_cons (t111 v h) (parents_cons (t110 v h) (parents_nil v)))))
theorem t336 : Sat v c336 := rupSound (a:=c336) (hs:=[c331,c334,c42,c335,c210,c2,c125,c141,c244,c8,c207,c129,c299,c198,c174,c199]) (by decide +kernel) (parents_cons (t331 v h) (parents_cons (t334 v h) (parents_cons (t42 v h) (parents_cons (t335 v h) (parents_cons (t210 v h) (parents_cons (t2 v h) (parents_cons (t125 v h) (parents_cons (t141 v h) (parents_cons (t244 v h) (parents_cons (t8 v h) (parents_cons (t207 v h) (parents_cons (t129 v h) (parents_cons (t299 v h) (parents_cons (t198 v h) (parents_cons (t174 v h) (parents_cons (t199 v h) (parents_nil v)))))))))))))))))
theorem t337 : Sat v c337 := rupSound (a:=c337) (hs:=[c4,c108,c2,c5]) (by decide +kernel) (parents_cons (t4 v h) (parents_cons (t108 v h) (parents_cons (t2 v h) (parents_cons (t5 v h) (parents_nil v)))))
theorem t338 : Sat v c338 := rupSound (a:=c338) (hs:=[c331,c326,c334,c336,c170,c323,c337,c193,c314,c176]) (by decide +kernel) (parents_cons (t331 v h) (parents_cons (t326 v h) (parents_cons (t334 v h) (parents_cons (t336 v h) (parents_cons (t170 v h) (parents_cons (t323 v h) (parents_cons (t337 v h) (parents_cons (t193 v h) (parents_cons (t314 v h) (parents_cons (t176 v h) (parents_nil v)))))))))))
theorem t339 : Sat v c339 := rupSound (a:=c339) (hs:=[c323,c193,c176]) (by decide +kernel) (parents_cons (t323 v h) (parents_cons (t193 v h) (parents_cons (t176 v h) (parents_nil v))))
theorem t340 : Sat v c340 := rupSound (a:=c340) (hs:=[c326,c338,c55,c331,c4,c337,c7,c142,c131,c339,c50,c51,c63,c176]) (by decide +kernel) (parents_cons (t326 v h) (parents_cons (t338 v h) (parents_cons (t55 v h) (parents_cons (t331 v h) (parents_cons (t4 v h) (parents_cons (t337 v h) (parents_cons (t7 v h) (parents_cons (t142 v h) (parents_cons (t131 v h) (parents_cons (t339 v h) (parents_cons (t50 v h) (parents_cons (t51 v h) (parents_cons (t63 v h) (parents_cons (t176 v h) (parents_nil v)))))))))))))))
theorem t341 : Sat v c341 := rupSound (a:=c341) (hs:=[c97,c71,c114]) (by decide +kernel) (parents_cons (t97 v h) (parents_cons (t71 v h) (parents_cons (t114 v h) (parents_nil v))))
theorem t342 : Sat v c342 := rupSound (a:=c342) (hs:=[c338,c326,c340,c39,c55,c331,c195,c325,c1,c254,c304,c6,c142,c160,c63,c133,c109,c172,c198,c129,c44,c341,c82,c272,c93,c31,c30]) (by decide +kernel) (parents_cons (t338 v h) (parents_cons (t326 v h) (parents_cons (t340 v h) (parents_cons (t39 v h) (parents_cons (t55 v h) (parents_cons (t331 v h) (parents_cons (t195 v h) (parents_cons (t325 v h) (parents_cons (t1 v h) (parents_cons (t254 v h) (parents_cons (t304 v h) (parents_cons (t6 v h) (parents_cons (t142 v h) (parents_cons (t160 v h) (parents_cons (t63 v h) (parents_cons (t133 v h) (parents_cons (t109 v h) (parents_cons (t172 v h) (parents_cons (t198 v h) (parents_cons (t129 v h) (parents_cons (t44 v h) (parents_cons (t341 v h) (parents_cons (t82 v h) (parents_cons (t272 v h) (parents_cons (t93 v h) (parents_cons (t31 v h) (parents_cons (t30 v h) (parents_nil v))))))))))))))))))))))))))))
theorem t343 : Sat v c343 := rupSound (a:=c343) (hs:=[c342,c331,c210,c326,c338,c340,c39,c8,c133,c156,c45,c112,c333,c207,c254,c115,c167,c28]) (by decide +kernel) (parents_cons (t342 v h) (parents_cons (t331 v h) (parents_cons (t210 v h) (parents_cons (t326 v h) (parents_cons (t338 v h) (parents_cons (t340 v h) (parents_cons (t39 v h) (parents_cons (t8 v h) (parents_cons (t133 v h) (parents_cons (t156 v h) (parents_cons (t45 v h) (parents_cons (t112 v h) (parents_cons (t333 v h) (parents_cons (t207 v h) (parents_cons (t254 v h) (parents_cons (t115 v h) (parents_cons (t167 v h) (parents_cons (t28 v h) (parents_nil v)))))))))))))))))))
theorem t344 : Sat v c344 := rupSound (a:=c344) (hs:=[c326,c331,c338,c340,c39,c342,c8,c333,c133,c323,c176,c343,c82,c97,c257]) (by decide +kernel) (parents_cons (t326 v h) (parents_cons (t331 v h) (parents_cons (t338 v h) (parents_cons (t340 v h) (parents_cons (t39 v h) (parents_cons (t342 v h) (parents_cons (t8 v h) (parents_cons (t333 v h) (parents_cons (t133 v h) (parents_cons (t323 v h) (parents_cons (t176 v h) (parents_cons (t343 v h) (parents_cons (t82 v h) (parents_cons (t97 v h) (parents_cons (t257 v h) (parents_nil v))))))))))))))))
theorem t345 : Sat v c345 := rupSound (a:=c345) (hs:=[c186,c216,c127]) (by decide +kernel) (parents_cons (t186 v h) (parents_cons (t216 v h) (parents_cons (t127 v h) (parents_nil v))))
theorem t346 : Sat v c346 := rupSound (a:=c346) (hs:=[c101,c55,c99,c96]) (by decide +kernel) (parents_cons (t101 v h) (parents_cons (t55 v h) (parents_cons (t99 v h) (parents_cons (t96 v h) (parents_nil v)))))
theorem t347 : Sat v c347 := rupSound (a:=c347) (hs:=[c12,c344,c82,c36,c71,c28,c207,c194,c345,c346,c132,c170,c141,c51,c8,c299]) (by decide +kernel) (parents_cons (t12 v h) (parents_cons (t344 v h) (parents_cons (t82 v h) (parents_cons (t36 v h) (parents_cons (t71 v h) (parents_cons (t28 v h) (parents_cons (t207 v h) (parents_cons (t194 v h) (parents_cons (t345 v h) (parents_cons (t346 v h) (parents_cons (t132 v h) (parents_cons (t170 v h) (parents_cons (t141 v h) (parents_cons (t51 v h) (parents_cons (t8 v h) (parents_cons (t299 v h) (parents_nil v)))))))))))))))))
theorem t348 : Sat v c348 := rupSound (a:=c348) (hs:=[c344,c210,c347,c303,c296,c288,c270,c266]) (by decide +kernel) (parents_cons (t344 v h) (parents_cons (t210 v h) (parents_cons (t347 v h) (parents_cons (t303 v h) (parents_cons (t296 v h) (parents_cons (t288 v h) (parents_cons (t270 v h) (parents_cons (t266 v h) (parents_nil v)))))))))
theorem t349 : Sat v c349 := rupSound (a:=c349) (hs:=[c344,c348,c320,c317]) (by decide +kernel) (parents_cons (t344 v h) (parents_cons (t348 v h) (parents_cons (t320 v h) (parents_cons (t317 v h) (parents_nil v)))))
theorem t350 : Sat v c350 := rupSound (a:=c350) (hs:=[c315,c318]) (by decide +kernel) (parents_cons (t315 v h) (parents_cons (t318 v h) (parents_nil v)))
theorem t351 : Sat v c351 := rupSound (a:=c351) (hs:=[c344,c12,c349,c173,c296,c350,c288,c319,c339,c82,c36,c176,c304,c195,c51,c160,c148,c221]) (by decide +kernel) (parents_cons (t344 v h) (parents_cons (t12 v h) (parents_cons (t349 v h) (parents_cons (t173 v h) (parents_cons (t296 v h) (parents_cons (t350 v h) (parents_cons (t288 v h) (parents_cons (t319 v h) (parents_cons (t339 v h) (parents_cons (t82 v h) (parents_cons (t36 v h) (parents_cons (t176 v h) (parents_cons (t304 v h) (parents_cons (t195 v h) (parents_cons (t51 v h) (parents_cons (t160 v h) (parents_cons (t148 v h) (parents_cons (t221 v h) (parents_nil v)))))))))))))))))))
theorem t352 : Sat v c352 := rupSound (a:=c352) (hs:=[c344,c12,c349,c173,c296,c350,c288,c351,c270,c266]) (by decide +kernel) (parents_cons (t344 v h) (parents_cons (t12 v h) (parents_cons (t349 v h) (parents_cons (t173 v h) (parents_cons (t296 v h) (parents_cons (t350 v h) (parents_cons (t288 v h) (parents_cons (t351 v h) (parents_cons (t270 v h) (parents_cons (t266 v h) (parents_nil v)))))))))))
theorem t353 : Sat v c353 := rupSound (a:=c353) (hs:=[c344,c303,c296,c288,c270,c266]) (by decide +kernel) (parents_cons (t344 v h) (parents_cons (t303 v h) (parents_cons (t296 v h) (parents_cons (t288 v h) (parents_cons (t270 v h) (parents_cons (t266 v h) (parents_nil v)))))))
theorem t354 : Sat v c354 := rupSound (a:=c354) (hs:=[c352,c353,c339,c82,c178,c97]) (by decide +kernel) (parents_cons (t352 v h) (parents_cons (t353 v h) (parents_cons (t339 v h) (parents_cons (t82 v h) (parents_cons (t178 v h) (parents_cons (t97 v h) (parents_nil v)))))))
theorem t355 : Sat v c355 := rupSound (a:=c355) (hs:=[c354,c312,c315,c318]) (by decide +kernel) (parents_cons (t354 v h) (parents_cons (t312 v h) (parents_cons (t315 v h) (parents_cons (t318 v h) (parents_nil v)))))
theorem t356 : Sat v c356 := rupSound (a:=c356) (hs:=[c344,c320,c317]) (by decide +kernel) (parents_cons (t344 v h) (parents_cons (t320 v h) (parents_cons (t317 v h) (parents_nil v))))
theorem t357 : Sat v c357 := rupSound (a:=c357) (hs:=[c344,c352,c355,c356,c353,c82,c97,c178,c228,c256,c323,c287,c292,c286]) (by decide +kernel) (parents_cons (t344 v h) (parents_cons (t352 v h) (parents_cons (t355 v h) (parents_cons (t356 v h) (parents_cons (t353 v h) (parents_cons (t82 v h) (parents_cons (t97 v h) (parents_cons (t178 v h) (parents_cons (t228 v h) (parents_cons (t256 v h) (parents_cons (t323 v h) (parents_cons (t287 v h) (parents_cons (t292 v h) (parents_cons (t286 v h) (parents_nil v)))))))))))))))
theorem t358 : Sat v c358 := rupSound (a:=c358) (hs:=[c344,c178,c228,c323,c287,c296,c284,c288,c256]) (by decide +kernel) (parents_cons (t344 v h) (parents_cons (t178 v h) (parents_cons (t228 v h) (parents_cons (t323 v h) (parents_cons (t287 v h) (parents_cons (t296 v h) (parents_cons (t284 v h) (parents_cons (t288 v h) (parents_cons (t256 v h) (parents_nil v))))))))))
theorem t359 : Sat v c359 := rupSound (a:=c359) (hs:=[c156,c358,c210,c357,c344,c296,c176,c8,c288,c272,c18,c141,c51,c54,c66,c207,c105,c346,c254,c190,c62,c115,c153,c28]) (by decide +kernel) (parents_cons (t156 v h) (parents_cons (t358 v h) (parents_cons (t210 v h) (parents_cons (t357 v h) (parents_cons (t344 v h) (parents_cons (t296 v h) (parents_cons (t176 v h) (parents_cons (t8 v h) (parents_cons (t288 v h) (parents_cons (t272 v h) (parents_cons (t18 v h) (parents_cons (t141 v h) (parents_cons (t51 v h) (parents_cons (t54 v h) (parents_cons (t66 v h) (parents_cons (t207 v h) (parents_cons (t105 v h) (parents_cons (t346 v h) (parents_cons (t254 v h) (parents_cons (t190 v h) (parents_cons (t62 v h) (parents_cons (t115 v h) (parents_cons (t153 v h) (parents_cons (t28 v h) (parents_nil v)))))))))))))))))))))))))
theorem t360 : Sat v c360 := rupSound (a:=c360) (hs:=[c358,c344,c156,c359,c171,c300,c194,c304,c51,c161,c132,c20,c55]) (by decide +kernel) (parents_cons (t358 v h) (parents_cons (t344 v h) (parents_cons (t156 v h) (parents_cons (t359 v h) (parents_cons (t171 v h) (parents_cons (t300 v h) (parents_cons (t194 v h) (parents_cons (t304 v h) (parents_cons (t51 v h) (parents_cons (t161 v h) (parents_cons (t132 v h) (parents_cons (t20 v h) (parents_cons (t55 v h) (parents_nil v))))))))))))))
theorem t361 : Sat v c361 := rupSound (a:=c361) (hs:=[c357,c210,c360,c81,c137,c192]) (by decide +kernel) (parents_cons (t357 v h) (parents_cons (t210 v h) (parents_cons (t360 v h) (parents_cons (t81 v h) (parents_cons (t137 v h) (parents_cons (t192 v h) (parents_nil v)))))))
theorem t362 : Sat v c362 := rupSound (a:=c362) (hs:=[c361,c357,c344,c303,c155,c81,c296,c172,c284,c288,c269,c29,c77,c104]) (by decide +kernel) (parents_cons (t361 v h) (parents_cons (t357 v h) (parents_cons (t344 v h) (parents_cons (t303 v h) (parents_cons (t155 v h) (parents_cons (t81 v h) (parents_cons (t296 v h) (parents_cons (t172 v h) (parents_cons (t284 v h) (parents_cons (t288 v h) (parents_cons (t269 v h) (parents_cons (t29 v h) (parents_cons (t77 v h) (parents_cons (t104 v h) (parents_nil v)))))))))))))))
theorem t363 : Sat v c363 := rupSound (a:=c363) (hs:=[c357,c344,c361,c362,c339,c178,c198,c173,c296,c176,c260,c288,c51,c272]) (by decide +kernel) (parents_cons (t357 v h) (parents_cons (t344 v h) (parents_cons (t361 v h) (parents_cons (t362 v h) (parents_cons (t339 v h) (parents_cons (t178 v h) (parents_cons (t198 v h) (parents_cons (t173 v h) (parents_cons (t296 v h) (parents_cons (t176 v h) (parents_cons (t260 v h) (parents_cons (t288 v h) (parents_cons (t51 v h) (parents_cons (t272 v h) (parents_nil v)))))))))))))))
theorem t364 : Sat v c364 := rupSound (a:=c364) (hs:=[c312,c356,c350]) (by decide +kernel) (parents_cons (t312 v h) (parents_cons (t356 v h) (parents_cons (t350 v h) (parents_nil v))))
theorem t365 : Sat v c365 := rupSound (a:=c365) (hs:=[c363,c364]) (by decide +kernel) (parents_cons (t363 v h) (parents_cons (t364 v h) (parents_nil v)))
theorem t366 : Sat v c366 := rupSound (a:=c366) (hs:=[c46,c130,c111]) (by decide +kernel) (parents_cons (t46 v h) (parents_cons (t130 v h) (parents_cons (t111 v h) (parents_nil v))))
theorem t367 : Sat v c367 := rupSound (a:=c367) (hs:=[c365,c177,c40,c4,c169]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t177 v h) (parents_cons (t40 v h) (parents_cons (t4 v h) (parents_cons (t169 v h) (parents_nil v))))))
theorem t368 : Sat v c368 := rupSound (a:=c368) (hs:=[c365,c65,c131,c52]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t65 v h) (parents_cons (t131 v h) (parents_cons (t52 v h) (parents_nil v)))))
theorem t369 : Sat v c369 := rupSound (a:=c369) (hs:=[c365,c209,c318,c155,c172,c177,c325,c193,c233,c197,c366,c367,c368,c56,c19,c53,c162]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t209 v h) (parents_cons (t318 v h) (parents_cons (t155 v h) (parents_cons (t172 v h) (parents_cons (t177 v h) (parents_cons (t325 v h) (parents_cons (t193 v h) (parents_cons (t233 v h) (parents_cons (t197 v h) (parents_cons (t366 v h) (parents_cons (t367 v h) (parents_cons (t368 v h) (parents_cons (t56 v h) (parents_cons (t19 v h) (parents_cons (t53 v h) (parents_cons (t162 v h) (parents_nil v))))))))))))))))))
theorem t370 : Sat v c370 := rupSound (a:=c370) (hs:=[c29,c149,c100]) (by decide +kernel) (parents_cons (t29 v h) (parents_cons (t149 v h) (parents_cons (t100 v h) (parents_nil v))))
theorem t371 : Sat v c371 := rupSound (a:=c371) (hs:=[c81,c98,c72,c185,c215,c128]) (by decide +kernel) (parents_cons (t81 v h) (parents_cons (t98 v h) (parents_cons (t72 v h) (parents_cons (t185 v h) (parents_cons (t215 v h) (parents_cons (t128 v h) (parents_nil v)))))))
theorem t372 : Sat v c372 := rupSound (a:=c372) (hs:=[c56,c370,c32,c183,c147,c102,c371,c78,c80,c135]) (by decide +kernel) (parents_cons (t56 v h) (parents_cons (t370 v h) (parents_cons (t32 v h) (parents_cons (t183 v h) (parents_cons (t147 v h) (parents_cons (t102 v h) (parents_cons (t371 v h) (parents_cons (t78 v h) (parents_cons (t80 v h) (parents_cons (t135 v h) (parents_nil v)))))))))))
theorem t373 : Sat v c373 := rupSound (a:=c373) (hs:=[c365,c366,c325,c367,c193,c177,c56,c107,c53,c52,c372,c327,c147,c95,c182]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t366 v h) (parents_cons (t325 v h) (parents_cons (t367 v h) (parents_cons (t193 v h) (parents_cons (t177 v h) (parents_cons (t56 v h) (parents_cons (t107 v h) (parents_cons (t53 v h) (parents_cons (t52 v h) (parents_cons (t372 v h) (parents_cons (t327 v h) (parents_cons (t147 v h) (parents_cons (t95 v h) (parents_cons (t182 v h) (parents_nil v))))))))))))))))
theorem t374 : Sat v c374 := rupSound (a:=c374) (hs:=[c102,c96,c99]) (by decide +kernel) (parents_cons (t102 v h) (parents_cons (t96 v h) (parents_cons (t99 v h) (parents_nil v))))
theorem t375 : Sat v c375 := rupSound (a:=c375) (hs:=[c209,c138,c82,c191]) (by decide +kernel) (parents_cons (t209 v h) (parents_cons (t138 v h) (parents_cons (t82 v h) (parents_cons (t191 v h) (parents_nil v)))))
theorem t376 : Sat v c376 := rupSound (a:=c376) (hs:=[c147,c32,c79,c77,c136]) (by decide +kernel) (parents_cons (t147 v h) (parents_cons (t32 v h) (parents_cons (t79 v h) (parents_cons (t77 v h) (parents_cons (t136 v h) (parents_nil v))))))
theorem t377 : Sat v c377 := rupSound (a:=c377) (hs:=[c365,c369,c173,c209,c325,c193,c171,c233,c367,c366,c373,c65,c368,c52,c375,c376,c30,c24,c77,c21,c104,c70,c191]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t369 v h) (parents_cons (t173 v h) (parents_cons (t209 v h) (parents_cons (t325 v h) (parents_cons (t193 v h) (parents_cons (t171 v h) (parents_cons (t233 v h) (parents_cons (t367 v h) (parents_cons (t366 v h) (parents_cons (t373 v h) (parents_cons (t65 v h) (parents_cons (t368 v h) (parents_cons (t52 v h) (parents_cons (t375 v h) (parents_cons (t376 v h) (parents_cons (t30 v h) (parents_cons (t24 v h) (parents_cons (t77 v h) (parents_cons (t21 v h) (parents_cons (t104 v h) (parents_cons (t70 v h) (parents_cons (t191 v h) (parents_nil v))))))))))))))))))))))))
theorem t379 : Sat v c379 := rupSound (a:=c379) (hs:=[c50,c52,c1]) (by decide +kernel) (parents_cons (t50 v h) (parents_cons (t52 v h) (parents_cons (t1 v h) (parents_nil v))))
theorem t380 : Sat v c380 := rupSound (a:=c380) (hs:=[c365,c243,c126,c107,c65,c6]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t243 v h) (parents_cons (t126 v h) (parents_cons (t107 v h) (parents_cons (t65 v h) (parents_cons (t6 v h) (parents_nil v)))))))
theorem t381 : Sat v c381 := rupSound (a:=c381) (hs:=[c365,c6,c107,c56,c4,c163]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t6 v h) (parents_cons (t107 v h) (parents_cons (t56 v h) (parents_cons (t4 v h) (parents_cons (t163 v h) (parents_nil v)))))))
theorem t382 : Sat v c382 := rupSound (a:=c382) (hs:=[c365,c37,c17,c106]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t37 v h) (parents_cons (t17 v h) (parents_cons (t106 v h) (parents_nil v)))))
theorem t383 : Sat v c383 := rupSound (a:=c383) (hs:=[c32,c148,c29]) (by decide +kernel) (parents_cons (t32 v h) (parents_cons (t148 v h) (parents_cons (t29 v h) (parents_nil v))))
theorem t384 : Sat v c384 := rupSound (a:=c384) (hs:=[c365,c98,c72,c27]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t98 v h) (parents_cons (t72 v h) (parents_cons (t27 v h) (parents_nil v)))))
theorem t385 : Sat v c385 := rupSound (a:=c385) (hs:=[c81,c29,c103,c78]) (by decide +kernel) (parents_cons (t81 v h) (parents_cons (t29 v h) (parents_cons (t103 v h) (parents_cons (t78 v h) (parents_nil v)))))
theorem t386 : Sat v c386 := rupSound (a:=c386) (hs:=[c365,c209,c369,c173,c377,c198,c208,c155,c175,c379,c199,c380,c381,c7,c142,c3,c383,c17,c382,c106,c384,c81,c191,c385,c100,c61,c189,c154]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t209 v h) (parents_cons (t369 v h) (parents_cons (t173 v h) (parents_cons (t377 v h) (parents_cons (t198 v h) (parents_cons (t208 v h) (parents_cons (t155 v h) (parents_cons (t175 v h) (parents_cons (t379 v h) (parents_cons (t199 v h) (parents_cons (t380 v h) (parents_cons (t381 v h) (parents_cons (t7 v h) (parents_cons (t142 v h) (parents_cons (t3 v h) (parents_cons (t383 v h) (parents_cons (t17 v h) (parents_cons (t382 v h) (parents_cons (t106 v h) (parents_cons (t384 v h) (parents_cons (t81 v h) (parents_cons (t191 v h) (parents_cons (t385 v h) (parents_cons (t100 v h) (parents_cons (t61 v h) (parents_cons (t189 v h) (parents_cons (t154 v h) (parents_nil v)))))))))))))))))))))))))))))
theorem t387 : Sat v c387 := rupSound (a:=c387) (hs:=[c365,c194,c175,c174,c172,c201,c237,c196]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t194 v h) (parents_cons (t175 v h) (parents_cons (t174 v h) (parents_cons (t172 v h) (parents_cons (t201 v h) (parents_cons (t237 v h) (parents_cons (t196 v h) (parents_nil v)))))))))
theorem t389 : Sat v c389 := rupSound (a:=c389) (hs:=[c386,c196,c56,c126,c235]) (by decide +kernel) (parents_cons (t386 v h) (parents_cons (t196 v h) (parents_cons (t56 v h) (parents_cons (t126 v h) (parents_cons (t235 v h) (parents_nil v))))))
theorem t390 : Sat v c390 := rupSound (a:=c390) (hs:=[c365,c387,c197,c174,c175,c308,c52,c171,c177,c100,c94,c371,c143,c92,c78,c223]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t387 v h) (parents_cons (t197 v h) (parents_cons (t174 v h) (parents_cons (t175 v h) (parents_cons (t308 v h) (parents_cons (t52 v h) (parents_cons (t171 v h) (parents_cons (t177 v h) (parents_cons (t100 v h) (parents_cons (t94 v h) (parents_cons (t371 v h) (parents_cons (t143 v h) (parents_cons (t92 v h) (parents_cons (t78 v h) (parents_cons (t223 v h) (parents_nil v)))))))))))))))))
theorem t391 : Sat v c391 := rupSound (a:=c391) (hs:=[c365,c386,c387,c197,c174,c175,c308,c52,c171,c177,c196,c253,c389,c169,c141,c8,c3,c390,c29,c147,c32]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t386 v h) (parents_cons (t387 v h) (parents_cons (t197 v h) (parents_cons (t174 v h) (parents_cons (t175 v h) (parents_cons (t308 v h) (parents_cons (t52 v h) (parents_cons (t171 v h) (parents_cons (t177 v h) (parents_cons (t196 v h) (parents_cons (t253 v h) (parents_cons (t389 v h) (parents_cons (t169 v h) (parents_cons (t141 v h) (parents_cons (t8 v h) (parents_cons (t3 v h) (parents_cons (t390 v h) (parents_cons (t29 v h) (parents_cons (t147 v h) (parents_cons (t32 v h) (parents_nil v))))))))))))))))))))))
theorem t392 : Sat v c392 := rupSound (a:=c392) (hs:=[c140,c92,c71]) (by decide +kernel) (parents_cons (t140 v h) (parents_cons (t92 v h) (parents_cons (t71 v h) (parents_nil v))))
theorem t393 : Sat v c393 := rupSound (a:=c393) (hs:=[c365,c386,c387,c177,c197,c196,c174,c253,c308,c175,c171,c52,c159,c391,c203,c337,c367,c169,c5,c110,c43,c130,c370,c32,c183,c147,c102,c392,c81,c98,c222,c217,c13,c76,c124,c241]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t386 v h) (parents_cons (t387 v h) (parents_cons (t177 v h) (parents_cons (t197 v h) (parents_cons (t196 v h) (parents_cons (t174 v h) (parents_cons (t253 v h) (parents_cons (t308 v h) (parents_cons (t175 v h) (parents_cons (t171 v h) (parents_cons (t52 v h) (parents_cons (t159 v h) (parents_cons (t391 v h) (parents_cons (t203 v h) (parents_cons (t337 v h) (parents_cons (t367 v h) (parents_cons (t169 v h) (parents_cons (t5 v h) (parents_cons (t110 v h) (parents_cons (t43 v h) (parents_cons (t130 v h) (parents_cons (t370 v h) (parents_cons (t32 v h) (parents_cons (t183 v h) (parents_cons (t147 v h) (parents_cons (t102 v h) (parents_cons (t392 v h) (parents_cons (t81 v h) (parents_cons (t98 v h) (parents_cons (t222 v h) (parents_cons (t217 v h) (parents_cons (t13 v h) (parents_cons (t76 v h) (parents_cons (t124 v h) (parents_cons (t241 v h) (parents_nil v)))))))))))))))))))))))))))))))))))))
theorem t394 : Sat v c394 := rupSound (a:=c394) (hs:=[c365,c386,c393,c156,c177,c171,c196,c174,c237]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t386 v h) (parents_cons (t393 v h) (parents_cons (t156 v h) (parents_cons (t177 v h) (parents_cons (t171 v h) (parents_cons (t196 v h) (parents_cons (t174 v h) (parents_cons (t237 v h) (parents_nil v))))))))))
theorem t395 : Sat v c395 := rupSound (a:=c395) (hs:=[c394,c386,c393,c156,c198,c249,c208,c194,c51,c203,c50]) (by decide +kernel) (parents_cons (t394 v h) (parents_cons (t386 v h) (parents_cons (t393 v h) (parents_cons (t156 v h) (parents_cons (t198 v h) (parents_cons (t249 v h) (parents_cons (t208 v h) (parents_cons (t194 v h) (parents_cons (t51 v h) (parents_cons (t203 v h) (parents_cons (t50 v h) (parents_nil v))))))))))))
theorem t397 : Sat v c397 := rupSound (a:=c397) (hs:=[c365,c386,c393,c156,c394,c198,c237,c196,c395,c2,c157,c249,c208,c330,c132,c45,c110,c112,c163,c200,c16,c47,c165,c88]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t386 v h) (parents_cons (t393 v h) (parents_cons (t156 v h) (parents_cons (t394 v h) (parents_cons (t198 v h) (parents_cons (t237 v h) (parents_cons (t196 v h) (parents_cons (t395 v h) (parents_cons (t2 v h) (parents_cons (t157 v h) (parents_cons (t249 v h) (parents_cons (t208 v h) (parents_cons (t330 v h) (parents_cons (t132 v h) (parents_cons (t45 v h) (parents_cons (t110 v h) (parents_cons (t112 v h) (parents_cons (t163 v h) (parents_cons (t200 v h) (parents_cons (t16 v h) (parents_cons (t47 v h) (parents_cons (t165 v h) (parents_cons (t88 v h) (parents_nil v)))))))))))))))))))))))))
theorem t398 : Sat v c398 := rupSound (a:=c398) (hs:=[c365,c386,c393,c156,c394,c198,c237,c196,c395,c2,c157,c249,c208,c9,c89,c180]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t386 v h) (parents_cons (t393 v h) (parents_cons (t156 v h) (parents_cons (t394 v h) (parents_cons (t198 v h) (parents_cons (t237 v h) (parents_cons (t196 v h) (parents_cons (t395 v h) (parents_cons (t2 v h) (parents_cons (t157 v h) (parents_cons (t249 v h) (parents_cons (t208 v h) (parents_cons (t9 v h) (parents_cons (t89 v h) (parents_cons (t180 v h) (parents_nil v)))))))))))))))))
theorem t399 : Sat v c399 := rupSound (a:=c399) (hs:=[c365,c386,c393,c156,c394,c198,c237,c196,c11,c97,c82]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t386 v h) (parents_cons (t393 v h) (parents_cons (t156 v h) (parents_cons (t394 v h) (parents_cons (t198 v h) (parents_cons (t237 v h) (parents_cons (t196 v h) (parents_cons (t11 v h) (parents_cons (t97 v h) (parents_cons (t82 v h) (parents_nil v))))))))))))
theorem t400 : Sat v c400 := rupSound (a:=c400) (hs:=[c365,c386,c393,c156,c394,c198,c237,c249,c196,c208,c397,c398,c399,c214,c59,c101,c26]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t386 v h) (parents_cons (t393 v h) (parents_cons (t156 v h) (parents_cons (t394 v h) (parents_cons (t198 v h) (parents_cons (t237 v h) (parents_cons (t249 v h) (parents_cons (t196 v h) (parents_cons (t208 v h) (parents_cons (t397 v h) (parents_cons (t398 v h) (parents_cons (t399 v h) (parents_cons (t214 v h) (parents_cons (t59 v h) (parents_cons (t101 v h) (parents_cons (t26 v h) (parents_nil v))))))))))))))))))
theorem t401 : Sat v c401 := rupSound (a:=c401) (hs:=[c365,c101,c177,c198,c34,c57]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t101 v h) (parents_cons (t177 v h) (parents_cons (t198 v h) (parents_cons (t34 v h) (parents_cons (t57 v h) (parents_nil v)))))))
theorem t402 : Sat v c402 := rupSound (a:=c402) (hs:=[c400,c365,c177,c401,c387,c201,c227,c155,c250,c232,c251]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t365 v h) (parents_cons (t177 v h) (parents_cons (t401 v h) (parents_cons (t387 v h) (parents_cons (t201 v h) (parents_cons (t227 v h) (parents_cons (t155 v h) (parents_cons (t250 v h) (parents_cons (t232 v h) (parents_cons (t251 v h) (parents_nil v))))))))))))
theorem t403 : Sat v c403 := rupSound (a:=c403) (hs:=[c400,c365,c385,c81,c387,c155,c172,c250,c175,c61,c232,c379,c71,c199,c154,c148,c189,c17,c106]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t365 v h) (parents_cons (t385 v h) (parents_cons (t81 v h) (parents_cons (t387 v h) (parents_cons (t155 v h) (parents_cons (t172 v h) (parents_cons (t250 v h) (parents_cons (t175 v h) (parents_cons (t61 v h) (parents_cons (t232 v h) (parents_cons (t379 v h) (parents_cons (t71 v h) (parents_cons (t199 v h) (parents_cons (t154 v h) (parents_cons (t148 v h) (parents_cons (t189 v h) (parents_cons (t17 v h) (parents_cons (t106 v h) (parents_nil v))))))))))))))))))))
theorem t404 : Sat v c404 := rupSound (a:=c404) (hs:=[c207,c71,c140]) (by decide +kernel) (parents_cons (t207 v h) (parents_cons (t71 v h) (parents_cons (t140 v h) (parents_nil v))))
theorem t405 : Sat v c405 := rupSound (a:=c405) (hs:=[c400,c365,c81,c402,c403,c404,c210,c240,c229]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t365 v h) (parents_cons (t81 v h) (parents_cons (t402 v h) (parents_cons (t403 v h) (parents_cons (t404 v h) (parents_cons (t210 v h) (parents_cons (t240 v h) (parents_cons (t229 v h) (parents_nil v))))))))))
theorem t406 : Sat v c406 := rupSound (a:=c406) (hs:=[c197,c387,c173,c155,c172]) (by decide +kernel) (parents_cons (t197 v h) (parents_cons (t387 v h) (parents_cons (t173 v h) (parents_cons (t155 v h) (parents_cons (t172 v h) (parents_nil v))))))
theorem t407 : Sat v c407 := rupSound (a:=c407) (hs:=[c405,c406]) (by decide +kernel) (parents_cons (t405 v h) (parents_cons (t406 v h) (parents_nil v)))
theorem t408 : Sat v c408 := rupSound (a:=c408) (hs:=[c173,c91,c172]) (by decide +kernel) (parents_cons (t173 v h) (parents_cons (t91 v h) (parents_cons (t172 v h) (parents_nil v))))
theorem t409 : Sat v c409 := rupSound (a:=c409) (hs:=[c365,c156,c196,c237]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t156 v h) (parents_cons (t196 v h) (parents_cons (t237 v h) (parents_nil v)))))
theorem t410 : Sat v c410 := rupSound (a:=c410) (hs:=[c409,c173,c408,c176,c193]) (by decide +kernel) (parents_cons (t409 v h) (parents_cons (t173 v h) (parents_cons (t408 v h) (parents_cons (t176 v h) (parents_cons (t193 v h) (parents_nil v))))))
theorem t411 : Sat v c411 := rupSound (a:=c411) (hs:=[c400,c198,c298,c174,c176,c193]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t198 v h) (parents_cons (t298 v h) (parents_cons (t174 v h) (parents_cons (t176 v h) (parents_cons (t193 v h) (parents_nil v)))))))
theorem t412 : Sat v c412 := rupSound (a:=c412) (hs:=[c410,c411]) (by decide +kernel) (parents_cons (t410 v h) (parents_cons (t411 v h) (parents_nil v)))
theorem t413 : Sat v c413 := rupSound (a:=c413) (hs:=[c402,c98,c407,c36,c412]) (by decide +kernel) (parents_cons (t402 v h) (parents_cons (t98 v h) (parents_cons (t407 v h) (parents_cons (t36 v h) (parents_cons (t412 v h) (parents_nil v))))))
theorem t414 : Sat v c414 := rupSound (a:=c414) (hs:=[c365,c400,c7,c65,c142,c42,c335]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t400 v h) (parents_cons (t7 v h) (parents_cons (t65 v h) (parents_cons (t142 v h) (parents_cons (t42 v h) (parents_cons (t335 v h) (parents_nil v))))))))
theorem t415 : Sat v c415 := rupSound (a:=c415) (hs:=[c365,c6,c381,c225]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t6 v h) (parents_cons (t381 v h) (parents_cons (t225 v h) (parents_nil v)))))
theorem t416 : Sat v c416 := rupSound (a:=c416) (hs:=[c415,c7,c414,c142,c3]) (by decide +kernel) (parents_cons (t415 v h) (parents_cons (t7 v h) (parents_cons (t414 v h) (parents_cons (t142 v h) (parents_cons (t3 v h) (parents_nil v))))))
theorem t417 : Sat v c417 := rupSound (a:=c417) (hs:=[c411,c173,c176,c200,c416]) (by decide +kernel) (parents_cons (t411 v h) (parents_cons (t173 v h) (parents_cons (t176 v h) (parents_cons (t200 v h) (parents_cons (t416 v h) (parents_nil v))))))
theorem t418 : Sat v c418 := rupSound (a:=c418) (hs:=[c365,c413,c402,c411,c409,c11,c173,c82,c176,c187,c417,c1,c51,c50]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t413 v h) (parents_cons (t402 v h) (parents_cons (t411 v h) (parents_cons (t409 v h) (parents_cons (t11 v h) (parents_cons (t173 v h) (parents_cons (t82 v h) (parents_cons (t176 v h) (parents_cons (t187 v h) (parents_cons (t417 v h) (parents_cons (t1 v h) (parents_cons (t51 v h) (parents_cons (t50 v h) (parents_nil v)))))))))))))))
theorem t419 : Sat v c419 := rupSound (a:=c419) (hs:=[c414,c6,c4,c107]) (by decide +kernel) (parents_cons (t414 v h) (parents_cons (t6 v h) (parents_cons (t4 v h) (parents_cons (t107 v h) (parents_nil v)))))
theorem t420 : Sat v c420 := rupSound (a:=c420) (hs:=[c400,c418,c155,c406,c250,c407,c402,c384,c207,c172,c175,c379,c199,c419,c6,c381,c107,c99,c374,c148,c181]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t418 v h) (parents_cons (t155 v h) (parents_cons (t406 v h) (parents_cons (t250 v h) (parents_cons (t407 v h) (parents_cons (t402 v h) (parents_cons (t384 v h) (parents_cons (t207 v h) (parents_cons (t172 v h) (parents_cons (t175 v h) (parents_cons (t379 v h) (parents_cons (t199 v h) (parents_cons (t419 v h) (parents_cons (t6 v h) (parents_cons (t381 v h) (parents_cons (t107 v h) (parents_cons (t99 v h) (parents_cons (t374 v h) (parents_cons (t148 v h) (parents_cons (t181 v h) (parents_nil v))))))))))))))))))))))
theorem t421 : Sat v c421 := rupSound (a:=c421) (hs:=[c400,c418,c406,c407,c402,c155,c250,c384,c207,c172,c175,c379,c199,c419,c420,c7,c3,c142]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t418 v h) (parents_cons (t406 v h) (parents_cons (t407 v h) (parents_cons (t402 v h) (parents_cons (t155 v h) (parents_cons (t250 v h) (parents_cons (t384 v h) (parents_cons (t207 v h) (parents_cons (t172 v h) (parents_cons (t175 v h) (parents_cons (t379 v h) (parents_cons (t199 v h) (parents_cons (t419 v h) (parents_cons (t420 v h) (parents_cons (t7 v h) (parents_cons (t3 v h) (parents_cons (t142 v h) (parents_nil v)))))))))))))))))))
theorem t422 : Sat v c422 := rupSound (a:=c422) (hs:=[c400,c418,c406,c421,c210,c387,c174,c207,c171,c250]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t418 v h) (parents_cons (t406 v h) (parents_cons (t421 v h) (parents_cons (t210 v h) (parents_cons (t387 v h) (parents_cons (t174 v h) (parents_cons (t207 v h) (parents_cons (t171 v h) (parents_cons (t250 v h) (parents_nil v)))))))))))
theorem t423 : Sat v c423 := rupSound (a:=c423) (hs:=[c365,c400,c210,c177,c251,c234]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t400 v h) (parents_cons (t210 v h) (parents_cons (t177 v h) (parents_cons (t251 v h) (parents_cons (t234 v h) (parents_nil v)))))))
theorem t430 : Sat v c430 := rupSound (a:=c430) (hs:=[c423,c411,c409]) (by decide +kernel) (parents_cons (t423 v h) (parents_cons (t411 v h) (parents_cons (t409 v h) (parents_nil v))))
theorem t431 : Sat v c431 := rupSound (a:=c431) (hs:=[c400,c430,c406,c174,c210,c207,c250,c171]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t430 v h) (parents_cons (t406 v h) (parents_cons (t174 v h) (parents_cons (t210 v h) (parents_cons (t207 v h) (parents_cons (t250 v h) (parents_cons (t171 v h) (parents_nil v)))))))))
theorem t432 : Sat v c432 := rupSound (a:=c432) (hs:=[c430,c431,c387]) (by decide +kernel) (parents_cons (t430 v h) (parents_cons (t431 v h) (parents_cons (t387 v h) (parents_nil v))))
theorem t433 : Sat v c433 := rupSound (a:=c433) (hs:=[c432,c422,c102,c199,c419,c142,c56,c7,c63,c6,c150,c181,c29,c148]) (by decide +kernel) (parents_cons (t432 v h) (parents_cons (t422 v h) (parents_cons (t102 v h) (parents_cons (t199 v h) (parents_cons (t419 v h) (parents_cons (t142 v h) (parents_cons (t56 v h) (parents_cons (t7 v h) (parents_cons (t63 v h) (parents_cons (t6 v h) (parents_cons (t150 v h) (parents_cons (t181 v h) (parents_cons (t29 v h) (parents_cons (t148 v h) (parents_nil v)))))))))))))))
theorem t434 : Sat v c434 := rupSound (a:=c434) (hs:=[c400,c365,c432,c411,c155,c250,c379,c172,c232,c199,c251,c419,c433,c107,c3,c6]) (by decide +kernel) (parents_cons (t400 v h) (parents_cons (t365 v h) (parents_cons (t432 v h) (parents_cons (t411 v h) (parents_cons (t155 v h) (parents_cons (t250 v h) (parents_cons (t379 v h) (parents_cons (t172 v h) (parents_cons (t232 v h) (parents_cons (t199 v h) (parents_cons (t251 v h) (parents_cons (t419 v h) (parents_cons (t433 v h) (parents_cons (t107 v h) (parents_cons (t3 v h) (parents_cons (t6 v h) (parents_nil v)))))))))))))))))
theorem t435 : Sat v c435 := rupSound (a:=c435) (hs:=[c365,c432,c400,c177,c229,c207,c240]) (by decide +kernel) (parents_cons (t365 v h) (parents_cons (t432 v h) (parents_cons (t400 v h) (parents_cons (t177 v h) (parents_cons (t229 v h) (parents_cons (t207 v h) (parents_cons (t240 v h) (parents_nil v))))))))
theorem t436 : Sat v c436 := rupSound (a:=c436) (hs:=[c432,c400,c411,c155,c250,c435,c172,c434,c175]) (by decide +kernel) (parents_cons (t432 v h) (parents_cons (t400 v h) (parents_cons (t411 v h) (parents_cons (t155 v h) (parents_cons (t250 v h) (parents_cons (t435 v h) (parents_cons (t172 v h) (parents_cons (t434 v h) (parents_cons (t175 v h) (parents_nil v))))))))))
theorem t437 : Sat v c437 := rupSound (a:=c437) (hs:=[c436,c406]) (by decide +kernel) (parents_cons (t436 v h) (parents_cons (t406 v h) (parents_nil v)))
theorem t438 : Sat v c438 := rupSound (a:=c438) (hs:=[c436,c432,c173]) (by decide +kernel) (parents_cons (t436 v h) (parents_cons (t432 v h) (parents_cons (t173 v h) (parents_nil v))))
theorem t439 : Sat v c439 := rupSound (a:=c439) (hs:=[c437,c432,c417]) (by decide +kernel) (parents_cons (t437 v h) (parents_cons (t432 v h) (parents_cons (t417 v h) (parents_nil v))))
theorem t440 : Sat v c440 := rupSound (a:=c440) (hs:=[c438,c437,c176]) (by decide +kernel) (parents_cons (t438 v h) (parents_cons (t437 v h) (parents_cons (t176 v h) (parents_nil v))))
theorem t441 : Sat v c441 := rupSound (a:=c441) (hs:=[c439,c432,c1]) (by decide +kernel) (parents_cons (t439 v h) (parents_cons (t432 v h) (parents_cons (t1 v h) (parents_nil v))))
theorem t442 : Sat v c442 := rupSound (a:=c442) (hs:=[c440,c432,c193]) (by decide +kernel) (parents_cons (t440 v h) (parents_cons (t432 v h) (parents_cons (t193 v h) (parents_nil v))))
theorem t444 : Sat v c444 := rupSound (a:=c444) (hs:=[c440,c439,c51]) (by decide +kernel) (parents_cons (t440 v h) (parents_cons (t439 v h) (parents_cons (t51 v h) (parents_nil v))))
theorem t446 : Sat v c446 := rupSound (a:=c446) (hs:=[c441,c444,c442,c50]) (by decide +kernel) (parents_cons (t441 v h) (parents_cons (t444 v h) (parents_cons (t442 v h) (parents_cons (t50 v h) (parents_nil v)))))
theorem no_assignment : False := by simpa [Sat,c446] using t446 v h
#print axioms no_assignment
end Case05
end PrimeCover
