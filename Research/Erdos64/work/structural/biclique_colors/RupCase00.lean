import UnitProof

namespace PrimeCover
namespace Case00
set_option maxRecDepth 8192

def c1 : Clause := [(19,true),(23,true),(29,true),(32,true)]
def c2 : Clause := [(32,false),(29,false),(23,false),(19,false)]
def c3 : Clause := [(0,true),(4,true),(24,true)]
def c4 : Clause := [(24,false),(4,false),(0,false)]
def c5 : Clause := [(2,true),(9,true),(19,true),(24,true)]
def c6 : Clause := [(24,false),(19,false),(9,false),(2,false)]
def c7 : Clause := [(11,true),(13,true),(30,true),(31,true)]
def c8 : Clause := [(31,false),(30,false),(13,false),(11,false)]
def c9 : Clause := [(7,true),(9,true),(16,true),(31,true)]
def c10 : Clause := [(31,false),(16,false),(9,false),(7,false)]
def c11 : Clause := [(4,true),(9,true),(18,true),(32,true)]
def c12 : Clause := [(32,false),(18,false),(9,false),(4,false)]
def c13 : Clause := [(4,true),(10,true),(19,true)]
def c14 : Clause := [(19,false),(10,false),(4,false)]
def c15 : Clause := [(4,true),(11,true),(20,true)]
def c16 : Clause := [(20,false),(11,false),(4,false)]
def c17 : Clause := [(7,true),(12,true),(23,true),(31,true)]
def c18 : Clause := [(31,false),(23,false),(12,false),(7,false)]
def c19 : Clause := [(4,true),(13,true),(22,true),(31,true)]
def c20 : Clause := [(31,false),(22,false),(13,false),(4,false)]
def c21 : Clause := [(0,true),(12,true),(16,true)]
def c22 : Clause := [(16,false),(12,false),(0,false)]
def c23 : Clause := [(1,true),(10,true),(22,true)]
def c24 : Clause := [(22,false),(10,false),(1,false)]
def c25 : Clause := [(2,true),(10,true),(23,true)]
def c26 : Clause := [(23,false),(10,false),(2,false)]
def c27 : Clause := [(5,true),(13,true),(23,true)]
def c28 : Clause := [(23,false),(13,false),(5,false)]
def c29 : Clause := [(0,true),(5,true),(25,true)]
def c30 : Clause := [(25,false),(5,false),(0,false)]
def c31 : Clause := [(9,true),(13,true),(25,true)]
def c32 : Clause := [(25,false),(13,false),(9,false)]
def c33 : Clause := [(17,true),(23,true),(25,true)]
def c34 : Clause := [(25,false),(23,false),(17,false)]
def c35 : Clause := [(6,true),(15,true),(22,true)]
def c36 : Clause := [(22,false),(15,false),(6,false)]
def c37 : Clause := [(0,true),(6,true),(26,true)]
def c38 : Clause := [(26,false),(6,false),(0,false)]
def c39 : Clause := [(8,true),(15,true),(26,true)]
def c40 : Clause := [(26,false),(15,false),(8,false)]
def c41 : Clause := [(18,true),(22,true),(26,true)]
def c42 : Clause := [(26,false),(22,false),(18,false)]
def c43 : Clause := [(5,true),(6,true),(33,true),(34,true)]
def c44 : Clause := [(34,false),(33,false),(6,false),(5,false)]
def c45 : Clause := [(0,true),(7,true),(27,true)]
def c46 : Clause := [(27,false),(7,false),(0,false)]
def c47 : Clause := [(0,true),(8,true),(22,true)]
def c48 : Clause := [(22,false),(8,false),(0,false)]
def c49 : Clause := [(3,true),(8,true),(18,true),(30,true)]
def c50 : Clause := [(30,false),(18,false),(8,false),(3,false)]
def c51 : Clause := [(5,true),(8,true),(17,true),(34,true)]
def c52 : Clause := [(34,false),(17,false),(8,false),(5,false)]
def c53 : Clause := [(0,true),(14,true),(22,true),(27,true)]
def c54 : Clause := [(27,false),(22,false),(14,false),(0,false)]
def c55 : Clause := [(0,true),(9,true),(23,true)]
def c56 : Clause := [(23,false),(9,false),(0,false)]
def c58 : Clause := [(26,false),(23,false),(9,false),(6,false)]
def c59 : Clause := [(6,true),(9,true),(18,true),(34,true)]
def c60 : Clause := [(34,false),(18,false),(9,false),(6,false)]
def c61 : Clause := [(7,true),(9,true),(23,true),(27,true)]
def c62 : Clause := [(27,false),(23,false),(9,false),(7,false)]
def c63 : Clause := [(6,true),(10,true),(22,true),(29,true)]
def c64 : Clause := [(29,false),(22,false),(10,false),(6,false)]
def c65 : Clause := [(0,true),(13,true),(17,true)]
def c66 : Clause := [(17,false),(13,false),(0,false)]
def c67 : Clause := [(3,true),(13,true),(20,true),(33,true)]
def c68 : Clause := [(33,false),(20,false),(13,false),(3,false)]
def c69 : Clause := [(6,true),(13,true),(22,true),(33,true)]
def c70 : Clause := [(33,false),(22,false),(13,false),(6,false)]
def c71 : Clause := [(7,true),(13,true),(21,true)]
def c72 : Clause := [(21,false),(13,false),(7,false)]
def c73 : Clause := [(10,true),(13,true),(28,true)]
def c74 : Clause := [(28,false),(13,false),(10,false)]
def c75 : Clause := [(0,true),(15,true),(18,true)]
def c76 : Clause := [(18,false),(15,false),(0,false)]
def c77 : Clause := [(2,true),(15,true),(23,true),(29,true)]
def c78 : Clause := [(29,false),(23,false),(15,false),(2,false)]
def c79 : Clause := [(5,true),(15,true),(23,true),(33,true)]
def c80 : Clause := [(33,false),(23,false),(15,false),(5,false)]
def c81 : Clause := [(10,true),(15,true),(29,true)]
def c82 : Clause := [(29,false),(15,false),(10,false)]
def c83 : Clause := [(13,true),(15,true),(33,true)]
def c84 : Clause := [(33,false),(15,false),(13,false)]
def c85 : Clause := [(2,true),(9,true),(17,true),(28,true)]
def c86 : Clause := [(28,false),(17,false),(9,false),(2,false)]
def c89 : Clause := [(0,true),(15,true),(17,true),(33,true)]
def c90 : Clause := [(33,false),(17,false),(15,false),(0,false)]
def c91 : Clause := [(0,true),(13,true),(18,true),(33,true)]
def c92 : Clause := [(33,false),(18,false),(13,false),(0,false)]
def c93 : Clause := [(1,true),(8,true),(18,true),(29,true)]
def c94 : Clause := [(29,false),(18,false),(8,false),(1,false)]
def c97 : Clause := [(5,true),(9,true),(18,true),(33,true)]
def c98 : Clause := [(33,false),(18,false),(9,false),(5,false)]
def c99 : Clause := [(4,true),(15,true),(19,true),(29,true)]
def c100 : Clause := [(29,false),(19,false),(15,false),(4,false)]
def c101 : Clause := [(7,true),(14,true),(20,true),(30,true)]
def c102 : Clause := [(30,false),(20,false),(14,false),(7,false)]
def c105 : Clause := [(5,true),(9,true),(21,true),(27,true)]
def c106 : Clause := [(27,false),(21,false),(9,false),(5,false)]
def c107 : Clause := [(1,true),(10,true),(23,true),(34,true)]
def c108 : Clause := [(34,false),(23,false),(10,false),(1,false)]
def c109 : Clause := [(5,true),(13,true),(22,true),(34,true)]
def c110 : Clause := [(34,false),(22,false),(13,false),(5,false)]
def c111 : Clause := [(0,true),(9,true),(22,true),(34,true)]
def c112 : Clause := [(34,false),(22,false),(9,false),(0,false)]
def c113 : Clause := [(0,true),(8,true),(23,true),(34,true)]
def c114 : Clause := [(34,false),(23,false),(8,false),(0,false)]
def c115 : Clause := [(20,true),(22,true),(30,true)]
def c116 : Clause := [(30,false),(22,false),(20,false)]
def c117 : Clause := [(6,true),(15,true),(23,true),(34,true)]
def c118 : Clause := [(34,false),(23,false),(15,false),(6,false)]
def c119 : Clause := [(22,true),(23,true),(34,true)]
def c120 : Clause := [(34,false),(23,false),(22,false)]
def c121 : Clause := [(15,false),(18,false),(22,true),(26,false)]
def c122 : Clause := [(18,false),(17,true),(22,true),(26,false),(28,false),(29,false)]
def c123 : Clause := [(15,true),(18,true),(22,true),(26,false)]
def c124 : Clause := [(23,false),(24,false),(25,false),(26,false),(28,false),(29,false),(32,false),(34,false)]
def c125 : Clause := [(15,false),(22,true),(23,true),(25,false),(26,false),(33,false)]
def c126 : Clause := [(22,true),(23,true),(25,false),(26,false),(33,false),(34,false)]
def c127 : Clause := [(0,false),(20,true),(23,true),(24,false),(25,false),(30,false),(31,false)]
def c128 : Clause := [(24,false),(25,false),(26,false),(28,false),(29,false),(30,false),(31,false),(32,false),(33,false),(34,false)]
def c129 : Clause := [(15,false),(23,true),(25,false),(28,false),(29,false),(33,false)]
def c130 : Clause := [(23,true),(25,false),(26,false),(28,false),(29,false),(30,false),(31,false),(33,false),(34,false)]
def c131 : Clause := [(25,false),(26,false),(34,false),(28,false),(29,false),(30,false),(31,false),(32,false),(33,false)]
def c133 : Clause := [(6,false),(25,true),(26,false),(33,false),(34,false)]
def c134 : Clause := [(15,true),(6,true),(25,true),(26,false),(34,false)]
def c135 : Clause := [(0,false),(15,false),(25,true),(33,false)]
def c136 : Clause := [(26,false),(28,false),(34,false),(33,false),(29,false),(30,false),(31,false),(32,false)]
def c137 : Clause := [(6,false),(15,false),(33,false),(34,false)]
def c138 : Clause := [(15,false),(26,true),(28,false),(29,false),(33,false),(34,false)]
def c139 : Clause := [(0,false),(15,true),(26,true),(33,false),(34,false)]
def c140 : Clause := [(26,true),(28,false),(34,false),(29,false),(33,false)]
def c141 : Clause := [(28,false),(29,false),(34,false),(33,false),(32,false),(30,false),(31,false)]
def c142 : Clause := [(15,true),(26,true),(28,true),(29,false),(33,false),(34,false)]
def c143 : Clause := [(15,false),(28,true),(29,false),(33,false)]
def c144 : Clause := [(0,true),(10,true),(26,false),(15,true),(29,false)]
def c145 : Clause := [(10,true),(26,false),(15,true),(28,true),(29,false),(30,false),(31,false)]
def c146 : Clause := [(0,false),(26,false),(15,true),(30,false),(31,false),(34,false)]
def c147 : Clause := [(29,false),(30,false),(34,false),(33,false),(32,false),(31,false)]
def c148 : Clause := [(15,true),(28,true),(26,false),(29,true),(30,false),(31,false),(33,false),(34,false)]
def c149 : Clause := [(22,false),(10,false),(8,true),(26,false),(29,true)]
def c150 : Clause := [(28,true),(26,false),(34,false),(29,true),(30,false),(31,false),(33,false)]
def c151 : Clause := [(0,false),(8,true),(15,false),(29,true),(33,false),(34,false)]
def c152 : Clause := [(15,false),(28,false),(26,false),(29,true),(33,false),(34,false)]
def c153 : Clause := [(26,false),(29,true),(34,false),(33,false),(30,false),(31,false)]
def c154 : Clause := [(15,true),(26,true),(29,true),(33,false),(34,false)]
def c155 : Clause := [(26,true),(29,true),(34,false),(33,false)]
def c156 : Clause := [(29,true),(30,false),(34,false),(33,false),(31,false)]
def c157 : Clause := [(30,false),(31,false),(34,false),(33,false),(32,false)]
def c158 : Clause := [(15,false),(29,true),(33,false),(34,false)]
def c159 : Clause := [(0,true),(29,true),(33,false),(34,false)]
def c160 : Clause := [(29,true),(33,false),(34,false)]
def c161 : Clause := [(27,false),(20,true),(22,false),(0,false),(30,true)]
def c162 : Clause := [(0,false),(15,true),(26,false),(30,true),(33,false),(34,false)]
def c163 : Clause := [(15,true),(26,false),(30,true),(33,false),(34,false)]
def c164 : Clause := [(0,true),(28,false),(10,true),(13,true),(8,true),(34,false)]
def c165 : Clause := [(26,false),(30,true),(32,false),(33,false),(34,false)]
def c166 : Clause := [(26,true),(33,false),(34,false),(29,false)]
def c167 : Clause := [(27,true),(9,true),(23,true),(5,true)]
def c168 : Clause := [(0,false),(15,true),(31,true),(26,false),(34,false)]
def c169 : Clause := [(15,true),(31,true),(33,false),(34,false)]
def c170 : Clause := [(32,false),(33,false),(34,false)]
def c171 : Clause := [(23,false),(0,false),(33,false),(34,false)]
def c172 : Clause := [(15,false),(23,true),(0,false),(29,false),(33,false)]
def c173 : Clause := [(0,false),(33,false),(34,false)]
def c174 : Clause := [(15,true),(9,false),(33,false),(34,false)]
def c175 : Clause := [(15,false),(33,false),(34,false)]
def c176 : Clause := [(33,false),(29,false),(34,false)]
def c177 : Clause := [(33,false),(34,false)]
def c178 : Clause := [(22,true),(15,true),(0,true),(34,false)]
def c179 : Clause := [(15,true),(0,true),(34,false)]
def c182 : Clause := [(15,false),(23,false),(0,false),(34,false)]
def c183 : Clause := [(23,false),(0,false),(34,false)]
def c184 : Clause := [(15,true),(23,true),(0,false),(33,true)]
def c185 : Clause := [(13,false),(23,true),(0,false),(33,true)]
def c187 : Clause := [(0,false),(34,false)]
def c188 : Clause := [(13,true),(9,false),(34,false)]
def c189 : Clause := [(5,false),(23,true),(34,false)]
def c190 : Clause := [(23,true),(34,false)]
def c191 : Clause := [(0,true),(34,false)]
def c192 : Clause := [(34,false)]
def c193 : Clause := [(6,true),(22,true),(0,true)]
def c194 : Clause := [(13,false),(9,false),(23,false),(0,true)]
def c195 : Clause := [(27,false),(5,false),(13,true),(9,false),(23,false)]
def c196 : Clause := [(31,false),(22,true),(23,false),(0,true)]
def c197 : Clause := [(30,false),(33,true),(14,false),(7,false),(13,true),(18,false),(8,false)]
def c198 : Clause := [(30,true),(31,true),(13,true),(22,true)]
def c199 : Clause := [(22,true),(23,false),(0,true)]
def c200 : Clause := [(15,false),(8,false),(22,false),(0,true)]
def c201 : Clause := [(15,true),(5,false),(13,true),(9,false),(0,true)]
def c202 : Clause := [(9,false),(23,false),(0,true)]
def c203 : Clause := [(13,true),(23,false),(0,true)]
def c204 : Clause := [(23,false),(0,true)]
def c205 : Clause := [(29,true),(4,false),(0,true)]
def c206 : Clause := [(29,false),(0,true)]
def c207 : Clause := [(0,true)]
def c208 : Clause := [(10,false),(29,true),(22,false),(8,true)]
def c209 : Clause := [(13,false),(15,false),(23,true)]
def c210 : Clause := [(29,true),(23,true)]
def c211 : Clause := [(15,false),(10,true),(23,true)]
def c212 : Clause := [(15,true),(23,true)]
def c213 : Clause := [(23,true)]
def c214 : Clause := [(9,false)]
def c215 : Clause := [(15,false)]
def c216 : Clause := [(26,true),(10,true)]
def c217 : Clause := [(26,false)]
def c218 : Clause := [(8,true)]
def c219 : Clause := [(10,true)]
def c220 : Clause := [(22,false)]
def c221 : Clause := [(2,false)]
def c224 : Clause := [(13,true)]
def c225 : Clause := [(17,false)]
def c227 : Clause := [(28,false)]
def c229 : Clause := []

def root (i : Nat) : Clause := (if i < 58 then (if i < 29 then (if i < 15 then (if i < 8 then (if i < 4 then (if i < 2 then c1 else (if i < 3 then c2 else c3)) else (if i < 6 then (if i < 5 then c4 else c5) else (if i < 7 then c6 else c7))) else (if i < 11 then (if i < 9 then c8 else (if i < 10 then c9 else c10)) else (if i < 13 then (if i < 12 then c11 else c12) else (if i < 14 then c13 else c14)))) else (if i < 22 then (if i < 18 then (if i < 16 then c15 else (if i < 17 then c16 else c17)) else (if i < 20 then (if i < 19 then c18 else c19) else (if i < 21 then c20 else c21))) else (if i < 25 then (if i < 23 then c22 else (if i < 24 then c23 else c24)) else (if i < 27 then (if i < 26 then c25 else c26) else (if i < 28 then c27 else c28))))) else (if i < 43 then (if i < 36 then (if i < 32 then (if i < 30 then c29 else (if i < 31 then c30 else c31)) else (if i < 34 then (if i < 33 then c32 else c33) else (if i < 35 then c34 else c35))) else (if i < 39 then (if i < 37 then c36 else (if i < 38 then c37 else c38)) else (if i < 41 then (if i < 40 then c39 else c40) else (if i < 42 then c41 else c42)))) else (if i < 50 then (if i < 46 then (if i < 44 then c43 else (if i < 45 then c44 else c45)) else (if i < 48 then (if i < 47 then c46 else c47) else (if i < 49 then c48 else c49))) else (if i < 53 then (if i < 51 then c50 else (if i < 52 then c51 else c52)) else (if i < 55 then (if i < 54 then c53 else c54) else (if i < 56 then c55 else c56)))))) else (if i < 86 then (if i < 72 then (if i < 65 then (if i < 61 then (if i < 59 then c58 else (if i < 60 then c59 else c60)) else (if i < 63 then (if i < 62 then c61 else c62) else (if i < 64 then c63 else c64))) else (if i < 68 then (if i < 66 then c65 else (if i < 67 then c66 else c67)) else (if i < 70 then (if i < 69 then c68 else c69) else (if i < 71 then c70 else c71)))) else (if i < 79 then (if i < 75 then (if i < 73 then c72 else (if i < 74 then c73 else c74)) else (if i < 77 then (if i < 76 then c75 else c76) else (if i < 78 then c77 else c78))) else (if i < 82 then (if i < 80 then c79 else (if i < 81 then c80 else c81)) else (if i < 84 then (if i < 83 then c82 else c83) else (if i < 85 then c84 else c85))))) else (if i < 106 then (if i < 97 then (if i < 91 then (if i < 89 then c86 else (if i < 90 then c89 else c90)) else (if i < 93 then (if i < 92 then c91 else c92) else (if i < 94 then c93 else c94))) else (if i < 100 then (if i < 98 then c97 else (if i < 99 then c98 else c99)) else (if i < 102 then (if i < 101 then c100 else c101) else (if i < 105 then c102 else c105)))) else (if i < 113 then (if i < 109 then (if i < 107 then c106 else (if i < 108 then c107 else c108)) else (if i < 111 then (if i < 110 then c109 else c110) else (if i < 112 then c111 else c112))) else (if i < 117 then (if i < 115 then (if i < 114 then c113 else c114) else (if i < 116 then c115 else c116)) else (if i < 119 then (if i < 118 then c117 else c118) else (if i < 120 then c119 else c120)))))))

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
theorem t89 : Sat v c89 := h 89
theorem t90 : Sat v c90 := h 90
theorem t91 : Sat v c91 := h 91
theorem t92 : Sat v c92 := h 92
theorem t93 : Sat v c93 := h 93
theorem t94 : Sat v c94 := h 94
theorem t97 : Sat v c97 := h 97
theorem t98 : Sat v c98 := h 98
theorem t99 : Sat v c99 := h 99
theorem t100 : Sat v c100 := h 100
theorem t101 : Sat v c101 := h 101
theorem t102 : Sat v c102 := h 102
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
theorem t121 : Sat v c121 := rupSound (a:=c121) (hs:=[c40,c76,c47]) (by decide +kernel) (parents_cons (t40 v h) (parents_cons (t76 v h) (parents_cons (t47 v h) (parents_nil v))))
theorem t122 : Sat v c122 := rupSound (a:=c122) (hs:=[c121,c35,c38,c65,c47,c74,c94,c23]) (by decide +kernel) (parents_cons (t121 v h) (parents_cons (t35 v h) (parents_cons (t38 v h) (parents_cons (t65 v h) (parents_cons (t47 v h) (parents_cons (t74 v h) (parents_cons (t94 v h) (parents_cons (t23 v h) (parents_nil v)))))))))
theorem t123 : Sat v c123 := rupSound (a:=c123) (hs:=[c35,c75,c38]) (by decide +kernel) (parents_cons (t35 v h) (parents_cons (t75 v h) (parents_cons (t38 v h) (parents_nil v))))
theorem t124 : Sat v c124 := rupSound (a:=c124) (hs:=[c120,c2,c34,c122,c123,c40,c82,c47,c13,c4]) (by decide +kernel) (parents_cons (t120 v h) (parents_cons (t2 v h) (parents_cons (t34 v h) (parents_cons (t122 v h) (parents_cons (t123 v h) (parents_cons (t40 v h) (parents_cons (t82 v h) (parents_cons (t47 v h) (parents_cons (t13 v h) (parents_cons (t4 v h) (parents_nil v)))))))))))
theorem t125 : Sat v c125 := rupSound (a:=c125) (hs:=[c40,c84,c47,c27,c30]) (by decide +kernel) (parents_cons (t40 v h) (parents_cons (t84 v h) (parents_cons (t47 v h) (parents_cons (t27 v h) (parents_cons (t30 v h) (parents_nil v))))))
theorem t126 : Sat v c126 := rupSound (a:=c126) (hs:=[c125,c35,c123,c38,c60,c55]) (by decide +kernel) (parents_cons (t125 v h) (parents_cons (t35 v h) (parents_cons (t123 v h) (parents_cons (t38 v h) (parents_cons (t60 v h) (parents_cons (t55 v h) (parents_nil v)))))))
theorem t127 : Sat v c127 := rupSound (a:=c127) (hs:=[c30,c4,c27,c15,c8]) (by decide +kernel) (parents_cons (t30 v h) (parents_cons (t4 v h) (parents_cons (t27 v h) (parents_cons (t15 v h) (parents_cons (t8 v h) (parents_nil v))))))
theorem t128 : Sat v c128 := rupSound (a:=c128) (hs:=[c124,c126,c42,c116,c127,c55,c75,c32,c82,c65,c25,c86]) (by decide +kernel) (parents_cons (t124 v h) (parents_cons (t126 v h) (parents_cons (t42 v h) (parents_cons (t116 v h) (parents_cons (t127 v h) (parents_cons (t55 v h) (parents_cons (t75 v h) (parents_cons (t32 v h) (parents_cons (t82 v h) (parents_cons (t65 v h) (parents_cons (t25 v h) (parents_cons (t86 v h) (parents_nil v)))))))))))))
theorem t129 : Sat v c129 := rupSound (a:=c129) (hs:=[c84,c82,c27,c25,c30,c55,c65,c86]) (by decide +kernel) (parents_cons (t84 v h) (parents_cons (t82 v h) (parents_cons (t27 v h) (parents_cons (t25 v h) (parents_cons (t30 v h) (parents_cons (t55 v h) (parents_cons (t65 v h) (parents_cons (t86 v h) (parents_nil v)))))))))
theorem t130 : Sat v c130 := rupSound (a:=c130) (hs:=[c126,c42,c116,c129,c75,c30,c27,c20,c8,c15]) (by decide +kernel) (parents_cons (t126 v h) (parents_cons (t42 v h) (parents_cons (t116 v h) (parents_cons (t129 v h) (parents_cons (t75 v h) (parents_cons (t30 v h) (parents_cons (t27 v h) (parents_cons (t20 v h) (parents_cons (t8 v h) (parents_cons (t15 v h) (parents_nil v)))))))))))
theorem t131 : Sat v c131 := rupSound (a:=c131) (hs:=[c128,c130,c120,c2,c34,c122,c123,c40,c78,c47,c5,c56]) (by decide +kernel) (parents_cons (t128 v h) (parents_cons (t130 v h) (parents_cons (t120 v h) (parents_cons (t2 v h) (parents_cons (t34 v h) (parents_cons (t122 v h) (parents_cons (t123 v h) (parents_cons (t40 v h) (parents_cons (t78 v h) (parents_cons (t47 v h) (parents_cons (t5 v h) (parents_cons (t56 v h) (parents_nil v)))))))))))))
theorem t133 : Sat v c133 := rupSound (a:=c133) (hs:=[c38,c44,c29]) (by decide +kernel) (parents_cons (t38 v h) (parents_cons (t44 v h) (parents_cons (t29 v h) (parents_nil v))))
theorem t134 : Sat v c134 := rupSound (a:=c134) (hs:=[c35,c42,c120,c75,c33,c112,c66,c31]) (by decide +kernel) (parents_cons (t35 v h) (parents_cons (t42 v h) (parents_cons (t120 v h) (parents_cons (t75 v h) (parents_cons (t33 v h) (parents_cons (t112 v h) (parents_cons (t66 v h) (parents_cons (t31 v h) (parents_nil v)))))))))
theorem t135 : Sat v c135 := rupSound (a:=c135) (hs:=[c84,c31,c56,c90,c33]) (by decide +kernel) (parents_cons (t84 v h) (parents_cons (t31 v h) (parents_cons (t56 v h) (parents_cons (t90 v h) (parents_cons (t33 v h) (parents_nil v))))))
theorem t136 : Sat v c136 := rupSound (a:=c136) (hs:=[c131,c133,c134,c84,c82,c31,c135,c29,c65,c80,c86,c25]) (by decide +kernel) (parents_cons (t131 v h) (parents_cons (t133 v h) (parents_cons (t134 v h) (parents_cons (t84 v h) (parents_cons (t82 v h) (parents_cons (t31 v h) (parents_cons (t135 v h) (parents_cons (t29 v h) (parents_cons (t65 v h) (parents_cons (t80 v h) (parents_cons (t86 v h) (parents_cons (t25 v h) (parents_nil v)))))))))))))
theorem t137 : Sat v c137 := rupSound (a:=c137) (hs:=[c84,c44,c118,c27]) (by decide +kernel) (parents_cons (t84 v h) (parents_cons (t44 v h) (parents_cons (t118 v h) (parents_cons (t27 v h) (parents_nil v)))))
theorem t138 : Sat v c138 := rupSound (a:=c138) (hs:=[c137,c37,c76,c135,c41,c129,c120]) (by decide +kernel) (parents_cons (t137 v h) (parents_cons (t37 v h) (parents_cons (t76 v h) (parents_cons (t135 v h) (parents_cons (t41 v h) (parents_cons (t129 v h) (parents_cons (t120 v h) (parents_nil v))))))))
theorem t139 : Sat v c139 := rupSound (a:=c139) (hs:=[c39,c48,c114,c41,c35,c92,c44,c27]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t48 v h) (parents_cons (t114 v h) (parents_cons (t41 v h) (parents_cons (t35 v h) (parents_cons (t92 v h) (parents_cons (t44 v h) (parents_cons (t27 v h) (parents_nil v)))))))))
theorem t140 : Sat v c140 := rupSound (a:=c140) (hs:=[c138,c39,c139,c37,c75,c44,c60,c94,c29,c55,c120,c34,c23,c65,c74]) (by decide +kernel) (parents_cons (t138 v h) (parents_cons (t39 v h) (parents_cons (t139 v h) (parents_cons (t37 v h) (parents_cons (t75 v h) (parents_cons (t44 v h) (parents_cons (t60 v h) (parents_cons (t94 v h) (parents_cons (t29 v h) (parents_cons (t55 v h) (parents_cons (t120 v h) (parents_cons (t34 v h) (parents_cons (t23 v h) (parents_cons (t65 v h) (parents_cons (t74 v h) (parents_nil v))))))))))))))))
theorem t141 : Sat v c141 := rupSound (a:=c141) (hs:=[c136,c140]) (by decide +kernel) (parents_cons (t136 v h) (parents_cons (t140 v h) (parents_nil v)))
theorem t142 : Sat v c142 := rupSound (a:=c142) (hs:=[c39,c139,c37,c75,c44,c60,c94,c29,c55,c120,c34,c23,c85,c26]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t139 v h) (parents_cons (t37 v h) (parents_cons (t75 v h) (parents_cons (t44 v h) (parents_cons (t60 v h) (parents_cons (t94 v h) (parents_cons (t29 v h) (parents_cons (t55 v h) (parents_cons (t120 v h) (parents_cons (t34 v h) (parents_cons (t23 v h) (parents_cons (t85 v h) (parents_cons (t26 v h) (parents_nil v)))))))))))))))
theorem t143 : Sat v c143 := rupSound (a:=c143) (hs:=[c84,c82,c73]) (by decide +kernel) (parents_cons (t84 v h) (parents_cons (t82 v h) (parents_cons (t73 v h) (parents_nil v))))
theorem t144 : Sat v c144 := rupSound (a:=c144) (hs:=[c75,c42,c47,c23,c94]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t42 v h) (parents_cons (t47 v h) (parents_cons (t23 v h) (parents_cons (t94 v h) (parents_nil v))))))
theorem t145 : Sat v c145 := rupSound (a:=c145) (hs:=[c73,c8,c144,c38,c35,c116,c20,c15]) (by decide +kernel) (parents_cons (t73 v h) (parents_cons (t8 v h) (parents_cons (t144 v h) (parents_cons (t38 v h) (parents_cons (t35 v h) (parents_cons (t116 v h) (parents_cons (t20 v h) (parents_cons (t15 v h) (parents_nil v)))))))))
theorem t146 : Sat v c146 := rupSound (a:=c146) (hs:=[c38,c134,c35,c30,c120,c116,c27,c8,c20,c15]) (by decide +kernel) (parents_cons (t38 v h) (parents_cons (t134 v h) (parents_cons (t35 v h) (parents_cons (t30 v h) (parents_cons (t120 v h) (parents_cons (t116 v h) (parents_cons (t27 v h) (parents_cons (t8 v h) (parents_cons (t20 v h) (parents_cons (t15 v h) (parents_nil v)))))))))))
theorem t147 : Sat v c147 := rupSound (a:=c147) (hs:=[c141,c143,c142,c145,c146,c75,c42,c35,c133,c60,c126,c34,c26,c85]) (by decide +kernel) (parents_cons (t141 v h) (parents_cons (t143 v h) (parents_cons (t142 v h) (parents_cons (t145 v h) (parents_cons (t146 v h) (parents_cons (t75 v h) (parents_cons (t42 v h) (parents_cons (t35 v h) (parents_cons (t133 v h) (parents_cons (t60 v h) (parents_cons (t126 v h) (parents_cons (t34 v h) (parents_cons (t26 v h) (parents_cons (t85 v h) (parents_nil v)))))))))))))))
theorem t148 : Sat v c148 := rupSound (a:=c148) (hs:=[c81,c146,c75,c42,c35,c133,c60,c126,c34,c26,c85]) (by decide +kernel) (parents_cons (t81 v h) (parents_cons (t146 v h) (parents_cons (t75 v h) (parents_cons (t42 v h) (parents_cons (t35 v h) (parents_cons (t133 v h) (parents_cons (t60 v h) (parents_cons (t126 v h) (parents_cons (t34 v h) (parents_cons (t26 v h) (parents_cons (t85 v h) (parents_nil v))))))))))))
theorem t149 : Sat v c149 := rupSound (a:=c149) (hs:=[c42,c24,c93]) (by decide +kernel) (parents_cons (t42 v h) (parents_cons (t24 v h) (parents_cons (t93 v h) (parents_nil v))))
theorem t150 : Sat v c150 := rupSound (a:=c150) (hs:=[c148,c40,c84,c73,c149,c121,c47,c93,c135,c108,c125]) (by decide +kernel) (parents_cons (t148 v h) (parents_cons (t40 v h) (parents_cons (t84 v h) (parents_cons (t73 v h) (parents_cons (t149 v h) (parents_cons (t121 v h) (parents_cons (t47 v h) (parents_cons (t93 v h) (parents_cons (t135 v h) (parents_cons (t108 v h) (parents_cons (t125 v h) (parents_nil v))))))))))))
theorem t151 : Sat v c151 := rupSound (a:=c151) (hs:=[c137,c84,c76,c135,c93,c30,c27,c120,c108,c63]) (by decide +kernel) (parents_cons (t137 v h) (parents_cons (t84 v h) (parents_cons (t76 v h) (parents_cons (t135 v h) (parents_cons (t93 v h) (parents_cons (t30 v h) (parents_cons (t27 v h) (parents_cons (t120 v h) (parents_cons (t108 v h) (parents_cons (t63 v h) (parents_nil v)))))))))))
theorem t152 : Sat v c152 := rupSound (a:=c152) (hs:=[c40,c84,c151,c47,c65,c120,c149,c55,c25,c86]) (by decide +kernel) (parents_cons (t40 v h) (parents_cons (t84 v h) (parents_cons (t151 v h) (parents_cons (t47 v h) (parents_cons (t65 v h) (parents_cons (t120 v h) (parents_cons (t149 v h) (parents_cons (t55 v h) (parents_cons (t25 v h) (parents_cons (t86 v h) (parents_nil v)))))))))))
theorem t153 : Sat v c153 := rupSound (a:=c153) (hs:=[c150,c152,c81,c146,c74,c75,c65,c42,c35,c44,c133,c27,c34]) (by decide +kernel) (parents_cons (t150 v h) (parents_cons (t152 v h) (parents_cons (t81 v h) (parents_cons (t146 v h) (parents_cons (t74 v h) (parents_cons (t75 v h) (parents_cons (t65 v h) (parents_cons (t42 v h) (parents_cons (t35 v h) (parents_cons (t44 v h) (parents_cons (t133 v h) (parents_cons (t27 v h) (parents_cons (t34 v h) (parents_nil v))))))))))))))
theorem t154 : Sat v c154 := rupSound (a:=c154) (hs:=[c81,c139,c37,c75,c44,c60,c29,c55,c34,c26,c65,c85,c74]) (by decide +kernel) (parents_cons (t81 v h) (parents_cons (t139 v h) (parents_cons (t37 v h) (parents_cons (t75 v h) (parents_cons (t44 v h) (parents_cons (t60 v h) (parents_cons (t29 v h) (parents_cons (t55 v h) (parents_cons (t34 v h) (parents_cons (t26 v h) (parents_cons (t65 v h) (parents_cons (t85 v h) (parents_cons (t74 v h) (parents_nil v))))))))))))))
theorem t155 : Sat v c155 := rupSound (a:=c155) (hs:=[c154,c137,c37,c76,c151,c41,c48]) (by decide +kernel) (parents_cons (t154 v h) (parents_cons (t137 v h) (parents_cons (t37 v h) (parents_cons (t76 v h) (parents_cons (t151 v h) (parents_cons (t41 v h) (parents_cons (t48 v h) (parents_nil v))))))))
theorem t156 : Sat v c156 := rupSound (a:=c156) (hs:=[c153,c155]) (by decide +kernel) (parents_cons (t153 v h) (parents_cons (t155 v h) (parents_nil v)))
theorem t157 : Sat v c157 := rupSound (a:=c157) (hs:=[c147,c156]) (by decide +kernel) (parents_cons (t147 v h) (parents_cons (t156 v h) (parents_nil v)))
theorem t158 : Sat v c158 := rupSound (a:=c158) (hs:=[c155,c40,c84,c152,c151,c47,c73,c149]) (by decide +kernel) (parents_cons (t155 v h) (parents_cons (t40 v h) (parents_cons (t84 v h) (parents_cons (t152 v h) (parents_cons (t151 v h) (parents_cons (t47 v h) (parents_cons (t73 v h) (parents_cons (t149 v h) (parents_nil v)))))))))
theorem t159 : Sat v c159 := rupSound (a:=c159) (hs:=[c158,c81,c155,c75,c42,c35,c133,c60,c126,c34,c26,c65,c85,c74]) (by decide +kernel) (parents_cons (t158 v h) (parents_cons (t81 v h) (parents_cons (t155 v h) (parents_cons (t75 v h) (parents_cons (t42 v h) (parents_cons (t35 v h) (parents_cons (t133 v h) (parents_cons (t60 v h) (parents_cons (t126 v h) (parents_cons (t34 v h) (parents_cons (t26 v h) (parents_cons (t65 v h) (parents_cons (t85 v h) (parents_cons (t74 v h) (parents_nil v)))))))))))))))
theorem t160 : Sat v c160 := rupSound (a:=c160) (hs:=[c155,c158,c81,c159,c38,c35,c48,c149]) (by decide +kernel) (parents_cons (t155 v h) (parents_cons (t158 v h) (parents_cons (t81 v h) (parents_cons (t159 v h) (parents_cons (t38 v h) (parents_cons (t35 v h) (parents_cons (t48 v h) (parents_cons (t149 v h) (parents_nil v)))))))))
theorem t161 : Sat v c161 := rupSound (a:=c161) (hs:=[c46,c54,c101]) (by decide +kernel) (parents_cons (t46 v h) (parents_cons (t54 v h) (parents_cons (t101 v h) (parents_nil v))))
theorem t162 : Sat v c162 := rupSound (a:=c162) (hs:=[c38,c134,c35,c30,c42,c120,c112,c48,c49,c27,c68,c161,c61,c105,c72]) (by decide +kernel) (parents_cons (t38 v h) (parents_cons (t134 v h) (parents_cons (t35 v h) (parents_cons (t30 v h) (parents_cons (t42 v h) (parents_cons (t120 v h) (parents_cons (t112 v h) (parents_cons (t48 v h) (parents_cons (t49 v h) (parents_cons (t27 v h) (parents_cons (t68 v h) (parents_cons (t161 v h) (parents_cons (t61 v h) (parents_cons (t105 v h) (parents_cons (t72 v h) (parents_nil v))))))))))))))))
theorem t163 : Sat v c163 := rupSound (a:=c163) (hs:=[c160,c162,c75,c144,c42,c35,c133,c60,c126,c34,c26,c122,c85]) (by decide +kernel) (parents_cons (t160 v h) (parents_cons (t162 v h) (parents_cons (t75 v h) (parents_cons (t144 v h) (parents_cons (t42 v h) (parents_cons (t35 v h) (parents_cons (t133 v h) (parents_cons (t60 v h) (parents_cons (t126 v h) (parents_cons (t34 v h) (parents_cons (t26 v h) (parents_cons (t122 v h) (parents_cons (t85 v h) (parents_nil v))))))))))))))
theorem t164 : Sat v c164 := rupSound (a:=c164) (hs:=[c47,c65,c120,c55,c25,c86]) (by decide +kernel) (parents_cons (t47 v h) (parents_cons (t65 v h) (parents_cons (t120 v h) (parents_cons (t55 v h) (parents_cons (t25 v h) (parents_cons (t86 v h) (parents_nil v)))))))
theorem t165 : Sat v c165 := rupSound (a:=c165) (hs:=[c160,c163,c40,c84,c82,c143,c164,c135,c129,c2,c78,c56,c124,c5]) (by decide +kernel) (parents_cons (t160 v h) (parents_cons (t163 v h) (parents_cons (t40 v h) (parents_cons (t84 v h) (parents_cons (t82 v h) (parents_cons (t143 v h) (parents_cons (t164 v h) (parents_cons (t135 v h) (parents_cons (t129 v h) (parents_cons (t2 v h) (parents_cons (t78 v h) (parents_cons (t56 v h) (parents_cons (t124 v h) (parents_cons (t5 v h) (parents_nil v)))))))))))))))
theorem t166 : Sat v c166 := rupSound (a:=c166) (hs:=[c140,c143,c142]) (by decide +kernel) (parents_cons (t140 v h) (parents_cons (t143 v h) (parents_cons (t142 v h) (parents_nil v))))
theorem t167 : Sat v c167 := rupSound (a:=c167) (hs:=[c27,c61,c105,c72]) (by decide +kernel) (parents_cons (t27 v h) (parents_cons (t61 v h) (parents_cons (t105 v h) (parents_cons (t72 v h) (parents_nil v)))))
theorem t168 : Sat v c168 := rupSound (a:=c168) (hs:=[c38,c134,c35,c30,c120,c112,c167,c46,c17,c9,c22]) (by decide +kernel) (parents_cons (t38 v h) (parents_cons (t134 v h) (parents_cons (t35 v h) (parents_cons (t30 v h) (parents_cons (t120 v h) (parents_cons (t112 v h) (parents_cons (t167 v h) (parents_cons (t46 v h) (parents_cons (t17 v h) (parents_cons (t9 v h) (parents_cons (t22 v h) (parents_nil v))))))))))))
theorem t169 : Sat v c169 := rupSound (a:=c169) (hs:=[c160,c166,c168,c75,c144,c42,c35,c133,c60,c126,c34,c26,c85,c122]) (by decide +kernel) (parents_cons (t160 v h) (parents_cons (t166 v h) (parents_cons (t168 v h) (parents_cons (t75 v h) (parents_cons (t144 v h) (parents_cons (t42 v h) (parents_cons (t35 v h) (parents_cons (t133 v h) (parents_cons (t60 v h) (parents_cons (t126 v h) (parents_cons (t34 v h) (parents_cons (t26 v h) (parents_cons (t85 v h) (parents_cons (t122 v h) (parents_nil v)))))))))))))))
theorem t170 : Sat v c170 := rupSound (a:=c170) (hs:=[c160,c166,c165,c157,c169,c40,c84,c82,c143,c164,c135,c129,c2,c78,c56,c124,c5]) (by decide +kernel) (parents_cons (t160 v h) (parents_cons (t166 v h) (parents_cons (t165 v h) (parents_cons (t157 v h) (parents_cons (t169 v h) (parents_cons (t40 v h) (parents_cons (t84 v h) (parents_cons (t82 v h) (parents_cons (t143 v h) (parents_cons (t164 v h) (parents_cons (t135 v h) (parents_cons (t129 v h) (parents_cons (t2 v h) (parents_cons (t78 v h) (parents_cons (t56 v h) (parents_cons (t124 v h) (parents_cons (t5 v h) (parents_nil v))))))))))))))))))
theorem t171 : Sat v c171 := rupSound (a:=c171) (hs:=[c160,c166,c38,c170,c120,c56,c35,c121,c11,c78,c4,c100,c5]) (by decide +kernel) (parents_cons (t160 v h) (parents_cons (t166 v h) (parents_cons (t38 v h) (parents_cons (t170 v h) (parents_cons (t120 v h) (parents_cons (t56 v h) (parents_cons (t35 v h) (parents_cons (t121 v h) (parents_cons (t11 v h) (parents_cons (t78 v h) (parents_cons (t4 v h) (parents_cons (t100 v h) (parents_cons (t5 v h) (parents_nil v))))))))))))))
theorem t172 : Sat v c172 := rupSound (a:=c172) (hs:=[c143,c135,c129]) (by decide +kernel) (parents_cons (t143 v h) (parents_cons (t135 v h) (parents_cons (t129 v h) (parents_nil v))))
theorem t173 : Sat v c173 := rupSound (a:=c173) (hs:=[c160,c166,c171,c172,c163,c168,c146]) (by decide +kernel) (parents_cons (t160 v h) (parents_cons (t166 v h) (parents_cons (t171 v h) (parents_cons (t172 v h) (parents_cons (t163 v h) (parents_cons (t168 v h) (parents_cons (t146 v h) (parents_nil v))))))))
theorem t174 : Sat v c174 := rupSound (a:=c174) (hs:=[c173,c160,c166,c75,c42,c60,c35]) (by decide +kernel) (parents_cons (t173 v h) (parents_cons (t160 v h) (parents_cons (t166 v h) (parents_cons (t75 v h) (parents_cons (t42 v h) (parents_cons (t60 v h) (parents_cons (t35 v h) (parents_nil v))))))))
theorem t175 : Sat v c175 := rupSound (a:=c175) (hs:=[c173,c160,c166,c40,c84,c82,c143,c164]) (by decide +kernel) (parents_cons (t173 v h) (parents_cons (t160 v h) (parents_cons (t166 v h) (parents_cons (t40 v h) (parents_cons (t84 v h) (parents_cons (t82 v h) (parents_cons (t143 v h) (parents_cons (t164 v h) (parents_nil v)))))))))
theorem t176 : Sat v c176 := rupSound (a:=c176) (hs:=[c166,c173,c175,c75,c144,c174,c42,c55,c35,c26,c133,c34,c122,c85]) (by decide +kernel) (parents_cons (t166 v h) (parents_cons (t173 v h) (parents_cons (t175 v h) (parents_cons (t75 v h) (parents_cons (t144 v h) (parents_cons (t174 v h) (parents_cons (t42 v h) (parents_cons (t55 v h) (parents_cons (t35 v h) (parents_cons (t26 v h) (parents_cons (t133 v h) (parents_cons (t34 v h) (parents_cons (t122 v h) (parents_cons (t85 v h) (parents_nil v)))))))))))))))
theorem t177 : Sat v c177 := rupSound (a:=c177) (hs:=[c160,c176]) (by decide +kernel) (parents_cons (t160 v h) (parents_cons (t176 v h) (parents_nil v)))
theorem t178 : Sat v c178 := rupSound (a:=c178) (hs:=[c75,c177,c89,c35,c47,c60,c52,c55,c29,c34]) (by decide +kernel) (parents_cons (t75 v h) (parents_cons (t177 v h) (parents_cons (t89 v h) (parents_cons (t35 v h) (parents_cons (t47 v h) (parents_cons (t60 v h) (parents_cons (t52 v h) (parents_cons (t55 v h) (parents_cons (t29 v h) (parents_cons (t34 v h) (parents_nil v)))))))))))
theorem t179 : Sat v c179 := rupSound (a:=c179) (hs:=[c177,c83,c178,c120,c110,c79]) (by decide +kernel) (parents_cons (t177 v h) (parents_cons (t83 v h) (parents_cons (t178 v h) (parents_cons (t120 v h) (parents_cons (t110 v h) (parents_cons (t79 v h) (parents_nil v)))))))
theorem t182 : Sat v c182 := rupSound (a:=c182) (hs:=[c56,c120,c177,c76,c118,c97,c69,c28]) (by decide +kernel) (parents_cons (t56 v h) (parents_cons (t120 v h) (parents_cons (t177 v h) (parents_cons (t76 v h) (parents_cons (t118 v h) (parents_cons (t97 v h) (parents_cons (t69 v h) (parents_cons (t28 v h) (parents_nil v)))))))))
theorem t183 : Sat v c183 := rupSound (a:=c183) (hs:=[c120,c114,c182,c35,c39,c38]) (by decide +kernel) (parents_cons (t120 v h) (parents_cons (t114 v h) (parents_cons (t182 v h) (parents_cons (t35 v h) (parents_cons (t39 v h) (parents_cons (t38 v h) (parents_nil v)))))))
theorem t184 : Sat v c184 := rupSound (a:=c184) (hs:=[c83,c79,c66,c30,c33]) (by decide +kernel) (parents_cons (t83 v h) (parents_cons (t79 v h) (parents_cons (t66 v h) (parents_cons (t30 v h) (parents_cons (t33 v h) (parents_nil v))))))
theorem t185 : Sat v c185 := rupSound (a:=c185) (hs:=[c184,c76,c66,c33,c30,c32,c97]) (by decide +kernel) (parents_cons (t184 v h) (parents_cons (t76 v h) (parents_cons (t66 v h) (parents_cons (t33 v h) (parents_cons (t30 v h) (parents_cons (t32 v h) (parents_cons (t97 v h) (parents_nil v))))))))
theorem t187 : Sat v c187 := rupSound (a:=c187) (hs:=[c177,c183,c184,c185,c76,c27,c30,c31,c112,c41,c69,c38]) (by decide +kernel) (parents_cons (t177 v h) (parents_cons (t183 v h) (parents_cons (t184 v h) (parents_cons (t185 v h) (parents_cons (t76 v h) (parents_cons (t27 v h) (parents_cons (t30 v h) (parents_cons (t31 v h) (parents_cons (t112 v h) (parents_cons (t41 v h) (parents_cons (t69 v h) (parents_cons (t38 v h) (parents_nil v)))))))))))))
theorem t188 : Sat v c188 := rupSound (a:=c188) (hs:=[c187,c177,c91,c60,c37,c69,c42]) (by decide +kernel) (parents_cons (t187 v h) (parents_cons (t177 v h) (parents_cons (t91 v h) (parents_cons (t60 v h) (parents_cons (t37 v h) (parents_cons (t69 v h) (parents_cons (t42 v h) (parents_nil v))))))))
theorem t189 : Sat v c189 := rupSound (a:=c189) (hs:=[c187,c55,c188,c32,c33,c110,c47,c52]) (by decide +kernel) (parents_cons (t187 v h) (parents_cons (t55 v h) (parents_cons (t188 v h) (parents_cons (t32 v h) (parents_cons (t33 v h) (parents_cons (t110 v h) (parents_cons (t47 v h) (parents_cons (t52 v h) (parents_nil v)))))))))
theorem t190 : Sat v c190 := rupSound (a:=c190) (hs:=[c187,c55,c188,c32,c189,c29]) (by decide +kernel) (parents_cons (t187 v h) (parents_cons (t55 v h) (parents_cons (t188 v h) (parents_cons (t32 v h) (parents_cons (t189 v h) (parents_cons (t29 v h) (parents_nil v)))))))
theorem t191 : Sat v c191 := rupSound (a:=c191) (hs:=[c179,c190,c120,c118,c47,c37,c40]) (by decide +kernel) (parents_cons (t179 v h) (parents_cons (t190 v h) (parents_cons (t120 v h) (parents_cons (t118 v h) (parents_cons (t47 v h) (parents_cons (t37 v h) (parents_cons (t40 v h) (parents_nil v))))))))
theorem t192 : Sat v c192 := rupSound (a:=c192) (hs:=[c187,c191]) (by decide +kernel) (parents_cons (t187 v h) (parents_cons (t191 v h) (parents_nil v)))
theorem t193 : Sat v c193 := rupSound (a:=c193) (hs:=[c47,c37,c35,c40]) (by decide +kernel) (parents_cons (t47 v h) (parents_cons (t37 v h) (parents_cons (t35 v h) (parents_cons (t40 v h) (parents_nil v)))))
theorem t194 : Sat v c194 := rupSound (a:=c194) (hs:=[c28,c32,c29]) (by decide +kernel) (parents_cons (t28 v h) (parents_cons (t32 v h) (parents_cons (t29 v h) (parents_nil v))))
theorem t195 : Sat v c195 := rupSound (a:=c195) (hs:=[c106,c62,c71]) (by decide +kernel) (parents_cons (t106 v h) (parents_cons (t62 v h) (parents_cons (t71 v h) (parents_nil v))))
theorem t196 : Sat v c196 := rupSound (a:=c196) (hs:=[c192,c111,c194,c109,c195,c45,c18,c10,c21]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t111 v h) (parents_cons (t194 v h) (parents_cons (t109 v h) (parents_cons (t195 v h) (parents_cons (t45 v h) (parents_cons (t18 v h) (parents_cons (t10 v h) (parents_cons (t21 v h) (parents_nil v))))))))))
theorem t197 : Sat v c197 := rupSound (a:=c197) (hs:=[c50,c102,c67]) (by decide +kernel) (parents_cons (t50 v h) (parents_cons (t102 v h) (parents_cons (t67 v h) (parents_nil v))))
theorem t198 : Sat v c198 := rupSound (a:=c198) (hs:=[c19,c115,c7,c16]) (by decide +kernel) (parents_cons (t19 v h) (parents_cons (t115 v h) (parents_cons (t7 v h) (parents_cons (t16 v h) (parents_nil v)))))
theorem t199 : Sat v c199 := rupSound (a:=c199) (hs:=[c192,c47,c111,c193,c58,c41,c194,c109,c195,c45,c53,c196,c198,c98,c197]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t47 v h) (parents_cons (t111 v h) (parents_cons (t193 v h) (parents_cons (t58 v h) (parents_cons (t41 v h) (parents_cons (t194 v h) (parents_cons (t109 v h) (parents_cons (t195 v h) (parents_cons (t45 v h) (parents_cons (t53 v h) (parents_cons (t196 v h) (parents_cons (t198 v h) (parents_cons (t98 v h) (parents_cons (t197 v h) (parents_nil v))))))))))))))))
theorem t200 : Sat v c200 := rupSound (a:=c200) (hs:=[c40,c36,c37]) (by decide +kernel) (parents_cons (t40 v h) (parents_cons (t36 v h) (parents_cons (t37 v h) (parents_nil v))))
theorem t201 : Sat v c201 := rupSound (a:=c201) (hs:=[c83,c75,c98]) (by decide +kernel) (parents_cons (t83 v h) (parents_cons (t75 v h) (parents_cons (t98 v h) (parents_nil v))))
theorem t202 : Sat v c202 := rupSound (a:=c202) (hs:=[c199,c194,c65,c34,c29,c201,c80,c36,c91,c37,c42]) (by decide +kernel) (parents_cons (t199 v h) (parents_cons (t194 v h) (parents_cons (t65 v h) (parents_cons (t34 v h) (parents_cons (t29 v h) (parents_cons (t201 v h) (parents_cons (t80 v h) (parents_cons (t36 v h) (parents_cons (t91 v h) (parents_cons (t37 v h) (parents_cons (t42 v h) (parents_nil v))))))))))))
theorem t203 : Sat v c203 := rupSound (a:=c203) (hs:=[c202,c65,c31,c34]) (by decide +kernel) (parents_cons (t202 v h) (parents_cons (t65 v h) (parents_cons (t31 v h) (parents_cons (t34 v h) (parents_nil v)))))
theorem t204 : Sat v c204 := rupSound (a:=c204) (hs:=[c192,c199,c203,c28,c29,c34,c51,c200,c89,c75,c70,c42,c37]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t199 v h) (parents_cons (t203 v h) (parents_cons (t28 v h) (parents_cons (t29 v h) (parents_cons (t34 v h) (parents_cons (t51 v h) (parents_cons (t200 v h) (parents_cons (t89 v h) (parents_cons (t75 v h) (parents_cons (t70 v h) (parents_cons (t42 v h) (parents_cons (t37 v h) (parents_nil v))))))))))))))
theorem t205 : Sat v c205 := rupSound (a:=c205) (hs:=[c192,c204,c55,c119,c113,c200,c75,c12,c81,c1,c14]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t204 v h) (parents_cons (t55 v h) (parents_cons (t119 v h) (parents_cons (t113 v h) (parents_cons (t200 v h) (parents_cons (t75 v h) (parents_cons (t12 v h) (parents_cons (t81 v h) (parents_cons (t1 v h) (parents_cons (t14 v h) (parents_nil v))))))))))))
theorem t206 : Sat v c206 := rupSound (a:=c206) (hs:=[c192,c204,c119,c113,c200,c75,c117,c94,c64,c107]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t204 v h) (parents_cons (t119 v h) (parents_cons (t113 v h) (parents_cons (t200 v h) (parents_cons (t75 v h) (parents_cons (t117 v h) (parents_cons (t94 v h) (parents_cons (t64 v h) (parents_cons (t107 v h) (parents_nil v)))))))))))
theorem t207 : Sat v c207 := rupSound (a:=c207) (hs:=[c192,c204,c119,c55,c113,c200,c206,c77,c205,c3,c99,c6]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t204 v h) (parents_cons (t119 v h) (parents_cons (t55 v h) (parents_cons (t113 v h) (parents_cons (t200 v h) (parents_cons (t206 v h) (parents_cons (t77 v h) (parents_cons (t205 v h) (parents_cons (t3 v h) (parents_cons (t99 v h) (parents_cons (t6 v h) (parents_nil v)))))))))))))
theorem t208 : Sat v c208 := rupSound (a:=c208) (hs:=[c207,c149,c24,c39,c93,c76]) (by decide +kernel) (parents_cons (t207 v h) (parents_cons (t149 v h) (parents_cons (t24 v h) (parents_cons (t39 v h) (parents_cons (t93 v h) (parents_cons (t76 v h) (parents_nil v)))))))
theorem t209 : Sat v c209 := rupSound (a:=c209) (hs:=[c207,c185,c84]) (by decide +kernel) (parents_cons (t207 v h) (parents_cons (t185 v h) (parents_cons (t84 v h) (parents_nil v))))
theorem t210 : Sat v c210 := rupSound (a:=c210) (hs:=[c192,c207,c119,c48,c208,c81,c25,c76,c36,c59,c209,c27,c73,c30,c86,c33]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t207 v h) (parents_cons (t119 v h) (parents_cons (t48 v h) (parents_cons (t208 v h) (parents_cons (t81 v h) (parents_cons (t25 v h) (parents_cons (t76 v h) (parents_cons (t36 v h) (parents_cons (t59 v h) (parents_cons (t209 v h) (parents_cons (t27 v h) (parents_cons (t73 v h) (parents_cons (t30 v h) (parents_cons (t86 v h) (parents_cons (t33 v h) (parents_nil v)))))))))))))))))
theorem t211 : Sat v c211 := rupSound (a:=c211) (hs:=[c192,c207,c25,c210,c119,c76,c172,c36,c209,c43,c59,c73,c30,c86,c33]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t207 v h) (parents_cons (t25 v h) (parents_cons (t210 v h) (parents_cons (t119 v h) (parents_cons (t76 v h) (parents_cons (t172 v h) (parents_cons (t36 v h) (parents_cons (t209 v h) (parents_cons (t43 v h) (parents_cons (t59 v h) (parents_cons (t73 v h) (parents_cons (t30 v h) (parents_cons (t86 v h) (parents_cons (t33 v h) (parents_nil v))))))))))))))))
theorem t212 : Sat v c212 := rupSound (a:=c212) (hs:=[c192,c207,c119,c48,c117,c39,c38]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t207 v h) (parents_cons (t119 v h) (parents_cons (t48 v h) (parents_cons (t117 v h) (parents_cons (t39 v h) (parents_cons (t38 v h) (parents_nil v))))))))
theorem t213 : Sat v c213 := rupSound (a:=c213) (hs:=[c210,c212,c82,c211]) (by decide +kernel) (parents_cons (t210 v h) (parents_cons (t212 v h) (parents_cons (t82 v h) (parents_cons (t211 v h) (parents_nil v)))))
theorem t214 : Sat v c214 := rupSound (a:=c214) (hs:=[c213,c207,c56]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t207 v h) (parents_cons (t56 v h) (parents_nil v))))
theorem t215 : Sat v c215 := rupSound (a:=c215) (hs:=[c192,c214,c207,c76,c59,c38,c36,c41]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t214 v h) (parents_cons (t207 v h) (parents_cons (t76 v h) (parents_cons (t59 v h) (parents_cons (t38 v h) (parents_cons (t36 v h) (parents_cons (t41 v h) (parents_nil v)))))))))
theorem t216 : Sat v c216 := rupSound (a:=c216) (hs:=[c215,c207,c81,c39,c48,c23,c41,c94]) (by decide +kernel) (parents_cons (t215 v h) (parents_cons (t207 v h) (parents_cons (t81 v h) (parents_cons (t39 v h) (parents_cons (t48 v h) (parents_cons (t23 v h) (parents_cons (t41 v h) (parents_cons (t94 v h) (parents_nil v)))))))))
theorem t217 : Sat v c217 := rupSound (a:=c217) (hs:=[c207,c192,c214,c215,c38,c59,c35,c42]) (by decide +kernel) (parents_cons (t207 v h) (parents_cons (t192 v h) (parents_cons (t214 v h) (parents_cons (t215 v h) (parents_cons (t38 v h) (parents_cons (t59 v h) (parents_cons (t35 v h) (parents_cons (t42 v h) (parents_nil v)))))))))
theorem t218 : Sat v c218 := rupSound (a:=c218) (hs:=[c217,c215,c39]) (by decide +kernel) (parents_cons (t217 v h) (parents_cons (t215 v h) (parents_cons (t39 v h) (parents_nil v))))
theorem t219 : Sat v c219 := rupSound (a:=c219) (hs:=[c217,c216]) (by decide +kernel) (parents_cons (t217 v h) (parents_cons (t216 v h) (parents_nil v)))
theorem t220 : Sat v c220 := rupSound (a:=c220) (hs:=[c218,c207,c48]) (by decide +kernel) (parents_cons (t218 v h) (parents_cons (t207 v h) (parents_cons (t48 v h) (parents_nil v))))
theorem t221 : Sat v c221 := rupSound (a:=c221) (hs:=[c219,c213,c26]) (by decide +kernel) (parents_cons (t219 v h) (parents_cons (t213 v h) (parents_cons (t26 v h) (parents_nil v))))
theorem t224 : Sat v c224 := rupSound (a:=c224) (hs:=[c192,c220,c214,c207,c109,c31,c30]) (by decide +kernel) (parents_cons (t192 v h) (parents_cons (t220 v h) (parents_cons (t214 v h) (parents_cons (t207 v h) (parents_cons (t109 v h) (parents_cons (t31 v h) (parents_cons (t30 v h) (parents_nil v))))))))
theorem t225 : Sat v c225 := rupSound (a:=c225) (hs:=[c224,c207,c66]) (by decide +kernel) (parents_cons (t224 v h) (parents_cons (t207 v h) (parents_cons (t66 v h) (parents_nil v))))
theorem t227 : Sat v c227 := rupSound (a:=c227) (hs:=[c224,c219,c74]) (by decide +kernel) (parents_cons (t224 v h) (parents_cons (t219 v h) (parents_cons (t74 v h) (parents_nil v))))
theorem t229 : Sat v c229 := rupSound (a:=c229) (hs:=[c227,c225,c214,c221,c85]) (by decide +kernel) (parents_cons (t227 v h) (parents_cons (t225 v h) (parents_cons (t214 v h) (parents_cons (t221 v h) (parents_cons (t85 v h) (parents_nil v))))))
theorem no_assignment : False := by simpa [Sat,c229] using t229 v h
#print axioms no_assignment
end Case00
end PrimeCover
