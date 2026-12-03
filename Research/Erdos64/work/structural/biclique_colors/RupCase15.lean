import UnitProof

namespace PrimeCover
namespace Case15
set_option maxRecDepth 8192

def c1 : Clause := [(1,true),(11,true),(46,true)]
def c2 : Clause := [(46,false),(11,false),(1,false)]
def c3 : Clause := [(1,true),(6,true),(68,true),(82,true)]
def c4 : Clause := [(82,false),(68,false),(6,false),(1,false)]
def c5 : Clause := [(7,true),(33,true),(53,true)]
def c6 : Clause := [(53,false),(33,false),(7,false)]
def c7 : Clause := [(0,true),(7,true),(69,true),(81,true)]
def c8 : Clause := [(81,false),(69,false),(7,false),(0,false)]
def c9 : Clause := [(1,true),(8,true),(71,true)]
def c10 : Clause := [(71,false),(8,false),(1,false)]
def c11 : Clause := [(11,true),(20,true),(71,true)]
def c12 : Clause := [(71,false),(20,false),(11,false)]
def c13 : Clause := [(36,true),(46,true),(71,true)]
def c14 : Clause := [(71,false),(46,false),(36,false)]
def c15 : Clause := [(7,true),(9,true),(78,true)]
def c16 : Clause := [(78,false),(9,false),(7,false)]
def c17 : Clause := [(29,true),(33,true),(78,true)]
def c18 : Clause := [(78,false),(33,false),(29,false)]
def c19 : Clause := [(53,true),(56,true),(78,true)]
def c20 : Clause := [(78,false),(56,false),(53,false)]
def c21 : Clause := [(8,true),(9,true),(83,true)]
def c22 : Clause := [(83,false),(9,false),(8,false)]
def c23 : Clause := [(7,true),(10,true),(35,true),(80,true)]
def c24 : Clause := [(80,false),(35,false),(10,false),(7,false)]
def c25 : Clause := [(8,true),(11,true),(36,true)]
def c26 : Clause := [(36,false),(11,false),(8,false)]
def c27 : Clause := [(9,true),(11,true),(37,true)]
def c28 : Clause := [(37,false),(11,false),(9,false)]
def c29 : Clause := [(9,true),(12,true),(39,true)]
def c30 : Clause := [(39,false),(12,false),(9,false)]
def c31 : Clause := [(8,true),(13,true),(38,true)]
def c32 : Clause := [(38,false),(13,false),(8,false)]
def c33 : Clause := [(3,true),(22,true),(46,true),(75,true)]
def c34 : Clause := [(75,false),(46,false),(22,false),(3,false)]
def c35 : Clause := [(1,true),(15,true),(37,true),(77,true)]
def c36 : Clause := [(77,false),(37,false),(15,false),(1,false)]
def c37 : Clause := [(12,true),(15,true),(72,true),(80,true)]
def c38 : Clause := [(80,false),(72,false),(15,false),(12,false)]
def c39 : Clause := [(7,true),(16,true),(46,true)]
def c40 : Clause := [(46,false),(16,false),(7,false)]
def c41 : Clause := [(16,true),(33,true),(64,true)]
def c42 : Clause := [(64,false),(33,false),(16,false)]
def c43 : Clause := [(46,true),(56,true),(64,true),(78,true)]
def c45 : Clause := [(23,true),(28,true),(68,true),(80,true)]
def c46 : Clause := [(80,false),(68,false),(28,false),(23,false)]
def c51 : Clause := [(8,true),(18,true),(43,true)]
def c52 : Clause := [(43,false),(18,false),(8,false)]
def c53 : Clause := [(1,true),(19,true),(43,true),(73,true)]
def c54 : Clause := [(73,false),(43,false),(19,false),(1,false)]
def c55 : Clause := [(1,true),(19,true),(37,true),(82,true)]
def c57 : Clause := [(2,true),(19,true),(43,true),(74,true)]
def c58 : Clause := [(74,false),(43,false),(19,false),(2,false)]
def c59 : Clause := [(8,true),(19,true),(42,true)]
def c60 : Clause := [(42,false),(19,false),(8,false)]
def c63 : Clause := [(8,true),(20,true),(46,true)]
def c64 : Clause := [(46,false),(20,false),(8,false)]
def c65 : Clause := [(9,true),(20,true),(46,true),(83,true)]
def c66 : Clause := [(83,false),(46,false),(20,false),(9,false)]
def c69 : Clause := [(62,true),(67,true),(77,true),(83,true)]
def c70 : Clause := [(83,false),(77,false),(67,false),(62,false)]
def c72 : Clause := [(83,false),(82,false),(20,false),(19,false)]
def c73 : Clause := [(18,true),(22,true),(82,true),(83,true)]
def c74 : Clause := [(83,false),(82,false),(22,false),(18,false)]
def c75 : Clause := [(42,true),(46,true),(82,true),(83,true)]
def c76 : Clause := [(83,false),(82,false),(46,false),(42,false)]
def c77 : Clause := [(1,true),(21,true),(45,true),(73,true)]
def c78 : Clause := [(73,false),(45,false),(21,false),(1,false)]
def c79 : Clause := [(1,true),(21,true),(37,true),(84,true)]
def c80 : Clause := [(84,false),(37,false),(21,false),(1,false)]
def c81 : Clause := [(0,true),(22,true),(37,true),(84,true)]
def c82 : Clause := [(84,false),(37,false),(22,false),(0,false)]
def c83 : Clause := [(11,true),(21,true),(72,true)]
def c84 : Clause := [(72,false),(21,false),(11,false)]
def c85 : Clause := [(32,true),(34,true),(83,true),(84,true)]
def c86 : Clause := [(84,false),(83,false),(34,false),(32,false)]
def c87 : Clause := [(44,true),(45,true),(83,true),(84,true)]
def c88 : Clause := [(84,false),(83,false),(45,false),(44,false)]
def c91 : Clause := [(7,true),(22,true),(41,true)]
def c92 : Clause := [(41,false),(22,false),(7,false)]
def c93 : Clause := [(8,true),(22,true),(44,true)]
def c94 : Clause := [(44,false),(22,false),(8,false)]
def c95 : Clause := [(11,true),(22,true),(73,true)]
def c96 : Clause := [(73,false),(22,false),(11,false)]
def c97 : Clause := [(12,true),(22,true),(74,true)]
def c98 : Clause := [(74,false),(22,false),(12,false)]
def c99 : Clause := [(1,true),(26,true),(58,true)]
def c100 : Clause := [(58,false),(26,false),(1,false)]
def c101 : Clause := [(11,true),(26,true),(67,true)]
def c102 : Clause := [(67,false),(26,false),(11,false)]
def c103 : Clause := [(2,true),(27,true),(48,true),(79,true)]
def c104 : Clause := [(79,false),(48,false),(27,false),(2,false)]
def c106 : Clause := [(80,false),(48,false),(26,false),(7,false)]
def c107 : Clause := [(8,true),(26,true),(58,true),(71,true)]
def c108 : Clause := [(71,false),(58,false),(26,false),(8,false)]
def c109 : Clause := [(36,true),(58,true),(67,true),(71,true)]
def c110 : Clause := [(71,false),(67,false),(58,false),(36,false)]
def c111 : Clause := [(8,true),(27,true),(52,true)]
def c112 : Clause := [(52,false),(27,false),(8,false)]
def c113 : Clause := [(9,true),(27,true),(52,true),(83,true)]
def c114 : Clause := [(83,false),(52,false),(27,false),(9,false)]
def c115 : Clause := [(42,true),(52,true),(62,true),(82,true)]
def c119 : Clause := [(4,true),(34,true),(51,true),(83,true)]
def c120 : Clause := [(83,false),(51,false),(34,false),(4,false)]
def c121 : Clause := [(8,true),(28,true),(53,true)]
def c122 : Clause := [(53,false),(28,false),(8,false)]
def c124 : Clause := [(71,false),(53,false),(28,false),(1,false)]
def c125 : Clause := [(36,true),(53,true),(64,true),(71,true)]
def c126 : Clause := [(71,false),(64,false),(53,false),(36,false)]
def c127 : Clause := [(9,true),(28,true),(53,true),(83,true)]
def c128 : Clause := [(83,false),(53,false),(28,false),(9,false)]
def c129 : Clause := [(8,true),(29,true),(53,true),(83,true)]
def c130 : Clause := [(83,false),(53,false),(29,false),(8,false)]
def c131 : Clause := [(22,true),(28,true),(63,true)]
def c132 : Clause := [(63,false),(28,false),(22,false)]
def c133 : Clause := [(44,true),(53,true),(63,true)]
def c134 : Clause := [(63,false),(53,false),(44,false)]
def c135 : Clause := [(26,true),(28,true),(71,true),(80,true)]
def c136 : Clause := [(80,false),(71,false),(28,false),(26,false)]
def c137 : Clause := [(9,true),(29,true),(53,true)]
def c138 : Clause := [(53,false),(29,false),(9,false)]
def c139 : Clause := [(5,true),(29,true),(52,true),(78,true)]
def c140 : Clause := [(78,false),(52,false),(29,false),(5,false)]
def c141 : Clause := [(13,true),(29,true),(64,true),(75,true)]
def c142 : Clause := [(75,false),(64,false),(29,false),(13,false)]
def c143 : Clause := [(16,true),(29,true),(64,true),(78,true)]
def c144 : Clause := [(78,false),(64,false),(29,false),(16,false)]
def c146 : Clause := [(83,false),(64,false),(29,false),(20,false)]
def c147 : Clause := [(9,true),(30,true),(54,true)]
def c148 : Clause := [(54,false),(30,false),(9,false)]
def c149 : Clause := [(15,true),(30,true),(62,true),(81,true)]
def c150 : Clause := [(81,false),(62,false),(30,false),(15,false)]
def c151 : Clause := [(9,true),(31,true),(55,true)]
def c152 : Clause := [(55,false),(31,false),(9,false)]
def c153 : Clause := [(43,true),(50,true),(61,true),(82,true)]
def c154 : Clause := [(82,false),(61,false),(50,false),(43,false)]
def c155 : Clause := [(48,true),(57,true),(71,true),(84,true)]
def c156 : Clause := [(84,false),(71,false),(57,false),(48,false)]
def c157 : Clause := [(1,true),(33,true),(48,true)]
def c158 : Clause := [(48,false),(33,false),(1,false)]
def c159 : Clause := [(46,true),(48,true),(59,true)]
def c160 : Clause := [(59,false),(48,false),(46,false)]
def c161 : Clause := [(9,true),(33,true),(56,true)]
def c162 : Clause := [(56,false),(33,false),(9,false)]
def c163 : Clause := [(11,true),(33,true),(59,true)]
def c164 : Clause := [(59,false),(33,false),(11,false)]
def c165 : Clause := [(22,true),(33,true),(65,true)]
def c166 : Clause := [(65,false),(33,false),(22,false)]
def c167 : Clause := [(24,true),(33,true),(69,true)]
def c168 : Clause := [(69,false),(33,false),(24,false)]
def c169 : Clause := [(31,true),(33,true),(81,true),(83,true)]
def c170 : Clause := [(83,false),(81,false),(33,false),(31,false)]
def c171 : Clause := [(54,true),(58,true),(81,true),(83,true)]
def c172 : Clause := [(83,false),(81,false),(58,false),(54,false)]
def c173 : Clause := [(9,true),(34,true),(58,true)]
def c174 : Clause := [(58,false),(34,false),(9,false)]
def c175 : Clause := [(6,true),(34,true),(57,true),(78,true)]
def c176 : Clause := [(78,false),(57,false),(34,false),(6,false)]
def c179 : Clause := [(40,true),(56,true),(67,true),(79,true)]
def c180 : Clause := [(79,false),(67,false),(56,false),(40,false)]
def c181 : Clause := [(7,true),(34,true),(56,true),(80,true)]
def c182 : Clause := [(80,false),(56,false),(34,false),(7,false)]
def c183 : Clause := [(8,true),(34,true),(58,true),(83,true)]
def c184 : Clause := [(83,false),(58,false),(34,false),(8,false)]
def c185 : Clause := [(11,true),(34,true),(60,true)]
def c186 : Clause := [(60,false),(34,false),(11,false)]
def c187 : Clause := [(37,true),(58,true),(60,true)]
def c188 : Clause := [(60,false),(58,false),(37,false)]
def c192 : Clause := [(83,false),(67,false),(34,false),(20,false)]
def c193 : Clause := [(28,true),(34,true),(80,true),(83,true)]
def c195 : Clause := [(2,true),(12,true),(36,true),(71,true)]
def c196 : Clause := [(71,false),(36,false),(12,false),(2,false)]
def c197 : Clause := [(9,true),(11,true),(36,true),(83,true)]
def c198 : Clause := [(83,false),(36,false),(11,false),(9,false)]
def c199 : Clause := [(8,true),(11,true),(37,true),(83,true)]
def c200 : Clause := [(83,false),(37,false),(11,false),(8,false)]
def c202 : Clause := [(71,false),(48,false),(28,false),(7,false)]
def c203 : Clause := [(8,true),(22,true),(36,true),(73,true)]
def c204 : Clause := [(73,false),(36,false),(22,false),(8,false)]
def c205 : Clause := [(8,true),(11,true),(44,true),(73,true)]
def c206 : Clause := [(73,false),(44,false),(11,false),(8,false)]
def c207 : Clause := [(11,true),(29,true),(59,true),(78,true)]
def c208 : Clause := [(78,false),(59,false),(29,false),(11,false)]
def c209 : Clause := [(1,true),(16,true),(37,true),(78,true)]
def c211 : Clause := [(9,true),(20,true),(37,true),(71,true)]
def c213 : Clause := [(1,true),(20,true),(37,true),(83,true)]
def c214 : Clause := [(83,false),(37,false),(20,false),(1,false)]
def c215 : Clause := [(9,true),(22,true),(37,true),(73,true)]
def c217 : Clause := [(9,true),(20,true),(38,true),(75,true)]
def c218 : Clause := [(75,false),(38,false),(20,false),(9,false)]
def c219 : Clause := [(5,true),(16,true),(39,true),(72,true)]
def c220 : Clause := [(72,false),(39,false),(16,false),(5,false)]
def c221 : Clause := [(7,true),(12,true),(39,true),(78,true)]
def c222 : Clause := [(78,false),(39,false),(12,false),(7,false)]
def c224 : Clause := [(74,false),(39,false),(22,false),(9,false)]
def c225 : Clause := [(9,true),(22,true),(41,true),(78,true)]
def c226 : Clause := [(78,false),(41,false),(22,false),(9,false)]
def c229 : Clause := [(7,true),(12,true),(41,true),(74,true)]
def c230 : Clause := [(74,false),(41,false),(12,false),(7,false)]
def c231 : Clause := [(37,true),(41,true),(73,true),(78,true)]
def c232 : Clause := [(78,false),(73,false),(41,false),(37,false)]
def c233 : Clause := [(1,true),(18,true),(42,true),(73,true)]
def c234 : Clause := [(73,false),(42,false),(18,false),(1,false)]
def c236 : Clause := [(83,false),(42,false),(19,false),(9,false)]
def c237 : Clause := [(9,true),(22,true),(43,true),(82,true)]
def c238 : Clause := [(82,false),(43,false),(22,false),(9,false)]
def c239 : Clause := [(9,true),(19,true),(46,true),(82,true)]
def c240 : Clause := [(82,false),(46,false),(19,false),(9,false)]
def c241 : Clause := [(0,true),(21,true),(44,true),(71,true)]
def c242 : Clause := [(71,false),(44,false),(21,false),(0,false)]
def c243 : Clause := [(20,true),(32,true),(60,true),(72,true)]
def c244 : Clause := [(72,false),(60,false),(32,false),(20,false)]
def c245 : Clause := [(1,true),(20,true),(44,true),(73,true)]
def c246 : Clause := [(73,false),(44,false),(20,false),(1,false)]
def c247 : Clause := [(9,true),(22,true),(44,true),(83,true)]
def c248 : Clause := [(83,false),(44,false),(22,false),(9,false)]
def c249 : Clause := [(8,true),(33,true),(50,true),(74,true)]
def c250 : Clause := [(74,false),(50,false),(33,false),(8,false)]
def c251 : Clause := [(37,true),(44,true),(73,true),(83,true)]
def c252 : Clause := [(83,false),(73,false),(44,false),(37,false)]
def c253 : Clause := [(61,true),(65,true),(74,true),(83,true)]
def c254 : Clause := [(83,false),(74,false),(65,false),(61,false)]
def c257 : Clause := [(35,true),(46,true),(68,true)]
def c258 : Clause := [(68,false),(46,false),(35,false)]
def c265 : Clause := [(8,true),(33,true),(48,true),(71,true)]
def c266 : Clause := [(71,false),(48,false),(33,false),(8,false)]
def c271 : Clause := [(36,true),(48,true),(59,true),(71,true)]
def c272 : Clause := [(71,false),(59,false),(48,false),(36,false)]
def c275 : Clause := [(3,true),(24,true),(51,true),(81,true)]
def c276 : Clause := [(81,false),(51,false),(24,false),(3,false)]
def c277 : Clause := [(8,true),(33,true),(51,true),(76,true)]
def c278 : Clause := [(76,false),(51,false),(33,false),(8,false)]
def c281 : Clause := [(2,true),(23,true),(52,true),(82,true)]
def c282 : Clause := [(82,false),(52,false),(23,false),(2,false)]
def c283 : Clause := [(1,true),(26,true),(52,true),(77,true)]
def c284 : Clause := [(77,false),(52,false),(26,false),(1,false)]
def c285 : Clause := [(50,true),(52,true),(73,true),(79,true)]
def c286 : Clause := [(79,false),(73,false),(52,false),(50,false)]
def c287 : Clause := [(1,true),(26,true),(53,true),(80,true)]
def c288 : Clause := [(80,false),(53,false),(26,false),(1,false)]
def c289 : Clause := [(9,true),(34,true),(53,true),(80,true)]
def c290 : Clause := [(80,false),(53,false),(34,false),(9,false)]
def c291 : Clause := [(9,true),(29,true),(58,true),(80,true)]
def c292 : Clause := [(80,false),(58,false),(29,false),(9,false)]
def c293 : Clause := [(46,true),(53,true),(64,true)]
def c294 : Clause := [(64,false),(53,false),(46,false)]
def c295 : Clause := [(7,true),(30,true),(55,true),(80,true)]
def c296 : Clause := [(80,false),(55,false),(30,false),(7,false)]
def c297 : Clause := [(8,true),(33,true),(55,true),(81,true)]
def c298 : Clause := [(81,false),(55,false),(33,false),(8,false)]
def c299 : Clause := [(8,true),(30,true),(58,true),(81,true)]
def c300 : Clause := [(81,false),(58,false),(30,false),(8,false)]
def c301 : Clause := [(8,true),(33,true),(56,true),(83,true)]
def c302 : Clause := [(83,false),(56,false),(33,false),(8,false)]
def c303 : Clause := [(8,true),(28,true),(56,true),(78,true)]
def c304 : Clause := [(78,false),(56,false),(28,false),(8,false)]
def c305 : Clause := [(7,true),(28,true),(56,true),(83,true)]
def c306 : Clause := [(83,false),(56,false),(28,false),(7,false)]
def c309 : Clause := [(7,true),(32,true),(57,true),(80,true)]
def c310 : Clause := [(80,false),(57,false),(32,false),(7,false)]
def c313 : Clause := [(6,true),(28,true),(58,true),(84,true)]
def c314 : Clause := [(84,false),(58,false),(28,false),(6,false)]
def c315 : Clause := [(53,true),(57,true),(79,true)]
def c316 : Clause := [(79,false),(57,false),(53,false)]
def c321 : Clause := [(41,true),(58,true),(65,true),(80,true)]
def c322 : Clause := [(80,false),(65,false),(58,false),(41,false)]
def c323 : Clause := [(46,true),(58,true),(67,true)]
def c324 : Clause := [(67,false),(58,false),(46,false)]
def c325 : Clause := [(52,true),(58,true),(77,true)]
def c326 : Clause := [(77,false),(58,false),(52,false)]
def c327 : Clause := [(53,true),(58,true),(80,true)]
def c328 : Clause := [(80,false),(58,false),(53,false)]
def c329 : Clause := [(22,true),(33,true),(59,true),(73,true)]
def c330 : Clause := [(73,false),(59,false),(33,false),(22,false)]
def c331 : Clause := [(36,true),(50,true),(59,true),(74,true)]
def c332 : Clause := [(74,false),(59,false),(50,false),(36,false)]
def c333 : Clause := [(36,true),(55,true),(59,true),(81,true)]
def c334 : Clause := [(81,false),(59,false),(55,false),(36,false)]
def c335 : Clause := [(36,true),(57,true),(59,true),(84,true)]
def c336 : Clause := [(84,false),(59,false),(57,false),(36,false)]
def c337 : Clause := [(20,true),(26,true),(60,true),(83,true)]
def c338 : Clause := [(83,false),(60,false),(26,false),(20,false)]
def c339 : Clause := [(37,true),(53,true),(60,true),(80,true)]
def c340 : Clause := [(80,false),(60,false),(53,false),(37,false)]
def c346 : Clause := [(83,false),(62,false),(27,false),(20,false)]
def c351 : Clause := [(41,true),(56,true),(63,true),(83,true)]
def c352 : Clause := [(83,false),(63,false),(56,false),(41,false)]
def c353 : Clause := [(15,true),(29,true),(64,true),(77,true)]
def c354 : Clause := [(77,false),(64,false),(29,false),(15,false)]
def c355 : Clause := [(17,true),(29,true),(64,true),(79,true)]
def c356 : Clause := [(79,false),(64,false),(29,false),(17,false)]
def c357 : Clause := [(19,true),(29,true),(64,true),(82,true)]
def c358 : Clause := [(82,false),(64,false),(29,false),(19,false)]
def c359 : Clause := [(21,true),(29,true),(64,true),(84,true)]
def c360 : Clause := [(84,false),(64,false),(29,false),(21,false)]
def c361 : Clause := [(46,true),(58,true),(64,true),(80,true)]
def c363 : Clause := [(46,true),(53,true),(67,true),(80,true)]
def c364 : Clause := [(80,false),(67,false),(53,false),(46,false)]
def c365 : Clause := [(39,true),(56,true),(65,true),(74,true)]
def c366 : Clause := [(74,false),(65,false),(56,false),(39,false)]
def c367 : Clause := [(43,true),(56,true),(65,true),(82,true)]
def c368 : Clause := [(82,false),(65,false),(56,false),(43,false)]
def c371 : Clause := [(20,true),(27,true),(67,true),(77,true)]
def c372 : Clause := [(77,false),(67,false),(27,false),(20,false)]
def c374 : Clause := [(80,false),(67,false),(28,false),(20,false)]
def c375 : Clause := [(20,true),(30,true),(67,true),(81,true)]
def c376 : Clause := [(81,false),(67,false),(30,false),(20,false)]
def c377 : Clause := [(48,true),(59,true),(64,true),(67,true),(80,true)]
def c378 : Clause := [(80,false),(67,false),(64,false),(59,false),(48,false)]
def c379 : Clause := [(10,true),(17,true),(40,true),(46,true),(68,true)]
def c380 : Clause := [(68,false),(46,false),(40,false),(17,false),(10,false)]
def c381 : Clause := [(4,true),(48,true),(56,true),(60,true),(67,true),(76,true)]
def c382 : Clause := [(76,false),(67,false),(60,false),(56,false),(48,false),(4,false)]
def c383 : Clause := [(34,false),(58,false),(60,false)]
def c384 : Clause := [(11,true),(36,true),(46,true),(71,false)]
def c386 : Clause := [(11,false),(58,true),(67,false),(71,false)]
def c387 : Clause := [(46,true),(11,true),(64,false),(67,false),(71,false),(80,false)]
def c390 : Clause := [(11,false),(67,false),(71,false),(81,false),(83,false)]
def c391 : Clause := [(58,false),(11,true),(67,false),(71,false)]
def c392 : Clause := [(46,true),(11,true),(71,false),(73,false),(82,false),(83,false)]
def c393 : Clause := [(67,false),(71,false),(73,false),(78,false),(80,false),(81,false),(82,false),(83,false)]
def c394 : Clause := [(53,true),(9,true),(1,true),(26,false),(78,false),(80,false)]
def c395 : Clause := [(11,true),(71,false),(73,false),(78,false),(80,false),(81,false),(82,false),(83,false)]
def c396 : Clause := [(58,true),(37,true),(9,true),(11,false)]
def c397 : Clause := [(8,false),(11,false),(81,false),(83,false)]
def c398 : Clause := [(71,false),(73,false),(83,false),(78,false),(80,false),(81,false),(82,false)]
def c399 : Clause := [(11,false),(71,true),(73,false),(81,false),(83,false)]
def c400 : Clause := [(8,true),(11,true),(71,true),(73,false),(82,false),(83,false)]
def c401 : Clause := [(73,false),(78,false),(83,false),(82,false),(80,false),(81,false)]
def c402 : Clause := [(8,false),(20,false),(11,true),(83,false)]
def c403 : Clause := [(71,true),(11,true),(73,true),(83,false)]
def c404 : Clause := [(8,true),(11,true),(73,true),(83,false)]
def c405 : Clause := [(11,true),(73,true),(83,false)]
def c406 : Clause := [(71,false),(8,true),(73,true),(82,false),(83,false)]
def c407 : Clause := [(73,true),(80,false),(81,false),(82,false),(83,false)]
def c408 : Clause := [(11,false),(80,false),(81,false),(82,false),(83,false)]
def c409 : Clause := [(58,false),(46,false),(71,false),(11,true)]
def c410 : Clause := [(71,false),(11,true),(78,true),(73,false),(80,false),(82,false),(83,false)]
def c411 : Clause := [(11,true),(78,true),(83,false),(73,false),(80,false),(82,false)]
def c412 : Clause := [(73,false),(80,false),(83,false),(82,false),(81,false)]
def c413 : Clause := [(80,false),(81,false),(83,false),(82,false)]
def c414 : Clause := [(71,true),(11,true),(73,false),(82,false),(83,false)]
def c415 : Clause := [(11,true),(73,false),(80,true),(82,false),(83,false)]
def c416 : Clause := [(78,true),(9,true),(1,true),(46,false),(37,true)]
def c417 : Clause := [(53,false),(78,false),(9,true),(46,false),(67,true),(71,false),(11,false),(80,true),(83,false),(84,false)]
def c418 : Clause := [(73,false),(81,false),(82,false),(83,false),(84,false)]
def c419 : Clause := [(33,false),(1,false),(11,false)]
def c420 : Clause := [(81,false),(82,false),(83,false),(84,false)]
def c421 : Clause := [(78,true),(37,true),(9,true),(73,true)]
def c422 : Clause := [(8,true),(73,true),(82,false),(83,false)]
def c423 : Clause := [(1,false),(8,false),(11,false)]
def c424 : Clause := [(73,true),(82,false),(83,false)]
def c425 : Clause := [(77,false),(67,false),(30,true),(64,false),(29,false),(81,true),(83,false)]
def c426 : Clause := [(33,true),(7,false),(78,false),(46,true),(8,false),(36,true),(1,true),(11,false),(82,false),(83,false),(84,false)]
def c427 : Clause := [(7,false),(78,false),(46,true),(8,false),(36,true),(1,true),(11,false),(82,false),(83,false),(84,false)]
def c428 : Clause := [(53,true),(7,true),(78,false),(9,true)]
def c429 : Clause := [(78,false),(46,true),(8,false),(36,true),(1,true),(11,false),(82,false),(83,false),(84,false)]
def c430 : Clause := [(53,false),(78,true),(8,false),(83,false)]
def c431 : Clause := [(78,true),(44,true),(8,false),(22,true),(83,false)]
def c432 : Clause := [(53,true),(26,true),(30,false),(78,false),(9,true),(36,true),(1,true),(11,false),(81,true)]
def c433 : Clause := [(8,false),(36,true),(1,true),(11,false),(82,false),(83,false),(84,false)]
def c434 : Clause := [(53,false),(78,false),(58,false),(9,true),(46,false),(71,false),(11,false),(83,false),(84,false)]
def c435 : Clause := [(8,true),(1,true),(11,false),(82,false),(83,false),(84,false)]
def c436 : Clause := [(1,true),(11,false),(84,false),(82,false),(83,false)]
def c437 : Clause := [(11,false),(82,false),(83,false),(84,false)]
def c439 : Clause := [(75,true),(64,true),(29,true),(20,true),(9,true),(8,false)]
def c440 : Clause := [(82,false),(83,false),(84,false)]
def c441 : Clause := [(51,false),(48,true),(60,true),(67,true),(56,true),(34,false),(8,false),(83,false)]
def c442 : Clause := [(81,true),(51,true),(3,true),(0,true),(7,true),(33,false)]
def c443 : Clause := [(53,false),(58,true),(46,false),(71,false),(37,false),(20,true),(8,false),(73,false),(83,false),(84,false)]
def c444 : Clause := [(8,false),(11,true),(83,false),(84,false)]
def c445 : Clause := [(46,false),(8,true),(11,true),(83,false)]
def c446 : Clause := [(53,true),(44,true),(8,true)]
def c447 : Clause := [(56,false),(53,false),(9,false)]
def c448 : Clause := [(34,false),(9,false),(20,false),(46,true),(83,false)]
def c449 : Clause := [(50,true),(33,true),(65,false),(43,true),(8,true),(82,true),(83,false)]
def c450 : Clause := [(52,false),(2,true),(50,false),(48,true),(9,false),(73,false),(83,false)]
def c451 : Clause := [(11,true),(83,false),(84,false)]
def c453 : Clause := [(53,false),(9,false),(44,false),(22,true),(83,false)]
def c454 : Clause := [(71,false),(53,true),(33,true),(8,true),(11,false)]
def c455 : Clause := [(9,false),(22,true),(33,true),(8,true),(83,false)]
def c456 : Clause := [(53,true),(56,false),(33,true),(8,true),(83,false)]
def c457 : Clause := [(22,true),(33,true),(8,true),(83,false)]
def c458 : Clause := [(1,false),(37,false),(8,true),(11,false),(83,false)]
def c459 : Clause := [(9,true),(33,true),(8,true),(11,false),(83,false)]
def c460 : Clause := [(20,true),(44,true),(73,true),(8,true),(11,false)]
def c461 : Clause := [(33,true),(8,true),(11,false),(83,false)]
def c462 : Clause := [(73,true),(9,false),(20,true),(1,true),(8,true),(83,false)]
def c464 : Clause := [(58,false),(27,true),(52,false),(46,false),(20,true)]
def c465 : Clause := [(58,true),(28,false),(53,true),(71,false),(1,true)]
def c466 : Clause := [(52,false),(58,false),(9,false),(46,false),(20,true),(83,false)]
def c467 : Clause := [(74,true),(65,true),(22,true),(56,true),(9,false)]
def c468 : Clause := [(9,false),(8,true),(83,false),(84,false)]
def c469 : Clause := [(53,true),(9,true),(33,false),(8,true),(83,false)]
def c470 : Clause := [(22,true),(37,false),(36,true),(8,true),(83,false)]
def c471 : Clause := [(8,true),(83,false),(84,false)]
def c472 : Clause := [(20,false),(8,false),(11,false)]
def c473 : Clause := [(73,true),(20,true),(1,true),(37,true),(9,true),(8,false)]
def c474 : Clause := [(33,false),(46,true),(71,false),(8,false),(11,false)]
def c475 : Clause := [(46,true),(83,false),(84,false)]
def c476 : Clause := [(83,false),(84,false)]
def c477 : Clause := [(73,false),(8,false),(11,false),(83,true)]
def c478 : Clause := [(58,false),(71,false),(37,false),(20,true),(8,false),(83,true)]
def c479 : Clause := [(53,true),(58,true),(71,false),(9,true),(1,true),(83,true)]
def c480 : Clause := [(53,false),(44,false),(8,false)]
def c481 : Clause := [(71,false),(53,true),(9,true),(20,true),(1,true),(8,false),(83,true)]
def c482 : Clause := [(58,true),(71,true),(1,true),(36,true),(11,false)]
def c483 : Clause := [(78,false),(28,false),(29,false),(9,true),(8,false)]
def c484 : Clause := [(33,true),(22,true),(73,true),(46,false),(1,true)]
def c486 : Clause := [(52,false),(58,false),(46,false),(20,true),(8,false)]
def c487 : Clause := [(43,false),(65,false),(56,false),(22,true),(8,false),(83,true)]
def c488 : Clause := [(43,true),(64,false),(29,false),(22,true),(73,true),(9,true),(1,true)]
def c489 : Clause := [(74,true),(82,false),(65,true),(43,false),(59,true),(36,true),(83,true)]
def c490 : Clause := [(8,false),(11,false),(83,true)]
def c491 : Clause := [(58,false),(57,true),(78,true),(28,false),(9,false),(84,false)]
def c492 : Clause := [(56,false),(22,true),(11,false),(84,false)]
def c493 : Clause := [(1,true),(11,false),(83,true)]
def c494 : Clause := [(11,false),(84,false)]
def c495 : Clause := [(33,true),(8,true),(84,false)]
def c496 : Clause := [(53,true),(33,false),(8,true),(83,true)]
def c497 : Clause := [(22,false),(78,false),(28,false),(56,true),(9,false),(83,true)]
def c498 : Clause := [(22,true),(20,false),(1,false),(8,true),(11,true)]
def c499 : Clause := [(74,false),(78,true),(22,false),(7,true),(9,false)]
def c500 : Clause := [(81,true),(58,true),(8,true),(83,true)]
def c501 : Clause := [(64,true),(67,true),(30,false),(81,false),(39,false),(26,false),(78,true),(72,false),(1,false),(29,true),(83,true)]
def c502 : Clause := [(1,false),(8,true),(84,false)]
def c503 : Clause := [(8,true),(84,false)]
def c504 : Clause := [(28,false),(58,true),(71,false),(1,true),(8,false)]
def c505 : Clause := [(33,true),(1,true),(11,true)]
def c506 : Clause := [(1,true),(84,false)]
def c507 : Clause := [(7,false),(33,false),(56,true),(9,false)]
def c508 : Clause := [(33,false),(56,true),(9,false),(84,false)]
def c509 : Clause := [(53,true),(33,true),(56,true),(9,false)]
def c510 : Clause := [(56,true),(9,false),(84,false)]
def c511 : Clause := [(22,false),(37,false),(21,true),(84,false)]
def c512 : Clause := [(68,true),(40,true),(80,false),(17,true),(7,false),(46,true)]
def c513 : Clause := [(22,true),(82,true),(84,false)]
def c514 : Clause := [(22,false),(21,true),(84,false)]
def c515 : Clause := [(58,true),(68,true),(17,true),(79,false),(7,false),(53,true),(56,false),(46,true)]
def c516 : Clause := [(58,false),(28,true),(29,false),(9,false),(83,true)]
def c517 : Clause := [(58,true),(9,false),(84,false)]
def c518 : Clause := [(9,false),(84,false)]
def c519 : Clause := [(84,false)]
def c520 : Clause := [(22,true),(1,false),(83,true),(9,true)]
def c521 : Clause := [(22,false),(28,false),(8,false),(53,true)]
def c522 : Clause := [(83,true),(9,true),(58,false),(53,true)]
def c523 : Clause := [(1,true),(9,true),(58,false),(7,false),(53,true),(56,false),(29,false)]
def c524 : Clause := [(9,true),(58,false),(7,false),(53,true),(56,false),(29,false)]
def c525 : Clause := [(83,false),(9,false),(53,true),(56,false)]
def c526 : Clause := [(11,true),(8,true),(83,true),(34,true),(58,false)]
def c527 : Clause := [(81,true),(8,true),(83,true),(33,true),(9,false)]
def c528 : Clause := [(82,false),(2,true),(74,true),(65,false),(64,false),(56,false),(29,false)]
def c529 : Clause := [(75,false),(64,false),(20,false),(8,true),(9,false),(29,false)]
def c530 : Clause := [(1,false),(8,true),(58,false),(7,false),(53,true),(56,false),(29,false)]
def c531 : Clause := [(8,true),(58,false),(7,false),(53,true),(56,false),(29,false)]
def c532 : Clause := [(58,false),(7,false),(29,false),(53,true),(56,false)]
def c533 : Clause := [(7,false),(53,true),(29,false),(56,false)]
def c534 : Clause := [(53,true),(56,false),(29,false)]
def c535 : Clause := [(82,true),(46,true),(83,true),(8,false),(9,true)]
def c537 : Clause := [(52,true),(67,false),(58,true),(20,false),(83,true),(9,true)]
def c538 : Clause := [(58,true),(8,false),(56,false),(29,false)]
def c539 : Clause := [(8,false),(56,false),(29,false)]
def c540 : Clause := [(56,false),(29,false)]
def c541 : Clause := [(53,false),(29,false)]
def c542 : Clause := [(29,false)]
def c543 : Clause := [(1,false),(22,true),(83,false),(8,true),(33,false)]
def c544 : Clause := [(11,true),(1,true),(83,false),(8,true)]
def c545 : Clause := [(8,true),(33,false),(53,true)]
def c546 : Clause := [(1,true),(37,true),(83,true),(8,false)]
def c547 : Clause := [(53,true),(56,true)]
def c548 : Clause := [(1,false),(83,false),(8,false)]
def c549 : Clause := [(11,true),(78,false),(83,false),(28,true),(8,false),(7,true),(33,false)]
def c550 : Clause := [(8,false),(33,false),(56,true)]
def c552 : Clause := [(9,false),(1,true),(11,false),(83,false),(8,true),(53,false)]
def c553 : Clause := [(58,true),(78,false),(9,true),(57,false),(71,false),(1,true)]
def c554 : Clause := [(22,true),(21,false),(36,true),(71,false),(83,false),(8,true)]
def c555 : Clause := [(11,false),(83,false),(33,false),(56,true)]
def c556 : Clause := [(83,false),(33,false),(56,true)]
def c557 : Clause := [(46,true),(78,true),(33,false),(56,true)]
def c558 : Clause := [(58,false),(11,true),(83,true),(8,true)]
def c559 : Clause := [(1,false),(11,true),(33,false),(56,true)]
def c560 : Clause := [(11,true),(33,false),(56,true)]
def c561 : Clause := [(33,false),(56,true)]
def c562 : Clause := [(8,true),(11,false),(56,true)]
def c563 : Clause := [(11,false),(56,true)]
def c564 : Clause := [(83,true),(56,true)]
def c565 : Clause := [(56,true)]
def c566 : Clause := [(33,true),(8,true),(83,false)]
def c567 : Clause := [(8,true),(83,false)]
def c568 : Clause := [(8,false),(83,false)]
def c569 : Clause := [(83,false)]
def c570 : Clause := [(33,true),(8,false)]
def c571 : Clause := [(33,false)]
def c572 : Clause := [(78,true)]
def c573 : Clause := [(8,false)]
def c574 : Clause := [(53,false)]
def c575 : Clause := []

def root (i : Nat) : Clause := (if i < 176 then (if i < 92 then (if i < 40 then (if i < 20 then (if i < 10 then (if i < 5 then (if i < 3 then (if i < 2 then c1 else c2) else (if i < 4 then c3 else c4)) else (if i < 7 then (if i < 6 then c5 else c6) else (if i < 8 then c7 else (if i < 9 then c8 else c9)))) else (if i < 15 then (if i < 12 then (if i < 11 then c10 else c11) else (if i < 13 then c12 else (if i < 14 then c13 else c14))) else (if i < 17 then (if i < 16 then c15 else c16) else (if i < 18 then c17 else (if i < 19 then c18 else c19))))) else (if i < 30 then (if i < 25 then (if i < 22 then (if i < 21 then c20 else c21) else (if i < 23 then c22 else (if i < 24 then c23 else c24))) else (if i < 27 then (if i < 26 then c25 else c26) else (if i < 28 then c27 else (if i < 29 then c28 else c29)))) else (if i < 35 then (if i < 32 then (if i < 31 then c30 else c31) else (if i < 33 then c32 else (if i < 34 then c33 else c34))) else (if i < 37 then (if i < 36 then c35 else c36) else (if i < 38 then c37 else (if i < 39 then c38 else c39)))))) else (if i < 69 then (if i < 54 then (if i < 45 then (if i < 42 then (if i < 41 then c40 else c41) else (if i < 43 then c42 else c43)) else (if i < 51 then (if i < 46 then c45 else c46) else (if i < 52 then c51 else (if i < 53 then c52 else c53)))) else (if i < 60 then (if i < 57 then (if i < 55 then c54 else c55) else (if i < 58 then c57 else (if i < 59 then c58 else c59))) else (if i < 64 then (if i < 63 then c60 else c63) else (if i < 65 then c64 else (if i < 66 then c65 else c66))))) else (if i < 80 then (if i < 75 then (if i < 72 then (if i < 70 then c69 else c70) else (if i < 73 then c72 else (if i < 74 then c73 else c74))) else (if i < 77 then (if i < 76 then c75 else c76) else (if i < 78 then c77 else (if i < 79 then c78 else c79)))) else (if i < 85 then (if i < 82 then (if i < 81 then c80 else c81) else (if i < 83 then c82 else (if i < 84 then c83 else c84))) else (if i < 87 then (if i < 86 then c85 else c86) else (if i < 88 then c87 else (if i < 91 then c88 else c91))))))) else (if i < 136 then (if i < 112 then (if i < 101 then (if i < 96 then (if i < 94 then (if i < 93 then c92 else c93) else (if i < 95 then c94 else c95)) else (if i < 98 then (if i < 97 then c96 else c97) else (if i < 99 then c98 else (if i < 100 then c99 else c100)))) else (if i < 107 then (if i < 103 then (if i < 102 then c101 else c102) else (if i < 104 then c103 else (if i < 106 then c104 else c106))) else (if i < 109 then (if i < 108 then c107 else c108) else (if i < 110 then c109 else (if i < 111 then c110 else c111))))) else (if i < 126 then (if i < 120 then (if i < 114 then (if i < 113 then c112 else c113) else (if i < 115 then c114 else (if i < 119 then c115 else c119))) else (if i < 122 then (if i < 121 then c120 else c121) else (if i < 124 then c122 else (if i < 125 then c124 else c125)))) else (if i < 131 then (if i < 128 then (if i < 127 then c126 else c127) else (if i < 129 then c128 else (if i < 130 then c129 else c130))) else (if i < 133 then (if i < 132 then c131 else c132) else (if i < 134 then c133 else (if i < 135 then c134 else c135)))))) else (if i < 156 then (if i < 146 then (if i < 140 then (if i < 138 then (if i < 137 then c136 else c137) else (if i < 139 then c138 else c139)) else (if i < 142 then (if i < 141 then c140 else c141) else (if i < 143 then c142 else (if i < 144 then c143 else c144)))) else (if i < 151 then (if i < 148 then (if i < 147 then c146 else c147) else (if i < 149 then c148 else (if i < 150 then c149 else c150))) else (if i < 153 then (if i < 152 then c151 else c152) else (if i < 154 then c153 else (if i < 155 then c154 else c155))))) else (if i < 166 then (if i < 161 then (if i < 158 then (if i < 157 then c156 else c157) else (if i < 159 then c158 else (if i < 160 then c159 else c160))) else (if i < 163 then (if i < 162 then c161 else c162) else (if i < 164 then c163 else (if i < 165 then c164 else c165)))) else (if i < 171 then (if i < 168 then (if i < 167 then c166 else c167) else (if i < 169 then c168 else (if i < 170 then c169 else c170))) else (if i < 173 then (if i < 172 then c171 else c172) else (if i < 174 then c173 else (if i < 175 then c174 else c175)))))))) else (if i < 284 then (if i < 226 then (if i < 202 then (if i < 187 then (if i < 182 then (if i < 180 then (if i < 179 then c176 else c179) else (if i < 181 then c180 else c181)) else (if i < 184 then (if i < 183 then c182 else c183) else (if i < 185 then c184 else (if i < 186 then c185 else c186)))) else (if i < 196 then (if i < 192 then (if i < 188 then c187 else c188) else (if i < 193 then c192 else (if i < 195 then c193 else c195))) else (if i < 198 then (if i < 197 then c196 else c197) else (if i < 199 then c198 else (if i < 200 then c199 else c200))))) else (if i < 214 then (if i < 207 then (if i < 204 then (if i < 203 then c202 else c203) else (if i < 205 then c204 else (if i < 206 then c205 else c206))) else (if i < 209 then (if i < 208 then c207 else c208) else (if i < 211 then c209 else (if i < 213 then c211 else c213)))) else (if i < 220 then (if i < 217 then (if i < 215 then c214 else c215) else (if i < 218 then c217 else (if i < 219 then c218 else c219))) else (if i < 222 then (if i < 221 then c220 else c221) else (if i < 224 then c222 else (if i < 225 then c224 else c225)))))) else (if i < 248 then (if i < 238 then (if i < 232 then (if i < 230 then (if i < 229 then c226 else c229) else (if i < 231 then c230 else c231)) else (if i < 234 then (if i < 233 then c232 else c233) else (if i < 236 then c234 else (if i < 237 then c236 else c237)))) else (if i < 243 then (if i < 240 then (if i < 239 then c238 else c239) else (if i < 241 then c240 else (if i < 242 then c241 else c242))) else (if i < 245 then (if i < 244 then c243 else c244) else (if i < 246 then c245 else (if i < 247 then c246 else c247))))) else (if i < 266 then (if i < 253 then (if i < 250 then (if i < 249 then c248 else c249) else (if i < 251 then c250 else (if i < 252 then c251 else c252))) else (if i < 257 then (if i < 254 then c253 else c254) else (if i < 258 then c257 else (if i < 265 then c258 else c265)))) else (if i < 277 then (if i < 272 then (if i < 271 then c266 else c271) else (if i < 275 then c272 else (if i < 276 then c275 else c276))) else (if i < 281 then (if i < 278 then c277 else c278) else (if i < 282 then c281 else (if i < 283 then c282 else c283))))))) else (if i < 331 then (if i < 303 then (if i < 293 then (if i < 288 then (if i < 286 then (if i < 285 then c284 else c285) else (if i < 287 then c286 else c287)) else (if i < 290 then (if i < 289 then c288 else c289) else (if i < 291 then c290 else (if i < 292 then c291 else c292)))) else (if i < 298 then (if i < 295 then (if i < 294 then c293 else c294) else (if i < 296 then c295 else (if i < 297 then c296 else c297))) else (if i < 300 then (if i < 299 then c298 else c299) else (if i < 301 then c300 else (if i < 302 then c301 else c302))))) else (if i < 321 then (if i < 310 then (if i < 305 then (if i < 304 then c303 else c304) else (if i < 306 then c305 else (if i < 309 then c306 else c309))) else (if i < 314 then (if i < 313 then c310 else c313) else (if i < 315 then c314 else (if i < 316 then c315 else c316)))) else (if i < 326 then (if i < 323 then (if i < 322 then c321 else c322) else (if i < 324 then c323 else (if i < 325 then c324 else c325))) else (if i < 328 then (if i < 327 then c326 else c327) else (if i < 329 then c328 else (if i < 330 then c329 else c330)))))) else (if i < 359 then (if i < 340 then (if i < 335 then (if i < 333 then (if i < 332 then c331 else c332) else (if i < 334 then c333 else c334)) else (if i < 337 then (if i < 336 then c335 else c336) else (if i < 338 then c337 else (if i < 339 then c338 else c339)))) else (if i < 354 then (if i < 351 then (if i < 346 then c340 else c346) else (if i < 352 then c351 else (if i < 353 then c352 else c353))) else (if i < 356 then (if i < 355 then c354 else c355) else (if i < 357 then c356 else (if i < 358 then c357 else c358))))) else (if i < 372 then (if i < 365 then (if i < 361 then (if i < 360 then c359 else c360) else (if i < 363 then c361 else (if i < 364 then c363 else c364))) else (if i < 367 then (if i < 366 then c365 else c366) else (if i < 368 then c367 else (if i < 371 then c368 else c371)))) else (if i < 378 then (if i < 375 then (if i < 374 then c372 else c374) else (if i < 376 then c375 else (if i < 377 then c376 else c377))) else (if i < 380 then (if i < 379 then c378 else c379) else (if i < 381 then c380 else (if i < 382 then c381 else c382)))))))))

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
theorem t45 : Sat v c45 := h 45
theorem t46 : Sat v c46 := h 46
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
theorem t119 : Sat v c119 := h 119
theorem t120 : Sat v c120 := h 120
theorem t121 : Sat v c121 := h 121
theorem t122 : Sat v c122 := h 122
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
theorem t192 : Sat v c192 := h 192
theorem t193 : Sat v c193 := h 193
theorem t195 : Sat v c195 := h 195
theorem t196 : Sat v c196 := h 196
theorem t197 : Sat v c197 := h 197
theorem t198 : Sat v c198 := h 198
theorem t199 : Sat v c199 := h 199
theorem t200 : Sat v c200 := h 200
theorem t202 : Sat v c202 := h 202
theorem t203 : Sat v c203 := h 203
theorem t204 : Sat v c204 := h 204
theorem t205 : Sat v c205 := h 205
theorem t206 : Sat v c206 := h 206
theorem t207 : Sat v c207 := h 207
theorem t208 : Sat v c208 := h 208
theorem t209 : Sat v c209 := h 209
theorem t211 : Sat v c211 := h 211
theorem t213 : Sat v c213 := h 213
theorem t214 : Sat v c214 := h 214
theorem t215 : Sat v c215 := h 215
theorem t217 : Sat v c217 := h 217
theorem t218 : Sat v c218 := h 218
theorem t219 : Sat v c219 := h 219
theorem t220 : Sat v c220 := h 220
theorem t221 : Sat v c221 := h 221
theorem t222 : Sat v c222 := h 222
theorem t224 : Sat v c224 := h 224
theorem t225 : Sat v c225 := h 225
theorem t226 : Sat v c226 := h 226
theorem t229 : Sat v c229 := h 229
theorem t230 : Sat v c230 := h 230
theorem t231 : Sat v c231 := h 231
theorem t232 : Sat v c232 := h 232
theorem t233 : Sat v c233 := h 233
theorem t234 : Sat v c234 := h 234
theorem t236 : Sat v c236 := h 236
theorem t237 : Sat v c237 := h 237
theorem t238 : Sat v c238 := h 238
theorem t239 : Sat v c239 := h 239
theorem t240 : Sat v c240 := h 240
theorem t241 : Sat v c241 := h 241
theorem t242 : Sat v c242 := h 242
theorem t243 : Sat v c243 := h 243
theorem t244 : Sat v c244 := h 244
theorem t245 : Sat v c245 := h 245
theorem t246 : Sat v c246 := h 246
theorem t247 : Sat v c247 := h 247
theorem t248 : Sat v c248 := h 248
theorem t249 : Sat v c249 := h 249
theorem t250 : Sat v c250 := h 250
theorem t251 : Sat v c251 := h 251
theorem t252 : Sat v c252 := h 252
theorem t253 : Sat v c253 := h 253
theorem t254 : Sat v c254 := h 254
theorem t257 : Sat v c257 := h 257
theorem t258 : Sat v c258 := h 258
theorem t265 : Sat v c265 := h 265
theorem t266 : Sat v c266 := h 266
theorem t271 : Sat v c271 := h 271
theorem t272 : Sat v c272 := h 272
theorem t275 : Sat v c275 := h 275
theorem t276 : Sat v c276 := h 276
theorem t277 : Sat v c277 := h 277
theorem t278 : Sat v c278 := h 278
theorem t281 : Sat v c281 := h 281
theorem t282 : Sat v c282 := h 282
theorem t283 : Sat v c283 := h 283
theorem t284 : Sat v c284 := h 284
theorem t285 : Sat v c285 := h 285
theorem t286 : Sat v c286 := h 286
theorem t287 : Sat v c287 := h 287
theorem t288 : Sat v c288 := h 288
theorem t289 : Sat v c289 := h 289
theorem t290 : Sat v c290 := h 290
theorem t291 : Sat v c291 := h 291
theorem t292 : Sat v c292 := h 292
theorem t293 : Sat v c293 := h 293
theorem t294 : Sat v c294 := h 294
theorem t295 : Sat v c295 := h 295
theorem t296 : Sat v c296 := h 296
theorem t297 : Sat v c297 := h 297
theorem t298 : Sat v c298 := h 298
theorem t299 : Sat v c299 := h 299
theorem t300 : Sat v c300 := h 300
theorem t301 : Sat v c301 := h 301
theorem t302 : Sat v c302 := h 302
theorem t303 : Sat v c303 := h 303
theorem t304 : Sat v c304 := h 304
theorem t305 : Sat v c305 := h 305
theorem t306 : Sat v c306 := h 306
theorem t309 : Sat v c309 := h 309
theorem t310 : Sat v c310 := h 310
theorem t313 : Sat v c313 := h 313
theorem t314 : Sat v c314 := h 314
theorem t315 : Sat v c315 := h 315
theorem t316 : Sat v c316 := h 316
theorem t321 : Sat v c321 := h 321
theorem t322 : Sat v c322 := h 322
theorem t323 : Sat v c323 := h 323
theorem t324 : Sat v c324 := h 324
theorem t325 : Sat v c325 := h 325
theorem t326 : Sat v c326 := h 326
theorem t327 : Sat v c327 := h 327
theorem t328 : Sat v c328 := h 328
theorem t329 : Sat v c329 := h 329
theorem t330 : Sat v c330 := h 330
theorem t331 : Sat v c331 := h 331
theorem t332 : Sat v c332 := h 332
theorem t333 : Sat v c333 := h 333
theorem t334 : Sat v c334 := h 334
theorem t335 : Sat v c335 := h 335
theorem t336 : Sat v c336 := h 336
theorem t337 : Sat v c337 := h 337
theorem t338 : Sat v c338 := h 338
theorem t339 : Sat v c339 := h 339
theorem t340 : Sat v c340 := h 340
theorem t346 : Sat v c346 := h 346
theorem t351 : Sat v c351 := h 351
theorem t352 : Sat v c352 := h 352
theorem t353 : Sat v c353 := h 353
theorem t354 : Sat v c354 := h 354
theorem t355 : Sat v c355 := h 355
theorem t356 : Sat v c356 := h 356
theorem t357 : Sat v c357 := h 357
theorem t358 : Sat v c358 := h 358
theorem t359 : Sat v c359 := h 359
theorem t360 : Sat v c360 := h 360
theorem t361 : Sat v c361 := h 361
theorem t363 : Sat v c363 := h 363
theorem t364 : Sat v c364 := h 364
theorem t365 : Sat v c365 := h 365
theorem t366 : Sat v c366 := h 366
theorem t367 : Sat v c367 := h 367
theorem t368 : Sat v c368 := h 368
theorem t371 : Sat v c371 := h 371
theorem t372 : Sat v c372 := h 372
theorem t374 : Sat v c374 := h 374
theorem t375 : Sat v c375 := h 375
theorem t376 : Sat v c376 := h 376
theorem t377 : Sat v c377 := h 377
theorem t378 : Sat v c378 := h 378
theorem t379 : Sat v c379 := h 379
theorem t380 : Sat v c380 := h 380
theorem t381 : Sat v c381 := h 381
theorem t382 : Sat v c382 := h 382
theorem t383 : Sat v c383 := rupSound (a:=c383) (hs:=[c188,c174,c186,c27]) (by decide +kernel) (parents_cons (t188 v h) (parents_cons (t174 v h) (parents_cons (t186 v h) (parents_cons (t27 v h) (parents_nil v)))))
theorem t384 : Sat v c384 := rupSound (a:=c384) (hs:=[c1,c25,c10]) (by decide +kernel) (parents_cons (t1 v h) (parents_cons (t25 v h) (parents_cons (t10 v h) (parents_nil v))))
theorem t386 : Sat v c386 := rupSound (a:=c386) (hs:=[c12,c102,c99,c2,c10,c63]) (by decide +kernel) (parents_cons (t12 v h) (parents_cons (t102 v h) (parents_cons (t99 v h) (parents_cons (t2 v h) (parents_cons (t10 v h) (parents_cons (t63 v h) (parents_nil v)))))))
theorem t387 : Sat v c387 := rupSound (a:=c387) (hs:=[c1,c384,c10,c126,c63,c121,c374]) (by decide +kernel) (parents_cons (t1 v h) (parents_cons (t384 v h) (parents_cons (t10 v h) (parents_cons (t126 v h) (parents_cons (t63 v h) (parents_cons (t121 v h) (parents_cons (t374 v h) (parents_nil v))))))))
theorem t390 : Sat v c390 := rupSound (a:=c390) (hs:=[c12,c386,c324,c172,c63,c22,c300,c147]) (by decide +kernel) (parents_cons (t12 v h) (parents_cons (t386 v h) (parents_cons (t324 v h) (parents_cons (t172 v h) (parents_cons (t63 v h) (parents_cons (t22 v h) (parents_cons (t300 v h) (parents_cons (t147 v h) (parents_nil v)))))))))
theorem t391 : Sat v c391 := rupSound (a:=c391) (hs:=[c324,c110,c384]) (by decide +kernel) (parents_cons (t324 v h) (parents_cons (t110 v h) (parents_cons (t384 v h) (parents_nil v))))
theorem t392 : Sat v c392 := rupSound (a:=c392) (hs:=[c1,c10,c63,c72,c214,c246,c59,c27,c93,c234,c238,c51]) (by decide +kernel) (parents_cons (t1 v h) (parents_cons (t10 v h) (parents_cons (t63 v h) (parents_cons (t72 v h) (parents_cons (t214 v h) (parents_cons (t246 v h) (parents_cons (t59 v h) (parents_cons (t27 v h) (parents_cons (t93 v h) (parents_cons (t234 v h) (parents_cons (t238 v h) (parents_cons (t51 v h) (parents_nil v)))))))))))))
theorem t393 : Sat v c393 := rupSound (a:=c393) (hs:=[c390,c391,c392,c14,c364,c25,c22,c173,c137,c18,c161,c182,c5]) (by decide +kernel) (parents_cons (t390 v h) (parents_cons (t391 v h) (parents_cons (t392 v h) (parents_cons (t14 v h) (parents_cons (t364 v h) (parents_cons (t25 v h) (parents_cons (t22 v h) (parents_cons (t173 v h) (parents_cons (t137 v h) (parents_cons (t18 v h) (parents_cons (t161 v h) (parents_cons (t182 v h) (parents_cons (t5 v h) (parents_nil v))))))))))))))
theorem t394 : Sat v c394 := rupSound (a:=c394) (hs:=[c137,c18,c157,c5,c106]) (by decide +kernel) (parents_cons (t137 v h) (parents_cons (t18 v h) (parents_cons (t157 v h) (parents_cons (t5 v h) (parents_cons (t106 v h) (parents_nil v))))))
theorem t395 : Sat v c395 := rupSound (a:=c395) (hs:=[c393,c101,c392,c14,c25,c10,c22,c394,c20,c161,c170,c298,c151]) (by decide +kernel) (parents_cons (t393 v h) (parents_cons (t101 v h) (parents_cons (t392 v h) (parents_cons (t14 v h) (parents_cons (t25 v h) (parents_cons (t10 v h) (parents_cons (t22 v h) (parents_cons (t394 v h) (parents_cons (t20 v h) (parents_cons (t161 v h) (parents_cons (t170 v h) (parents_cons (t298 v h) (parents_cons (t151 v h) (parents_nil v))))))))))))))
theorem t396 : Sat v c396 := rupSound (a:=c396) (hs:=[c173,c187,c186]) (by decide +kernel) (parents_cons (t173 v h) (parents_cons (t187 v h) (parents_cons (t186 v h) (parents_nil v))))
theorem t397 : Sat v c397 := rupSound (a:=c397) (hs:=[c22,c200,c396,c172,c300,c147]) (by decide +kernel) (parents_cons (t22 v h) (parents_cons (t200 v h) (parents_cons (t396 v h) (parents_cons (t172 v h) (parents_cons (t300 v h) (parents_cons (t147 v h) (parents_nil v)))))))
theorem t398 : Sat v c398 := rupSound (a:=c398) (hs:=[c395,c96,c12,c397,c63,c93,c76,c2,c252,c59,c240,c396,c328,c121,c137,c18,c157,c5,c202]) (by decide +kernel) (parents_cons (t395 v h) (parents_cons (t96 v h) (parents_cons (t12 v h) (parents_cons (t397 v h) (parents_cons (t63 v h) (parents_cons (t93 v h) (parents_cons (t76 v h) (parents_cons (t2 v h) (parents_cons (t252 v h) (parents_cons (t59 v h) (parents_cons (t240 v h) (parents_cons (t396 v h) (parents_cons (t328 v h) (parents_cons (t121 v h) (parents_cons (t137 v h) (parents_cons (t18 v h) (parents_cons (t157 v h) (parents_cons (t5 v h) (parents_cons (t202 v h) (parents_nil v))))))))))))))))))))
theorem t399 : Sat v c399 := rupSound (a:=c399) (hs:=[c96,c397,c9,c93,c2,c246,c63]) (by decide +kernel) (parents_cons (t96 v h) (parents_cons (t397 v h) (parents_cons (t9 v h) (parents_cons (t93 v h) (parents_cons (t2 v h) (parents_cons (t246 v h) (parents_cons (t63 v h) (parents_nil v))))))))
theorem t400 : Sat v c400 := rupSound (a:=c400) (hs:=[c11,c72,c9,c59,c214,c246,c234,c27,c93,c51,c238]) (by decide +kernel) (parents_cons (t11 v h) (parents_cons (t72 v h) (parents_cons (t9 v h) (parents_cons (t59 v h) (parents_cons (t214 v h) (parents_cons (t246 v h) (parents_cons (t234 v h) (parents_cons (t27 v h) (parents_cons (t93 v h) (parents_cons (t51 v h) (parents_cons (t238 v h) (parents_nil v))))))))))))
theorem t401 : Sat v c401 := rupSound (a:=c401) (hs:=[c398,c399,c11,c400,c64,c22,c1,c27,c214]) (by decide +kernel) (parents_cons (t398 v h) (parents_cons (t399 v h) (parents_cons (t11 v h) (parents_cons (t400 v h) (parents_cons (t64 v h) (parents_cons (t22 v h) (parents_cons (t1 v h) (parents_cons (t27 v h) (parents_cons (t214 v h) (parents_nil v))))))))))
theorem t402 : Sat v c402 := rupSound (a:=c402) (hs:=[c64,c22,c1,c27,c214]) (by decide +kernel) (parents_cons (t64 v h) (parents_cons (t22 v h) (parents_cons (t1 v h) (parents_cons (t27 v h) (parents_cons (t214 v h) (parents_nil v))))))
theorem t403 : Sat v c403 := rupSound (a:=c403) (hs:=[c95,c11,c402,c9,c205,c214,c248,c27]) (by decide +kernel) (parents_cons (t95 v h) (parents_cons (t11 v h) (parents_cons (t402 v h) (parents_cons (t9 v h) (parents_cons (t205 v h) (parents_cons (t214 v h) (parents_cons (t248 v h) (parents_cons (t27 v h) (parents_nil v)))))))))
theorem t404 : Sat v c404 := rupSound (a:=c404) (hs:=[c403,c95,c25,c205,c14,c248,c1,c63,c27,c214]) (by decide +kernel) (parents_cons (t403 v h) (parents_cons (t95 v h) (parents_cons (t25 v h) (parents_cons (t205 v h) (parents_cons (t14 v h) (parents_cons (t248 v h) (parents_cons (t1 v h) (parents_cons (t63 v h) (parents_cons (t27 v h) (parents_cons (t214 v h) (parents_nil v)))))))))))
theorem t405 : Sat v c405 := rupSound (a:=c405) (hs:=[c95,c403,c404,c10,c94,c402,c245]) (by decide +kernel) (parents_cons (t95 v h) (parents_cons (t403 v h) (parents_cons (t404 v h) (parents_cons (t10 v h) (parents_cons (t94 v h) (parents_cons (t402 v h) (parents_cons (t245 v h) (parents_nil v))))))))
theorem t406 : Sat v c406 := rupSound (a:=c406) (hs:=[c405,c12,c63,c14,c76,c2,c203,c233,c74]) (by decide +kernel) (parents_cons (t405 v h) (parents_cons (t12 v h) (parents_cons (t63 v h) (parents_cons (t14 v h) (parents_cons (t76 v h) (parents_cons (t2 v h) (parents_cons (t203 v h) (parents_cons (t233 v h) (parents_cons (t74 v h) (parents_nil v))))))))))
theorem t407 : Sat v c407 := rupSound (a:=c407) (hs:=[c405,c397,c406,c9,c2,c13,c63,c198,c214,c396,c328,c137,c293,c146]) (by decide +kernel) (parents_cons (t405 v h) (parents_cons (t397 v h) (parents_cons (t406 v h) (parents_cons (t9 v h) (parents_cons (t2 v h) (parents_cons (t13 v h) (parents_cons (t63 v h) (parents_cons (t198 v h) (parents_cons (t214 v h) (parents_cons (t396 v h) (parents_cons (t328 v h) (parents_cons (t137 v h) (parents_cons (t293 v h) (parents_cons (t146 v h) (parents_nil v)))))))))))))))
theorem t408 : Sat v c408 := rupSound (a:=c408) (hs:=[c407,c401,c96,c397,c399,c93,c12,c252,c63,c76,c2,c59,c209,c240,c40,c15]) (by decide +kernel) (parents_cons (t407 v h) (parents_cons (t401 v h) (parents_cons (t96 v h) (parents_cons (t397 v h) (parents_cons (t399 v h) (parents_cons (t93 v h) (parents_cons (t12 v h) (parents_cons (t252 v h) (parents_cons (t63 v h) (parents_cons (t76 v h) (parents_cons (t2 v h) (parents_cons (t59 v h) (parents_cons (t209 v h) (parents_cons (t240 v h) (parents_cons (t40 v h) (parents_cons (t15 v h) (parents_nil v)))))))))))))))))
theorem t409 : Sat v c409 := rupSound (a:=c409) (hs:=[c14,c25,c324,c108,c101]) (by decide +kernel) (parents_cons (t14 v h) (parents_cons (t25 v h) (parents_cons (t324 v h) (parents_cons (t108 v h) (parents_cons (t101 v h) (parents_nil v))))))
theorem t410 : Sat v c410 := rupSound (a:=c410) (hs:=[c392,c14,c25,c10,c22,c15,c409,c99,c173,c106,c182,c157,c19,c6]) (by decide +kernel) (parents_cons (t392 v h) (parents_cons (t14 v h) (parents_cons (t25 v h) (parents_cons (t10 v h) (parents_cons (t22 v h) (parents_cons (t15 v h) (parents_cons (t409 v h) (parents_cons (t99 v h) (parents_cons (t173 v h) (parents_cons (t106 v h) (parents_cons (t182 v h) (parents_cons (t157 v h) (parents_cons (t19 v h) (parents_cons (t6 v h) (parents_nil v)))))))))))))))
theorem t411 : Sat v c411 := rupSound (a:=c411) (hs:=[c410,c11,c400,c402]) (by decide +kernel) (parents_cons (t410 v h) (parents_cons (t11 v h) (parents_cons (t400 v h) (parents_cons (t402 v h) (parents_nil v)))))
theorem t412 : Sat v c412 := rupSound (a:=c412) (hs:=[c401,c408,c411]) (by decide +kernel) (parents_cons (t401 v h) (parents_cons (t408 v h) (parents_cons (t411 v h) (parents_nil v))))
theorem t413 : Sat v c413 := rupSound (a:=c413) (hs:=[c407,c412]) (by decide +kernel) (parents_cons (t407 v h) (parents_cons (t412 v h) (parents_nil v)))
theorem t414 : Sat v c414 := rupSound (a:=c414) (hs:=[c11,c400,c402]) (by decide +kernel) (parents_cons (t11 v h) (parents_cons (t400 v h) (parents_cons (t402 v h) (parents_nil v))))
theorem t415 : Sat v c415 := rupSound (a:=c415) (hs:=[c414,c392,c14,c409,c25,c327,c22,c130,c291]) (by decide +kernel) (parents_cons (t414 v h) (parents_cons (t392 v h) (parents_cons (t14 v h) (parents_cons (t409 v h) (parents_cons (t25 v h) (parents_cons (t327 v h) (parents_cons (t22 v h) (parents_cons (t130 v h) (parents_cons (t291 v h) (parents_nil v))))))))))
theorem t416 : Sat v c416 := rupSound (a:=c416) (hs:=[c209,c15,c40]) (by decide +kernel) (parents_cons (t209 v h) (parents_cons (t15 v h) (parents_cons (t40 v h) (parents_nil v))))
theorem t417 : Sat v c417 := rupSound (a:=c417) (hs:=[c294,c20,c161,c164,c6,c377,c181,c156,c86,c309]) (by decide +kernel) (parents_cons (t294 v h) (parents_cons (t20 v h) (parents_cons (t161 v h) (parents_cons (t164 v h) (parents_cons (t6 v h) (parents_cons (t377 v h) (parents_cons (t181 v h) (parents_cons (t156 v h) (parents_cons (t86 v h) (parents_cons (t309 v h) (parents_nil v)))))))))))
theorem t418 : Sat v c418 := rupSound (a:=c418) (hs:=[c413,c415,c96,c397,c399,c93,c12,c390,c252,c63,c76,c2,c59,c240,c396,c416,c417,c339,c289,c383]) (by decide +kernel) (parents_cons (t413 v h) (parents_cons (t415 v h) (parents_cons (t96 v h) (parents_cons (t397 v h) (parents_cons (t399 v h) (parents_cons (t93 v h) (parents_cons (t12 v h) (parents_cons (t390 v h) (parents_cons (t252 v h) (parents_cons (t63 v h) (parents_cons (t76 v h) (parents_cons (t2 v h) (parents_cons (t59 v h) (parents_cons (t240 v h) (parents_cons (t396 v h) (parents_cons (t416 v h) (parents_cons (t417 v h) (parents_cons (t339 v h) (parents_cons (t289 v h) (parents_cons (t383 v h) (parents_nil v)))))))))))))))))))))
theorem t419 : Sat v c419 := rupSound (a:=c419) (hs:=[c2,c164,c158,c159]) (by decide +kernel) (parents_cons (t2 v h) (parents_cons (t164 v h) (parents_cons (t158 v h) (parents_cons (t159 v h) (parents_nil v)))))
theorem t420 : Sat v c420 := rupSound (a:=c420) (hs:=[c413,c418,c405,c397,c406,c9,c2,c13,c63,c198,c214,c396,c172,c100,c147,c135,c376,c363,c419,c161,c20,c306,c15]) (by decide +kernel) (parents_cons (t413 v h) (parents_cons (t418 v h) (parents_cons (t405 v h) (parents_cons (t397 v h) (parents_cons (t406 v h) (parents_cons (t9 v h) (parents_cons (t2 v h) (parents_cons (t13 v h) (parents_cons (t63 v h) (parents_cons (t198 v h) (parents_cons (t214 v h) (parents_cons (t396 v h) (parents_cons (t172 v h) (parents_cons (t100 v h) (parents_cons (t147 v h) (parents_cons (t135 v h) (parents_cons (t376 v h) (parents_cons (t363 v h) (parents_cons (t419 v h) (parents_cons (t161 v h) (parents_cons (t20 v h) (parents_cons (t306 v h) (parents_cons (t15 v h) (parents_nil v))))))))))))))))))))))))
theorem t421 : Sat v c421 := rupSound (a:=c421) (hs:=[c215,c15,c231,c92]) (by decide +kernel) (parents_cons (t215 v h) (parents_cons (t15 v h) (parents_cons (t231 v h) (parents_cons (t92 v h) (parents_nil v)))))
theorem t422 : Sat v c422 := rupSound (a:=c422) (hs:=[c405,c406,c9,c2,c419,c13,c63,c198,c214,c161,c421,c20,c121,c5,c306]) (by decide +kernel) (parents_cons (t405 v h) (parents_cons (t406 v h) (parents_cons (t9 v h) (parents_cons (t2 v h) (parents_cons (t419 v h) (parents_cons (t13 v h) (parents_cons (t63 v h) (parents_cons (t198 v h) (parents_cons (t214 v h) (parents_cons (t161 v h) (parents_cons (t421 v h) (parents_cons (t20 v h) (parents_cons (t121 v h) (parents_cons (t5 v h) (parents_cons (t306 v h) (parents_nil v))))))))))))))))
theorem t423 : Sat v c423 := rupSound (a:=c423) (hs:=[c26,c2,c10,c13]) (by decide +kernel) (parents_cons (t26 v h) (parents_cons (t2 v h) (parents_cons (t10 v h) (parents_cons (t13 v h) (parents_nil v)))))
theorem t424 : Sat v c424 := rupSound (a:=c424) (hs:=[c405,c422,c26,c22,c200,c215,c74,c94,c423,c233,c245,c76,c12,c13]) (by decide +kernel) (parents_cons (t405 v h) (parents_cons (t422 v h) (parents_cons (t26 v h) (parents_cons (t22 v h) (parents_cons (t200 v h) (parents_cons (t215 v h) (parents_cons (t74 v h) (parents_cons (t94 v h) (parents_cons (t423 v h) (parents_cons (t233 v h) (parents_cons (t245 v h) (parents_cons (t76 v h) (parents_cons (t12 v h) (parents_cons (t13 v h) (parents_nil v)))))))))))))))
theorem t425 : Sat v c425 := rupSound (a:=c425) (hs:=[c354,c70,c149]) (by decide +kernel) (parents_cons (t354 v h) (parents_cons (t70 v h) (parents_cons (t149 v h) (parents_nil v))))
theorem t426 : Sat v c426 := rupSound (a:=c426) (hs:=[c200,c22,c396,c13,c108,c12,c424,c96,c420,c157,c161,c165,c156,c20,c315,c137,c293,c287,c208,c144,c333,c296,c375,c425,c283,c35,c140,c286,c331,c366,c29,c219,c38]) (by decide +kernel) (parents_cons (t200 v h) (parents_cons (t22 v h) (parents_cons (t396 v h) (parents_cons (t13 v h) (parents_cons (t108 v h) (parents_cons (t12 v h) (parents_cons (t424 v h) (parents_cons (t96 v h) (parents_cons (t420 v h) (parents_cons (t157 v h) (parents_cons (t161 v h) (parents_cons (t165 v h) (parents_cons (t156 v h) (parents_cons (t20 v h) (parents_cons (t315 v h) (parents_cons (t137 v h) (parents_cons (t293 v h) (parents_cons (t287 v h) (parents_cons (t208 v h) (parents_cons (t144 v h) (parents_cons (t333 v h) (parents_cons (t296 v h) (parents_cons (t375 v h) (parents_cons (t425 v h) (parents_cons (t283 v h) (parents_cons (t35 v h) (parents_cons (t140 v h) (parents_cons (t286 v h) (parents_cons (t331 v h) (parents_cons (t366 v h) (parents_cons (t29 v h) (parents_cons (t219 v h) (parents_cons (t38 v h) (parents_nil v))))))))))))))))))))))))))))))))))
theorem t427 : Sat v c427 := rupSound (a:=c427) (hs:=[c22,c426,c18,c6,c137]) (by decide +kernel) (parents_cons (t22 v h) (parents_cons (t426 v h) (parents_cons (t18 v h) (parents_cons (t6 v h) (parents_cons (t137 v h) (parents_nil v))))))
theorem t428 : Sat v c428 := rupSound (a:=c428) (hs:=[c137,c5,c18]) (by decide +kernel) (parents_cons (t137 v h) (parents_cons (t5 v h) (parents_cons (t18 v h) (parents_nil v))))
theorem t429 : Sat v c429 := rupSound (a:=c429) (hs:=[c200,c22,c396,c184,c427,c428,c328,c20,c181]) (by decide +kernel) (parents_cons (t200 v h) (parents_cons (t22 v h) (parents_cons (t396 v h) (parents_cons (t184 v h) (parents_cons (t427 v h) (parents_cons (t428 v h) (parents_cons (t328 v h) (parents_cons (t20 v h) (parents_cons (t181 v h) (parents_nil v))))))))))
theorem t430 : Sat v c430 := rupSound (a:=c430) (hs:=[c22,c15,c130,c6,c17]) (by decide +kernel) (parents_cons (t22 v h) (parents_cons (t15 v h) (parents_cons (t130 v h) (parents_cons (t6 v h) (parents_cons (t17 v h) (parents_nil v))))))
theorem t431 : Sat v c431 := rupSound (a:=c431) (hs:=[c22,c225,c430,c19,c133,c352]) (by decide +kernel) (parents_cons (t22 v h) (parents_cons (t225 v h) (parents_cons (t430 v h) (parents_cons (t19 v h) (parents_cons (t133 v h) (parents_cons (t352 v h) (parents_nil v)))))))
theorem t432 : Sat v c432 := rupSound (a:=c432) (hs:=[c137,c287,c428,c208,c296,c333]) (by decide +kernel) (parents_cons (t137 v h) (parents_cons (t287 v h) (parents_cons (t428 v h) (parents_cons (t208 v h) (parents_cons (t296 v h) (parents_cons (t333 v h) (parents_nil v)))))))
theorem t433 : Sat v c433 := rupSound (a:=c433) (hs:=[c424,c96,c420,c22,c200,c206,c396,c431,c429,c64,c324,c211,c375,c108,c432,c328,c417]) (by decide +kernel) (parents_cons (t424 v h) (parents_cons (t96 v h) (parents_cons (t420 v h) (parents_cons (t22 v h) (parents_cons (t200 v h) (parents_cons (t206 v h) (parents_cons (t396 v h) (parents_cons (t431 v h) (parents_cons (t429 v h) (parents_cons (t64 v h) (parents_cons (t324 v h) (parents_cons (t211 v h) (parents_cons (t375 v h) (parents_cons (t108 v h) (parents_cons (t432 v h) (parents_cons (t328 v h) (parents_cons (t417 v h) (parents_nil v))))))))))))))))))
theorem t434 : Sat v c434 := rupSound (a:=c434) (hs:=[c324,c328,c417]) (by decide +kernel) (parents_cons (t324 v h) (parents_cons (t328 v h) (parents_cons (t417 v h) (parents_nil v))))
theorem t435 : Sat v c435 := rupSound (a:=c435) (hs:=[c424,c96,c93,c9,c252,c12,c63,c76,c59,c240,c396,c416,c434,c121,c137,c428,c202,c18,c157]) (by decide +kernel) (parents_cons (t424 v h) (parents_cons (t96 v h) (parents_cons (t93 v h) (parents_cons (t9 v h) (parents_cons (t252 v h) (parents_cons (t12 v h) (parents_cons (t63 v h) (parents_cons (t76 v h) (parents_cons (t59 v h) (parents_cons (t240 v h) (parents_cons (t396 v h) (parents_cons (t416 v h) (parents_cons (t434 v h) (parents_cons (t121 v h) (parents_cons (t137 v h) (parents_cons (t428 v h) (parents_cons (t202 v h) (parents_cons (t18 v h) (parents_cons (t157 v h) (parents_nil v))))))))))))))))))))
theorem t436 : Sat v c436 := rupSound (a:=c436) (hs:=[c435,c26,c433]) (by decide +kernel) (parents_cons (t435 v h) (parents_cons (t26 v h) (parents_cons (t433 v h) (parents_nil v))))
theorem t437 : Sat v c437 := rupSound (a:=c437) (hs:=[c424,c96,c436,c2,c423,c63,c93,c246]) (by decide +kernel) (parents_cons (t424 v h) (parents_cons (t96 v h) (parents_cons (t436 v h) (parents_cons (t2 v h) (parents_cons (t423 v h) (parents_cons (t63 v h) (parents_cons (t93 v h) (parents_cons (t246 v h) (parents_nil v)))))))))
theorem t439 : Sat v c439 := rupSound (a:=c439) (hs:=[c217,c141,c32]) (by decide +kernel) (parents_cons (t217 v h) (parents_cons (t141 v h) (parents_cons (t32 v h) (parents_nil v))))
theorem t440 : Sat v c440 := rupSound (a:=c440) (hs:=[c420,c424,c437,c414,c415,c392,c411,c14,c409,c25,c22,c402,c10,c27,c173,c99,c232,c394,c130,c364,c294,c20,c340,c161,c266,c6,c91,c82,c7,c168,c439,c34,c275,c278,c120,c381]) (by decide +kernel) (parents_cons (t420 v h) (parents_cons (t424 v h) (parents_cons (t437 v h) (parents_cons (t414 v h) (parents_cons (t415 v h) (parents_cons (t392 v h) (parents_cons (t411 v h) (parents_cons (t14 v h) (parents_cons (t409 v h) (parents_cons (t25 v h) (parents_cons (t22 v h) (parents_cons (t402 v h) (parents_cons (t10 v h) (parents_cons (t27 v h) (parents_cons (t173 v h) (parents_cons (t99 v h) (parents_cons (t232 v h) (parents_cons (t394 v h) (parents_cons (t130 v h) (parents_cons (t364 v h) (parents_cons (t294 v h) (parents_cons (t20 v h) (parents_cons (t340 v h) (parents_cons (t161 v h) (parents_cons (t266 v h) (parents_cons (t6 v h) (parents_cons (t91 v h) (parents_cons (t82 v h) (parents_cons (t7 v h) (parents_cons (t168 v h) (parents_cons (t439 v h) (parents_cons (t34 v h) (parents_cons (t275 v h) (parents_cons (t278 v h) (parents_cons (t120 v h) (parents_cons (t381 v h) (parents_nil v)))))))))))))))))))))))))))))))))))))
theorem t441 : Sat v c441 := rupSound (a:=c441) (hs:=[c22,c161,c278,c120,c381]) (by decide +kernel) (parents_cons (t22 v h) (parents_cons (t161 v h) (parents_cons (t278 v h) (parents_cons (t120 v h) (parents_cons (t381 v h) (parents_nil v))))))
theorem t442 : Sat v c442 := rupSound (a:=c442) (hs:=[c7,c275,c168]) (by decide +kernel) (parents_cons (t7 v h) (parents_cons (t275 v h) (parents_cons (t168 v h) (parents_nil v))))
theorem t443 : Sat v c443 := rupSound (a:=c443) (hs:=[c22,c173,c130,c294,c430,c291,c439,c232,c20,c364,c340,c161,c266,c6,c91,c82,c34,c441,c442,c170,c298,c151]) (by decide +kernel) (parents_cons (t22 v h) (parents_cons (t173 v h) (parents_cons (t130 v h) (parents_cons (t294 v h) (parents_cons (t430 v h) (parents_cons (t291 v h) (parents_cons (t439 v h) (parents_cons (t232 v h) (parents_cons (t20 v h) (parents_cons (t364 v h) (parents_cons (t340 v h) (parents_cons (t161 v h) (parents_cons (t266 v h) (parents_cons (t6 v h) (parents_cons (t91 v h) (parents_cons (t82 v h) (parents_cons (t34 v h) (parents_cons (t441 v h) (parents_cons (t442 v h) (parents_cons (t170 v h) (parents_cons (t298 v h) (parents_cons (t151 v h) (parents_nil v)))))))))))))))))))))))
theorem t444 : Sat v c444 := rupSound (a:=c444) (hs:=[c405,c22,c402,c27,c11,c10,c1,c409,c173,c99,c443,c327,c394,c15,c19,c182]) (by decide +kernel) (parents_cons (t405 v h) (parents_cons (t22 v h) (parents_cons (t402 v h) (parents_cons (t27 v h) (parents_cons (t11 v h) (parents_cons (t10 v h) (parents_cons (t1 v h) (parents_cons (t409 v h) (parents_cons (t173 v h) (parents_cons (t99 v h) (parents_cons (t443 v h) (parents_cons (t327 v h) (parents_cons (t394 v h) (parents_cons (t15 v h) (parents_cons (t19 v h) (parents_cons (t182 v h) (parents_nil v)))))))))))))))))
theorem t445 : Sat v c445 := rupSound (a:=c445) (hs:=[c25,c14,c11,c9,c214,c66,c27]) (by decide +kernel) (parents_cons (t25 v h) (parents_cons (t14 v h) (parents_cons (t11 v h) (parents_cons (t9 v h) (parents_cons (t214 v h) (parents_cons (t66 v h) (parents_cons (t27 v h) (parents_nil v))))))))
theorem t446 : Sat v c446 := rupSound (a:=c446) (hs:=[c93,c121,c133,c132]) (by decide +kernel) (parents_cons (t93 v h) (parents_cons (t121 v h) (parents_cons (t133 v h) (parents_cons (t132 v h) (parents_nil v)))))
theorem t447 : Sat v c447 := rupSound (a:=c447) (hs:=[c138,c162,c20,c17]) (by decide +kernel) (parents_cons (t138 v h) (parents_cons (t162 v h) (parents_cons (t20 v h) (parents_cons (t17 v h) (parents_nil v)))))
theorem t448 : Sat v c448 := rupSound (a:=c448) (hs:=[c174,c192,c323]) (by decide +kernel) (parents_cons (t174 v h) (parents_cons (t192 v h) (parents_cons (t323 v h) (parents_nil v))))
theorem t449 : Sat v c449 := rupSound (a:=c449) (hs:=[c153,c249,c254]) (by decide +kernel) (parents_cons (t153 v h) (parents_cons (t249 v h) (parents_cons (t254 v h) (parents_nil v))))
theorem t450 : Sat v c450 := rupSound (a:=c450) (hs:=[c114,c286,c103]) (by decide +kernel) (parents_cons (t114 v h) (parents_cons (t286 v h) (parents_cons (t103 v h) (parents_nil v))))
theorem t451 : Sat v c451 := rupSound (a:=c451) (hs:=[c440,c405,c444,c25,c445,c1,c63,c214,c246,c27,c93,c446,c128,c138,c447,c303,c16,c226,c448,c185,c181,c338,c328,c107,c126,c357,c236,c54,c367,c166,c163,c272,c449,c332,c229,c196,c450,c115,c111,c346]) (by decide +kernel) (parents_cons (t440 v h) (parents_cons (t405 v h) (parents_cons (t444 v h) (parents_cons (t25 v h) (parents_cons (t445 v h) (parents_cons (t1 v h) (parents_cons (t63 v h) (parents_cons (t214 v h) (parents_cons (t246 v h) (parents_cons (t27 v h) (parents_cons (t93 v h) (parents_cons (t446 v h) (parents_cons (t128 v h) (parents_cons (t138 v h) (parents_cons (t447 v h) (parents_cons (t303 v h) (parents_cons (t16 v h) (parents_cons (t226 v h) (parents_cons (t448 v h) (parents_cons (t185 v h) (parents_cons (t181 v h) (parents_cons (t338 v h) (parents_cons (t328 v h) (parents_cons (t107 v h) (parents_cons (t126 v h) (parents_cons (t357 v h) (parents_cons (t236 v h) (parents_cons (t54 v h) (parents_cons (t367 v h) (parents_cons (t166 v h) (parents_cons (t163 v h) (parents_cons (t272 v h) (parents_cons (t449 v h) (parents_cons (t332 v h) (parents_cons (t229 v h) (parents_cons (t196 v h) (parents_cons (t450 v h) (parents_cons (t115 v h) (parents_cons (t111 v h) (parents_cons (t346 v h) (parents_nil v)))))))))))))))))))))))))))))))))))))))))
theorem t453 : Sat v c453 := rupSound (a:=c453) (hs:=[c128,c134,c131]) (by decide +kernel) (parents_cons (t128 v h) (parents_cons (t134 v h) (parents_cons (t131 v h) (parents_nil v))))
theorem t454 : Sat v c454 := rupSound (a:=c454) (hs:=[c5,c121,c12,c63,c2,c157,c202]) (by decide +kernel) (parents_cons (t5 v h) (parents_cons (t121 v h) (parents_cons (t12 v h) (parents_cons (t63 v h) (parents_cons (t2 v h) (parents_cons (t157 v h) (parents_cons (t202 v h) (parents_nil v))))))))
theorem t455 : Sat v c455 := rupSound (a:=c455) (hs:=[c93,c453,c121,c5,c306,c16,c19]) (by decide +kernel) (parents_cons (t93 v h) (parents_cons (t453 v h) (parents_cons (t121 v h) (parents_cons (t5 v h) (parents_cons (t306 v h) (parents_cons (t16 v h) (parents_cons (t19 v h) (parents_nil v))))))))
theorem t456 : Sat v c456 := rupSound (a:=c456) (hs:=[c121,c5,c306]) (by decide +kernel) (parents_cons (t121 v h) (parents_cons (t5 v h) (parents_cons (t306 v h) (parents_nil v))))
theorem t457 : Sat v c457 := rupSound (a:=c457) (hs:=[c93,c455,c161,c456,c134,c20,c131,c15,c306]) (by decide +kernel) (parents_cons (t93 v h) (parents_cons (t455 v h) (parents_cons (t161 v h) (parents_cons (t456 v h) (parents_cons (t134 v h) (parents_cons (t20 v h) (parents_cons (t131 v h) (parents_cons (t15 v h) (parents_cons (t306 v h) (parents_nil v))))))))))
theorem t458 : Sat v c458 := rupSound (a:=c458) (hs:=[c2,c214,c63]) (by decide +kernel) (parents_cons (t2 v h) (parents_cons (t214 v h) (parents_cons (t63 v h) (parents_nil v))))
theorem t459 : Sat v c459 := rupSound (a:=c459) (hs:=[c457,c96,c161,c456,c20,c15,c421,c458,c9,c12,c63,c40,c294,c41]) (by decide +kernel) (parents_cons (t457 v h) (parents_cons (t96 v h) (parents_cons (t161 v h) (parents_cons (t456 v h) (parents_cons (t20 v h) (parents_cons (t15 v h) (parents_cons (t421 v h) (parents_cons (t458 v h) (parents_cons (t9 v h) (parents_cons (t12 v h) (parents_cons (t63 v h) (parents_cons (t40 v h) (parents_cons (t294 v h) (parents_cons (t41 v h) (parents_nil v)))))))))))))))
theorem t460 : Sat v c460 := rupSound (a:=c460) (hs:=[c63,c245,c2]) (by decide +kernel) (parents_cons (t63 v h) (parents_cons (t245 v h) (parents_cons (t2 v h) (parents_nil v))))
theorem t461 : Sat v c461 := rupSound (a:=c461) (hs:=[c457,c96,c459,c198,c248,c460,c12,c66,c13]) (by decide +kernel) (parents_cons (t457 v h) (parents_cons (t96 v h) (parents_cons (t459 v h) (parents_cons (t198 v h) (parents_cons (t248 v h) (parents_cons (t460 v h) (parents_cons (t12 v h) (parents_cons (t66 v h) (parents_cons (t13 v h) (parents_nil v))))))))))
theorem t462 : Sat v c462 := rupSound (a:=c462) (hs:=[c9,c63,c14,c203,c245,c248]) (by decide +kernel) (parents_cons (t9 v h) (parents_cons (t63 v h) (parents_cons (t14 v h) (parents_cons (t203 v h) (parents_cons (t245 v h) (parents_cons (t248 v h) (parents_nil v)))))))
theorem t464 : Sat v c464 := rupSound (a:=c464) (hs:=[c324,c326,c371]) (by decide +kernel) (parents_cons (t324 v h) (parents_cons (t326 v h) (parents_cons (t371 v h) (parents_nil v))))
theorem t465 : Sat v c465 := rupSound (a:=c465) (hs:=[c99,c327,c136]) (by decide +kernel) (parents_cons (t99 v h) (parents_cons (t327 v h) (parents_cons (t136 v h) (parents_nil v))))
theorem t466 : Sat v c466 := rupSound (a:=c466) (hs:=[c114,c464]) (by decide +kernel) (parents_cons (t114 v h) (parents_cons (t464 v h) (parents_nil v)))
theorem t467 : Sat v c467 := rupSound (a:=c467) (hs:=[c97,c365,c30]) (by decide +kernel) (parents_cons (t97 v h) (parents_cons (t365 v h) (parents_cons (t30 v h) (parents_nil v))))
theorem t468 : Sat v c468 := rupSound (a:=c468) (hs:=[c451,c461,c419,c9,c12,c63,c440,c28,c162,c55,c462,c96,c93,c453,c121,c19,c16,c91,c465,c174,c314,c181,c3,c322,c46,c466,c281,c467,c367,c58]) (by decide +kernel) (parents_cons (t451 v h) (parents_cons (t461 v h) (parents_cons (t419 v h) (parents_cons (t9 v h) (parents_cons (t12 v h) (parents_cons (t63 v h) (parents_cons (t440 v h) (parents_cons (t28 v h) (parents_cons (t162 v h) (parents_cons (t55 v h) (parents_cons (t462 v h) (parents_cons (t96 v h) (parents_cons (t93 v h) (parents_cons (t453 v h) (parents_cons (t121 v h) (parents_cons (t19 v h) (parents_cons (t16 v h) (parents_cons (t91 v h) (parents_cons (t465 v h) (parents_cons (t174 v h) (parents_cons (t314 v h) (parents_cons (t181 v h) (parents_cons (t3 v h) (parents_cons (t322 v h) (parents_cons (t46 v h) (parents_cons (t466 v h) (parents_cons (t281 v h) (parents_cons (t467 v h) (parents_cons (t367 v h) (parents_cons (t58 v h) (parents_nil v)))))))))))))))))))))))))))))))
theorem t469 : Sat v c469 := rupSound (a:=c469) (hs:=[c121,c137,c18,c15,c19,c306]) (by decide +kernel) (parents_cons (t121 v h) (parents_cons (t137 v h) (parents_cons (t18 v h) (parents_cons (t15 v h) (parents_cons (t19 v h) (parents_cons (t306 v h) (parents_nil v)))))))
theorem t470 : Sat v c470 := rupSound (a:=c470) (hs:=[c203,c93,c252]) (by decide +kernel) (parents_cons (t203 v h) (parents_cons (t93 v h) (parents_cons (t252 v h) (parents_nil v))))
theorem t471 : Sat v c471 := rupSound (a:=c471) (hs:=[c451,c461,c419,c9,c12,c63,c14,c468,c469,c6,c15,c434,c173,c396,c186,c86,c243,c84,c470,c96,c245,c77,c88]) (by decide +kernel) (parents_cons (t451 v h) (parents_cons (t461 v h) (parents_cons (t419 v h) (parents_cons (t9 v h) (parents_cons (t12 v h) (parents_cons (t63 v h) (parents_cons (t14 v h) (parents_cons (t468 v h) (parents_cons (t469 v h) (parents_cons (t6 v h) (parents_cons (t15 v h) (parents_cons (t434 v h) (parents_cons (t173 v h) (parents_cons (t396 v h) (parents_cons (t186 v h) (parents_cons (t86 v h) (parents_cons (t243 v h) (parents_cons (t84 v h) (parents_cons (t470 v h) (parents_cons (t96 v h) (parents_cons (t245 v h) (parents_cons (t77 v h) (parents_cons (t88 v h) (parents_nil v))))))))))))))))))))))))
theorem t472 : Sat v c472 := rupSound (a:=c472) (hs:=[c26,c12,c64,c13]) (by decide +kernel) (parents_cons (t26 v h) (parents_cons (t12 v h) (parents_cons (t64 v h) (parents_cons (t13 v h) (parents_nil v)))))
theorem t473 : Sat v c473 := rupSound (a:=c473) (hs:=[c215,c245,c94]) (by decide +kernel) (parents_cons (t215 v h) (parents_cons (t245 v h) (parents_cons (t94 v h) (parents_nil v))))
theorem t474 : Sat v c474 := rupSound (a:=c474) (hs:=[c164,c266,c159]) (by decide +kernel) (parents_cons (t164 v h) (parents_cons (t266 v h) (parents_cons (t159 v h) (parents_nil v))))
theorem t475 : Sat v c475 := rupSound (a:=c475) (hs:=[c451,c471,c22,c200,c423,c472,c473,c96,c206,c431,c396,c211,c108,c184,c397,c26,c474,c161,c157,c165,c20,c156,c137,c289,c432,c293,c315,c208,c375,c425,c144,c283,c35,c140,c286,c331,c366,c29,c219,c38]) (by decide +kernel) (parents_cons (t451 v h) (parents_cons (t471 v h) (parents_cons (t22 v h) (parents_cons (t200 v h) (parents_cons (t423 v h) (parents_cons (t472 v h) (parents_cons (t473 v h) (parents_cons (t96 v h) (parents_cons (t206 v h) (parents_cons (t431 v h) (parents_cons (t396 v h) (parents_cons (t211 v h) (parents_cons (t108 v h) (parents_cons (t184 v h) (parents_cons (t397 v h) (parents_cons (t26 v h) (parents_cons (t474 v h) (parents_cons (t161 v h) (parents_cons (t157 v h) (parents_cons (t165 v h) (parents_cons (t20 v h) (parents_cons (t156 v h) (parents_cons (t137 v h) (parents_cons (t289 v h) (parents_cons (t432 v h) (parents_cons (t293 v h) (parents_cons (t315 v h) (parents_cons (t208 v h) (parents_cons (t375 v h) (parents_cons (t425 v h) (parents_cons (t144 v h) (parents_cons (t283 v h) (parents_cons (t35 v h) (parents_cons (t140 v h) (parents_cons (t286 v h) (parents_cons (t331 v h) (parents_cons (t366 v h) (parents_cons (t29 v h) (parents_cons (t219 v h) (parents_cons (t38 v h) (parents_nil v)))))))))))))))))))))))))))))))))))))))))
theorem t476 : Sat v c476 := rupSound (a:=c476) (hs:=[c451,c471,c26,c22,c200,c397,c423,c396,c472,c211,c108,c473,c96,c206,c431,c475,c324,c434,c375,c432]) (by decide +kernel) (parents_cons (t451 v h) (parents_cons (t471 v h) (parents_cons (t26 v h) (parents_cons (t22 v h) (parents_cons (t200 v h) (parents_cons (t397 v h) (parents_cons (t423 v h) (parents_cons (t396 v h) (parents_cons (t472 v h) (parents_cons (t211 v h) (parents_cons (t108 v h) (parents_cons (t473 v h) (parents_cons (t96 v h) (parents_cons (t206 v h) (parents_cons (t431 v h) (parents_cons (t475 v h) (parents_cons (t324 v h) (parents_cons (t434 v h) (parents_cons (t375 v h) (parents_cons (t432 v h) (parents_nil v)))))))))))))))))))))
theorem t477 : Sat v c477 := rupSound (a:=c477) (hs:=[c423,c472,c213,c28,c96,c206,c247]) (by decide +kernel) (parents_cons (t423 v h) (parents_cons (t472 v h) (parents_cons (t213 v h) (parents_cons (t28 v h) (parents_cons (t96 v h) (parents_cons (t206 v h) (parents_cons (t247 v h) (parents_nil v))))))))
theorem t478 : Sat v c478 := rupSound (a:=c478) (hs:=[c188,c108,c337]) (by decide +kernel) (parents_cons (t188 v h) (parents_cons (t108 v h) (parents_cons (t337 v h) (parents_nil v))))
theorem t479 : Sat v c479 := rupSound (a:=c479) (hs:=[c127,c465]) (by decide +kernel) (parents_cons (t127 v h) (parents_cons (t465 v h) (parents_nil v)))
theorem t480 : Sat v c480 := rupSound (a:=c480) (hs:=[c94,c122,c134,c131]) (by decide +kernel) (parents_cons (t94 v h) (parents_cons (t122 v h) (parents_cons (t134 v h) (parents_cons (t131 v h) (parents_nil v)))))
theorem t481 : Sat v c481 := rupSound (a:=c481) (hs:=[c213,c478,c479]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t478 v h) (parents_cons (t479 v h) (parents_nil v))))
theorem t482 : Sat v c482 := rupSound (a:=c482) (hs:=[c109,c99,c102]) (by decide +kernel) (parents_cons (t109 v h) (parents_cons (t99 v h) (parents_cons (t102 v h) (parents_nil v))))
theorem t483 : Sat v c483 := rupSound (a:=c483) (hs:=[c18,c304,c161]) (by decide +kernel) (parents_cons (t18 v h) (parents_cons (t304 v h) (parents_cons (t161 v h) (parents_nil v))))
theorem t484 : Sat v c484 := rupSound (a:=c484) (hs:=[c157,c329,c160]) (by decide +kernel) (parents_cons (t157 v h) (parents_cons (t329 v h) (parents_cons (t160 v h) (parents_nil v))))
theorem t486 : Sat v c486 := rupSound (a:=c486) (hs:=[c112,c464]) (by decide +kernel) (parents_cons (t112 v h) (parents_cons (t464 v h) (parents_nil v)))
theorem t487 : Sat v c487 := rupSound (a:=c487) (hs:=[c52,c368,c73]) (by decide +kernel) (parents_cons (t52 v h) (parents_cons (t368 v h) (parents_cons (t73 v h) (parents_nil v))))
theorem t488 : Sat v c488 := rupSound (a:=c488) (hs:=[c53,c237,c358]) (by decide +kernel) (parents_cons (t53 v h) (parents_cons (t237 v h) (parents_cons (t358 v h) (parents_nil v))))
theorem t489 : Sat v c489 := rupSound (a:=c489) (hs:=[c331,c253,c154]) (by decide +kernel) (parents_cons (t331 v h) (parents_cons (t253 v h) (parents_cons (t154 v h) (parents_nil v))))
theorem t490 : Sat v c490 := rupSound (a:=c490) (hs:=[c26,c423,c472,c213,c28,c65,c477,c245,c94,c480,c137,c127,c481,c125,c482,c483,c15,c19,c225,c484,c164,c271,c486,c113,c488,c52,c487,c73,c489,c230,c250,c195,c285,c104]) (by decide +kernel) (parents_cons (t26 v h) (parents_cons (t423 v h) (parents_cons (t472 v h) (parents_cons (t213 v h) (parents_cons (t28 v h) (parents_cons (t65 v h) (parents_cons (t477 v h) (parents_cons (t245 v h) (parents_cons (t94 v h) (parents_cons (t480 v h) (parents_cons (t137 v h) (parents_cons (t127 v h) (parents_cons (t481 v h) (parents_cons (t125 v h) (parents_cons (t482 v h) (parents_cons (t483 v h) (parents_cons (t15 v h) (parents_cons (t19 v h) (parents_cons (t225 v h) (parents_cons (t484 v h) (parents_cons (t164 v h) (parents_cons (t271 v h) (parents_cons (t486 v h) (parents_cons (t113 v h) (parents_cons (t488 v h) (parents_cons (t52 v h) (parents_cons (t487 v h) (parents_cons (t73 v h) (parents_cons (t489 v h) (parents_cons (t230 v h) (parents_cons (t250 v h) (parents_cons (t195 v h) (parents_cons (t285 v h) (parents_cons (t104 v h) (parents_nil v)))))))))))))))))))))))))))))))))))
theorem t491 : Sat v c491 := rupSound (a:=c491) (hs:=[c174,c314,c175]) (by decide +kernel) (parents_cons (t174 v h) (parents_cons (t314 v h) (parents_cons (t175 v h) (parents_nil v))))
theorem t492 : Sat v c492 := rupSound (a:=c492) (hs:=[c476,c490,c93,c21,c162,c447,c5,c121,c454,c16,c9,c2,c63,c13,c246,c329,c336,c491,c323,c107,c102]) (by decide +kernel) (parents_cons (t476 v h) (parents_cons (t490 v h) (parents_cons (t93 v h) (parents_cons (t21 v h) (parents_cons (t162 v h) (parents_cons (t447 v h) (parents_cons (t5 v h) (parents_cons (t121 v h) (parents_cons (t454 v h) (parents_cons (t16 v h) (parents_cons (t9 v h) (parents_cons (t2 v h) (parents_cons (t63 v h) (parents_cons (t13 v h) (parents_cons (t246 v h) (parents_cons (t329 v h) (parents_cons (t336 v h) (parents_cons (t491 v h) (parents_cons (t323 v h) (parents_cons (t107 v h) (parents_cons (t102 v h) (parents_nil v))))))))))))))))))))))
theorem t493 : Sat v c493 := rupSound (a:=c493) (hs:=[c490,c21,c28,c9,c213,c12]) (by decide +kernel) (parents_cons (t490 v h) (parents_cons (t21 v h) (parents_cons (t28 v h) (parents_cons (t9 v h) (parents_cons (t213 v h) (parents_cons (t12 v h) (parents_nil v)))))))
theorem t494 : Sat v c494 := rupSound (a:=c494) (hs:=[c476,c490,c21,c28,c493,c419,c301,c447,c492,c5,c96,c16,c92,c231]) (by decide +kernel) (parents_cons (t476 v h) (parents_cons (t490 v h) (parents_cons (t21 v h) (parents_cons (t28 v h) (parents_cons (t493 v h) (parents_cons (t419 v h) (parents_cons (t301 v h) (parents_cons (t447 v h) (parents_cons (t492 v h) (parents_cons (t5 v h) (parents_cons (t96 v h) (parents_cons (t16 v h) (parents_cons (t92 v h) (parents_cons (t231 v h) (parents_nil v)))))))))))))))
theorem t495 : Sat v c495 := rupSound (a:=c495) (hs:=[c494,c25,c476,c21,c163,c301,c336,c447,c121,c5,c16,c491,c327,c183,c182]) (by decide +kernel) (parents_cons (t494 v h) (parents_cons (t25 v h) (parents_cons (t476 v h) (parents_cons (t21 v h) (parents_cons (t163 v h) (parents_cons (t301 v h) (parents_cons (t336 v h) (parents_cons (t447 v h) (parents_cons (t121 v h) (parents_cons (t5 v h) (parents_cons (t16 v h) (parents_cons (t491 v h) (parents_cons (t327 v h) (parents_cons (t183 v h) (parents_cons (t182 v h) (parents_nil v))))))))))))))))
theorem t496 : Sat v c496 := rupSound (a:=c496) (hs:=[c21,c162,c129,c19,c18]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t162 v h) (parents_cons (t129 v h) (parents_cons (t19 v h) (parents_cons (t18 v h) (parents_nil v))))))
theorem t497 : Sat v c497 := rupSound (a:=c497) (hs:=[c132,c226,c351]) (by decide +kernel) (parents_cons (t132 v h) (parents_cons (t226 v h) (parents_cons (t351 v h) (parents_nil v))))
theorem t498 : Sat v c498 := rupSound (a:=c498) (hs:=[c95,c93,c246]) (by decide +kernel) (parents_cons (t95 v h) (parents_cons (t93 v h) (parents_cons (t246 v h) (parents_nil v))))
theorem t499 : Sat v c499 := rupSound (a:=c499) (hs:=[c98,c224,c221]) (by decide +kernel) (parents_cons (t98 v h) (parents_cons (t224 v h) (parents_cons (t221 v h) (parents_nil v))))
theorem t500 : Sat v c500 := rupSound (a:=c500) (hs:=[c21,c299,c171,c148]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t299 v h) (parents_cons (t171 v h) (parents_cons (t148 v h) (parents_nil v)))))
theorem t501 : Sat v c501 := rupSound (a:=c501) (hs:=[c143,c220,c139,c284,c69,c353,c150]) (by decide +kernel) (parents_cons (t143 v h) (parents_cons (t220 v h) (parents_cons (t139 v h) (parents_cons (t284 v h) (parents_cons (t69 v h) (parents_cons (t353 v h) (parents_cons (t150 v h) (parents_nil v))))))))
theorem t502 : Sat v c502 := rupSound (a:=c502) (hs:=[c476,c21,c495,c162,c496,c6,c305,c138,c494,c25,c199,c80,c83,c124,c11,c498,c166,c497,c207,c336,c491,c183,c107,c290,c499,c365,c500,c334,c295,c376,c501,c323,c294]) (by decide +kernel) (parents_cons (t476 v h) (parents_cons (t21 v h) (parents_cons (t495 v h) (parents_cons (t162 v h) (parents_cons (t496 v h) (parents_cons (t6 v h) (parents_cons (t305 v h) (parents_cons (t138 v h) (parents_cons (t494 v h) (parents_cons (t25 v h) (parents_cons (t199 v h) (parents_cons (t80 v h) (parents_cons (t83 v h) (parents_cons (t124 v h) (parents_cons (t11 v h) (parents_cons (t498 v h) (parents_cons (t166 v h) (parents_cons (t497 v h) (parents_cons (t207 v h) (parents_cons (t336 v h) (parents_cons (t491 v h) (parents_cons (t183 v h) (parents_cons (t107 v h) (parents_cons (t290 v h) (parents_cons (t499 v h) (parents_cons (t365 v h) (parents_cons (t500 v h) (parents_cons (t334 v h) (parents_cons (t295 v h) (parents_cons (t376 v h) (parents_cons (t501 v h) (parents_cons (t323 v h) (parents_cons (t294 v h) (parents_nil v))))))))))))))))))))))))))))))))))
theorem t503 : Sat v c503 := rupSound (a:=c503) (hs:=[c494,c25,c502,c1,c9,c14]) (by decide +kernel) (parents_cons (t494 v h) (parents_cons (t25 v h) (parents_cons (t502 v h) (parents_cons (t1 v h) (parents_cons (t9 v h) (parents_cons (t14 v h) (parents_nil v)))))))
theorem t504 : Sat v c504 := rupSound (a:=c504) (hs:=[c122,c465]) (by decide +kernel) (parents_cons (t122 v h) (parents_cons (t465 v h) (parents_nil v)))
theorem t505 : Sat v c505 := rupSound (a:=c505) (hs:=[c1,c163,c157,c160]) (by decide +kernel) (parents_cons (t1 v h) (parents_cons (t163 v h) (parents_cons (t157 v h) (parents_cons (t160 v h) (parents_nil v)))))
theorem t506 : Sat v c506 := rupSound (a:=c506) (hs:=[c503,c494,c476,c1,c64,c11,c213,c478,c14,c197,c504,c505,c162,c305,c6,c16,c19]) (by decide +kernel) (parents_cons (t503 v h) (parents_cons (t494 v h) (parents_cons (t476 v h) (parents_cons (t1 v h) (parents_cons (t64 v h) (parents_cons (t11 v h) (parents_cons (t213 v h) (parents_cons (t478 v h) (parents_cons (t14 v h) (parents_cons (t197 v h) (parents_cons (t504 v h) (parents_cons (t505 v h) (parents_cons (t162 v h) (parents_cons (t305 v h) (parents_cons (t6 v h) (parents_cons (t16 v h) (parents_cons (t19 v h) (parents_nil v))))))))))))))))))
theorem t507 : Sat v c507 := rupSound (a:=c507) (hs:=[c16,c6,c19]) (by decide +kernel) (parents_cons (t16 v h) (parents_cons (t6 v h) (parents_cons (t19 v h) (parents_nil v))))
theorem t508 : Sat v c508 := rupSound (a:=c508) (hs:=[c503,c494,c506,c10,c11,c64,c476,c507,c305,c39,c122,c42,c293]) (by decide +kernel) (parents_cons (t503 v h) (parents_cons (t494 v h) (parents_cons (t506 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t64 v h) (parents_cons (t476 v h) (parents_cons (t507 v h) (parents_cons (t305 v h) (parents_cons (t39 v h) (parents_cons (t122 v h) (parents_cons (t42 v h) (parents_cons (t293 v h) (parents_nil v))))))))))))))
theorem t509 : Sat v c509 := rupSound (a:=c509) (hs:=[c19,c5,c16]) (by decide +kernel) (parents_cons (t19 v h) (parents_cons (t5 v h) (parents_cons (t16 v h) (parents_nil v))))
theorem t510 : Sat v c510 := rupSound (a:=c510) (hs:=[c503,c476,c508,c509,c122,c138,c305,c17,c16]) (by decide +kernel) (parents_cons (t503 v h) (parents_cons (t476 v h) (parents_cons (t508 v h) (parents_cons (t509 v h) (parents_cons (t122 v h) (parents_cons (t138 v h) (parents_cons (t305 v h) (parents_cons (t17 v h) (parents_cons (t16 v h) (parents_nil v))))))))))
theorem t511 : Sat v c511 := rupSound (a:=c511) (hs:=[c503,c506,c10,c94,c82,c241]) (by decide +kernel) (parents_cons (t503 v h) (parents_cons (t506 v h) (parents_cons (t10 v h) (parents_cons (t94 v h) (parents_cons (t82 v h) (parents_cons (t241 v h) (parents_nil v)))))))
theorem t512 : Sat v c512 := rupSound (a:=c512) (hs:=[c257,c379,c24]) (by decide +kernel) (parents_cons (t257 v h) (parents_cons (t379 v h) (parents_cons (t24 v h) (parents_nil v))))
theorem t513 : Sat v c513 := rupSound (a:=c513) (hs:=[c476,c503,c494,c506,c10,c11,c64,c75,c95,c73,c234]) (by decide +kernel) (parents_cons (t476 v h) (parents_cons (t503 v h) (parents_cons (t494 v h) (parents_cons (t506 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t64 v h) (parents_cons (t75 v h) (parents_cons (t95 v h) (parents_cons (t73 v h) (parents_cons (t234 v h) (parents_nil v))))))))))))
theorem t514 : Sat v c514 := rupSound (a:=c514) (hs:=[c503,c506,c10,c494,c11,c64,c13,c476,c94,c204,c511,c251]) (by decide +kernel) (parents_cons (t503 v h) (parents_cons (t506 v h) (parents_cons (t10 v h) (parents_cons (t494 v h) (parents_cons (t11 v h) (parents_cons (t64 v h) (parents_cons (t13 v h) (parents_cons (t476 v h) (parents_cons (t94 v h) (parents_cons (t204 v h) (parents_cons (t511 v h) (parents_cons (t251 v h) (parents_nil v)))))))))))))
theorem t515 : Sat v c515 := rupSound (a:=c515) (hs:=[c323,c327,c180,c512]) (by decide +kernel) (parents_cons (t323 v h) (parents_cons (t327 v h) (parents_cons (t180 v h) (parents_cons (t512 v h) (parents_nil v)))))
theorem t516 : Sat v c516 := rupSound (a:=c516) (hs:=[c174,c292,c193]) (by decide +kernel) (parents_cons (t174 v h) (parents_cons (t292 v h) (parents_cons (t193 v h) (parents_nil v))))
theorem t517 : Sat v c517 := rupSound (a:=c517) (hs:=[c503,c494,c506,c10,c11,c64,c510,c447,c293,c162,c5,c16,c17,c360,c514,c513,c13,c163,c336,c315,c356,c327,c515,c182,c4,c175]) (by decide +kernel) (parents_cons (t503 v h) (parents_cons (t494 v h) (parents_cons (t506 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t64 v h) (parents_cons (t510 v h) (parents_cons (t447 v h) (parents_cons (t293 v h) (parents_cons (t162 v h) (parents_cons (t5 v h) (parents_cons (t16 v h) (parents_cons (t17 v h) (parents_cons (t360 v h) (parents_cons (t514 v h) (parents_cons (t513 v h) (parents_cons (t13 v h) (parents_cons (t163 v h) (parents_cons (t336 v h) (parents_cons (t315 v h) (parents_cons (t356 v h) (parents_cons (t327 v h) (parents_cons (t515 v h) (parents_cons (t182 v h) (parents_cons (t4 v h) (parents_cons (t175 v h) (parents_nil v)))))))))))))))))))))))))))
theorem t518 : Sat v c518 := rupSound (a:=c518) (hs:=[c503,c506,c10,c494,c11,c64,c13,c476,c510,c162,c447,c163,c5,c336,c16,c17,c517,c491,c516]) (by decide +kernel) (parents_cons (t503 v h) (parents_cons (t506 v h) (parents_cons (t10 v h) (parents_cons (t494 v h) (parents_cons (t11 v h) (parents_cons (t64 v h) (parents_cons (t13 v h) (parents_cons (t476 v h) (parents_cons (t510 v h) (parents_cons (t162 v h) (parents_cons (t447 v h) (parents_cons (t163 v h) (parents_cons (t5 v h) (parents_cons (t336 v h) (parents_cons (t16 v h) (parents_cons (t17 v h) (parents_cons (t517 v h) (parents_cons (t491 v h) (parents_cons (t516 v h) (parents_nil v))))))))))))))))))))
theorem t519 : Sat v c519 := rupSound (a:=c519) (hs:=[c476,c494,c503,c506,c10,c11,c518,c27,c80,c514,c95,c247,c246]) (by decide +kernel) (parents_cons (t476 v h) (parents_cons (t494 v h) (parents_cons (t503 v h) (parents_cons (t506 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t518 v h) (parents_cons (t27 v h) (parents_cons (t80 v h) (parents_cons (t514 v h) (parents_cons (t95 v h) (parents_cons (t247 v h) (parents_cons (t246 v h) (parents_nil v))))))))))))))
theorem t520 : Sat v c520 := rupSound (a:=c520) (hs:=[c21,c490,c10,c11,c95,c247,c246]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t490 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t95 v h) (parents_cons (t247 v h) (parents_cons (t246 v h) (parents_nil v))))))))
theorem t521 : Sat v c521 := rupSound (a:=c521) (hs:=[c94,c132,c133]) (by decide +kernel) (parents_cons (t94 v h) (parents_cons (t132 v h) (parents_cons (t133 v h) (parents_nil v))))
theorem t522 : Sat v c522 := rupSound (a:=c522) (hs:=[c21,c127,c490,c521,c520,c1,c64,c409,c11]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t127 v h) (parents_cons (t490 v h) (parents_cons (t521 v h) (parents_cons (t520 v h) (parents_cons (t1 v h) (parents_cons (t64 v h) (parents_cons (t409 v h) (parents_cons (t11 v h) (parents_nil v))))))))))
theorem t523 : Sat v c523 := rupSound (a:=c523) (hs:=[c519,c522,c306,c121,c184,c289,c302,c505,c157,c26,c472,c200,c397,c106,c473,c79,c96,c206,c84,c165,c431,c432,c375,c324,c293,c144,c425,c283,c140,c219,c222,c366,c97]) (by decide +kernel) (parents_cons (t519 v h) (parents_cons (t522 v h) (parents_cons (t306 v h) (parents_cons (t121 v h) (parents_cons (t184 v h) (parents_cons (t289 v h) (parents_cons (t302 v h) (parents_cons (t505 v h) (parents_cons (t157 v h) (parents_cons (t26 v h) (parents_cons (t472 v h) (parents_cons (t200 v h) (parents_cons (t397 v h) (parents_cons (t106 v h) (parents_cons (t473 v h) (parents_cons (t79 v h) (parents_cons (t96 v h) (parents_cons (t206 v h) (parents_cons (t84 v h) (parents_cons (t165 v h) (parents_cons (t431 v h) (parents_cons (t432 v h) (parents_cons (t375 v h) (parents_cons (t324 v h) (parents_cons (t293 v h) (parents_cons (t144 v h) (parents_cons (t425 v h) (parents_cons (t283 v h) (parents_cons (t140 v h) (parents_cons (t219 v h) (parents_cons (t222 v h) (parents_cons (t366 v h) (parents_cons (t97 v h) (parents_nil v))))))))))))))))))))))))))))))))))
theorem t524 : Sat v c524 := rupSound (a:=c524) (hs:=[c522,c306,c121,c523,c423,c10,c402,c11]) (by decide +kernel) (parents_cons (t522 v h) (parents_cons (t306 v h) (parents_cons (t121 v h) (parents_cons (t523 v h) (parents_cons (t423 v h) (parents_cons (t10 v h) (parents_cons (t402 v h) (parents_cons (t11 v h) (parents_nil v)))))))))
theorem t525 : Sat v c525 := rupSound (a:=c525) (hs:=[c162,c22,c456]) (by decide +kernel) (parents_cons (t162 v h) (parents_cons (t22 v h) (parents_cons (t456 v h) (parents_nil v))))
theorem t526 : Sat v c526 := rupSound (a:=c526) (hs:=[c185,c199,c188]) (by decide +kernel) (parents_cons (t185 v h) (parents_cons (t199 v h) (parents_cons (t188 v h) (parents_nil v))))
theorem t527 : Sat v c527 := rupSound (a:=c527) (hs:=[c169,c297,c152]) (by decide +kernel) (parents_cons (t169 v h) (parents_cons (t297 v h) (parents_cons (t152 v h) (parents_nil v))))
theorem t528 : Sat v c528 := rupSound (a:=c528) (hs:=[c358,c368,c57]) (by decide +kernel) (parents_cons (t358 v h) (parents_cons (t368 v h) (parents_cons (t57 v h) (parents_nil v))))
theorem t529 : Sat v c529 := rupSound (a:=c529) (hs:=[c142,c218,c31]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t218 v h) (parents_cons (t31 v h) (parents_nil v))))
theorem t530 : Sat v c530 := rupSound (a:=c530) (hs:=[c519,c524,c162,c525,c527,c292,c174,c526,c28,c339,c454,c265,c446,c16,c2,c63,c293,c363,c246,c231,c92,c81,c8,c167,c529,c33,c276,c119,c277,c382]) (by decide +kernel) (parents_cons (t519 v h) (parents_cons (t524 v h) (parents_cons (t162 v h) (parents_cons (t525 v h) (parents_cons (t527 v h) (parents_cons (t292 v h) (parents_cons (t174 v h) (parents_cons (t526 v h) (parents_cons (t28 v h) (parents_cons (t339 v h) (parents_cons (t454 v h) (parents_cons (t265 v h) (parents_cons (t446 v h) (parents_cons (t16 v h) (parents_cons (t2 v h) (parents_cons (t63 v h) (parents_cons (t293 v h) (parents_cons (t363 v h) (parents_cons (t246 v h) (parents_cons (t231 v h) (parents_cons (t92 v h) (parents_cons (t81 v h) (parents_cons (t8 v h) (parents_cons (t167 v h) (parents_cons (t529 v h) (parents_cons (t33 v h) (parents_cons (t276 v h) (parents_cons (t119 v h) (parents_cons (t277 v h) (parents_cons (t382 v h) (parents_nil v)))))))))))))))))))))))))))))))
theorem t531 : Sat v c531 := rupSound (a:=c531) (hs:=[c524,c525,c174,c526,c530,c493]) (by decide +kernel) (parents_cons (t524 v h) (parents_cons (t525 v h) (parents_cons (t174 v h) (parents_cons (t526 v h) (parents_cons (t530 v h) (parents_cons (t493 v h) (parents_nil v)))))))
theorem t532 : Sat v c532 := rupSound (a:=c532) (hs:=[c519,c524,c162,c174,c525,c516,c85,c531,c490,c521,c505,c185,c95,c10,c11,c246,c244,c87,c83,c78]) (by decide +kernel) (parents_cons (t519 v h) (parents_cons (t524 v h) (parents_cons (t162 v h) (parents_cons (t174 v h) (parents_cons (t525 v h) (parents_cons (t516 v h) (parents_cons (t85 v h) (parents_cons (t531 v h) (parents_cons (t490 v h) (parents_cons (t521 v h) (parents_cons (t505 v h) (parents_cons (t185 v h) (parents_cons (t95 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t246 v h) (parents_cons (t244 v h) (parents_cons (t87 v h) (parents_cons (t83 v h) (parents_cons (t78 v h) (parents_nil v)))))))))))))))))))))
theorem t533 : Sat v c533 := rupSound (a:=c533) (hs:=[c519,c532,c327,c182,c173,c162,c525,c85,c183,c310,c490,c163,c505,c10,c11,c155,c64,c293,c323,c378]) (by decide +kernel) (parents_cons (t519 v h) (parents_cons (t532 v h) (parents_cons (t327 v h) (parents_cons (t182 v h) (parents_cons (t173 v h) (parents_cons (t162 v h) (parents_cons (t525 v h) (parents_cons (t85 v h) (parents_cons (t183 v h) (parents_cons (t310 v h) (parents_cons (t490 v h) (parents_cons (t163 v h) (parents_cons (t505 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t155 v h) (parents_cons (t64 v h) (parents_cons (t293 v h) (parents_cons (t323 v h) (parents_cons (t378 v h) (parents_nil v)))))))))))))))))))))
theorem t534 : Sat v c534 := rupSound (a:=c534) (hs:=[c533,c5,c162,c18,c15]) (by decide +kernel) (parents_cons (t533 v h) (parents_cons (t5 v h) (parents_cons (t162 v h) (parents_cons (t18 v h) (parents_cons (t15 v h) (parents_nil v))))))
theorem t535 : Sat v c535 := rupSound (a:=c535) (hs:=[c75,c239,c60]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t239 v h) (parents_cons (t60 v h) (parents_nil v))))
theorem t537 : Sat v c537 := rupSound (a:=c537) (hs:=[c325,c113,c372]) (by decide +kernel) (parents_cons (t325 v h) (parents_cons (t113 v h) (parents_cons (t372 v h) (parents_nil v))))
theorem t538 : Sat v c538 := rupSound (a:=c538) (hs:=[c519,c534,c138,c130,c490,c20,c15,c6,c505,c10,c11,c64,c535,c480,c247,c92,c122,c173,c313,c323,c182,c321,c361,c4,c45,c537,c282,c528,c98,c366,c29]) (by decide +kernel) (parents_cons (t519 v h) (parents_cons (t534 v h) (parents_cons (t138 v h) (parents_cons (t130 v h) (parents_cons (t490 v h) (parents_cons (t20 v h) (parents_cons (t15 v h) (parents_cons (t6 v h) (parents_cons (t505 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t64 v h) (parents_cons (t535 v h) (parents_cons (t480 v h) (parents_cons (t247 v h) (parents_cons (t92 v h) (parents_cons (t122 v h) (parents_cons (t173 v h) (parents_cons (t313 v h) (parents_cons (t323 v h) (parents_cons (t182 v h) (parents_cons (t321 v h) (parents_cons (t361 v h) (parents_cons (t4 v h) (parents_cons (t45 v h) (parents_cons (t537 v h) (parents_cons (t282 v h) (parents_cons (t528 v h) (parents_cons (t98 v h) (parents_cons (t366 v h) (parents_cons (t29 v h) (parents_nil v))))))))))))))))))))))))))))))))
theorem t539 : Sat v c539 := rupSound (a:=c539) (hs:=[c534,c138,c20,c15,c6,c130,c122,c490,c505,c10,c538,c328,c100,c135]) (by decide +kernel) (parents_cons (t534 v h) (parents_cons (t138 v h) (parents_cons (t20 v h) (parents_cons (t15 v h) (parents_cons (t6 v h) (parents_cons (t130 v h) (parents_cons (t122 v h) (parents_cons (t490 v h) (parents_cons (t505 v h) (parents_cons (t10 v h) (parents_cons (t538 v h) (parents_cons (t328 v h) (parents_cons (t100 v h) (parents_cons (t135 v h) (parents_nil v)))))))))))))))
theorem t540 : Sat v c540 := rupSound (a:=c540) (hs:=[c534,c138,c20,c15,c6,c539,c21,c461,c27,c505,c445,c214,c63]) (by decide +kernel) (parents_cons (t534 v h) (parents_cons (t138 v h) (parents_cons (t20 v h) (parents_cons (t15 v h) (parents_cons (t6 v h) (parents_cons (t539 v h) (parents_cons (t21 v h) (parents_cons (t461 v h) (parents_cons (t27 v h) (parents_cons (t505 v h) (parents_cons (t445 v h) (parents_cons (t214 v h) (parents_cons (t63 v h) (parents_nil v))))))))))))))
theorem t541 : Sat v c541 := rupSound (a:=c541) (hs:=[c540,c138,c161,c18,c6,c15]) (by decide +kernel) (parents_cons (t540 v h) (parents_cons (t138 v h) (parents_cons (t161 v h) (parents_cons (t18 v h) (parents_cons (t6 v h) (parents_cons (t15 v h) (parents_nil v)))))))
theorem t542 : Sat v c542 := rupSound (a:=c542) (hs:=[c540,c541,c19,c18,c161,c509]) (by decide +kernel) (parents_cons (t540 v h) (parents_cons (t541 v h) (parents_cons (t19 v h) (parents_cons (t18 v h) (parents_cons (t161 v h) (parents_cons (t509 v h) (parents_nil v)))))))
theorem t543 : Sat v c543 := rupSound (a:=c543) (hs:=[c419,c445,c498,c63]) (by decide +kernel) (parents_cons (t419 v h) (parents_cons (t445 v h) (parents_cons (t498 v h) (parents_cons (t63 v h) (parents_nil v)))))
theorem t544 : Sat v c544 := rupSound (a:=c544) (hs:=[c1,c445]) (by decide +kernel) (parents_cons (t1 v h) (parents_cons (t445 v h) (parents_nil v)))
theorem t545 : Sat v c545 := rupSound (a:=c545) (hs:=[c542,c519,c137,c129,c446,c248,c543,c9,c544,c28,c79,c81,c242]) (by decide +kernel) (parents_cons (t542 v h) (parents_cons (t519 v h) (parents_cons (t137 v h) (parents_cons (t129 v h) (parents_cons (t446 v h) (parents_cons (t248 v h) (parents_cons (t543 v h) (parents_cons (t9 v h) (parents_cons (t544 v h) (parents_cons (t28 v h) (parents_cons (t79 v h) (parents_cons (t81 v h) (parents_cons (t242 v h) (parents_nil v))))))))))))))
theorem t546 : Sat v c546 := rupSound (a:=c546) (hs:=[c490,c1,c213,c64]) (by decide +kernel) (parents_cons (t490 v h) (parents_cons (t1 v h) (parents_cons (t213 v h) (parents_cons (t64 v h) (parents_nil v)))))
theorem t547 : Sat v c547 := rupSound (a:=c547) (hs:=[c542,c137,c19,c16,c509,c545,c22,c490,c305,c521,c91,c95,c232,c546,c10,c11,c64,c293,c39,c42]) (by decide +kernel) (parents_cons (t542 v h) (parents_cons (t137 v h) (parents_cons (t19 v h) (parents_cons (t16 v h) (parents_cons (t509 v h) (parents_cons (t545 v h) (parents_cons (t22 v h) (parents_cons (t490 v h) (parents_cons (t305 v h) (parents_cons (t521 v h) (parents_cons (t91 v h) (parents_cons (t95 v h) (parents_cons (t232 v h) (parents_cons (t546 v h) (parents_cons (t10 v h) (parents_cons (t11 v h) (parents_cons (t64 v h) (parents_cons (t293 v h) (parents_cons (t39 v h) (parents_cons (t42 v h) (parents_nil v)))))))))))))))))))))
theorem t548 : Sat v c548 := rupSound (a:=c548) (hs:=[c423,c10,c402,c11]) (by decide +kernel) (parents_cons (t423 v h) (parents_cons (t10 v h) (parents_cons (t402 v h) (parents_cons (t11 v h) (parents_nil v)))))
theorem t549 : Sat v c549 := rupSound (a:=c549) (hs:=[c519,c548,c22,c405,c27,c402,c1,c232,c11,c14,c91,c409,c330,c173,c313,c335,c176]) (by decide +kernel) (parents_cons (t519 v h) (parents_cons (t548 v h) (parents_cons (t22 v h) (parents_cons (t405 v h) (parents_cons (t27 v h) (parents_cons (t402 v h) (parents_cons (t1 v h) (parents_cons (t232 v h) (parents_cons (t11 v h) (parents_cons (t14 v h) (parents_cons (t91 v h) (parents_cons (t409 v h) (parents_cons (t330 v h) (parents_cons (t173 v h) (parents_cons (t313 v h) (parents_cons (t335 v h) (parents_cons (t176 v h) (parents_nil v))))))))))))))))))
theorem t550 : Sat v c550 := rupSound (a:=c550) (hs:=[c547,c6,c122,c305,c22,c430,c549,c472,c200,c164,c211,c396,c474,c266,c328,c324,c294,c377]) (by decide +kernel) (parents_cons (t547 v h) (parents_cons (t6 v h) (parents_cons (t122 v h) (parents_cons (t305 v h) (parents_cons (t22 v h) (parents_cons (t430 v h) (parents_cons (t549 v h) (parents_cons (t472 v h) (parents_cons (t200 v h) (parents_cons (t164 v h) (parents_cons (t211 v h) (parents_cons (t396 v h) (parents_cons (t474 v h) (parents_cons (t266 v h) (parents_cons (t328 v h) (parents_cons (t324 v h) (parents_cons (t294 v h) (parents_cons (t377 v h) (parents_nil v)))))))))))))))))))
theorem t552 : Sat v c552 := rupSound (a:=c552) (hs:=[c9,c12,c462,c96,c93,c453]) (by decide +kernel) (parents_cons (t9 v h) (parents_cons (t12 v h) (parents_cons (t462 v h) (parents_cons (t96 v h) (parents_cons (t93 v h) (parents_cons (t453 v h) (parents_nil v)))))))
theorem t553 : Sat v c553 := rupSound (a:=c553) (hs:=[c542,c519,c99,c291,c173,c136,c176,c313]) (by decide +kernel) (parents_cons (t542 v h) (parents_cons (t519 v h) (parents_cons (t99 v h) (parents_cons (t291 v h) (parents_cons (t173 v h) (parents_cons (t136 v h) (parents_cons (t176 v h) (parents_cons (t313 v h) (parents_nil v)))))))))
theorem t554 : Sat v c554 := rupSound (a:=c554) (hs:=[c519,c93,c470,c81,c242]) (by decide +kernel) (parents_cons (t519 v h) (parents_cons (t93 v h) (parents_cons (t470 v h) (parents_cons (t81 v h) (parents_cons (t242 v h) (parents_nil v))))))
theorem t555 : Sat v c555 := rupSound (a:=c555) (hs:=[c519,c542,c550,c547,c6,c164,c419,c9,c12,c63,c14,c294,c335,c359,c316,c355,c552,c15,c553,c328,c324,c181,c179,c176,c554,c96,c424,c3,c258,c380,c23]) (by decide +kernel) (parents_cons (t519 v h) (parents_cons (t542 v h) (parents_cons (t550 v h) (parents_cons (t547 v h) (parents_cons (t6 v h) (parents_cons (t164 v h) (parents_cons (t419 v h) (parents_cons (t9 v h) (parents_cons (t12 v h) (parents_cons (t63 v h) (parents_cons (t14 v h) (parents_cons (t294 v h) (parents_cons (t335 v h) (parents_cons (t359 v h) (parents_cons (t316 v h) (parents_cons (t355 v h) (parents_cons (t552 v h) (parents_cons (t15 v h) (parents_cons (t553 v h) (parents_cons (t328 v h) (parents_cons (t324 v h) (parents_cons (t181 v h) (parents_cons (t179 v h) (parents_cons (t176 v h) (parents_cons (t554 v h) (parents_cons (t96 v h) (parents_cons (t424 v h) (parents_cons (t3 v h) (parents_cons (t258 v h) (parents_cons (t380 v h) (parents_cons (t23 v h) (parents_nil v))))))))))))))))))))))))))))))))
theorem t556 : Sat v c556 := rupSound (a:=c556) (hs:=[c550,c555,c405,c445,c544,c158,c543,c159,c330]) (by decide +kernel) (parents_cons (t550 v h) (parents_cons (t555 v h) (parents_cons (t405 v h) (parents_cons (t445 v h) (parents_cons (t544 v h) (parents_cons (t158 v h) (parents_cons (t543 v h) (parents_cons (t159 v h) (parents_cons (t330 v h) (parents_nil v))))))))))
theorem t557 : Sat v c557 := rupSound (a:=c557) (hs:=[c547,c6,c39,c43,c42]) (by decide +kernel) (parents_cons (t547 v h) (parents_cons (t6 v h) (parents_cons (t39 v h) (parents_cons (t43 v h) (parents_cons (t42 v h) (parents_nil v))))))
theorem t558 : Sat v c558 := rupSound (a:=c558) (hs:=[c21,c174,c526]) (by decide +kernel) (parents_cons (t21 v h) (parents_cons (t174 v h) (parents_cons (t526 v h) (parents_nil v))))
theorem t559 : Sat v c559 := rupSound (a:=c559) (hs:=[c542,c556,c550,c558,c500,c25,c199,c547,c6,c305,c21,c124,c11,c498,c166,c497,c499,c207,c365,c30,c557,c294,c107,c288,c334,c295,c376,c501,c37,c36,c150,c69]) (by decide +kernel) (parents_cons (t542 v h) (parents_cons (t556 v h) (parents_cons (t550 v h) (parents_cons (t558 v h) (parents_cons (t500 v h) (parents_cons (t25 v h) (parents_cons (t199 v h) (parents_cons (t547 v h) (parents_cons (t6 v h) (parents_cons (t305 v h) (parents_cons (t21 v h) (parents_cons (t124 v h) (parents_cons (t11 v h) (parents_cons (t498 v h) (parents_cons (t166 v h) (parents_cons (t497 v h) (parents_cons (t499 v h) (parents_cons (t207 v h) (parents_cons (t365 v h) (parents_cons (t30 v h) (parents_cons (t557 v h) (parents_cons (t294 v h) (parents_cons (t107 v h) (parents_cons (t288 v h) (parents_cons (t334 v h) (parents_cons (t295 v h) (parents_cons (t376 v h) (parents_cons (t501 v h) (parents_cons (t37 v h) (parents_cons (t36 v h) (parents_cons (t150 v h) (parents_cons (t69 v h) (parents_nil v)))))))))))))))))))))))))))))))))
theorem t560 : Sat v c560 := rupSound (a:=c560) (hs:=[c550,c25,c559,c9,c1,c14]) (by decide +kernel) (parents_cons (t550 v h) (parents_cons (t25 v h) (parents_cons (t559 v h) (parents_cons (t9 v h) (parents_cons (t1 v h) (parents_cons (t14 v h) (parents_nil v)))))))
theorem t561 : Sat v c561 := rupSound (a:=c561) (hs:=[c556,c560,c493,c419]) (by decide +kernel) (parents_cons (t556 v h) (parents_cons (t560 v h) (parents_cons (t493 v h) (parents_cons (t419 v h) (parents_nil v)))))
theorem t562 : Sat v c562 := rupSound (a:=c562) (hs:=[c561,c301,c461]) (by decide +kernel) (parents_cons (t561 v h) (parents_cons (t301 v h) (parents_cons (t461 v h) (parents_nil v))))
theorem t563 : Sat v c563 := rupSound (a:=c563) (hs:=[c561,c161,c562,c22,c490]) (by decide +kernel) (parents_cons (t561 v h) (parents_cons (t161 v h) (parents_cons (t562 v h) (parents_cons (t22 v h) (parents_cons (t490 v h) (parents_nil v))))))
theorem t564 : Sat v c564 := rupSound (a:=c564) (hs:=[c542,c561,c17,c161,c16,c547,c301,c305,c122]) (by decide +kernel) (parents_cons (t542 v h) (parents_cons (t561 v h) (parents_cons (t17 v h) (parents_cons (t161 v h) (parents_cons (t16 v h) (parents_cons (t547 v h) (parents_cons (t301 v h) (parents_cons (t305 v h) (parents_cons (t122 v h) (parents_nil v))))))))))
theorem t565 : Sat v c565 := rupSound (a:=c565) (hs:=[c542,c547,c561,c161,c17,c16,c563,c163,c505,c564,c22,c457,c405,c445,c25,c226,c63,c448,c181,c328,c288,c323,c107,c387,c392,c272,c357,c236,c54,c367,c449,c332,c229,c196,c450,c111,c115,c346]) (by decide +kernel) (parents_cons (t542 v h) (parents_cons (t547 v h) (parents_cons (t561 v h) (parents_cons (t161 v h) (parents_cons (t17 v h) (parents_cons (t16 v h) (parents_cons (t563 v h) (parents_cons (t163 v h) (parents_cons (t505 v h) (parents_cons (t564 v h) (parents_cons (t22 v h) (parents_cons (t457 v h) (parents_cons (t405 v h) (parents_cons (t445 v h) (parents_cons (t25 v h) (parents_cons (t226 v h) (parents_cons (t63 v h) (parents_cons (t448 v h) (parents_cons (t181 v h) (parents_cons (t328 v h) (parents_cons (t288 v h) (parents_cons (t323 v h) (parents_cons (t107 v h) (parents_cons (t387 v h) (parents_cons (t392 v h) (parents_cons (t272 v h) (parents_cons (t357 v h) (parents_cons (t236 v h) (parents_cons (t54 v h) (parents_cons (t367 v h) (parents_cons (t449 v h) (parents_cons (t332 v h) (parents_cons (t229 v h) (parents_cons (t196 v h) (parents_cons (t450 v h) (parents_cons (t111 v h) (parents_cons (t115 v h) (parents_cons (t346 v h) (parents_nil v)))))))))))))))))))))))))))))))))))))))
theorem t566 : Sat v c566 := rupSound (a:=c566) (hs:=[c565,c542,c456,c17,c20]) (by decide +kernel) (parents_cons (t565 v h) (parents_cons (t542 v h) (parents_cons (t456 v h) (parents_cons (t17 v h) (parents_cons (t20 v h) (parents_nil v))))))
theorem t567 : Sat v c567 := rupSound (a:=c567) (hs:=[c565,c566,c162,c545,c20,c6,c15]) (by decide +kernel) (parents_cons (t565 v h) (parents_cons (t566 v h) (parents_cons (t162 v h) (parents_cons (t545 v h) (parents_cons (t20 v h) (parents_cons (t6 v h) (parents_cons (t15 v h) (parents_nil v))))))))
theorem t568 : Sat v c568 := rupSound (a:=c568) (hs:=[c565,c542,c302,c22,c17,c137,c20]) (by decide +kernel) (parents_cons (t565 v h) (parents_cons (t542 v h) (parents_cons (t302 v h) (parents_cons (t22 v h) (parents_cons (t17 v h) (parents_cons (t137 v h) (parents_cons (t20 v h) (parents_nil v))))))))
theorem t569 : Sat v c569 := rupSound (a:=c569) (hs:=[c567,c568]) (by decide +kernel) (parents_cons (t567 v h) (parents_cons (t568 v h) (parents_nil v)))
theorem t570 : Sat v c570 := rupSound (a:=c570) (hs:=[c542,c565,c569,c17,c304,c20,c127,c5,c16]) (by decide +kernel) (parents_cons (t542 v h) (parents_cons (t565 v h) (parents_cons (t569 v h) (parents_cons (t17 v h) (parents_cons (t304 v h) (parents_cons (t20 v h) (parents_cons (t127 v h) (parents_cons (t5 v h) (parents_cons (t16 v h) (parents_nil v))))))))))
theorem t571 : Sat v c571 := rupSound (a:=c571) (hs:=[c542,c565,c162,c137,c20,c6,c15]) (by decide +kernel) (parents_cons (t542 v h) (parents_cons (t565 v h) (parents_cons (t162 v h) (parents_cons (t137 v h) (parents_cons (t20 v h) (parents_cons (t6 v h) (parents_cons (t15 v h) (parents_nil v))))))))
theorem t572 : Sat v c572 := rupSound (a:=c572) (hs:=[c571,c542,c17]) (by decide +kernel) (parents_cons (t571 v h) (parents_cons (t542 v h) (parents_cons (t17 v h) (parents_nil v))))
theorem t573 : Sat v c573 := rupSound (a:=c573) (hs:=[c571,c570]) (by decide +kernel) (parents_cons (t571 v h) (parents_cons (t570 v h) (parents_nil v)))
theorem t574 : Sat v c574 := rupSound (a:=c574) (hs:=[c572,c565,c20]) (by decide +kernel) (parents_cons (t572 v h) (parents_cons (t565 v h) (parents_cons (t20 v h) (parents_nil v))))
theorem t575 : Sat v c575 := rupSound (a:=c575) (hs:=[c573,c574,c542,c569,c129]) (by decide +kernel) (parents_cons (t573 v h) (parents_cons (t574 v h) (parents_cons (t542 v h) (parents_cons (t569 v h) (parents_cons (t129 v h) (parents_nil v))))))
theorem no_assignment : False := by simpa [Sat,c575] using t575 v h
#print axioms no_assignment
end Case15
end PrimeCover
