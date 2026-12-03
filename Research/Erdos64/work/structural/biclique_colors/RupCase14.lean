import UnitProof

namespace PrimeCover
namespace Case14
set_option maxRecDepth 8192

def c1 : Clause := [(0,true),(10,true),(21,true)]
def c2 : Clause := [(21,false),(10,false),(0,false)]
def c3 : Clause := [(1,true),(6,true),(17,true)]
def c4 : Clause := [(17,false),(6,false),(1,false)]
def c5 : Clause := [(1,true),(13,true),(20,true)]
def c6 : Clause := [(20,false),(13,false),(1,false)]
def c7 : Clause := [(2,true),(9,true),(15,true)]
def c8 : Clause := [(15,false),(9,false),(2,false)]
def c9 : Clause := [(2,true),(12,true),(21,true)]
def c10 : Clause := [(21,false),(12,false),(2,false)]
def c11 : Clause := [(1,true),(2,true),(28,true),(29,true)]
def c12 : Clause := [(29,false),(28,false),(2,false),(1,false)]
def c13 : Clause := [(0,true),(4,true),(27,true)]
def c14 : Clause := [(27,false),(4,false),(0,false)]
def c15 : Clause := [(10,true),(14,true),(27,true)]
def c16 : Clause := [(27,false),(14,false),(10,false)]
def c17 : Clause := [(19,true),(21,true),(27,true)]
def c18 : Clause := [(27,false),(21,false),(19,false)]
def c19 : Clause := [(3,true),(4,true),(30,true)]
def c20 : Clause := [(30,false),(4,false),(3,false)]
def c21 : Clause := [(0,true),(5,true),(17,true)]
def c22 : Clause := [(17,false),(5,false),(0,false)]
def c23 : Clause := [(5,true),(10,true),(25,true)]
def c24 : Clause := [(25,false),(10,false),(5,false)]
def c25 : Clause := [(6,true),(13,true),(23,true)]
def c26 : Clause := [(23,false),(13,false),(6,false)]
def c27 : Clause := [(0,true),(6,true),(15,true),(26,true)]
def c28 : Clause := [(26,false),(15,false),(6,false),(0,false)]
def c29 : Clause := [(4,true),(7,true),(15,true)]
def c30 : Clause := [(15,false),(7,false),(4,false)]
def c31 : Clause := [(7,true),(14,true),(23,true)]
def c32 : Clause := [(23,false),(14,false),(7,false)]
def c33 : Clause := [(5,true),(7,true),(27,true),(29,true)]
def c34 : Clause := [(29,false),(27,false),(7,false),(5,false)]
def c35 : Clause := [(3,true),(8,true),(17,true)]
def c36 : Clause := [(17,false),(8,false),(3,false)]
def c37 : Clause := [(1,true),(9,true),(17,true),(28,true)]
def c38 : Clause := [(28,false),(17,false),(9,false),(1,false)]
def c39 : Clause := [(3,true),(9,true),(16,true)]
def c40 : Clause := [(16,false),(9,false),(3,false)]
def c41 : Clause := [(6,true),(9,true),(28,true)]
def c42 : Clause := [(28,false),(9,false),(6,false)]
def c43 : Clause := [(12,true),(13,true),(28,true)]
def c44 : Clause := [(28,false),(13,false),(12,false)]
def c45 : Clause := [(23,true),(24,true),(28,true)]
def c46 : Clause := [(28,false),(24,false),(23,false)]
def c47 : Clause := [(1,true),(10,true),(20,true),(26,true)]
def c48 : Clause := [(26,false),(20,false),(10,false),(1,false)]
def c49 : Clause := [(3,true),(10,true),(18,true)]
def c50 : Clause := [(18,false),(10,false),(3,false)]
def c51 : Clause := [(4,true),(10,true),(19,true)]
def c52 : Clause := [(19,false),(10,false),(4,false)]
def c53 : Clause := [(6,true),(10,true),(23,true),(26,true)]
def c54 : Clause := [(26,false),(23,false),(10,false),(6,false)]
def c55 : Clause := [(8,true),(10,true),(22,true)]
def c56 : Clause := [(22,false),(10,false),(8,false)]
def c57 : Clause := [(17,true),(18,true),(22,true)]
def c58 : Clause := [(22,false),(18,false),(17,false)]
def c59 : Clause := [(3,true),(11,true),(20,true)]
def c60 : Clause := [(20,false),(11,false),(3,false)]
def c61 : Clause := [(8,true),(11,true),(23,true)]
def c62 : Clause := [(23,false),(11,false),(8,false)]
def c63 : Clause := [(4,true),(11,true),(20,true),(30,true)]
def c64 : Clause := [(30,false),(20,false),(11,false),(4,false)]
def c65 : Clause := [(9,true),(12,true),(23,true)]
def c66 : Clause := [(23,false),(12,false),(9,false)]
def c67 : Clause := [(1,true),(12,true),(20,true),(28,true)]
def c68 : Clause := [(28,false),(20,false),(12,false),(1,false)]
def c69 : Clause := [(0,true),(13,true),(21,true),(26,true)]
def c71 : Clause := [(5,true),(13,true),(25,true),(26,true)]
def c73 : Clause := [(9,true),(13,true),(24,true)]
def c74 : Clause := [(24,false),(13,false),(9,false)]
def c75 : Clause := [(10,true),(13,true),(26,true)]
def c76 : Clause := [(26,false),(13,false),(10,false)]
def c77 : Clause := [(4,true),(14,true),(21,true)]
def c78 : Clause := [(21,false),(14,false),(4,false)]
def c79 : Clause := [(3,true),(14,true),(21,true),(30,true)]
def c80 : Clause := [(30,false),(21,false),(14,false),(3,false)]
def c81 : Clause := [(8,true),(14,true),(25,true),(30,true)]
def c82 : Clause := [(30,false),(25,false),(14,false),(8,false)]
def c83 : Clause := [(15,true),(21,true),(23,true)]
def c84 : Clause := [(23,false),(21,false),(15,false)]
def c85 : Clause := [(3,true),(11,true),(21,true),(29,true)]
def c86 : Clause := [(29,false),(21,false),(11,false),(3,false)]
def c87 : Clause := [(2,true),(7,true),(16,true),(30,true)]
def c88 : Clause := [(30,false),(16,false),(7,false),(2,false)]
def c89 : Clause := [(4,true),(7,true),(17,true),(29,true)]
def c90 : Clause := [(29,false),(17,false),(7,false),(4,false)]
def c91 : Clause := [(15,true),(17,true),(29,true)]
def c92 : Clause := [(29,false),(17,false),(15,false)]
def c93 : Clause := [(20,true),(21,true),(29,true)]
def c94 : Clause := [(29,false),(21,false),(20,false)]
def c95 : Clause := [(23,true),(25,true),(29,true)]
def c96 : Clause := [(29,false),(25,false),(23,false)]
def c97 : Clause := [(17,true),(20,true),(23,true)]
def c98 : Clause := [(23,false),(20,false),(17,false)]
def c99 : Clause := [(0,true),(10,true),(20,true),(29,true)]
def c100 : Clause := [(29,false),(20,false),(10,false),(0,false)]
def c101 : Clause := [(5,true),(10,true),(23,true),(29,true)]
def c102 : Clause := [(29,false),(23,false),(10,false),(5,false)]
def c103 : Clause := [(1,true),(13,true),(21,true),(29,true)]
def c104 : Clause := [(29,false),(21,false),(13,false),(1,false)]
def c105 : Clause := [(6,true),(13,true),(25,true),(29,true)]
def c106 : Clause := [(29,false),(25,false),(13,false),(6,false)]
def c107 : Clause := [(17,true),(21,true),(25,true)]
def c108 : Clause := [(25,false),(21,false),(17,false)]
def c109 : Clause := [(21,false),(25,false),(29,false)]
def c111 : Clause := [(10,false),(25,false),(29,false)]
def c112 : Clause := [(25,false),(26,false),(29,false)]
def c113 : Clause := [(10,true),(21,true),(25,true)]
def c114 : Clause := [(21,true),(26,false),(28,false),(29,false)]
def c115 : Clause := [(17,false),(1,false),(28,false),(29,false)]
def c116 : Clause := [(10,false),(26,false),(28,false),(29,false)]
def c117 : Clause := [(26,false),(27,false),(28,false),(29,false),(30,false)]
def c118 : Clause := [(6,false),(13,false),(28,false)]
def c119 : Clause := [(20,true),(1,true),(15,true),(26,true),(27,false),(28,false)]
def c120 : Clause := [(17,false),(26,true),(27,false),(28,false),(29,false)]
def c121 : Clause := [(25,false),(26,true),(29,false)]
def c122 : Clause := [(26,true),(27,false),(29,false),(28,false)]
def c123 : Clause := [(27,false),(28,false),(30,false),(29,false)]
def c124 : Clause := [(13,true),(23,false),(26,true),(29,false)]
def c125 : Clause := [(17,true),(26,true),(28,false),(29,false)]
def c126 : Clause := [(23,false),(26,true),(27,true),(28,false),(29,false)]
def c127 : Clause := [(26,true),(27,true),(28,false),(29,false)]
def c128 : Clause := [(28,false),(29,false),(30,false)]
def c129 : Clause := [(14,false),(23,false),(21,false)]
def c130 : Clause := [(3,true),(20,true),(17,true)]
def c131 : Clause := [(10,true),(7,false),(14,true),(25,true),(29,false)]
def c132 : Clause := [(17,true),(25,true),(29,false),(30,false)]
def c133 : Clause := [(10,false),(23,false),(26,false),(28,true)]
def c134 : Clause := [(3,true),(10,true),(23,false),(17,false)]
def c135 : Clause := [(23,false),(26,false),(29,false),(30,false)]
def c136 : Clause := [(4,true),(0,true),(5,false),(15,true),(29,false)]
def c137 : Clause := [(4,false),(23,true),(17,false),(29,false)]
def c138 : Clause := [(5,false),(4,true),(17,false),(29,false)]
def c139 : Clause := [(26,false),(29,false),(30,false)]
def c140 : Clause := [(23,true),(13,false),(15,true),(28,true)]
def c141 : Clause := [(4,true),(17,false),(26,true),(28,true),(29,false)]
def c142 : Clause := [(29,false),(30,false)]
def c143 : Clause := [(0,false),(21,false),(17,false),(25,true)]
def c144 : Clause := [(6,false),(17,false),(23,false)]
def c145 : Clause := [(17,false),(25,true),(29,true)]
def c146 : Clause := [(25,true),(29,true)]
def c147 : Clause := [(28,false),(1,false),(20,false),(23,false),(15,false)]
def c148 : Clause := [(6,true),(20,false),(23,false),(15,false),(17,true)]
def c150 : Clause := [(4,false),(21,true),(30,false)]
def c151 : Clause := [(23,false),(17,true),(30,false)]
def c152 : Clause := [(8,true),(23,true),(17,true)]
def c153 : Clause := [(10,true),(4,true),(14,true)]
def c154 : Clause := [(17,true),(30,false)]
def c155 : Clause := [(0,true),(30,false)]
def c156 : Clause := [(2,false),(7,false),(30,false)]
def c157 : Clause := [(1,true),(2,true),(30,false)]
def c158 : Clause := [(1,false),(30,false)]
def c159 : Clause := [(30,false)]
def c161 : Clause := [(21,false),(20,false),(17,false)]
def c162 : Clause := [(3,false),(20,false),(17,false),(23,true)]
def c163 : Clause := [(10,false),(7,true),(14,false),(29,true)]
def c164 : Clause := [(20,false),(17,false),(23,true)]
def c165 : Clause := [(29,true),(20,true),(17,false)]
def c166 : Clause := [(17,false),(23,true)]
def c167 : Clause := [(23,true),(13,false),(1,true)]
def c168 : Clause := [(28,true),(13,false),(1,true)]
def c169 : Clause := [(4,true),(17,false),(23,false)]
def c170 : Clause := [(14,false),(4,false),(28,false),(25,true),(29,false)]
def c171 : Clause := [(13,false),(1,true)]
def c172 : Clause := [(25,true),(17,true),(20,false)]
def c173 : Clause := [(23,false),(1,true)]
def c175 : Clause := [(29,false),(25,false)]
def c176 : Clause := [(10,false),(1,true)]
def c177 : Clause := [(4,false),(1,true)]
def c178 : Clause := [(13,true),(1,true)]
def c179 : Clause := [(1,true)]
def c180 : Clause := [(26,false),(4,true),(23,true),(21,false)]
def c181 : Clause := [(10,false),(23,true),(21,false)]
def c182 : Clause := [(23,true),(21,false)]
def c183 : Clause := [(2,false),(29,false),(21,false)]
def c184 : Clause := [(17,true),(10,true),(21,false)]
def c185 : Clause := [(10,true),(21,false)]
def c186 : Clause := [(26,false),(21,false)]
def c187 : Clause := [(23,false),(21,false)]
def c188 : Clause := [(21,false)]
def c189 : Clause := [(4,false),(10,false),(17,true)]
def c190 : Clause := [(10,false),(17,true)]
def c191 : Clause := [(17,true)]
def c192 : Clause := [(23,true)]
def c193 : Clause := [(20,false)]
def c194 : Clause := [(6,false)]
def c195 : Clause := [(4,true)]
def c196 : Clause := [(29,true)]
def c197 : Clause := [(15,false)]
def c198 : Clause := [(25,false)]
def c199 : Clause := [(28,false)]
def c201 : Clause := [(10,true)]
def c203 : Clause := [(26,false)]
def c204 : Clause := [(19,false)]
def c207 : Clause := [(0,true)]
def c209 : Clause := [(27,true)]
def c211 : Clause := []

def root (i : Nat) : Clause := (if i < 54 then (if i < 27 then (if i < 14 then (if i < 7 then (if i < 4 then (if i < 2 then c1 else (if i < 3 then c2 else c3)) else (if i < 5 then c4 else (if i < 6 then c5 else c6))) else (if i < 10 then (if i < 8 then c7 else (if i < 9 then c8 else c9)) else (if i < 12 then (if i < 11 then c10 else c11) else (if i < 13 then c12 else c13)))) else (if i < 20 then (if i < 17 then (if i < 15 then c14 else (if i < 16 then c15 else c16)) else (if i < 18 then c17 else (if i < 19 then c18 else c19))) else (if i < 23 then (if i < 21 then c20 else (if i < 22 then c21 else c22)) else (if i < 25 then (if i < 24 then c23 else c24) else (if i < 26 then c25 else c26))))) else (if i < 40 then (if i < 33 then (if i < 30 then (if i < 28 then c27 else (if i < 29 then c28 else c29)) else (if i < 31 then c30 else (if i < 32 then c31 else c32))) else (if i < 36 then (if i < 34 then c33 else (if i < 35 then c34 else c35)) else (if i < 38 then (if i < 37 then c36 else c37) else (if i < 39 then c38 else c39)))) else (if i < 47 then (if i < 43 then (if i < 41 then c40 else (if i < 42 then c41 else c42)) else (if i < 45 then (if i < 44 then c43 else c44) else (if i < 46 then c45 else c46))) else (if i < 50 then (if i < 48 then c47 else (if i < 49 then c48 else c49)) else (if i < 52 then (if i < 51 then c50 else c51) else (if i < 53 then c52 else c53)))))) else (if i < 82 then (if i < 67 then (if i < 60 then (if i < 57 then (if i < 55 then c54 else (if i < 56 then c55 else c56)) else (if i < 58 then c57 else (if i < 59 then c58 else c59))) else (if i < 63 then (if i < 61 then c60 else (if i < 62 then c61 else c62)) else (if i < 65 then (if i < 64 then c63 else c64) else (if i < 66 then c65 else c66)))) else (if i < 75 then (if i < 71 then (if i < 68 then c67 else (if i < 69 then c68 else c69)) else (if i < 73 then c71 else (if i < 74 then c73 else c74))) else (if i < 78 then (if i < 76 then c75 else (if i < 77 then c76 else c77)) else (if i < 80 then (if i < 79 then c78 else c79) else (if i < 81 then c80 else c81))))) else (if i < 95 then (if i < 88 then (if i < 85 then (if i < 83 then c82 else (if i < 84 then c83 else c84)) else (if i < 86 then c85 else (if i < 87 then c86 else c87))) else (if i < 91 then (if i < 89 then c88 else (if i < 90 then c89 else c90)) else (if i < 93 then (if i < 92 then c91 else c92) else (if i < 94 then c93 else c94)))) else (if i < 102 then (if i < 98 then (if i < 96 then c95 else (if i < 97 then c96 else c97)) else (if i < 100 then (if i < 99 then c98 else c99) else (if i < 101 then c100 else c101))) else (if i < 105 then (if i < 103 then c102 else (if i < 104 then c103 else c104)) else (if i < 107 then (if i < 106 then c105 else c106) else (if i < 108 then c107 else c108)))))))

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
theorem t71 : Sat v c71 := h 71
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
theorem t109 : Sat v c109 := rupSound (a:=c109) (hs:=[c96,c94,c108,c97]) (by decide +kernel) (parents_cons (t96 v h) (parents_cons (t94 v h) (parents_cons (t108 v h) (parents_cons (t97 v h) (parents_nil v)))))
theorem t111 : Sat v c111 := rupSound (a:=c111) (hs:=[c96,c109,c83,c92,c97,c100,c24,c21]) (by decide +kernel) (parents_cons (t96 v h) (parents_cons (t109 v h) (parents_cons (t83 v h) (parents_cons (t92 v h) (parents_cons (t97 v h) (parents_cons (t100 v h) (parents_cons (t24 v h) (parents_cons (t21 v h) (parents_nil v)))))))))
theorem t112 : Sat v c112 := rupSound (a:=c112) (hs:=[c96,c109,c83,c92,c97,c111,c1,c28,c3,c25,c6]) (by decide +kernel) (parents_cons (t96 v h) (parents_cons (t109 v h) (parents_cons (t83 v h) (parents_cons (t92 v h) (parents_cons (t97 v h) (parents_cons (t111 v h) (parents_cons (t1 v h) (parents_cons (t28 v h) (parents_cons (t3 v h) (parents_cons (t25 v h) (parents_cons (t6 v h) (parents_nil v))))))))))))
theorem t113 : Sat v c113 := rupSound (a:=c113) (hs:=[c107,c1,c23,c22]) (by decide +kernel) (parents_cons (t107 v h) (parents_cons (t1 v h) (parents_cons (t23 v h) (parents_cons (t22 v h) (parents_nil v)))))
theorem t114 : Sat v c114 := rupSound (a:=c114) (hs:=[c112,c107,c92,c83,c46,c98,c113,c76,c5,c73,c38]) (by decide +kernel) (parents_cons (t112 v h) (parents_cons (t107 v h) (parents_cons (t92 v h) (parents_cons (t83 v h) (parents_cons (t46 v h) (parents_cons (t98 v h) (parents_cons (t113 v h) (parents_cons (t76 v h) (parents_cons (t5 v h) (parents_cons (t73 v h) (parents_cons (t38 v h) (parents_nil v))))))))))))
theorem t115 : Sat v c115 := rupSound (a:=c115) (hs:=[c12,c92,c38,c7]) (by decide +kernel) (parents_cons (t12 v h) (parents_cons (t92 v h) (parents_cons (t38 v h) (parents_cons (t7 v h) (parents_nil v)))))
theorem t116 : Sat v c116 := rupSound (a:=c116) (hs:=[c114,c94,c76,c2,c5,c115,c97,c21,c102]) (by decide +kernel) (parents_cons (t114 v h) (parents_cons (t94 v h) (parents_cons (t76 v h) (parents_cons (t2 v h) (parents_cons (t5 v h) (parents_cons (t115 v h) (parents_cons (t97 v h) (parents_cons (t21 v h) (parents_cons (t102 v h) (parents_nil v))))))))))
theorem t117 : Sat v c117 := rupSound (a:=c117) (hs:=[c112,c114,c18,c94,c116,c23,c51,c34,c20,c78,c31,c49,c59,c62,c35,c55,c58]) (by decide +kernel) (parents_cons (t112 v h) (parents_cons (t114 v h) (parents_cons (t18 v h) (parents_cons (t94 v h) (parents_cons (t116 v h) (parents_cons (t23 v h) (parents_cons (t51 v h) (parents_cons (t34 v h) (parents_cons (t20 v h) (parents_cons (t78 v h) (parents_cons (t31 v h) (parents_cons (t49 v h) (parents_cons (t59 v h) (parents_cons (t62 v h) (parents_cons (t35 v h) (parents_cons (t55 v h) (parents_cons (t58 v h) (parents_nil v))))))))))))))))))
theorem t118 : Sat v c118 := rupSound (a:=c118) (hs:=[c44,c26,c42,c65]) (by decide +kernel) (parents_cons (t44 v h) (parents_cons (t26 v h) (parents_cons (t42 v h) (parents_cons (t65 v h) (parents_nil v)))))
theorem t119 : Sat v c119 := rupSound (a:=c119) (hs:=[c47,c5,c16,c118,c27,c14,c2,c77]) (by decide +kernel) (parents_cons (t47 v h) (parents_cons (t5 v h) (parents_cons (t16 v h) (parents_cons (t118 v h) (parents_cons (t27 v h) (parents_cons (t14 v h) (parents_cons (t2 v h) (parents_cons (t77 v h) (parents_nil v)))))))))
theorem t120 : Sat v c120 := rupSound (a:=c120) (hs:=[c92,c115,c119,c98,c94,c83]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t115 v h) (parents_cons (t119 v h) (parents_cons (t98 v h) (parents_cons (t94 v h) (parents_cons (t83 v h) (parents_nil v)))))))
theorem t121 : Sat v c121 := rupSound (a:=c121) (hs:=[c96,c111,c53,c75,c106]) (by decide +kernel) (parents_cons (t96 v h) (parents_cons (t111 v h) (parents_cons (t53 v h) (parents_cons (t75 v h) (parents_cons (t106 v h) (parents_nil v))))))
theorem t122 : Sat v c122 := rupSound (a:=c122) (hs:=[c120,c121,c107,c94,c97,c84,c119,c104,c71,c75,c102]) (by decide +kernel) (parents_cons (t120 v h) (parents_cons (t121 v h) (parents_cons (t107 v h) (parents_cons (t94 v h) (parents_cons (t97 v h) (parents_cons (t84 v h) (parents_cons (t119 v h) (parents_cons (t104 v h) (parents_cons (t71 v h) (parents_cons (t75 v h) (parents_cons (t102 v h) (parents_nil v))))))))))))
theorem t123 : Sat v c123 := rupSound (a:=c123) (hs:=[c117,c122]) (by decide +kernel) (parents_cons (t117 v h) (parents_cons (t122 v h) (parents_nil v)))
theorem t124 : Sat v c124 := rupSound (a:=c124) (hs:=[c121,c71,c75,c102]) (by decide +kernel) (parents_cons (t121 v h) (parents_cons (t71 v h) (parents_cons (t75 v h) (parents_cons (t102 v h) (parents_nil v)))))
theorem t125 : Sat v c125 := rupSound (a:=c125) (hs:=[c121,c107,c94,c97,c124,c104,c118,c3]) (by decide +kernel) (parents_cons (t121 v h) (parents_cons (t107 v h) (parents_cons (t94 v h) (parents_cons (t97 v h) (parents_cons (t124 v h) (parents_cons (t104 v h) (parents_cons (t118 v h) (parents_cons (t3 v h) (parents_nil v)))))))))
theorem t126 : Sat v c126 := rupSound (a:=c126) (hs:=[c125,c115,c92,c98,c124,c47,c118,c27,c2,c17,c52,c77,c29,c32]) (by decide +kernel) (parents_cons (t125 v h) (parents_cons (t115 v h) (parents_cons (t92 v h) (parents_cons (t98 v h) (parents_cons (t124 v h) (parents_cons (t47 v h) (parents_cons (t118 v h) (parents_cons (t27 v h) (parents_cons (t2 v h) (parents_cons (t17 v h) (parents_cons (t52 v h) (parents_cons (t77 v h) (parents_cons (t29 v h) (parents_cons (t32 v h) (parents_nil v)))))))))))))))
theorem t127 : Sat v c127 := rupSound (a:=c127) (hs:=[c125,c92,c115,c126,c83,c94,c47,c5,c2,c118,c27]) (by decide +kernel) (parents_cons (t125 v h) (parents_cons (t92 v h) (parents_cons (t115 v h) (parents_cons (t126 v h) (parents_cons (t83 v h) (parents_cons (t94 v h) (parents_cons (t47 v h) (parents_cons (t5 v h) (parents_cons (t2 v h) (parents_cons (t118 v h) (parents_cons (t27 v h) (parents_nil v))))))))))))
theorem t128 : Sat v c128 := rupSound (a:=c128) (hs:=[c123,c127,c112,c114,c116,c94,c15,c23,c78,c80,c13,c59,c22,c97,c35,c62]) (by decide +kernel) (parents_cons (t123 v h) (parents_cons (t127 v h) (parents_cons (t112 v h) (parents_cons (t114 v h) (parents_cons (t116 v h) (parents_cons (t94 v h) (parents_cons (t15 v h) (parents_cons (t23 v h) (parents_cons (t78 v h) (parents_cons (t80 v h) (parents_cons (t13 v h) (parents_cons (t59 v h) (parents_cons (t22 v h) (parents_cons (t97 v h) (parents_cons (t35 v h) (parents_cons (t62 v h) (parents_nil v)))))))))))))))))
theorem t129 : Sat v c129 := rupSound (a:=c129) (hs:=[c84,c78,c32,c29]) (by decide +kernel) (parents_cons (t84 v h) (parents_cons (t78 v h) (parents_cons (t32 v h) (parents_cons (t29 v h) (parents_nil v)))))
theorem t130 : Sat v c130 := rupSound (a:=c130) (hs:=[c97,c59,c35,c62]) (by decide +kernel) (parents_cons (t97 v h) (parents_cons (t59 v h) (parents_cons (t35 v h) (parents_cons (t62 v h) (parents_nil v)))))
theorem t131 : Sat v c131 := rupSound (a:=c131) (hs:=[c23,c15,c34]) (by decide +kernel) (parents_cons (t23 v h) (parents_cons (t15 v h) (parents_cons (t34 v h) (parents_nil v))))
theorem t132 : Sat v c132 := rupSound (a:=c132) (hs:=[c107,c94,c97,c84,c129,c130,c20,c29,c131,c102,c2,c21]) (by decide +kernel) (parents_cons (t107 v h) (parents_cons (t94 v h) (parents_cons (t97 v h) (parents_cons (t84 v h) (parents_cons (t129 v h) (parents_cons (t130 v h) (parents_cons (t20 v h) (parents_cons (t29 v h) (parents_cons (t131 v h) (parents_cons (t102 v h) (parents_cons (t2 v h) (parents_cons (t21 v h) (parents_nil v)))))))))))))
theorem t133 : Sat v c133 := rupSound (a:=c133) (hs:=[c76,c54,c43,c41,c66]) (by decide +kernel) (parents_cons (t76 v h) (parents_cons (t54 v h) (parents_cons (t43 v h) (parents_cons (t41 v h) (parents_cons (t66 v h) (parents_nil v))))))
theorem t134 : Sat v c134 := rupSound (a:=c134) (hs:=[c98,c49,c59,c58,c62,c55]) (by decide +kernel) (parents_cons (t98 v h) (parents_cons (t49 v h) (parents_cons (t59 v h) (parents_cons (t58 v h) (parents_cons (t62 v h) (parents_cons (t55 v h) (parents_nil v)))))))
theorem t135 : Sat v c135 := rupSound (a:=c135) (hs:=[c112,c132,c92,c128,c133,c134,c113,c20,c80,c29,c131]) (by decide +kernel) (parents_cons (t112 v h) (parents_cons (t132 v h) (parents_cons (t92 v h) (parents_cons (t128 v h) (parents_cons (t133 v h) (parents_cons (t134 v h) (parents_cons (t113 v h) (parents_cons (t20 v h) (parents_cons (t80 v h) (parents_cons (t29 v h) (parents_cons (t131 v h) (parents_nil v))))))))))))
theorem t136 : Sat v c136 := rupSound (a:=c136) (hs:=[c29,c13,c34]) (by decide +kernel) (parents_cons (t29 v h) (parents_cons (t13 v h) (parents_cons (t34 v h) (parents_nil v))))
theorem t137 : Sat v c137 := rupSound (a:=c137) (hs:=[c92,c83,c78,c90,c31]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t83 v h) (parents_cons (t78 v h) (parents_cons (t90 v h) (parents_cons (t31 v h) (parents_nil v))))))
theorem t138 : Sat v c138 := rupSound (a:=c138) (hs:=[c92,c22,c136]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t22 v h) (parents_cons (t136 v h) (parents_nil v))))
theorem t139 : Sat v c139 := rupSound (a:=c139) (hs:=[c112,c132,c92,c135,c83,c94,c137,c138,c23,c76,c5,c25,c4]) (by decide +kernel) (parents_cons (t112 v h) (parents_cons (t132 v h) (parents_cons (t92 v h) (parents_cons (t135 v h) (parents_cons (t83 v h) (parents_cons (t94 v h) (parents_cons (t137 v h) (parents_cons (t138 v h) (parents_cons (t23 v h) (parents_cons (t76 v h) (parents_cons (t5 v h) (parents_cons (t25 v h) (parents_cons (t4 v h) (parents_nil v))))))))))))))
theorem t140 : Sat v c140 := rupSound (a:=c140) (hs:=[c45,c83,c74,c7,c65,c10]) (by decide +kernel) (parents_cons (t45 v h) (parents_cons (t83 v h) (parents_cons (t74 v h) (parents_cons (t7 v h) (parents_cons (t65 v h) (parents_cons (t10 v h) (parents_nil v)))))))
theorem t141 : Sat v c141 := rupSound (a:=c141) (hs:=[c92,c121,c29,c138,c23,c71,c140,c32,c26,c77,c27,c2]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t121 v h) (parents_cons (t29 v h) (parents_cons (t138 v h) (parents_cons (t23 v h) (parents_cons (t71 v h) (parents_cons (t140 v h) (parents_cons (t32 v h) (parents_cons (t26 v h) (parents_cons (t77 v h) (parents_cons (t27 v h) (parents_cons (t2 v h) (parents_nil v)))))))))))))
theorem t142 : Sat v c142 := rupSound (a:=c142) (hs:=[c128,c139,c121,c132,c92,c141,c20,c137,c134,c124,c26,c52,c27,c14,c2,c17]) (by decide +kernel) (parents_cons (t128 v h) (parents_cons (t139 v h) (parents_cons (t121 v h) (parents_cons (t132 v h) (parents_cons (t92 v h) (parents_cons (t141 v h) (parents_cons (t20 v h) (parents_cons (t137 v h) (parents_cons (t134 v h) (parents_cons (t124 v h) (parents_cons (t26 v h) (parents_cons (t52 v h) (parents_cons (t27 v h) (parents_cons (t14 v h) (parents_cons (t2 v h) (parents_cons (t17 v h) (parents_nil v)))))))))))))))))
theorem t143 : Sat v c143 := rupSound (a:=c143) (hs:=[c2,c22,c23]) (by decide +kernel) (parents_cons (t2 v h) (parents_cons (t22 v h) (parents_cons (t23 v h) (parents_nil v))))
theorem t144 : Sat v c144 := rupSound (a:=c144) (hs:=[c98,c4,c26,c5]) (by decide +kernel) (parents_cons (t98 v h) (parents_cons (t4 v h) (parents_cons (t26 v h) (parents_cons (t5 v h) (parents_nil v)))))
theorem t145 : Sat v c145 := rupSound (a:=c145) (hs:=[c95,c98,c93,c84,c143,c99,c144,c27,c105,c76]) (by decide +kernel) (parents_cons (t95 v h) (parents_cons (t98 v h) (parents_cons (t93 v h) (parents_cons (t84 v h) (parents_cons (t143 v h) (parents_cons (t99 v h) (parents_cons (t144 v h) (parents_cons (t27 v h) (parents_cons (t105 v h) (parents_cons (t76 v h) (parents_nil v)))))))))))
theorem t146 : Sat v c146 := rupSound (a:=c146) (hs:=[c95,c145,c91,c107,c84]) (by decide +kernel) (parents_cons (t95 v h) (parents_cons (t145 v h) (parents_cons (t91 v h) (parents_cons (t107 v h) (parents_cons (t84 v h) (parents_nil v))))))
theorem t147 : Sat v c147 := rupSound (a:=c147) (hs:=[c6,c84,c46,c68,c73,c9,c8]) (by decide +kernel) (parents_cons (t6 v h) (parents_cons (t84 v h) (parents_cons (t46 v h) (parents_cons (t68 v h) (parents_cons (t73 v h) (parents_cons (t9 v h) (parents_cons (t8 v h) (parents_nil v))))))))
theorem t148 : Sat v c148 := rupSound (a:=c148) (hs:=[c3,c6,c147,c41,c43,c66]) (by decide +kernel) (parents_cons (t3 v h) (parents_cons (t6 v h) (parents_cons (t147 v h) (parents_cons (t41 v h) (parents_cons (t43 v h) (parents_cons (t66 v h) (parents_nil v)))))))
theorem t150 : Sat v c150 := rupSound (a:=c150) (hs:=[c142,c93,c20,c64,c85]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t93 v h) (parents_cons (t20 v h) (parents_cons (t64 v h) (parents_cons (t85 v h) (parents_nil v))))))
theorem t151 : Sat v c151 := rupSound (a:=c151) (hs:=[c142,c91,c84,c150,c89,c77,c32]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t91 v h) (parents_cons (t84 v h) (parents_cons (t150 v h) (parents_cons (t89 v h) (parents_cons (t77 v h) (parents_cons (t32 v h) (parents_nil v))))))))
theorem t152 : Sat v c152 := rupSound (a:=c152) (hs:=[c97,c35,c61,c60]) (by decide +kernel) (parents_cons (t97 v h) (parents_cons (t35 v h) (parents_cons (t61 v h) (parents_cons (t60 v h) (parents_nil v)))))
theorem t153 : Sat v c153 := rupSound (a:=c153) (hs:=[c77,c51,c15,c18]) (by decide +kernel) (parents_cons (t77 v h) (parents_cons (t51 v h) (parents_cons (t15 v h) (parents_cons (t18 v h) (parents_nil v)))))
theorem t154 : Sat v c154 := rupSound (a:=c154) (hs:=[c142,c146,c91,c151,c152,c82,c31,c30,c77,c153,c2,c24,c21]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t146 v h) (parents_cons (t91 v h) (parents_cons (t151 v h) (parents_cons (t152 v h) (parents_cons (t82 v h) (parents_cons (t31 v h) (parents_cons (t30 v h) (parents_cons (t77 v h) (parents_cons (t153 v h) (parents_cons (t2 v h) (parents_cons (t24 v h) (parents_cons (t21 v h) (parents_nil v))))))))))))))
theorem t155 : Sat v c155 := rupSound (a:=c155) (hs:=[c142,c146,c154,c108,c150,c77,c1,c13,c16]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t146 v h) (parents_cons (t154 v h) (parents_cons (t108 v h) (parents_cons (t150 v h) (parents_cons (t77 v h) (parents_cons (t1 v h) (parents_cons (t13 v h) (parents_cons (t16 v h) (parents_nil v))))))))))
theorem t156 : Sat v c156 := rupSound (a:=c156) (hs:=[c142,c146,c154,c108,c93,c98,c150,c77,c82,c61,c60,c83,c8,c88,c39]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t146 v h) (parents_cons (t154 v h) (parents_cons (t108 v h) (parents_cons (t93 v h) (parents_cons (t98 v h) (parents_cons (t150 v h) (parents_cons (t77 v h) (parents_cons (t82 v h) (parents_cons (t61 v h) (parents_cons (t60 v h) (parents_cons (t83 v h) (parents_cons (t8 v h) (parents_cons (t88 v h) (parents_cons (t39 v h) (parents_nil v))))))))))))))))
theorem t157 : Sat v c157 := rupSound (a:=c157) (hs:=[c142,c146,c154,c108,c9,c103,c11,c44]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t146 v h) (parents_cons (t154 v h) (parents_cons (t108 v h) (parents_cons (t9 v h) (parents_cons (t103 v h) (parents_cons (t11 v h) (parents_cons (t44 v h) (parents_nil v)))))))))
theorem t158 : Sat v c158 := rupSound (a:=c158) (hs:=[c154,c142,c146,c108,c93,c98,c6,c4,c25]) (by decide +kernel) (parents_cons (t154 v h) (parents_cons (t142 v h) (parents_cons (t146 v h) (parents_cons (t108 v h) (parents_cons (t93 v h) (parents_cons (t98 v h) (parents_cons (t6 v h) (parents_cons (t4 v h) (parents_cons (t25 v h) (parents_nil v))))))))))
theorem t159 : Sat v c159 := rupSound (a:=c159) (hs:=[c142,c146,c154,c108,c93,c150,c98,c77,c155,c22,c101,c16,c158,c33,c157,c156]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t146 v h) (parents_cons (t154 v h) (parents_cons (t108 v h) (parents_cons (t93 v h) (parents_cons (t150 v h) (parents_cons (t98 v h) (parents_cons (t77 v h) (parents_cons (t155 v h) (parents_cons (t22 v h) (parents_cons (t101 v h) (parents_cons (t16 v h) (parents_cons (t158 v h) (parents_cons (t33 v h) (parents_cons (t157 v h) (parents_cons (t156 v h) (parents_nil v)))))))))))))))))
theorem t161 : Sat v c161 := rupSound (a:=c161) (hs:=[c94,c108,c146]) (by decide +kernel) (parents_cons (t94 v h) (parents_cons (t108 v h) (parents_cons (t146 v h) (parents_nil v))))
theorem t162 : Sat v c162 := rupSound (a:=c162) (hs:=[c60,c36,c61]) (by decide +kernel) (parents_cons (t60 v h) (parents_cons (t36 v h) (parents_cons (t61 v h) (parents_nil v))))
theorem t163 : Sat v c163 := rupSound (a:=c163) (hs:=[c146,c24,c16,c33]) (by decide +kernel) (parents_cons (t146 v h) (parents_cons (t24 v h) (parents_cons (t16 v h) (parents_cons (t33 v h) (parents_nil v)))))
theorem t164 : Sat v c164 := rupSound (a:=c164) (hs:=[c159,c161,c83,c92,c162,c19,c79,c30,c163,c101,c1,c22]) (by decide +kernel) (parents_cons (t159 v h) (parents_cons (t161 v h) (parents_cons (t83 v h) (parents_cons (t92 v h) (parents_cons (t162 v h) (parents_cons (t19 v h) (parents_cons (t79 v h) (parents_cons (t30 v h) (parents_cons (t163 v h) (parents_cons (t101 v h) (parents_cons (t1 v h) (parents_cons (t22 v h) (parents_nil v)))))))))))))
theorem t165 : Sat v c165 := rupSound (a:=c165) (hs:=[c146,c93,c108]) (by decide +kernel) (parents_cons (t146 v h) (parents_cons (t93 v h) (parents_cons (t108 v h) (parents_nil v))))
theorem t166 : Sat v c166 := rupSound (a:=c166) (hs:=[c159,c164,c165,c92,c137,c83,c19,c63,c86]) (by decide +kernel) (parents_cons (t159 v h) (parents_cons (t164 v h) (parents_cons (t165 v h) (parents_cons (t92 v h) (parents_cons (t137 v h) (parents_cons (t83 v h) (parents_cons (t19 v h) (parents_cons (t63 v h) (parents_cons (t86 v h) (parents_nil v))))))))))
theorem t167 : Sat v c167 := rupSound (a:=c167) (hs:=[c166,c3,c118,c45,c37,c74]) (by decide +kernel) (parents_cons (t166 v h) (parents_cons (t3 v h) (parents_cons (t118 v h) (parents_cons (t45 v h) (parents_cons (t37 v h) (parents_cons (t74 v h) (parents_nil v)))))))
theorem t168 : Sat v c168 := rupSound (a:=c168) (hs:=[c167,c26,c3,c98,c41,c67,c66]) (by decide +kernel) (parents_cons (t167 v h) (parents_cons (t26 v h) (parents_cons (t3 v h) (parents_cons (t98 v h) (parents_cons (t41 v h) (parents_cons (t67 v h) (parents_cons (t66 v h) (parents_nil v))))))))
theorem t169 : Sat v c169 := rupSound (a:=c169) (hs:=[c159,c98,c165,c96,c92,c19,c29,c36,c32,c81]) (by decide +kernel) (parents_cons (t159 v h) (parents_cons (t98 v h) (parents_cons (t165 v h) (parents_cons (t96 v h) (parents_cons (t92 v h) (parents_cons (t19 v h) (parents_cons (t29 v h) (parents_cons (t36 v h) (parents_cons (t32 v h) (parents_cons (t81 v h) (parents_nil v)))))))))))
theorem t170 : Sat v c170 := rupSound (a:=c170) (hs:=[c78,c113,c114,c16,c127]) (by decide +kernel) (parents_cons (t78 v h) (parents_cons (t113 v h) (parents_cons (t114 v h) (parents_cons (t16 v h) (parents_cons (t127 v h) (parents_nil v))))))
theorem t171 : Sat v c171 := rupSound (a:=c171) (hs:=[c159,c167,c26,c3,c98,c165,c96,c168,c169,c170,c81,c36,c62,c59]) (by decide +kernel) (parents_cons (t159 v h) (parents_cons (t167 v h) (parents_cons (t26 v h) (parents_cons (t3 v h) (parents_cons (t98 v h) (parents_cons (t165 v h) (parents_cons (t96 v h) (parents_cons (t168 v h) (parents_cons (t169 v h) (parents_cons (t170 v h) (parents_cons (t81 v h) (parents_cons (t36 v h) (parents_cons (t62 v h) (parents_cons (t59 v h) (parents_nil v)))))))))))))))
theorem t172 : Sat v c172 := rupSound (a:=c172) (hs:=[c146,c107,c94]) (by decide +kernel) (parents_cons (t146 v h) (parents_cons (t107 v h) (parents_cons (t94 v h) (parents_nil v))))
theorem t173 : Sat v c173 := rupSound (a:=c173) (hs:=[c171,c5,c98,c172,c96,c91,c103,c84]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t5 v h) (parents_cons (t98 v h) (parents_cons (t172 v h) (parents_cons (t96 v h) (parents_cons (t91 v h) (parents_cons (t103 v h) (parents_cons (t84 v h) (parents_nil v)))))))))
theorem t175 : Sat v c175 := rupSound (a:=c175) (hs:=[c112,c121]) (by decide +kernel) (parents_cons (t112 v h) (parents_cons (t121 v h) (parents_nil v)))
theorem t176 : Sat v c176 := rupSound (a:=c176) (hs:=[c171,c5,c173,c166,c172,c175,c103,c2,c24,c21]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t5 v h) (parents_cons (t173 v h) (parents_cons (t166 v h) (parents_cons (t172 v h) (parents_cons (t175 v h) (parents_cons (t103 v h) (parents_cons (t2 v h) (parents_cons (t24 v h) (parents_cons (t21 v h) (parents_nil v)))))))))))
theorem t177 : Sat v c177 := rupSound (a:=c177) (hs:=[c171,c5,c173,c166,c172,c175,c103,c91,c30,c78,c31]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t5 v h) (parents_cons (t173 v h) (parents_cons (t166 v h) (parents_cons (t172 v h) (parents_cons (t175 v h) (parents_cons (t103 v h) (parents_cons (t91 v h) (parents_cons (t30 v h) (parents_cons (t78 v h) (parents_cons (t31 v h) (parents_nil v))))))))))))
theorem t178 : Sat v c178 := rupSound (a:=c178) (hs:=[c5,c173,c166,c25,c172,c175,c91,c103,c176,c75,c28,c177,c51,c13,c18]) (by decide +kernel) (parents_cons (t5 v h) (parents_cons (t173 v h) (parents_cons (t166 v h) (parents_cons (t25 v h) (parents_cons (t172 v h) (parents_cons (t175 v h) (parents_cons (t91 v h) (parents_cons (t103 v h) (parents_cons (t176 v h) (parents_cons (t75 v h) (parents_cons (t28 v h) (parents_cons (t177 v h) (parents_cons (t51 v h) (parents_cons (t13 v h) (parents_cons (t18 v h) (parents_nil v))))))))))))))))
theorem t179 : Sat v c179 := rupSound (a:=c179) (hs:=[c171,c178]) (by decide +kernel) (parents_cons (t171 v h) (parents_cons (t178 v h) (parents_nil v)))
theorem t180 : Sat v c180 := rupSound (a:=c180) (hs:=[c179,c166,c97,c94,c91,c6,c25,c28,c48,c13,c51,c18]) (by decide +kernel) (parents_cons (t179 v h) (parents_cons (t166 v h) (parents_cons (t97 v h) (parents_cons (t94 v h) (parents_cons (t91 v h) (parents_cons (t6 v h) (parents_cons (t25 v h) (parents_cons (t28 v h) (parents_cons (t48 v h) (parents_cons (t13 v h) (parents_cons (t51 v h) (parents_cons (t18 v h) (parents_nil v)))))))))))))
theorem t181 : Sat v c181 := rupSound (a:=c181) (hs:=[c166,c97,c172,c2,c24,c21]) (by decide +kernel) (parents_cons (t166 v h) (parents_cons (t97 v h) (parents_cons (t172 v h) (parents_cons (t2 v h) (parents_cons (t24 v h) (parents_cons (t21 v h) (parents_nil v)))))))
theorem t182 : Sat v c182 := rupSound (a:=c182) (hs:=[c179,c166,c97,c6,c94,c91,c181,c75,c180,c30,c78,c31]) (by decide +kernel) (parents_cons (t179 v h) (parents_cons (t166 v h) (parents_cons (t97 v h) (parents_cons (t6 v h) (parents_cons (t94 v h) (parents_cons (t91 v h) (parents_cons (t181 v h) (parents_cons (t75 v h) (parents_cons (t180 v h) (parents_cons (t30 v h) (parents_cons (t78 v h) (parents_cons (t31 v h) (parents_nil v)))))))))))))
theorem t183 : Sat v c183 := rupSound (a:=c183) (hs:=[c179,c104,c12,c10,c43]) (by decide +kernel) (parents_cons (t179 v h) (parents_cons (t104 v h) (parents_cons (t12 v h) (parents_cons (t10 v h) (parents_cons (t43 v h) (parents_nil v))))))
theorem t184 : Sat v c184 := rupSound (a:=c184) (hs:=[c159,c182,c129,c153,c15,c14,c84,c91,c21,c94,c34,c130,c183,c7,c87,c40]) (by decide +kernel) (parents_cons (t159 v h) (parents_cons (t182 v h) (parents_cons (t129 v h) (parents_cons (t153 v h) (parents_cons (t15 v h) (parents_cons (t14 v h) (parents_cons (t84 v h) (parents_cons (t91 v h) (parents_cons (t21 v h) (parents_cons (t94 v h) (parents_cons (t34 v h) (parents_cons (t130 v h) (parents_cons (t183 v h) (parents_cons (t7 v h) (parents_cons (t87 v h) (parents_cons (t40 v h) (parents_nil v)))))))))))))))))
theorem t185 : Sat v c185 := rupSound (a:=c185) (hs:=[c159,c182,c129,c184,c108,c134,c81,c36]) (by decide +kernel) (parents_cons (t159 v h) (parents_cons (t182 v h) (parents_cons (t129 v h) (parents_cons (t184 v h) (parents_cons (t108 v h) (parents_cons (t134 v h) (parents_cons (t81 v h) (parents_cons (t36 v h) (parents_nil v)))))))))
theorem t186 : Sat v c186 := rupSound (a:=c186) (hs:=[c179,c185,c182,c84,c133,c48,c116,c165,c91]) (by decide +kernel) (parents_cons (t179 v h) (parents_cons (t185 v h) (parents_cons (t182 v h) (parents_cons (t84 v h) (parents_cons (t133 v h) (parents_cons (t48 v h) (parents_cons (t116 v h) (parents_cons (t165 v h) (parents_cons (t91 v h) (parents_nil v))))))))))
theorem t187 : Sat v c187 := rupSound (a:=c187) (hs:=[c179,c84,c185,c2,c186,c27,c4,c26,c91,c124]) (by decide +kernel) (parents_cons (t179 v h) (parents_cons (t84 v h) (parents_cons (t185 v h) (parents_cons (t2 v h) (parents_cons (t186 v h) (parents_cons (t27 v h) (parents_cons (t4 v h) (parents_cons (t26 v h) (parents_cons (t91 v h) (parents_cons (t124 v h) (parents_nil v)))))))))))
theorem t188 : Sat v c188 := rupSound (a:=c188) (hs:=[c182,c187]) (by decide +kernel) (parents_cons (t182 v h) (parents_cons (t187 v h) (parents_nil v)))
theorem t189 : Sat v c189 := rupSound (a:=c189) (hs:=[c188,c179,c107,c175,c93,c6,c48,c69,c24,c91,c30,c14,c33]) (by decide +kernel) (parents_cons (t188 v h) (parents_cons (t179 v h) (parents_cons (t107 v h) (parents_cons (t175 v h) (parents_cons (t93 v h) (parents_cons (t6 v h) (parents_cons (t48 v h) (parents_cons (t69 v h) (parents_cons (t24 v h) (parents_cons (t91 v h) (parents_cons (t30 v h) (parents_cons (t14 v h) (parents_cons (t33 v h) (parents_nil v))))))))))))))
theorem t190 : Sat v c190 := rupSound (a:=c190) (hs:=[c188,c159,c107,c175,c189,c89,c77,c32,c19,c152,c50,c56,c57]) (by decide +kernel) (parents_cons (t188 v h) (parents_cons (t159 v h) (parents_cons (t107 v h) (parents_cons (t175 v h) (parents_cons (t189 v h) (parents_cons (t89 v h) (parents_cons (t77 v h) (parents_cons (t32 v h) (parents_cons (t19 v h) (parents_cons (t152 v h) (parents_cons (t50 v h) (parents_cons (t56 v h) (parents_cons (t57 v h) (parents_nil v))))))))))))))
theorem t191 : Sat v c191 := rupSound (a:=c191) (hs:=[c179,c188,c107,c175,c93,c91,c6,c190,c75,c1,c28,c25,c148]) (by decide +kernel) (parents_cons (t179 v h) (parents_cons (t188 v h) (parents_cons (t107 v h) (parents_cons (t175 v h) (parents_cons (t93 v h) (parents_cons (t91 v h) (parents_cons (t6 v h) (parents_cons (t190 v h) (parents_cons (t75 v h) (parents_cons (t1 v h) (parents_cons (t28 v h) (parents_cons (t25 v h) (parents_cons (t148 v h) (parents_nil v))))))))))))))
theorem t192 : Sat v c192 := rupSound (a:=c192) (hs:=[c191,c166]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t166 v h) (parents_nil v)))
theorem t193 : Sat v c193 := rupSound (a:=c193) (hs:=[c191,c192,c98]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t192 v h) (parents_cons (t98 v h) (parents_nil v))))
theorem t194 : Sat v c194 := rupSound (a:=c194) (hs:=[c191,c192,c144]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t192 v h) (parents_cons (t144 v h) (parents_nil v))))
theorem t195 : Sat v c195 := rupSound (a:=c195) (hs:=[c191,c192,c169]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t192 v h) (parents_cons (t169 v h) (parents_nil v))))
theorem t196 : Sat v c196 := rupSound (a:=c196) (hs:=[c191,c193,c165]) (by decide +kernel) (parents_cons (t191 v h) (parents_cons (t193 v h) (parents_cons (t165 v h) (parents_nil v))))
theorem t197 : Sat v c197 := rupSound (a:=c197) (hs:=[c196,c191,c92]) (by decide +kernel) (parents_cons (t196 v h) (parents_cons (t191 v h) (parents_cons (t92 v h) (parents_nil v))))
theorem t198 : Sat v c198 := rupSound (a:=c198) (hs:=[c196,c192,c96]) (by decide +kernel) (parents_cons (t196 v h) (parents_cons (t192 v h) (parents_cons (t96 v h) (parents_nil v))))
theorem t199 : Sat v c199 := rupSound (a:=c199) (hs:=[c196,c191,c179,c115]) (by decide +kernel) (parents_cons (t196 v h) (parents_cons (t191 v h) (parents_cons (t179 v h) (parents_cons (t115 v h) (parents_nil v)))))
theorem t201 : Sat v c201 := rupSound (a:=c201) (hs:=[c198,c188,c113]) (by decide +kernel) (parents_cons (t198 v h) (parents_cons (t188 v h) (parents_cons (t113 v h) (parents_nil v))))
theorem t203 : Sat v c203 := rupSound (a:=c203) (hs:=[c199,c192,c201,c133]) (by decide +kernel) (parents_cons (t199 v h) (parents_cons (t192 v h) (parents_cons (t201 v h) (parents_cons (t133 v h) (parents_nil v)))))
theorem t204 : Sat v c204 := rupSound (a:=c204) (hs:=[c201,c195,c52]) (by decide +kernel) (parents_cons (t201 v h) (parents_cons (t195 v h) (parents_cons (t52 v h) (parents_nil v))))
theorem t207 : Sat v c207 := rupSound (a:=c207) (hs:=[c203,c197,c194,c27]) (by decide +kernel) (parents_cons (t203 v h) (parents_cons (t197 v h) (parents_cons (t194 v h) (parents_cons (t27 v h) (parents_nil v)))))
theorem t209 : Sat v c209 := rupSound (a:=c209) (hs:=[c204,c188,c17]) (by decide +kernel) (parents_cons (t204 v h) (parents_cons (t188 v h) (parents_cons (t17 v h) (parents_nil v))))
theorem t211 : Sat v c211 := rupSound (a:=c211) (hs:=[c209,c207,c195,c14]) (by decide +kernel) (parents_cons (t209 v h) (parents_cons (t207 v h) (parents_cons (t195 v h) (parents_cons (t14 v h) (parents_nil v)))))
theorem no_assignment : False := by simpa [Sat,c211] using t211 v h
#print axioms no_assignment
end Case14
end PrimeCover
