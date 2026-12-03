import UnitProof

namespace PrimeCover
namespace Case01
set_option maxRecDepth 8192

def c1 : Clause := [(7,true),(13,true),(23,true)]
def c2 : Clause := [(23,false),(13,false),(7,false)]
def c3 : Clause := [(0,true),(6,true),(25,true),(31,true)]
def c4 : Clause := [(31,false),(25,false),(6,false),(0,false)]
def c5 : Clause := [(15,true),(19,true),(25,true),(31,true)]
def c6 : Clause := [(31,false),(25,false),(19,false),(15,false)]
def c7 : Clause := [(0,true),(11,true),(15,true)]
def c8 : Clause := [(15,false),(11,false),(0,false)]
def c9 : Clause := [(14,true),(18,true),(23,true),(30,true)]
def c10 : Clause := [(30,false),(23,false),(18,false),(14,false)]
def c11 : Clause := [(7,true),(10,true),(22,true),(32,true)]
def c12 : Clause := [(32,false),(22,false),(10,false),(7,false)]
def c13 : Clause := [(5,true),(12,true),(15,true),(25,true)]
def c14 : Clause := [(25,false),(15,false),(12,false),(5,false)]
def c15 : Clause := [(1,true),(12,true),(15,true),(32,true)]
def c16 : Clause := [(32,false),(15,false),(12,false),(1,false)]
def c17 : Clause := [(15,true),(20,true),(24,true)]
def c18 : Clause := [(24,false),(20,false),(15,false)]
def c19 : Clause := [(3,true),(12,true),(14,true),(22,true)]
def c20 : Clause := [(22,false),(14,false),(12,false),(3,false)]
def c21 : Clause := [(0,true),(12,true),(19,true),(24,true)]
def c22 : Clause := [(24,false),(19,false),(12,false),(0,false)]
def c25 : Clause := [(1,true),(9,true),(17,true),(25,true)]
def c26 : Clause := [(25,false),(17,false),(9,false),(1,false)]
def c27 : Clause := [(6,true),(7,true),(14,true)]
def c28 : Clause := [(14,false),(7,false),(6,false)]
def c29 : Clause := [(2,true),(3,true),(26,true)]
def c30 : Clause := [(26,false),(3,false),(2,false)]
def c31 : Clause := [(4,true),(11,true),(21,true)]
def c32 : Clause := [(21,false),(11,false),(4,false)]
def c33 : Clause := [(2,true),(4,true),(27,true)]
def c34 : Clause := [(27,false),(4,false),(2,false)]
def c35 : Clause := [(9,true),(11,true),(27,true)]
def c36 : Clause := [(27,false),(11,false),(9,false)]
def c37 : Clause := [(16,true),(21,true),(27,true)]
def c38 : Clause := [(27,false),(21,false),(16,false)]
def c39 : Clause := [(5,true),(13,true),(20,true)]
def c40 : Clause := [(20,false),(13,false),(5,false)]
def c41 : Clause := [(2,true),(5,true),(28,true)]
def c42 : Clause := [(28,false),(5,false),(2,false)]
def c43 : Clause := [(8,true),(13,true),(28,true)]
def c44 : Clause := [(28,false),(13,false),(8,false)]
def c45 : Clause := [(17,true),(20,true),(28,true)]
def c46 : Clause := [(28,false),(20,false),(17,false)]
def c47 : Clause := [(4,true),(5,true),(31,true),(32,true)]
def c48 : Clause := [(32,false),(31,false),(5,false),(4,false)]
def c49 : Clause := [(2,true),(6,true),(29,true)]
def c50 : Clause := [(29,false),(6,false),(2,false)]
def c51 : Clause := [(3,true),(6,true),(30,true)]
def c52 : Clause := [(30,false),(6,false),(3,false)]
def c53 : Clause := [(2,true),(8,true),(20,true)]
def c54 : Clause := [(20,false),(8,false),(2,false)]
def c57 : Clause := [(6,true),(8,true),(20,true),(29,true)]
def c58 : Clause := [(29,false),(20,false),(8,false),(6,false)]
def c59 : Clause := [(2,true),(12,true),(20,true),(29,true)]
def c60 : Clause := [(29,false),(20,false),(12,false),(2,false)]
def c61 : Clause := [(2,true),(9,true),(21,true)]
def c62 : Clause := [(21,false),(9,false),(2,false)]
def c63 : Clause := [(3,true),(9,true),(21,true),(26,true)]
def c65 : Clause := [(5,true),(9,true),(17,true),(32,true)]
def c66 : Clause := [(32,false),(17,false),(9,false),(5,false)]
def c67 : Clause := [(6,true),(9,true),(21,true),(29,true)]
def c69 : Clause := [(3,true),(10,true),(21,true)]
def c70 : Clause := [(21,false),(10,false),(3,false)]
def c72 : Clause := [(32,false),(26,false),(10,false),(8,false)]
def c73 : Clause := [(2,true),(11,true),(16,true)]
def c74 : Clause := [(16,false),(11,false),(2,false)]
def c75 : Clause := [(5,true),(11,true),(20,true),(31,true)]
def c76 : Clause := [(31,false),(20,false),(11,false),(5,false)]
def c77 : Clause := [(6,true),(11,true),(19,true)]
def c78 : Clause := [(19,false),(11,false),(6,false)]
def c79 : Clause := [(6,true),(12,true),(20,true)]
def c80 : Clause := [(20,false),(12,false),(6,false)]
def c81 : Clause := [(9,true),(12,true),(29,true),(32,true)]
def c82 : Clause := [(32,false),(29,false),(12,false),(9,false)]
def c83 : Clause := [(0,true),(13,true),(15,true),(31,true)]
def c84 : Clause := [(31,false),(15,false),(13,false),(0,false)]
def c85 : Clause := [(2,true),(13,true),(17,true)]
def c86 : Clause := [(17,false),(13,false),(2,false)]
def c87 : Clause := [(3,true),(13,true),(18,true)]
def c88 : Clause := [(18,false),(13,false),(3,false)]
def c89 : Clause := [(4,true),(13,true),(21,true),(31,true)]
def c90 : Clause := [(31,false),(21,false),(13,false),(4,false)]
def c91 : Clause := [(11,true),(13,true),(31,true)]
def c92 : Clause := [(31,false),(13,false),(11,false)]
def c93 : Clause := [(2,true),(7,true),(14,true),(29,true)]
def c94 : Clause := [(29,false),(14,false),(7,false),(2,false)]
def c95 : Clause := [(5,true),(8,true),(16,true),(31,true)]
def c96 : Clause := [(31,false),(16,false),(8,false),(5,false)]
def c97 : Clause := [(6,true),(11,true),(16,true),(29,true)]
def c98 : Clause := [(29,false),(16,false),(11,false),(6,false)]
def c99 : Clause := [(2,true),(11,true),(19,true),(29,true)]
def c101 : Clause := [(2,true),(13,true),(16,true),(31,true)]
def c102 : Clause := [(31,false),(16,false),(13,false),(2,false)]
def c103 : Clause := [(2,true),(11,true),(17,true),(31,true)]
def c104 : Clause := [(31,false),(17,false),(11,false),(2,false)]
def c107 : Clause := [(4,true),(9,true),(17,true),(31,true)]
def c109 : Clause := [(6,true),(13,true),(17,true),(29,true)]
def c110 : Clause := [(29,false),(17,false),(13,false),(6,false)]
def c111 : Clause := [(5,true),(12,true),(17,true),(29,true)]
def c112 : Clause := [(29,false),(17,false),(12,false),(5,false)]
def c113 : Clause := [(5,true),(8,true),(18,true),(26,true)]
def c114 : Clause := [(26,false),(18,false),(8,false),(5,false)]
def c115 : Clause := [(3,true),(11,true),(18,true),(31,true)]
def c116 : Clause := [(31,false),(18,false),(11,false),(3,false)]
def c117 : Clause := [(4,true),(9,true),(19,true),(29,true)]
def c118 : Clause := [(29,false),(19,false),(9,false),(4,false)]
def c119 : Clause := [(4,true),(10,true),(19,true),(30,true)]
def c120 : Clause := [(30,false),(19,false),(10,false),(4,false)]
def c122 : Clause := [(31,false),(19,false),(13,false),(6,false)]
def c123 : Clause := [(17,true),(19,true),(29,true),(31,true)]
def c124 : Clause := [(31,false),(29,false),(19,false),(17,false)]
def c125 : Clause := [(4,true),(11,true),(20,true),(32,true)]
def c126 : Clause := [(32,false),(20,false),(11,false),(4,false)]
def c127 : Clause := [(2,true),(9,true),(20,true),(32,true)]
def c128 : Clause := [(32,false),(20,false),(9,false),(2,false)]
def c129 : Clause := [(2,true),(8,true),(21,true),(32,true)]
def c130 : Clause := [(32,false),(21,false),(8,false),(2,false)]
def c131 : Clause := [(5,true),(13,true),(21,true),(32,true)]
def c133 : Clause := [(6,true),(12,true),(21,true),(32,true)]
def c134 : Clause := [(32,false),(21,false),(12,false),(6,false)]
def c135 : Clause := [(20,true),(21,true),(32,true)]
def c136 : Clause := [(32,false),(21,false),(20,false)]
def c138 : Clause := [(13,true),(17,true),(20,true),(28,false)]
def c139 : Clause := [(19,false),(20,true),(24,false),(25,false),(28,false),(29,false),(31,false)]
def c140 : Clause := [(11,true),(19,true),(16,true),(29,false)]
def c141 : Clause := [(21,false),(24,false),(25,false),(26,false),(27,false),(28,false),(29,false),(30,false),(31,false),(32,false)]
def c142 : Clause := [(20,true),(13,true),(21,true),(28,false),(32,false)]
def c143 : Clause := [(13,true),(22,false),(23,false),(21,true),(26,false),(28,false),(29,false),(30,false),(32,false)]
def c144 : Clause := [(13,false),(21,true),(24,false),(25,false),(27,false),(28,false),(29,false),(31,false)]
def c145 : Clause := [(23,false),(13,true),(21,true),(26,false),(28,false),(29,false),(30,false),(32,false)]
def c146 : Clause := [(24,false),(25,false),(32,false),(26,false),(27,false),(28,false),(29,false),(30,false),(31,false)]
def c147 : Clause := [(13,true),(21,true),(26,false),(28,false),(29,false),(30,false),(32,false)]
def c148 : Clause := [(21,true),(25,false),(26,false),(27,false),(28,false),(29,false),(30,false),(31,false),(32,false)]
def c149 : Clause := [(25,false),(26,false),(32,false),(31,false),(27,false),(28,false),(29,false),(30,false)]
def c150 : Clause := [(13,true),(20,true),(26,false),(28,false),(29,false),(30,false)]
def c151 : Clause := [(21,false),(26,false),(27,false),(28,false),(29,false),(30,false),(31,false),(32,false)]
def c152 : Clause := [(26,false),(27,false),(32,false),(31,false),(30,false),(28,false),(29,false)]
def c153 : Clause := [(13,false),(21,true),(26,true),(27,false),(28,false),(31,false),(32,false)]
def c154 : Clause := [(21,true),(26,true),(32,false),(27,false),(28,false),(31,false)]
def c155 : Clause := [(13,true),(20,true),(26,true),(28,false),(29,false),(30,false)]
def c156 : Clause := [(15,true),(12,false),(19,false),(11,true),(20,true)]
def c157 : Clause := [(27,false),(28,false),(32,false),(31,false),(30,false),(29,false)]
def c158 : Clause := [(13,false),(20,true),(21,false),(27,true),(28,false),(31,false)]
def c159 : Clause := [(13,true),(20,true),(30,false),(28,false),(29,false)]
def c160 : Clause := [(21,false),(28,false),(29,false),(30,false),(31,false),(32,false)]
def c161 : Clause := [(13,true),(21,true),(27,true),(28,false),(32,false)]
def c162 : Clause := [(15,false),(12,true),(19,true),(20,false),(13,false),(31,false)]
def c163 : Clause := [(28,false),(29,false),(32,false),(31,false),(30,false)]
def c164 : Clause := [(20,false),(11,true),(13,false),(28,true),(32,false)]
def c165 : Clause := [(13,false),(28,true),(29,false),(31,false),(32,false)]
def c166 : Clause := [(20,true),(13,true),(28,true),(29,false),(30,false),(31,false)]
def c167 : Clause := [(29,false),(30,false),(32,false),(31,false)]
def c168 : Clause := [(28,true),(20,false),(13,true),(32,false)]
def c169 : Clause := [(20,false),(13,true),(29,true),(32,false)]
def c170 : Clause := [(28,false),(13,true),(29,true),(32,false)]
def c171 : Clause := [(2,true),(13,true),(29,true),(32,false)]
def c172 : Clause := [(13,true),(29,true),(31,false),(32,false)]
def c173 : Clause := [(2,false),(20,true),(29,true),(31,false),(32,false)]
def c174 : Clause := [(2,true),(13,false),(29,true),(31,false)]
def c175 : Clause := [(29,true),(31,false),(32,false)]
def c176 : Clause := [(2,false),(21,true),(13,false),(31,false)]
def c177 : Clause := [(20,false),(13,false),(31,false),(32,false)]
def c178 : Clause := [(13,false),(31,false),(32,false)]
def c179 : Clause := [(2,false),(5,false),(20,true),(29,false)]
def c180 : Clause := [(20,true),(31,false),(32,false)]
def c181 : Clause := [(29,false),(31,false),(32,false)]
def c182 : Clause := [(31,false),(32,false)]
def c183 : Clause := [(20,false),(13,true),(32,false)]
def c184 : Clause := [(13,true),(29,false),(32,false)]
def c185 : Clause := [(2,true),(20,true),(13,false),(29,false)]
def c186 : Clause := [(20,true),(13,false),(29,false),(31,true)]
def c187 : Clause := [(2,false),(29,false),(32,false)]
def c188 : Clause := [(29,false),(32,false)]
def c189 : Clause := [(2,true),(5,true),(20,false),(29,true)]
def c190 : Clause := [(20,false),(13,false),(32,false)]
def c191 : Clause := [(2,false),(13,false),(32,false)]
def c192 : Clause := [(13,false),(32,false)]
def c193 : Clause := [(32,false)]
def c194 : Clause := [(11,false),(6,false),(9,true),(29,true),(21,false)]
def c195 : Clause := [(11,true),(2,false),(20,true)]
def c196 : Clause := [(15,false),(6,true),(31,true),(11,false),(12,false),(5,false)]
def c197 : Clause := [(2,false),(29,true),(20,true),(13,true)]
def c198 : Clause := [(11,false),(9,false),(2,true),(21,false)]
def c199 : Clause := [(2,true),(20,true),(13,true)]
def c200 : Clause := [(20,true),(13,true)]
def c201 : Clause := [(2,false),(13,true)]
def c202 : Clause := [(11,true),(5,false),(13,true)]
def c203 : Clause := [(15,true),(31,true),(19,true),(9,false),(12,true),(17,false)]
def c204 : Clause := [(29,true),(13,true)]
def c205 : Clause := [(13,true)]
def c206 : Clause := [(2,true),(20,false)]
def c207 : Clause := [(29,false),(20,false)]
def c208 : Clause := [(3,false),(20,false)]
def c209 : Clause := [(20,false)]
def c210 : Clause := [(21,true)]
def c211 : Clause := [(2,false)]
def c212 : Clause := [(8,true)]
def c213 : Clause := [(9,true)]
def c214 : Clause := [(29,false)]
def c215 : Clause := [(28,false)]
def c216 : Clause := [(11,false)]
def c217 : Clause := [(6,true)]
def c218 : Clause := [(31,false)]
def c219 : Clause := [(12,true)]
def c221 : Clause := [(5,true)]
def c228 : Clause := [(3,true)]
def c229 : Clause := [(30,false)]
def c230 : Clause := [(18,false)]
def c231 : Clause := [(10,false)]
def c233 : Clause := [(14,false)]
def c234 : Clause := [(23,true)]
def c235 : Clause := [(7,true)]
def c236 : Clause := []

def root (i : Nat) : Clause := (if i < 67 then (if i < 33 then (if i < 16 then (if i < 8 then (if i < 4 then (if i < 2 then c1 else (if i < 3 then c2 else c3)) else (if i < 6 then (if i < 5 then c4 else c5) else (if i < 7 then c6 else c7))) else (if i < 12 then (if i < 10 then (if i < 9 then c8 else c9) else (if i < 11 then c10 else c11)) else (if i < 14 then (if i < 13 then c12 else c13) else (if i < 15 then c14 else c15)))) else (if i < 25 then (if i < 19 then (if i < 17 then c16 else (if i < 18 then c17 else c18)) else (if i < 21 then (if i < 20 then c19 else c20) else (if i < 22 then c21 else c22))) else (if i < 29 then (if i < 27 then (if i < 26 then c25 else c26) else (if i < 28 then c27 else c28)) else (if i < 31 then (if i < 30 then c29 else c30) else (if i < 32 then c31 else c32))))) else (if i < 48 then (if i < 40 then (if i < 36 then (if i < 34 then c33 else (if i < 35 then c34 else c35)) else (if i < 38 then (if i < 37 then c36 else c37) else (if i < 39 then c38 else c39))) else (if i < 44 then (if i < 42 then (if i < 41 then c40 else c41) else (if i < 43 then c42 else c43)) else (if i < 46 then (if i < 45 then c44 else c45) else (if i < 47 then c46 else c47)))) else (if i < 58 then (if i < 52 then (if i < 50 then (if i < 49 then c48 else c49) else (if i < 51 then c50 else c51)) else (if i < 54 then (if i < 53 then c52 else c53) else (if i < 57 then c54 else c57))) else (if i < 62 then (if i < 60 then (if i < 59 then c58 else c59) else (if i < 61 then c60 else c61)) else (if i < 65 then (if i < 63 then c62 else c63) else (if i < 66 then c65 else c66)))))) else (if i < 101 then (if i < 84 then (if i < 76 then (if i < 72 then (if i < 69 then c67 else (if i < 70 then c69 else c70)) else (if i < 74 then (if i < 73 then c72 else c73) else (if i < 75 then c74 else c75))) else (if i < 80 then (if i < 78 then (if i < 77 then c76 else c77) else (if i < 79 then c78 else c79)) else (if i < 82 then (if i < 81 then c80 else c81) else (if i < 83 then c82 else c83)))) else (if i < 92 then (if i < 88 then (if i < 86 then (if i < 85 then c84 else c85) else (if i < 87 then c86 else c87)) else (if i < 90 then (if i < 89 then c88 else c89) else (if i < 91 then c90 else c91))) else (if i < 96 then (if i < 94 then (if i < 93 then c92 else c93) else (if i < 95 then c94 else c95)) else (if i < 98 then (if i < 97 then c96 else c97) else (if i < 99 then c98 else c99))))) else (if i < 119 then (if i < 111 then (if i < 104 then (if i < 102 then c101 else (if i < 103 then c102 else c103)) else (if i < 109 then (if i < 107 then c104 else c107) else (if i < 110 then c109 else c110))) else (if i < 115 then (if i < 113 then (if i < 112 then c111 else c112) else (if i < 114 then c113 else c114)) else (if i < 117 then (if i < 116 then c115 else c116) else (if i < 118 then c117 else c118)))) else (if i < 128 then (if i < 124 then (if i < 122 then (if i < 120 then c119 else c120) else (if i < 123 then c122 else c123)) else (if i < 126 then (if i < 125 then c124 else c125) else (if i < 127 then c126 else c127))) else (if i < 133 then (if i < 130 then (if i < 129 then c128 else c129) else (if i < 131 then c130 else c131)) else (if i < 135 then (if i < 134 then c133 else c134) else (if i < 136 then c135 else c136)))))))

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
theorem t57 : Sat v c57 := h 57
theorem t58 : Sat v c58 := h 58
theorem t59 : Sat v c59 := h 59
theorem t60 : Sat v c60 := h 60
theorem t61 : Sat v c61 := h 61
theorem t62 : Sat v c62 := h 62
theorem t63 : Sat v c63 := h 63
theorem t65 : Sat v c65 := h 65
theorem t66 : Sat v c66 := h 66
theorem t67 : Sat v c67 := h 67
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
theorem t101 : Sat v c101 := h 101
theorem t102 : Sat v c102 := h 102
theorem t103 : Sat v c103 := h 103
theorem t104 : Sat v c104 := h 104
theorem t107 : Sat v c107 := h 107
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
theorem t133 : Sat v c133 := h 133
theorem t134 : Sat v c134 := h 134
theorem t135 : Sat v c135 := h 135
theorem t136 : Sat v c136 := h 136
theorem t138 : Sat v c138 := rupSound (a:=c138) (hs:=[c39,c85,c42]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t85 v h) (parents_cons (t42 v h) (parents_nil v))))
theorem t139 : Sat v c139 := rupSound (a:=c139) (hs:=[c124,c6,c138,c92,c122,c7,c79,c22]) (by decide +kernel) (parents_cons (t124 v h) (parents_cons (t6 v h) (parents_cons (t138 v h) (parents_cons (t92 v h) (parents_cons (t122 v h) (parents_cons (t7 v h) (parents_cons (t79 v h) (parents_cons (t22 v h) (parents_nil v)))))))))
theorem t140 : Sat v c140 := rupSound (a:=c140) (hs:=[c73,c77,c50]) (by decide +kernel) (parents_cons (t73 v h) (parents_cons (t77 v h) (parents_cons (t50 v h) (parents_nil v))))
theorem t141 : Sat v c141 := rupSound (a:=c141) (hs:=[c38,c136,c139,c140,c92,c39,c138,c42,c112,c53,c79,c114,c52,c87]) (by decide +kernel) (parents_cons (t38 v h) (parents_cons (t136 v h) (parents_cons (t139 v h) (parents_cons (t140 v h) (parents_cons (t92 v h) (parents_cons (t39 v h) (parents_cons (t138 v h) (parents_cons (t42 v h) (parents_cons (t112 v h) (parents_cons (t53 v h) (parents_cons (t79 v h) (parents_cons (t114 v h) (parents_cons (t52 v h) (parents_cons (t87 v h) (parents_nil v)))))))))))))))
theorem t142 : Sat v c142 := rupSound (a:=c142) (hs:=[c39,c138,c42,c66,c61]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t138 v h) (parents_cons (t42 v h) (parents_cons (t66 v h) (parents_cons (t61 v h) (parents_nil v))))))
theorem t143 : Sat v c143 := rupSound (a:=c143) (hs:=[c142,c46,c85,c50,c30,c69,c87,c12,c10,c27]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t46 v h) (parents_cons (t85 v h) (parents_cons (t50 v h) (parents_cons (t30 v h) (parents_cons (t69 v h) (parents_cons (t87 v h) (parents_cons (t12 v h) (parents_cons (t10 v h) (parents_cons (t27 v h) (parents_nil v)))))))))))
theorem t144 : Sat v c144 := rupSound (a:=c144) (hs:=[c92,c44,c31,c34,c61,c53,c118,c18,c77,c7,c4]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t44 v h) (parents_cons (t31 v h) (parents_cons (t34 v h) (parents_cons (t61 v h) (parents_cons (t53 v h) (parents_cons (t118 v h) (parents_cons (t18 v h) (parents_cons (t77 v h) (parents_cons (t7 v h) (parents_cons (t4 v h) (parents_nil v))))))))))))
theorem t145 : Sat v c145 := rupSound (a:=c145) (hs:=[c142,c46,c85,c30,c87,c60,c143,c19,c10]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t46 v h) (parents_cons (t85 v h) (parents_cons (t30 v h) (parents_cons (t87 v h) (parents_cons (t60 v h) (parents_cons (t143 v h) (parents_cons (t19 v h) (parents_cons (t10 v h) (parents_nil v))))))))))
theorem t146 : Sat v c146 := rupSound (a:=c146) (hs:=[c141,c144,c142,c46,c85,c60,c30,c69,c145,c1,c94,c12,c19]) (by decide +kernel) (parents_cons (t141 v h) (parents_cons (t144 v h) (parents_cons (t142 v h) (parents_cons (t46 v h) (parents_cons (t85 v h) (parents_cons (t60 v h) (parents_cons (t30 v h) (parents_cons (t69 v h) (parents_cons (t145 v h) (parents_cons (t1 v h) (parents_cons (t94 v h) (parents_cons (t12 v h) (parents_cons (t19 v h) (parents_nil v))))))))))))))
theorem t147 : Sat v c147 := rupSound (a:=c147) (hs:=[c142,c145,c46,c1,c85,c94,c60,c30,c19,c69,c12]) (by decide +kernel) (parents_cons (t142 v h) (parents_cons (t145 v h) (parents_cons (t46 v h) (parents_cons (t1 v h) (parents_cons (t85 v h) (parents_cons (t94 v h) (parents_cons (t60 v h) (parents_cons (t30 v h) (parents_cons (t19 v h) (parents_cons (t69 v h) (parents_cons (t12 v h) (parents_nil v))))))))))))
theorem t148 : Sat v c148 := rupSound (a:=c148) (hs:=[c146,c147,c92,c31,c34,c61,c118,c82,c77,c21,c4]) (by decide +kernel) (parents_cons (t146 v h) (parents_cons (t147 v h) (parents_cons (t92 v h) (parents_cons (t31 v h) (parents_cons (t34 v h) (parents_cons (t61 v h) (parents_cons (t118 v h) (parents_cons (t82 v h) (parents_cons (t77 v h) (parents_cons (t21 v h) (parents_cons (t4 v h) (parents_nil v))))))))))))
theorem t149 : Sat v c149 := rupSound (a:=c149) (hs:=[c146,c148,c38,c136,c17,c6,c140,c92,c8,c39,c21,c14]) (by decide +kernel) (parents_cons (t146 v h) (parents_cons (t148 v h) (parents_cons (t38 v h) (parents_cons (t136 v h) (parents_cons (t17 v h) (parents_cons (t6 v h) (parents_cons (t140 v h) (parents_cons (t92 v h) (parents_cons (t8 v h) (parents_cons (t39 v h) (parents_cons (t21 v h) (parents_cons (t14 v h) (parents_nil v)))))))))))))
theorem t150 : Sat v c150 := rupSound (a:=c150) (hs:=[c39,c138,c42,c112,c53,c79,c114,c52,c87]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t138 v h) (parents_cons (t42 v h) (parents_cons (t112 v h) (parents_cons (t53 v h) (parents_cons (t79 v h) (parents_cons (t114 v h) (parents_cons (t52 v h) (parents_cons (t87 v h) (parents_nil v))))))))))
theorem t151 : Sat v c151 := rupSound (a:=c151) (hs:=[c149,c38,c136,c150,c92,c140,c73,c124,c122,c62,c79,c25,c16,c17,c7,c22]) (by decide +kernel) (parents_cons (t149 v h) (parents_cons (t38 v h) (parents_cons (t136 v h) (parents_cons (t150 v h) (parents_cons (t92 v h) (parents_cons (t140 v h) (parents_cons (t73 v h) (parents_cons (t124 v h) (parents_cons (t122 v h) (parents_cons (t62 v h) (parents_cons (t79 v h) (parents_cons (t25 v h) (parents_cons (t16 v h) (parents_cons (t17 v h) (parents_cons (t7 v h) (parents_cons (t22 v h) (parents_nil v)))))))))))))))))
theorem t152 : Sat v c152 := rupSound (a:=c152) (hs:=[c149,c151,c147,c92,c44,c31,c34,c48,c61,c53,c118,c82,c13,c18,c84,c21]) (by decide +kernel) (parents_cons (t149 v h) (parents_cons (t151 v h) (parents_cons (t147 v h) (parents_cons (t92 v h) (parents_cons (t44 v h) (parents_cons (t31 v h) (parents_cons (t34 v h) (parents_cons (t48 v h) (parents_cons (t61 v h) (parents_cons (t53 v h) (parents_cons (t118 v h) (parents_cons (t82 v h) (parents_cons (t13 v h) (parents_cons (t18 v h) (parents_cons (t84 v h) (parents_cons (t21 v h) (parents_nil v)))))))))))))))))
theorem t153 : Sat v c153 := rupSound (a:=c153) (hs:=[c92,c44,c31,c34,c48,c29,c113,c88]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t44 v h) (parents_cons (t31 v h) (parents_cons (t34 v h) (parents_cons (t48 v h) (parents_cons (t29 v h) (parents_cons (t113 v h) (parents_cons (t88 v h) (parents_nil v)))))))))
theorem t154 : Sat v c154 := rupSound (a:=c154) (hs:=[c153,c142,c46,c85,c54,c42,c34,c128,c113,c31,c63,c116]) (by decide +kernel) (parents_cons (t153 v h) (parents_cons (t142 v h) (parents_cons (t46 v h) (parents_cons (t85 v h) (parents_cons (t54 v h) (parents_cons (t42 v h) (parents_cons (t34 v h) (parents_cons (t128 v h) (parents_cons (t113 v h) (parents_cons (t31 v h) (parents_cons (t63 v h) (parents_cons (t116 v h) (parents_nil v)))))))))))))
theorem t155 : Sat v c155 := rupSound (a:=c155) (hs:=[c39,c138,c42,c112,c29,c79,c52]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t138 v h) (parents_cons (t42 v h) (parents_cons (t112 v h) (parents_cons (t29 v h) (parents_cons (t79 v h) (parents_cons (t52 v h) (parents_nil v))))))))
theorem t156 : Sat v c156 := rupSound (a:=c156) (hs:=[c17,c7,c22]) (by decide +kernel) (parents_cons (t17 v h) (parents_cons (t7 v h) (parents_cons (t22 v h) (parents_nil v))))
theorem t157 : Sat v c157 := rupSound (a:=c157) (hs:=[c152,c154,c38,c136,c155,c92,c140,c73,c124,c122,c62,c79,c156,c6,c16,c25]) (by decide +kernel) (parents_cons (t152 v h) (parents_cons (t154 v h) (parents_cons (t38 v h) (parents_cons (t136 v h) (parents_cons (t155 v h) (parents_cons (t92 v h) (parents_cons (t140 v h) (parents_cons (t73 v h) (parents_cons (t124 v h) (parents_cons (t122 v h) (parents_cons (t62 v h) (parents_cons (t79 v h) (parents_cons (t156 v h) (parents_cons (t6 v h) (parents_cons (t16 v h) (parents_cons (t25 v h) (parents_nil v)))))))))))))))))
theorem t158 : Sat v c158 := rupSound (a:=c158) (hs:=[c92,c44,c35,c53,c62]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t44 v h) (parents_cons (t35 v h) (parents_cons (t53 v h) (parents_cons (t62 v h) (parents_nil v))))))
theorem t159 : Sat v c159 := rupSound (a:=c159) (hs:=[c150,c155]) (by decide +kernel) (parents_cons (t150 v h) (parents_cons (t155 v h) (parents_nil v)))
theorem t160 : Sat v c160 := rupSound (a:=c160) (hs:=[c157,c136,c158,c159]) (by decide +kernel) (parents_cons (t157 v h) (parents_cons (t136 v h) (parents_cons (t158 v h) (parents_cons (t159 v h) (parents_nil v)))))
theorem t161 : Sat v c161 := rupSound (a:=c161) (hs:=[c37,c142,c46,c85,c128,c74,c35]) (by decide +kernel) (parents_cons (t37 v h) (parents_cons (t142 v h) (parents_cons (t46 v h) (parents_cons (t85 v h) (parents_cons (t128 v h) (parents_cons (t74 v h) (parents_cons (t35 v h) (parents_nil v))))))))
theorem t162 : Sat v c162 := rupSound (a:=c162) (hs:=[c18,c84,c21]) (by decide +kernel) (parents_cons (t18 v h) (parents_cons (t84 v h) (parents_cons (t21 v h) (parents_nil v))))
theorem t163 : Sat v c163 := rupSound (a:=c163) (hs:=[c157,c160,c37,c161,c92,c44,c102,c31,c35,c53,c48,c118,c82,c77,c162,c7,c13,c4]) (by decide +kernel) (parents_cons (t157 v h) (parents_cons (t160 v h) (parents_cons (t37 v h) (parents_cons (t161 v h) (parents_cons (t92 v h) (parents_cons (t44 v h) (parents_cons (t102 v h) (parents_cons (t31 v h) (parents_cons (t35 v h) (parents_cons (t53 v h) (parents_cons (t48 v h) (parents_cons (t118 v h) (parents_cons (t82 v h) (parents_cons (t77 v h) (parents_cons (t162 v h) (parents_cons (t7 v h) (parents_cons (t13 v h) (parents_cons (t4 v h) (parents_nil v)))))))))))))))))))
theorem t164 : Sat v c164 := rupSound (a:=c164) (hs:=[c136,c40,c31,c41,c34,c128,c35]) (by decide +kernel) (parents_cons (t136 v h) (parents_cons (t40 v h) (parents_cons (t31 v h) (parents_cons (t41 v h) (parents_cons (t34 v h) (parents_cons (t128 v h) (parents_cons (t35 v h) (parents_nil v))))))))
theorem t165 : Sat v c165 := rupSound (a:=c165) (hs:=[c92,c164,c45,c110,c124,c77]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t164 v h) (parents_cons (t45 v h) (parents_cons (t110 v h) (parents_cons (t124 v h) (parents_cons (t77 v h) (parents_nil v)))))))
theorem t166 : Sat v c166 := rupSound (a:=c166) (hs:=[c43,c45,c39,c124,c96,c112,c140,c79,c104,c52,c29,c87,c114]) (by decide +kernel) (parents_cons (t43 v h) (parents_cons (t45 v h) (parents_cons (t39 v h) (parents_cons (t124 v h) (parents_cons (t96 v h) (parents_cons (t112 v h) (parents_cons (t140 v h) (parents_cons (t79 v h) (parents_cons (t104 v h) (parents_cons (t52 v h) (parents_cons (t29 v h) (parents_cons (t87 v h) (parents_cons (t114 v h) (parents_nil v))))))))))))))
theorem t167 : Sat v c167 := rupSound (a:=c167) (hs:=[c163,c165,c43,c166,c136,c54,c41,c61,c85,c66]) (by decide +kernel) (parents_cons (t163 v h) (parents_cons (t165 v h) (parents_cons (t43 v h) (parents_cons (t166 v h) (parents_cons (t136 v h) (parents_cons (t54 v h) (parents_cons (t41 v h) (parents_cons (t61 v h) (parents_cons (t85 v h) (parents_cons (t66 v h) (parents_nil v)))))))))))
theorem t168 : Sat v c168 := rupSound (a:=c168) (hs:=[c136,c43,c54,c41,c61,c85,c66]) (by decide +kernel) (parents_cons (t136 v h) (parents_cons (t43 v h) (parents_cons (t54 v h) (parents_cons (t41 v h) (parents_cons (t61 v h) (parents_cons (t85 v h) (parents_cons (t66 v h) (parents_nil v))))))))
theorem t169 : Sat v c169 := rupSound (a:=c169) (hs:=[c168,c46,c85,c109,c42,c80,c111]) (by decide +kernel) (parents_cons (t168 v h) (parents_cons (t46 v h) (parents_cons (t85 v h) (parents_cons (t109 v h) (parents_cons (t42 v h) (parents_cons (t80 v h) (parents_cons (t111 v h) (parents_nil v))))))))
theorem t170 : Sat v c170 := rupSound (a:=c170) (hs:=[c169,c39,c142,c42,c49,c59,c134]) (by decide +kernel) (parents_cons (t169 v h) (parents_cons (t39 v h) (parents_cons (t142 v h) (parents_cons (t42 v h) (parents_cons (t49 v h) (parents_cons (t59 v h) (parents_cons (t134 v h) (parents_nil v))))))))
theorem t171 : Sat v c171 := rupSound (a:=c171) (hs:=[c169,c39,c170,c45,c66,c49,c61,c59,c134]) (by decide +kernel) (parents_cons (t169 v h) (parents_cons (t39 v h) (parents_cons (t170 v h) (parents_cons (t45 v h) (parents_cons (t66 v h) (parents_cons (t49 v h) (parents_cons (t61 v h) (parents_cons (t59 v h) (parents_cons (t134 v h) (parents_nil v))))))))))
theorem t172 : Sat v c172 := rupSound (a:=c172) (hs:=[c169,c39,c48,c170,c43,c45,c171,c130,c104,c31]) (by decide +kernel) (parents_cons (t169 v h) (parents_cons (t39 v h) (parents_cons (t48 v h) (parents_cons (t170 v h) (parents_cons (t43 v h) (parents_cons (t45 v h) (parents_cons (t171 v h) (parents_cons (t130 v h) (parents_cons (t104 v h) (parents_cons (t31 v h) (parents_nil v)))))))))))
theorem t173 : Sat v c173 := rupSound (a:=c173) (hs:=[c172,c92,c86,c102,c45,c97,c42,c111,c134,c31,c37,c34]) (by decide +kernel) (parents_cons (t172 v h) (parents_cons (t92 v h) (parents_cons (t86 v h) (parents_cons (t102 v h) (parents_cons (t45 v h) (parents_cons (t97 v h) (parents_cons (t42 v h) (parents_cons (t111 v h) (parents_cons (t134 v h) (parents_cons (t31 v h) (parents_cons (t37 v h) (parents_cons (t34 v h) (parents_nil v)))))))))))))
theorem t174 : Sat v c174 := rupSound (a:=c174) (hs:=[c92,c49,c99,c122]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t49 v h) (parents_cons (t99 v h) (parents_cons (t122 v h) (parents_nil v)))))
theorem t175 : Sat v c175 := rupSound (a:=c175) (hs:=[c172,c92,c174,c86,c102,c173,c97,c40,c80,c111]) (by decide +kernel) (parents_cons (t172 v h) (parents_cons (t92 v h) (parents_cons (t174 v h) (parents_cons (t86 v h) (parents_cons (t102 v h) (parents_cons (t173 v h) (parents_cons (t97 v h) (parents_cons (t40 v h) (parents_cons (t80 v h) (parents_cons (t111 v h) (parents_nil v)))))))))))
theorem t176 : Sat v c176 := rupSound (a:=c176) (hs:=[c92,c31,c102,c34,c37]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t31 v h) (parents_cons (t102 v h) (parents_cons (t34 v h) (parents_cons (t37 v h) (parents_nil v))))))
theorem t177 : Sat v c177 := rupSound (a:=c177) (hs:=[c92,c175,c136,c40,c31,c176,c61,c118,c82,c162,c77,c7,c13,c4]) (by decide +kernel) (parents_cons (t92 v h) (parents_cons (t175 v h) (parents_cons (t136 v h) (parents_cons (t40 v h) (parents_cons (t31 v h) (parents_cons (t176 v h) (parents_cons (t61 v h) (parents_cons (t118 v h) (parents_cons (t82 v h) (parents_cons (t162 v h) (parents_cons (t77 v h) (parents_cons (t7 v h) (parents_cons (t13 v h) (parents_cons (t4 v h) (parents_nil v)))))))))))))))
theorem t178 : Sat v c178 := rupSound (a:=c178) (hs:=[c175,c167,c165,c44,c177,c53,c50,c42,c51,c30,c88,c113]) (by decide +kernel) (parents_cons (t175 v h) (parents_cons (t167 v h) (parents_cons (t165 v h) (parents_cons (t44 v h) (parents_cons (t177 v h) (parents_cons (t53 v h) (parents_cons (t50 v h) (parents_cons (t42 v h) (parents_cons (t51 v h) (parents_cons (t30 v h) (parents_cons (t88 v h) (parents_cons (t113 v h) (parents_nil v)))))))))))))
theorem t179 : Sat v c179 := rupSound (a:=c179) (hs:=[c50,c42,c79,c45,c112]) (by decide +kernel) (parents_cons (t50 v h) (parents_cons (t42 v h) (parents_cons (t79 v h) (parents_cons (t45 v h) (parents_cons (t112 v h) (parents_nil v))))))
theorem t180 : Sat v c180 := rupSound (a:=c180) (hs:=[c178,c175,c167,c39,c48,c179,c53,c85,c124,c66,c119,c61,c72,c70,c29]) (by decide +kernel) (parents_cons (t178 v h) (parents_cons (t175 v h) (parents_cons (t167 v h) (parents_cons (t39 v h) (parents_cons (t48 v h) (parents_cons (t179 v h) (parents_cons (t53 v h) (parents_cons (t85 v h) (parents_cons (t124 v h) (parents_cons (t66 v h) (parents_cons (t119 v h) (parents_cons (t61 v h) (parents_cons (t72 v h) (parents_cons (t70 v h) (parents_cons (t29 v h) (parents_nil v))))))))))))))))
theorem t181 : Sat v c181 := rupSound (a:=c181) (hs:=[c167,c178,c180,c136,c168,c46,c161,c154,c85,c30,c50,c51]) (by decide +kernel) (parents_cons (t167 v h) (parents_cons (t178 v h) (parents_cons (t180 v h) (parents_cons (t136 v h) (parents_cons (t168 v h) (parents_cons (t46 v h) (parents_cons (t161 v h) (parents_cons (t154 v h) (parents_cons (t85 v h) (parents_cons (t30 v h) (parents_cons (t50 v h) (parents_cons (t51 v h) (parents_nil v)))))))))))))
theorem t182 : Sat v c182 := rupSound (a:=c182) (hs:=[c175,c181]) (by decide +kernel) (parents_cons (t175 v h) (parents_cons (t181 v h) (parents_nil v)))
theorem t183 : Sat v c183 := rupSound (a:=c183) (hs:=[c182,c91,c136,c126,c89]) (by decide +kernel) (parents_cons (t182 v h) (parents_cons (t91 v h) (parents_cons (t136 v h) (parents_cons (t126 v h) (parents_cons (t89 v h) (parents_nil v))))))
theorem t184 : Sat v c184 := rupSound (a:=c184) (hs:=[c182,c91,c183,c39,c179,c101,c85,c98,c112,c79]) (by decide +kernel) (parents_cons (t182 v h) (parents_cons (t91 v h) (parents_cons (t183 v h) (parents_cons (t39 v h) (parents_cons (t179 v h) (parents_cons (t101 v h) (parents_cons (t85 v h) (parents_cons (t98 v h) (parents_cons (t112 v h) (parents_cons (t79 v h) (parents_nil v)))))))))))
theorem t185 : Sat v c185 := rupSound (a:=c185) (hs:=[c53,c44,c45,c41,c110,c112,c79]) (by decide +kernel) (parents_cons (t53 v h) (parents_cons (t44 v h) (parents_cons (t45 v h) (parents_cons (t41 v h) (parents_cons (t110 v h) (parents_cons (t112 v h) (parents_cons (t79 v h) (parents_nil v))))))))
theorem t186 : Sat v c186 := rupSound (a:=c186) (hs:=[c185,c86,c179,c45,c44,c75,c95,c74]) (by decide +kernel) (parents_cons (t185 v h) (parents_cons (t86 v h) (parents_cons (t179 v h) (parents_cons (t45 v h) (parents_cons (t44 v h) (parents_cons (t75 v h) (parents_cons (t95 v h) (parents_cons (t74 v h) (parents_nil v)))))))))
theorem t187 : Sat v c187 := rupSound (a:=c187) (hs:=[c182,c184,c186,c86,c128,c107,c126,c34,c35]) (by decide +kernel) (parents_cons (t182 v h) (parents_cons (t184 v h) (parents_cons (t186 v h) (parents_cons (t86 v h) (parents_cons (t128 v h) (parents_cons (t107 v h) (parents_cons (t126 v h) (parents_cons (t34 v h) (parents_cons (t35 v h) (parents_nil v))))))))))
theorem t188 : Sat v c188 := rupSound (a:=c188) (hs:=[c182,c184,c186,c136,c40,c187,c61,c41,c46,c103,c126,c36,c33]) (by decide +kernel) (parents_cons (t182 v h) (parents_cons (t184 v h) (parents_cons (t186 v h) (parents_cons (t136 v h) (parents_cons (t40 v h) (parents_cons (t187 v h) (parents_cons (t61 v h) (parents_cons (t41 v h) (parents_cons (t46 v h) (parents_cons (t103 v h) (parents_cons (t126 v h) (parents_cons (t36 v h) (parents_cons (t33 v h) (parents_nil v))))))))))))))
theorem t189 : Sat v c189 := rupSound (a:=c189) (hs:=[c49,c41,c80,c46,c111]) (by decide +kernel) (parents_cons (t49 v h) (parents_cons (t41 v h) (parents_cons (t80 v h) (parents_cons (t46 v h) (parents_cons (t111 v h) (parents_nil v))))))
theorem t190 : Sat v c190 := rupSound (a:=c190) (hs:=[c188,c136,c40,c189,c86,c128,c111,c67,c80]) (by decide +kernel) (parents_cons (t188 v h) (parents_cons (t136 v h) (parents_cons (t40 v h) (parents_cons (t189 v h) (parents_cons (t86 v h) (parents_cons (t128 v h) (parents_cons (t111 v h) (parents_cons (t67 v h) (parents_cons (t80 v h) (parents_nil v))))))))))
theorem t191 : Sat v c191 := rupSound (a:=c191) (hs:=[c190,c188,c182,c86,c45,c123,c44,c42,c57,c75,c78]) (by decide +kernel) (parents_cons (t190 v h) (parents_cons (t188 v h) (parents_cons (t182 v h) (parents_cons (t86 v h) (parents_cons (t45 v h) (parents_cons (t123 v h) (parents_cons (t44 v h) (parents_cons (t42 v h) (parents_cons (t57 v h) (parents_cons (t75 v h) (parents_cons (t78 v h) (parents_nil v))))))))))))
theorem t192 : Sat v c192 := rupSound (a:=c192) (hs:=[c188,c190,c191,c49,c53,c59,c44,c134,c45,c41,c61,c66]) (by decide +kernel) (parents_cons (t188 v h) (parents_cons (t190 v h) (parents_cons (t191 v h) (parents_cons (t49 v h) (parents_cons (t53 v h) (parents_cons (t59 v h) (parents_cons (t44 v h) (parents_cons (t134 v h) (parents_cons (t45 v h) (parents_cons (t41 v h) (parents_cons (t61 v h) (parents_cons (t66 v h) (parents_nil v)))))))))))))
theorem t193 : Sat v c193 := rupSound (a:=c193) (hs:=[c182,c188,c192,c91,c170,c171,c74,c43,c130,c89,c37,c34]) (by decide +kernel) (parents_cons (t182 v h) (parents_cons (t188 v h) (parents_cons (t192 v h) (parents_cons (t91 v h) (parents_cons (t170 v h) (parents_cons (t171 v h) (parents_cons (t74 v h) (parents_cons (t43 v h) (parents_cons (t130 v h) (parents_cons (t89 v h) (parents_cons (t37 v h) (parents_cons (t34 v h) (parents_nil v)))))))))))))
theorem t194 : Sat v c194 := rupSound (a:=c194) (hs:=[c32,c78,c117]) (by decide +kernel) (parents_cons (t32 v h) (parents_cons (t78 v h) (parents_cons (t117 v h) (parents_nil v))))
theorem t195 : Sat v c195 := rupSound (a:=c195) (hs:=[c193,c135,c62,c125,c35,c34]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t135 v h) (parents_cons (t62 v h) (parents_cons (t125 v h) (parents_cons (t35 v h) (parents_cons (t34 v h) (parents_nil v)))))))
theorem t196 : Sat v c196 := rupSound (a:=c196) (hs:=[c14,c8,c3]) (by decide +kernel) (parents_cons (t14 v h) (parents_cons (t8 v h) (parents_cons (t3 v h) (parents_nil v))))
theorem t197 : Sat v c197 := rupSound (a:=c197) (hs:=[c193,c39,c135,c62,c42,c81,c45,c195,c32,c104,c194,c117,c196,c17,c83,c22]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t39 v h) (parents_cons (t135 v h) (parents_cons (t62 v h) (parents_cons (t42 v h) (parents_cons (t81 v h) (parents_cons (t45 v h) (parents_cons (t195 v h) (parents_cons (t32 v h) (parents_cons (t104 v h) (parents_cons (t194 v h) (parents_cons (t117 v h) (parents_cons (t196 v h) (parents_cons (t17 v h) (parents_cons (t83 v h) (parents_cons (t22 v h) (parents_nil v)))))))))))))))))
theorem t198 : Sat v c198 := rupSound (a:=c198) (hs:=[c32,c36,c33]) (by decide +kernel) (parents_cons (t32 v h) (parents_cons (t36 v h) (parents_cons (t33 v h) (parents_nil v))))
theorem t199 : Sat v c199 := rupSound (a:=c199) (hs:=[c193,c39,c135,c53,c127,c198,c91,c73,c96]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t39 v h) (parents_cons (t135 v h) (parents_cons (t53 v h) (parents_cons (t127 v h) (parents_cons (t198 v h) (parents_cons (t91 v h) (parents_cons (t73 v h) (parents_cons (t96 v h) (parents_nil v))))))))))
theorem t200 : Sat v c200 := rupSound (a:=c200) (hs:=[c39,c199,c179,c197]) (by decide +kernel) (parents_cons (t39 v h) (parents_cons (t199 v h) (parents_cons (t179 v h) (parents_cons (t197 v h) (parents_nil v)))))
theorem t201 : Sat v c201 := rupSound (a:=c201) (hs:=[c193,c200,c54,c43,c42,c46,c131,c65,c62]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t200 v h) (parents_cons (t54 v h) (parents_cons (t43 v h) (parents_cons (t42 v h) (parents_cons (t46 v h) (parents_cons (t131 v h) (parents_cons (t65 v h) (parents_cons (t62 v h) (parents_nil v))))))))))
theorem t202 : Sat v c202 := rupSound (a:=c202) (hs:=[c200,c201,c85,c46,c43,c91,c73,c96]) (by decide +kernel) (parents_cons (t200 v h) (parents_cons (t201 v h) (parents_cons (t85 v h) (parents_cons (t46 v h) (parents_cons (t43 v h) (parents_cons (t91 v h) (parents_cons (t73 v h) (parents_cons (t96 v h) (parents_nil v)))))))))
theorem t203 : Sat v c203 := rupSound (a:=c203) (hs:=[c193,c5,c15,c26]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t5 v h) (parents_cons (t15 v h) (parents_cons (t26 v h) (parents_nil v)))))
theorem t204 : Sat v c204 := rupSound (a:=c204) (hs:=[c193,c201,c85,c200,c49,c189,c80,c81,c202,c78,c76,c203,c18,c8,c21]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t201 v h) (parents_cons (t85 v h) (parents_cons (t200 v h) (parents_cons (t49 v h) (parents_cons (t189 v h) (parents_cons (t80 v h) (parents_cons (t81 v h) (parents_cons (t202 v h) (parents_cons (t78 v h) (parents_cons (t76 v h) (parents_cons (t203 v h) (parents_cons (t18 v h) (parents_cons (t8 v h) (parents_cons (t21 v h) (parents_nil v))))))))))))))))
theorem t205 : Sat v c205 := rupSound (a:=c205) (hs:=[c193,c200,c201,c85,c46,c43,c204,c41,c58,c202,c112,c76,c133,c101,c32,c38,c33]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t200 v h) (parents_cons (t201 v h) (parents_cons (t85 v h) (parents_cons (t46 v h) (parents_cons (t43 v h) (parents_cons (t204 v h) (parents_cons (t41 v h) (parents_cons (t58 v h) (parents_cons (t202 v h) (parents_cons (t112 v h) (parents_cons (t76 v h) (parents_cons (t133 v h) (parents_cons (t101 v h) (parents_cons (t32 v h) (parents_cons (t38 v h) (parents_cons (t33 v h) (parents_nil v))))))))))))))))))
theorem t206 : Sat v c206 := rupSound (a:=c206) (hs:=[c193,c205,c40,c41,c44,c46,c129,c65,c198,c103,c73,c90,c38,c33]) (by decide +kernel) (parents_cons (t193 v h) (parents_cons (t205 v h) (parents_cons (t40 v h) (parents_cons (t41 v h) (parents_cons (t44 v h) (parents_cons (t46 v h) (parents_cons (t129 v h) (parents_cons (t65 v h) (parents_cons (t198 v h) (parents_cons (t103 v h) (parents_cons (t73 v h) (parents_cons (t90 v h) (parents_cons (t38 v h) (parents_cons (t33 v h) (parents_nil v)))))))))))))))
theorem t207 : Sat v c207 := rupSound (a:=c207) (hs:=[c205,c193,c206,c40,c86,c65,c62,c60,c50,c133]) (by decide +kernel) (parents_cons (t205 v h) (parents_cons (t193 v h) (parents_cons (t206 v h) (parents_cons (t40 v h) (parents_cons (t86 v h) (parents_cons (t65 v h) (parents_cons (t62 v h) (parents_cons (t60 v h) (parents_cons (t50 v h) (parents_cons (t133 v h) (parents_nil v)))))))))))
theorem t208 : Sat v c208 := rupSound (a:=c208) (hs:=[c205,c206,c54,c40,c30,c88,c113]) (by decide +kernel) (parents_cons (t205 v h) (parents_cons (t206 v h) (parents_cons (t54 v h) (parents_cons (t40 v h) (parents_cons (t30 v h) (parents_cons (t88 v h) (parents_cons (t113 v h) (parents_nil v))))))))
theorem t209 : Sat v c209 := rupSound (a:=c209) (hs:=[c205,c193,c40,c206,c86,c65,c62,c176,c47,c207,c111,c123,c80,c208,c51,c69,c120]) (by decide +kernel) (parents_cons (t205 v h) (parents_cons (t193 v h) (parents_cons (t40 v h) (parents_cons (t206 v h) (parents_cons (t86 v h) (parents_cons (t65 v h) (parents_cons (t62 v h) (parents_cons (t176 v h) (parents_cons (t47 v h) (parents_cons (t207 v h) (parents_cons (t111 v h) (parents_cons (t123 v h) (parents_cons (t80 v h) (parents_cons (t208 v h) (parents_cons (t51 v h) (parents_cons (t69 v h) (parents_cons (t120 v h) (parents_nil v))))))))))))))))))
theorem t210 : Sat v c210 := rupSound (a:=c210) (hs:=[c209,c193,c135]) (by decide +kernel) (parents_cons (t209 v h) (parents_cons (t193 v h) (parents_cons (t135 v h) (parents_nil v))))
theorem t211 : Sat v c211 := rupSound (a:=c211) (hs:=[c205,c210,c209,c193,c86,c62,c45,c65,c42]) (by decide +kernel) (parents_cons (t205 v h) (parents_cons (t210 v h) (parents_cons (t209 v h) (parents_cons (t193 v h) (parents_cons (t86 v h) (parents_cons (t62 v h) (parents_cons (t45 v h) (parents_cons (t65 v h) (parents_cons (t42 v h) (parents_nil v))))))))))
theorem t212 : Sat v c212 := rupSound (a:=c212) (hs:=[c211,c209,c53]) (by decide +kernel) (parents_cons (t211 v h) (parents_cons (t209 v h) (parents_cons (t53 v h) (parents_nil v))))
theorem t213 : Sat v c213 := rupSound (a:=c213) (hs:=[c211,c209,c193,c127]) (by decide +kernel) (parents_cons (t211 v h) (parents_cons (t209 v h) (parents_cons (t193 v h) (parents_cons (t127 v h) (parents_nil v)))))
theorem t214 : Sat v c214 := rupSound (a:=c214) (hs:=[c211,c205,c209,c185]) (by decide +kernel) (parents_cons (t211 v h) (parents_cons (t205 v h) (parents_cons (t209 v h) (parents_cons (t185 v h) (parents_nil v)))))
theorem t215 : Sat v c215 := rupSound (a:=c215) (hs:=[c212,c205,c44]) (by decide +kernel) (parents_cons (t212 v h) (parents_cons (t205 v h) (parents_cons (t44 v h) (parents_nil v))))
theorem t216 : Sat v c216 := rupSound (a:=c216) (hs:=[c213,c211,c210,c198]) (by decide +kernel) (parents_cons (t213 v h) (parents_cons (t211 v h) (parents_cons (t210 v h) (parents_cons (t198 v h) (parents_nil v)))))
theorem t217 : Sat v c217 := rupSound (a:=c217) (hs:=[c214,c211,c49]) (by decide +kernel) (parents_cons (t214 v h) (parents_cons (t211 v h) (parents_cons (t49 v h) (parents_nil v))))
theorem t218 : Sat v c218 := rupSound (a:=c218) (hs:=[c214,c211,c205,c174]) (by decide +kernel) (parents_cons (t214 v h) (parents_cons (t211 v h) (parents_cons (t205 v h) (parents_cons (t174 v h) (parents_nil v)))))
theorem t219 : Sat v c219 := rupSound (a:=c219) (hs:=[c214,c209,c211,c59]) (by decide +kernel) (parents_cons (t214 v h) (parents_cons (t209 v h) (parents_cons (t211 v h) (parents_cons (t59 v h) (parents_nil v)))))
theorem t221 : Sat v c221 := rupSound (a:=c221) (hs:=[c215,c211,c41]) (by decide +kernel) (parents_cons (t215 v h) (parents_cons (t211 v h) (parents_cons (t41 v h) (parents_nil v))))
theorem t228 : Sat v c228 := rupSound (a:=c228) (hs:=[c211,c218,c216,c212,c221,c29,c115,c114]) (by decide +kernel) (parents_cons (t211 v h) (parents_cons (t218 v h) (parents_cons (t216 v h) (parents_cons (t212 v h) (parents_cons (t221 v h) (parents_cons (t29 v h) (parents_cons (t115 v h) (parents_cons (t114 v h) (parents_nil v)))))))))
theorem t229 : Sat v c229 := rupSound (a:=c229) (hs:=[c228,c217,c52]) (by decide +kernel) (parents_cons (t228 v h) (parents_cons (t217 v h) (parents_cons (t52 v h) (parents_nil v))))
theorem t230 : Sat v c230 := rupSound (a:=c230) (hs:=[c228,c205,c88]) (by decide +kernel) (parents_cons (t228 v h) (parents_cons (t205 v h) (parents_cons (t88 v h) (parents_nil v))))
theorem t231 : Sat v c231 := rupSound (a:=c231) (hs:=[c228,c210,c70]) (by decide +kernel) (parents_cons (t228 v h) (parents_cons (t210 v h) (parents_cons (t70 v h) (parents_nil v))))
theorem t233 : Sat v c233 := rupSound (a:=c233) (hs:=[c228,c219,c217,c193,c231,c20,c28,c11]) (by decide +kernel) (parents_cons (t228 v h) (parents_cons (t219 v h) (parents_cons (t217 v h) (parents_cons (t193 v h) (parents_cons (t231 v h) (parents_cons (t20 v h) (parents_cons (t28 v h) (parents_cons (t11 v h) (parents_nil v)))))))))
theorem t234 : Sat v c234 := rupSound (a:=c234) (hs:=[c233,c230,c229,c9]) (by decide +kernel) (parents_cons (t233 v h) (parents_cons (t230 v h) (parents_cons (t229 v h) (parents_cons (t9 v h) (parents_nil v)))))
theorem t235 : Sat v c235 := rupSound (a:=c235) (hs:=[c233,c211,c214,c93]) (by decide +kernel) (parents_cons (t233 v h) (parents_cons (t211 v h) (parents_cons (t214 v h) (parents_cons (t93 v h) (parents_nil v)))))
theorem t236 : Sat v c236 := rupSound (a:=c236) (hs:=[c235,c234,c205,c2]) (by decide +kernel) (parents_cons (t235 v h) (parents_cons (t234 v h) (parents_cons (t205 v h) (parents_cons (t2 v h) (parents_nil v)))))
theorem no_assignment : False := by simpa [Sat,c236] using t236 v h
#print axioms no_assignment
end Case01
end PrimeCover
