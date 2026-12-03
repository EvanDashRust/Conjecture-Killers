import H15Methods

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

def row000 : Row := row (-2) (-1) 1 1 0 0 0

def row001 : Row := row (-2) 0 1 1 0 0 1

def row002 : Row := row (-1) (-1) (-1) 0 0 0 0

def row003 : Row := row (-1) (-1) 0 0 0 0 (-1)

def row004 : Row := row (-1) (-1) 0 0 0 0 0

def row005 : Row := row (-1) (-1) 0 1 (-1) 1 (-1)

def row006 : Row := row (-1) (-1) 0 1 (-1) 2 (-1)

def row007 : Row := row (-1) (-1) 0 1 0 0 (-1)

def row008 : Row := row (-1) (-1) 1 (-1) 0 (-1) (-1)

def row009 : Row := row (-1) (-1) 1 0 0 (-1) (-1)

def row010 : Row := row (-1) (-1) 1 0 0 (-1) 1

def row011 : Row := row (-1) (-1) 1 1 (-1) (-1) 0

def row012 : Row := row (-1) (-1) 1 1 (-1) 0 0

def row013 : Row := row (-1) (-1) 1 1 0 0 0

def row014 : Row := row (-1) (-1) 2 1 (-1) (-1) 0

def row015 : Row := row (-1) 0 (-1) 0 0 0 0

def row016 : Row := row (-1) 0 (-1) 1 0 1 0

def row017 : Row := row (-1) 0 (-1) 1 0 2 0

def row018 : Row := row (-1) 0 0 (-1) 0 (-1) (-1)

def row019 : Row := row (-1) 0 0 (-1) 0 (-1) 0

def row020 : Row := row (-1) 0 0 (-1) 0 1 0

def row021 : Row := row (-1) 0 0 (-1) 1 (-1) 0

def row022 : Row := row (-1) 0 0 0 (-1) 0 (-1)

def row023 : Row := row (-1) 0 0 0 (-1) 0 0

def row024 : Row := row (-1) 0 0 0 (-1) 1 0

def row025 : Row := row (-1) 0 0 0 0 (-1) (-1)

def row026 : Row := row (-1) 0 0 0 0 (-1) 0

def row027 : Row := row (-1) 0 0 0 0 (-1) 1

def row028 : Row := row (-1) 0 0 0 0 0 0

def row029 : Row := row (-1) 0 0 0 0 0 1

def row030 : Row := row (-1) 0 0 0 0 1 0

def row031 : Row := row (-1) 0 0 0 0 1 1

def row032 : Row := row (-1) 0 0 0 1 (-1) 0

def row033 : Row := row (-1) 0 0 1 (-1) (-1) 0

def row034 : Row := row (-1) 0 0 1 (-1) 0 0

def row035 : Row := row (-1) 0 0 1 (-1) 2 0

def row036 : Row := row (-1) 0 0 1 0 (-1) 0

def row037 : Row := row (-1) 0 0 1 0 0 0

def row038 : Row := row (-1) 0 0 1 0 1 0

def row039 : Row := row (-1) 0 0 2 (-1) 0 0

def row040 : Row := row (-1) 0 0 2 0 0 0

def row041 : Row := row (-1) 0 1 (-1) 0 (-1) 0

def row042 : Row := row (-1) 0 1 0 0 (-1) 0

def row043 : Row := row (-1) 0 1 0 0 (-1) 1

def row044 : Row := row (-1) 0 1 0 0 (-1) 2

def row045 : Row := row (-1) 0 1 0 0 0 1

def row046 : Row := row (-1) 0 1 0 0 0 2

def row047 : Row := row (-1) 0 1 1 (-1) 0 0

def row048 : Row := row (-1) 0 1 1 0 (-1) (-1)

def row049 : Row := row (-1) 0 1 1 0 0 1

def row050 : Row := row (-1) 0 1 1 1 0 1

def row051 : Row := row (-1) 1 (-1) 0 (-1) 0 0

def row052 : Row := row (-1) 1 (-1) 0 0 (-1) 0

def row053 : Row := row (-1) 1 (-1) 0 0 0 (-2)

def row054 : Row := row (-1) 1 (-1) 0 0 0 (-1)

def row055 : Row := row (-1) 1 (-1) 0 0 0 0

def row056 : Row := row (-1) 1 (-1) 0 0 1 1

def row057 : Row := row (-1) 1 (-1) 0 1 0 0

def row058 : Row := row (-1) 1 (-1) 0 1 0 1

def row059 : Row := row (-1) 1 (-1) 0 2 0 1

def row060 : Row := row (-1) 1 (-1) 1 0 2 1

def row061 : Row := row (-1) 1 (-1) 1 1 0 0

def row062 : Row := row (-1) 1 0 (-1) 0 (-2) 0

def row063 : Row := row (-1) 1 0 (-1) 0 (-1) 0

def row064 : Row := row (-1) 1 0 (-1) 1 (-1) 1

def row065 : Row := row (-1) 1 0 0 0 (-1) 0

def row066 : Row := row (-1) 1 0 0 0 (-1) 1

def row067 : Row := row (-1) 1 0 0 0 0 1

def row068 : Row := row (-1) 1 0 0 1 (-1) 1

def row069 : Row := row (-1) 1 0 0 1 0 1

def row070 : Row := row (-1) 1 0 1 0 0 1

def row071 : Row := row (-1) 1 0 1 1 1 0

def row072 : Row := row (-1) 1 0 2 0 0 1

def row073 : Row := row (-1) 2 (-2) 0 0 0 (-2)

def row074 : Row := row (-1) 2 (-2) 0 0 0 0

def row075 : Row := row (-1) 2 (-2) 0 2 0 1

def row076 : Row := row (-1) 2 (-2) 1 0 1 0

def row077 : Row := row 0 (-2) 1 0 0 0 (-1)

def row078 : Row := row 0 (-2) 1 0 0 0 0

def row079 : Row := row 0 (-2) 1 0 0 0 1

def row080 : Row := row 0 (-2) 1 0 0 1 0

def row081 : Row := row 0 (-2) 1 1 (-1) 0 (-1)

def row082 : Row := row 0 (-2) 2 0 0 (-1) 0

def row083 : Row := row 0 (-2) 2 0 0 0 1

def row084 : Row := row 0 (-1) (-1) 0 0 (-1) 0

def row085 : Row := row 0 (-1) 0 (-1) 0 0 (-1)

def row086 : Row := row 0 (-1) 0 (-1) 0 0 0

def row087 : Row := row 0 (-1) 0 0 (-1) 1 (-1)

def row088 : Row := row 0 (-1) 0 0 0 0 (-2)

def row089 : Row := row 0 (-1) 0 0 0 0 (-1)

def row090 : Row := row 0 (-1) 0 0 0 0 0

def row091 : Row := row 0 (-1) 0 0 0 1 (-1)

def row092 : Row := row 0 (-1) 0 0 0 1 0

def row093 : Row := row 0 (-1) 0 0 1 0 0

def row094 : Row := row 0 (-1) 0 0 1 1 0

def row095 : Row := row 0 (-1) 0 1 (-1) 0 (-1)

def row096 : Row := row 0 (-1) 0 1 (-1) 0 0

def row097 : Row := row 0 (-1) 0 1 (-1) 1 (-1)

def row098 : Row := row 0 (-1) 0 1 0 0 (-1)

def row099 : Row := row 0 (-1) 0 1 0 0 0

def row100 : Row := row 0 (-1) 0 1 0 0 1

def row101 : Row := row 0 (-1) 0 1 0 1 0

def row102 : Row := row 0 (-1) 0 2 (-1) 1 (-1)

def row103 : Row := row 0 (-1) 1 (-1) 0 0 (-1)

def row104 : Row := row 0 (-1) 1 (-1) 0 0 0

def row105 : Row := row 0 (-1) 1 (-1) 0 0 1

def row106 : Row := row 0 (-1) 1 0 (-2) 0 (-1)

def row107 : Row := row 0 (-1) 1 0 (-1) (-1) 0

def row108 : Row := row 0 (-1) 1 0 (-1) 0 (-1)

def row109 : Row := row 0 (-1) 1 0 (-1) 0 0

def row110 : Row := row 0 (-1) 1 0 (-1) 0 1

def row111 : Row := row 0 (-1) 1 0 0 (-1) (-1)

def row112 : Row := row 0 (-1) 1 0 0 (-1) 0

def row113 : Row := row 0 (-1) 1 0 0 (-1) 1

def row114 : Row := row 0 (-1) 1 0 0 0 (-1)

def row115 : Row := row 0 (-1) 1 0 0 0 0

def row116 : Row := row 0 (-1) 1 0 0 0 1

def row117 : Row := row 0 (-1) 1 0 0 0 2

def row118 : Row := row 0 (-1) 1 0 0 1 0

def row119 : Row := row 0 (-1) 1 0 0 1 1

def row120 : Row := row 0 (-1) 1 0 1 (-1) 0

def row121 : Row := row 0 (-1) 1 0 1 0 0

def row122 : Row := row 0 (-1) 1 0 1 0 1

def row123 : Row := row 0 (-1) 1 1 (-1) (-1) (-1)

def row124 : Row := row 0 (-1) 1 1 (-1) 0 0

def row125 : Row := row 0 (-1) 1 1 0 0 0

def row126 : Row := row 0 (-1) 1 1 0 0 1

def row127 : Row := row 0 (-1) 1 1 0 1 1

def row128 : Row := row 0 0 (-1) 0 (-1) 0 1

def row129 : Row := row 0 0 (-1) 0 (-1) 1 0

def row130 : Row := row 0 0 (-1) 0 0 0 (-1)

def row131 : Row := row 0 0 (-1) 0 0 1 (-2)

def row132 : Row := row 0 0 (-1) 0 0 1 (-1)

def row133 : Row := row 0 0 (-1) 0 0 1 0

def row134 : Row := row 0 0 (-1) 0 1 0 0

def row135 : Row := row 0 0 (-1) 0 1 1 0

def row136 : Row := row 0 0 (-1) 1 (-1) 0 0

def row137 : Row := row 0 0 (-1) 1 0 0 0

def row138 : Row := row 0 0 (-1) 1 0 0 1

def row139 : Row := row 0 0 (-1) 1 0 1 0

def row140 : Row := row 0 0 (-1) 1 1 0 1

def row141 : Row := row 0 0 0 (-1) 0 (-1) 0

def row142 : Row := row 0 0 0 (-1) 0 0 (-1)

def row143 : Row := row 0 0 0 (-1) 0 0 0

def row144 : Row := row 0 0 0 (-1) 0 0 1

def row145 : Row := row 0 0 0 (-1) 1 0 0

def row146 : Row := row 0 0 0 0 (-1) (-1) 0

def row147 : Row := row 0 0 0 0 (-1) 0 (-1)

def row148 : Row := row 0 0 0 0 (-1) 0 0

def row149 : Row := row 0 0 0 0 (-1) 1 0

def row150 : Row := row 0 0 0 0 0 (-1) 0

def row151 : Row := row 0 0 0 0 0 0 (-2)

def row152 : Row := row 0 0 0 0 0 0 (-1)

def row153 : Row := row 0 0 0 0 0 0 0

def row154 : Row := row 0 0 0 0 0 0 1

def row155 : Row := row 0 0 0 0 0 0 2

def row156 : Row := row 0 0 0 0 0 1 (-2)

def row157 : Row := row 0 0 0 0 0 1 (-1)

def row158 : Row := row 0 0 0 0 0 1 0

def row159 : Row := row 0 0 0 0 0 1 1

def row160 : Row := row 0 0 0 0 1 (-1) 0

def row161 : Row := row 0 0 0 0 1 0 0

def row162 : Row := row 0 0 0 0 1 0 1

def row163 : Row := row 0 0 0 0 1 0 2

def row164 : Row := row 0 0 0 0 1 1 0

def row165 : Row := row 0 0 0 1 (-1) 0 (-1)

def row166 : Row := row 0 0 0 1 (-1) 0 0

def row167 : Row := row 0 0 0 1 (-1) 1 (-1)

def row168 : Row := row 0 0 0 1 0 (-1) 2

def row169 : Row := row 0 0 0 1 0 0 (-1)

def row170 : Row := row 0 0 0 1 0 0 0

def row171 : Row := row 0 0 0 1 0 0 1

def row172 : Row := row 0 0 0 1 0 1 0

def row173 : Row := row 0 0 0 1 0 2 0

def row174 : Row := row 0 0 0 1 1 0 0

def row175 : Row := row 0 0 0 1 1 0 1

def row176 : Row := row 0 0 0 1 1 1 1

def row177 : Row := row 0 0 0 2 (-1) 1 0

def row178 : Row := row 0 0 1 (-2) 0 0 0

def row179 : Row := row 0 0 1 (-1) 0 0 0

def row180 : Row := row 0 0 1 (-1) 0 0 1

def row181 : Row := row 0 0 1 0 (-1) (-1) 0

def row182 : Row := row 0 0 1 0 (-1) 0 0

def row183 : Row := row 0 0 1 0 0 (-1) 0

def row184 : Row := row 0 0 1 0 0 (-1) 1

def row185 : Row := row 0 0 1 0 0 (-1) 2

def row186 : Row := row 0 0 1 0 0 0 (-1)

def row187 : Row := row 0 0 1 0 0 0 0

def row188 : Row := row 0 0 1 0 0 0 1

def row189 : Row := row 0 0 1 0 0 0 2

def row190 : Row := row 0 0 1 0 0 1 0

def row191 : Row := row 0 0 1 0 1 (-1) 0

def row192 : Row := row 0 0 1 0 1 0 0

def row193 : Row := row 0 0 1 1 0 0 0

def row194 : Row := row 0 0 1 1 0 0 1

def row195 : Row := row 0 1 (-1) (-1) 0 (-1) 0

def row196 : Row := row 0 1 (-1) (-1) 0 0 0

def row197 : Row := row 0 1 (-1) 0 0 (-1) 0

def row198 : Row := row 0 1 (-1) 0 0 0 (-1)

def row199 : Row := row 0 1 (-1) 0 0 0 0

def row200 : Row := row 0 1 (-1) 0 0 1 0

def row201 : Row := row 0 1 (-1) 0 1 0 0

def row202 : Row := row 0 1 (-1) 0 1 1 0

def row203 : Row := row 0 1 (-1) 1 0 0 0

def row204 : Row := row 0 1 (-1) 1 0 1 0

def row205 : Row := row 0 1 0 (-1) 0 0 0

def row206 : Row := row 0 1 0 (-1) 0 0 1

def row207 : Row := row 0 1 0 0 (-1) (-1) 0

def row208 : Row := row 0 1 0 0 (-1) 0 0

def row209 : Row := row 0 1 0 0 0 (-1) (-1)

def row210 : Row := row 0 1 0 0 0 (-1) 0

def row211 : Row := row 0 1 0 0 0 (-1) 1

def row212 : Row := row 0 1 0 0 0 0 (-1)

def row213 : Row := row 0 1 0 0 0 0 0

def row214 : Row := row 0 1 0 0 0 0 1

def row215 : Row := row 0 1 0 0 0 0 2

def row216 : Row := row 0 1 0 0 0 1 0

def row217 : Row := row 0 1 0 0 1 (-1) 0

def row218 : Row := row 0 1 0 0 1 0 0

def row219 : Row := row 0 1 0 1 0 0 0

def row220 : Row := row 0 1 0 1 0 0 1

def row221 : Row := row 0 1 1 0 0 0 (-1)

def row222 : Row := row 0 1 1 0 0 0 0

def row223 : Row := row 0 2 (-2) 0 0 0 (-2)

def row224 : Row := row 0 2 (-2) 0 0 0 0

def row225 : Row := row 0 2 (-2) 0 2 1 1

def row226 : Row := row 1 (-1) 0 0 (-1) 2 0

def row227 : Row := row 1 (-1) 0 0 0 0 0

def row228 : Row := row 1 (-1) 1 0 0 1 1

def row229 : Row := row 1 0 (-1) (-1) 2 0 0

def row230 : Row := row 1 0 (-1) 0 (-1) 1 (-1)

def row231 : Row := row 1 0 (-1) 0 0 0 (-1)

def row232 : Row := row 1 0 (-1) 0 0 0 0

def row233 : Row := row 1 0 (-1) 0 0 0 1

def row234 : Row := row 1 0 (-1) 0 1 (-1) (-1)

def row235 : Row := row 1 0 (-1) 0 1 0 (-2)

def row236 : Row := row 1 0 (-1) 0 2 1 0

def row237 : Row := row 1 0 (-1) 1 0 1 (-1)

def row238 : Row := row 1 0 0 (-1) 0 (-1) 0

def row239 : Row := row 1 0 0 (-1) 0 0 0

def row240 : Row := row 1 0 0 (-1) 0 1 0

def row241 : Row := row 1 0 0 0 (-1) 0 (-1)

def row242 : Row := row 1 0 0 0 (-1) 0 0

def row243 : Row := row 1 0 0 0 (-1) 1 0

def row244 : Row := row 1 0 0 0 0 0 (-1)

def row245 : Row := row 1 0 0 0 0 0 0

def row246 : Row := row 1 0 0 0 0 0 1

def row247 : Row := row 1 0 0 0 0 1 0

def row248 : Row := row 1 0 0 0 0 1 1

def row249 : Row := row 1 0 0 0 1 0 0

def row250 : Row := row 1 0 0 0 1 0 1

def row251 : Row := row 1 0 0 0 1 1 0

def row252 : Row := row 1 0 0 1 (-1) 0 0

def row253 : Row := row 1 0 0 1 0 0 0

def row254 : Row := row 1 0 0 1 0 2 1

def row255 : Row := row 1 0 1 0 (-1) 0 0

def row256 : Row := row 1 0 1 0 0 0 0

def row257 : Row := row 1 0 1 0 0 0 1

def row258 : Row := row 1 1 (-2) 0 1 0 0

def row259 : Row := row 1 1 (-1) (-1) 1 0 0

def row260 : Row := row 1 1 (-1) 0 0 1 (-1)

def row261 : Row := row 1 1 (-1) 1 0 0 1

def row262 : Row := row 1 1 0 (-1) 1 (-1) 0

def row263 : Row := row 1 1 0 0 0 0 1

def row264 : Row := row 1 1 0 0 0 1 0

def row265 : Row := row 1 1 1 1 0 0 0

def row266 : Row := row 2 0 (-1) (-1) 0 0 0

def row267 : Row := row 2 0 (-1) (-1) 1 0 (-1)

def row268 : Row := row 2 1 (-1) 0 0 0 0

def basis0 : List Row := [row245, row213, row187, row170, row161, row158, row154]

def basis1 : List Row := [row245, row213, row188, row170, row162, row158]

def basis2 : List Row := [row245, row199, row170, row161, row158, row154]

def basis3 : List Row := [row247, row213, row187, row172, row161, row154]

def basis4 : List Row := [row245, row213, row187, row161, row158, row154]

def basis5 : List Row := [row245, row214, row188, row170, row161, row158]

def basis6 : List Row := [row245, row213, row187, row170, row161, row158]

def basis7 : List Row := [row245, row213, row187, row170, row161, row158, row155]

def basis8 : List Row := [row245, row214, row188, row170, row161, row158, row155]

def basis9 : List Row := [row245, row218, row187, row170, row158, row154]

def basis10 : List Row := [row245, row213, row182, row170, row158, row154]

def basis11 : List Row := [row245, row213, row187, row170, row158, row154]

def basis12 : List Row := [row245, row213, row170, row161, row158, row154]

def basis13 : List Row := [row245, row187, row170, row161, row158, row154]

def basis14 : List Row := [row245, row210, row183, row170, row161, row154]

def basis15 : List Row := [row245, row213, row187, row170, row161, row154]

def basis16 : List Row := [row239, row213, row187, row161, row158, row154]

def basis17 : List Row := [row239, row205, row179, row161, row158, row154]

def basis18 : List Row := [row213, row187, row170, row161, row158, row154]

def basis19 : List Row := [row232, row199, row170, row161, row158, row154]

def basis20 : List Row := []

def basis21 : List Row := [row247]

def basis22 : List Row := [row247, row201]

def basis23 : List Row := [row247, row198, row162]

def basis24 : List Row := [row247, row198, row173, row162]

def basis25 : List Row := [row245, row198, row170, row162, row158]

def basis26 : List Row := [row245, row214, row189, row170, row162, row158]

def basis27 : List Row := [row245, row212, row187, row170, row162, row158]

def basis28 : List Row := [row247, row198, row172, row162]

def basis29 : List Row := [row247, row211, row185, row172, row162]

def basis30 : List Row := [row247, row210, row184, row172, row162]

def basis31 : List Row := [row247, row209, row183, row172, row162]

def basis32 : List Row := [row247, row199, row172, row161, row154]

def basis33 : List Row := [row247, row216, row190, row172, row161, row154]

def basis34 : List Row := [row247, row210, row183, row172, row161, row154]

def basis35 : List Row := [row247, row198, row170, row162]

def basis36 : List Row := [row245, row198, row162, row158]

def basis37 : List Row := [row245, row214, row189, row162, row158]

def basis38 : List Row := [row245, row213, row188, row162, row158]

def basis39 : List Row := [row245, row213, row188, row171, row162, row158]

def basis40 : List Row := [row245, row213, row188, row169, row162, row158]

def basis41 : List Row := [row245, row212, row187, row162, row158]

def basis42 : List Row := [row245, row199, row161, row158, row154]

def basis43 : List Row := [row245, row219, row193, row161, row158, row154]

def basis44 : List Row := [row245, row205, row179, row161, row158, row154]

def basis45 : List Row := [row247, row199, row161]

def basis46 : List Row := [row247, row199, row173, row161]

def basis47 : List Row := [row245, row199, row170, row161, row158]

def basis48 : List Row := [row245, row215, row189, row170, row161, row158]

def basis49 : List Row := [row245, row212, row186, row170, row161, row158]

def basis50 : List Row := [row245, row199, row170, row161, row158, row155]

def basis51 : List Row := [row247, row199, row172, row161]

def basis52 : List Row := [row244, row199, row169, row161, row159]

def basis53 : List Row := [row246, row199, row171, row161, row157]

def basis54 : List Row := [row247, row199, row170, row161]

def basis55 : List Row := [row245, row199, row161, row158]

def basis56 : List Row := [row245, row220, row194, row161, row158]

def basis57 : List Row := [row245, row214, row188, row161, row158]

def basis58 : List Row := [row245, row214, row188, row171, row161, row158]

def basis59 : List Row := [row245, row214, row188, row169, row161, row158]

def basis60 : List Row := [row245, row206, row180, row161, row158]

def basis61 : List Row := [row247, row201, row154]

def basis62 : List Row := [row247, row201, row173, row154]

def basis63 : List Row := [row245, row201, row170, row158, row154]

def basis64 : List Row := [row247, row201, row172, row154]

def basis65 : List Row := [row247, row197, row172, row164, row154]

def basis66 : List Row := [row247, row200, row172, row160, row154]

def basis67 : List Row := [row247, row201, row170, row154]

def basis68 : List Row := [row245, row201, row158, row154]

def basis69 : List Row := [row245, row201, row174, row158, row154]

def basis70 : List Row := [row245, row201, row166, row158, row154]

def basis71 : List Row := [row247, row198]

def basis72 : List Row := [row247, row198, row176]

def basis73 : List Row := [row247, row198, row172]

def basis74 : List Row := [row247, row198, row172, row163]

def basis75 : List Row := [row247, row198, row172, row161]

def basis76 : List Row := [row247, row199, row172, row154]

def basis77 : List Row := [row247, row217, row191, row172, row154]

def basis78 : List Row := [row245, row218, row192, row170, row158, row154]

def basis79 : List Row := [row247, row210, row183, row172, row154]

def basis80 : List Row := [row247, row207, row181, row172, row154]

def basis81 : List Row := [row247, row198, row167]

def basis82 : List Row := [row247, row162]

def basis83 : List Row := [row247, row199, row162]

def basis84 : List Row := [row247, row199, row161, row154]

def basis85 : List Row := [row247, row199, row173, row161, row154]

def basis86 : List Row := [row247, row199, row170, row161, row154]

def basis87 : List Row := [row247, row161, row154]

def basis88 : List Row := [row247, row204, row161, row154]

def basis89 : List Row := [row247, row195, row161, row154]

def basis90 : List Row := [row247, row172, row161, row154]

def basis91 : List Row := [row247, row216, row172, row161, row154]

def basis92 : List Row := [row247, row213, row172, row161, row154]

def basis93 : List Row := [row247, row213, row183, row172, row161, row154]

def basis94 : List Row := [row247, row210, row172, row161, row154]

def basis95 : List Row := [row245, row170, row161, row158, row154]

def basis96 : List Row := [row245]

def basis97 : List Row := [row245, row172]

def basis98 : List Row := [row245, row170, row158]

def basis99 : List Row := [row245, row201, row170, row158]

def basis100 : List Row := [row245, row198, row170, row158]

def basis101 : List Row := [row245, row198, row170, row163, row158]

def basis102 : List Row := [row245, row198, row170, row161, row158]

def basis103 : List Row := [row245, row199, row170, row158, row154]

def basis104 : List Row := [row245, row208, row182, row170, row158, row154]

def basis105 : List Row := [row245, row170, row162, row158]

def basis106 : List Row := [row245, row199, row170, row162, row158]

def basis107 : List Row := [row245, row170]

def basis108 : List Row := [row245, row201, row170]

def basis109 : List Row := [row245, row198, row170, row162]

def basis110 : List Row := [row245, row211, row185, row170, row162]

def basis111 : List Row := [row245, row210, row184, row170, row162]

def basis112 : List Row := [row245, row214, row189, row170, row162, row159]

def basis113 : List Row := [row245, row212, row187, row170, row162, row157]

def basis114 : List Row := [row245, row209, row183, row170, row162]

def basis115 : List Row := [row245, row199, row170, row161, row154]

def basis116 : List Row := [row245, row199, row170, row161]

def basis117 : List Row := [row245, row214, row188, row170, row161]

def basis118 : List Row := [row245, row214, row188, row170, row161, row159]

def basis119 : List Row := [row245, row214, row188, row170, row161, row157]

def basis120 : List Row := [row245, row211, row184, row170, row161]

def basis121 : List Row := [row245, row215, row189, row170, row161, row159]

def basis122 : List Row := [row245, row213, row187, row170, row161, row157]

def basis123 : List Row := [row245, row212, row186, row170, row161, row156]

def basis124 : List Row := [row245, row211, row184, row170, row161, row155]

def basis125 : List Row := [row245, row201, row170, row154]

def basis126 : List Row := [row245, row197, row170, row164, row154]

def basis127 : List Row := [row245, row200, row170, row160, row154]

def basis128 : List Row := [row245, row198, row170]

def basis129 : List Row := [row245, row198, row170, row163]

def basis130 : List Row := [row245, row198, row170, row161]

def basis131 : List Row := [row245, row199, row170, row154]

def basis132 : List Row := [row245, row213, row187, row170, row154]

def basis133 : List Row := [row245, row213, row187, row170, row164, row154]

def basis134 : List Row := [row245, row213, row187, row170, row160, row154]

def basis135 : List Row := [row245, row210, row183, row170, row154]

def basis136 : List Row := [row245, row210, row183, row170, row164, row154]

def basis137 : List Row := [row245, row210, row183, row170, row160, row154]

def basis138 : List Row := [row245, row170, row162]

def basis139 : List Row := [row245, row199, row170, row162]

def basis140 : List Row := [row245, row170, row161, row154]

def basis141 : List Row := [row245, row213, row170, row161, row154]

def basis142 : List Row := [row245, row213, row190, row170, row161, row154]

def basis143 : List Row := [row245, row213, row183, row170, row161, row154]

def basis144 : List Row := [row245, row187, row170, row161, row154]

def basis145 : List Row := [row245, row210, row187, row170, row161, row154]

def basis146 : List Row := [row245, row158]

def basis147 : List Row := [row245, row201, row158]

def basis148 : List Row := [row245, row198, row158]

def basis149 : List Row := [row245, row198, row175, row158]

def basis150 : List Row := [row245, row198, row165, row158]

def basis151 : List Row := [row245, row162, row158]

def basis152 : List Row := [row245, row199, row162, row158]

def basis153 : List Row := [row245, row161, row158, row154]

def basis154 : List Row := [row245, row203, row161, row158, row154]

def basis155 : List Row := [row245, row196, row161, row158, row154]

def basis156 : List Row := [row158]

def basis157 : List Row := [row239, row158]

def basis158 : List Row := [row239, row201, row158]

def basis159 : List Row := [row239, row198, row162, row158]

def basis160 : List Row := [row239, row214, row189, row162, row158]

def basis161 : List Row := [row239, row213, row188, row162, row158]

def basis162 : List Row := [row246, row213, row188, row171, row162, row158]

def basis163 : List Row := [row244, row213, row188, row169, row162, row158]

def basis164 : List Row := [row239, row212, row187, row162, row158]

def basis165 : List Row := [row239, row199, row161, row158, row154]

def basis166 : List Row := [row239, row199, row161, row158]

def basis167 : List Row := [row239, row214, row188, row161, row158]

def basis168 : List Row := [row246, row214, row188, row171, row161, row158]

def basis169 : List Row := [row244, row214, row188, row169, row161, row158]

def basis170 : List Row := [row239, row206, row180, row161, row158]

def basis171 : List Row := [row246, row215, row189, row171, row161, row158]

def basis172 : List Row := [row244, row213, row187, row169, row161, row158]

def basis173 : List Row := [row239, row201, row158, row154]

def basis174 : List Row := [row249, row201, row174, row158, row154]

def basis175 : List Row := [row242, row201, row166, row158, row154]

def basis176 : List Row := [row239, row198, row158]

def basis177 : List Row := [row239, row198, row163, row158]

def basis178 : List Row := [row239, row198, row161, row158]

def basis179 : List Row := [row239, row199, row158, row154]

def basis180 : List Row := [row239, row213, row187, row158, row154]

def basis181 : List Row := [row249, row213, row187, row174, row158, row154]

def basis182 : List Row := [row242, row213, row187, row166, row158, row154]

def basis183 : List Row := [row239, row205, row179, row158, row154]

def basis184 : List Row := [row249, row218, row192, row174, row158, row154]

def basis185 : List Row := [row242, row208, row182, row166, row158, row154]

def basis186 : List Row := [row239, row162, row158]

def basis187 : List Row := [row239, row199, row162, row158]

def basis188 : List Row := [row239, row161, row158, row154]

def basis189 : List Row := [row239, row213, row161, row158, row154]

def basis190 : List Row := [row239, row213, row193, row161, row158, row154]

def basis191 : List Row := [row239, row213, row179, row161, row158, row154]

def basis192 : List Row := [row239, row205, row161, row158, row154]

def basis193 : List Row := [row239, row205, row187, row161, row158, row154]

def basis194 : List Row := [row239, row205, row178, row161, row158, row154]

def basis195 : List Row := [row170, row158]

def basis196 : List Row := [row201, row170, row158]

def basis197 : List Row := [row198, row170, row162, row158]

def basis198 : List Row := [row214, row189, row170, row162, row158]

def basis199 : List Row := [row213, row188, row170, row162, row158]

def basis200 : List Row := [row246, row213, row188, row170, row162, row158]

def basis201 : List Row := [row244, row213, row188, row170, row162, row158]

def basis202 : List Row := [row212, row187, row170, row162, row158]

def basis203 : List Row := [row199, row170, row161, row158, row154]

def basis204 : List Row := [row199, row170, row161, row158]

def basis205 : List Row := [row231, row199, row170, row161, row158]

def basis206 : List Row := [row246, row215, row189, row170, row161, row158]

def basis207 : List Row := [row244, row213, row187, row170, row161, row158]

def basis208 : List Row := [row214, row188, row170, row161, row158]

def basis209 : List Row := [row246, row214, row188, row170, row161, row158]

def basis210 : List Row := [row244, row214, row188, row170, row161, row158]

def basis211 : List Row := [row201, row170, row158, row154]

def basis212 : List Row := [row218, row187, row170, row158, row154]

def basis213 : List Row := [row249, row218, row187, row170, row158, row154]

def basis214 : List Row := [row242, row218, row187, row170, row158, row154]

def basis215 : List Row := [row213, row182, row170, row158, row154]

def basis216 : List Row := [row249, row213, row182, row170, row158, row154]

def basis217 : List Row := [row242, row213, row182, row170, row158, row154]

def basis218 : List Row := [row198, row170, row158]

def basis219 : List Row := [row250, row198, row170, row158]

def basis220 : List Row := [row241, row198, row170, row158]

def basis221 : List Row := [row170, row162, row158]

def basis222 : List Row := [row199, row170, row162, row158]

def basis223 : List Row := [row170, row161, row158, row154]

def basis224 : List Row := [row213, row170, row161, row158, row154]

def basis225 : List Row := [row256, row213, row170, row161, row158, row154]

def basis226 : List Row := [row232, row213, row170, row161, row158, row154]

def basis227 : List Row := [row187, row170, row161, row158, row154]

def basis228 : List Row := [row227, row187, row170, row161, row158, row154]

def gaps0 : List Row := [row089]

def gaps1 : List Row := [row147]

def gaps2 : List Row := [row147]

def gaps3 : List Row := [row130]

def gaps4 : List Row := [row116]

def gaps5 : List Row := [row134]

def gaps6 : List Row := [row043, row143]

def gaps7 : List Row := [row037]

def gaps8 : List Row := [row109]

def gaps9 : List Row := [row152]

def gaps10 : List Row := [row152]

def gaps11 : List Row := [row037]

def gaps12 : List Row := [row152]

def gaps13 : List Row := [row026, row028, row150]

def gaps14 : List Row := [row150]

def gaps15 : List Row := [row148]

def gaps16 : List Row := [row148]

def gaps17 : List Row := [row115]

def gaps18 : List Row := [row148]

def gaps19 : List Row := [row152]

def gaps20 : List Row := [row090]

def gaps21 : List Row := [row116]

def gaps22 : List Row := [row148]

def gaps23 : List Row := [row116]

def gaps24 : List Row := [row026, row037, row141]

def gaps25 : List Row := [row150]

def gaps26 : List Row := [row092]

def gaps27 : List Row := [row049, row148]

def gaps28 : List Row := [row047]

def gaps29 : List Row := [row150]

def gaps30 : List Row := [row037]

def gaps31 : List Row := [row109]

def gaps32 : List Row := [row115, row116, row152]

def gaps33 : List Row := [row152]

def gaps34 : List Row := [row109, row116, row147]

def gaps35 : List Row := [row028, row053, row054, row055, row073, row115, row117, row152]

def gaps36 : List Row := [row028, row055, row057, row058, row059, row075, row106, row115, row147]

def gaps37 : List Row := [row004, row010, row015, row028, row055, row115, row116]

def gaps38 : List Row := [row115, row124, row125, row143, row145, row148]

def gaps39 : List Row := [row105, row115, row116, row125, row143, row144]

def gaps40 : List Row := [row080, row083, row092, row115, row133]

def gaps41 : List Row := [row092, row094, row115, row122, row133, row148]

def gaps42 : List Row := [row011, row033, row034, row107, row112, row115, row146, row148, row150]

def gaps43 : List Row := [row026, row052, row055, row112, row115, row118, row150]

def gaps44 : List Row := [row096, row104, row109, row115, row136, row137]

def gaps45 : List Row := [row028, row051, row055, row057, row061, row074, row109, row121, row148]

def gaps46 : List Row := [row121, row129, row133, row135, row148]

def gaps47 : List Row := [row082, row107, row109, row112, row120, row121, row148, row150]

def gaps48 : List Row := [row081, row095, row098, row111, row114, row115, row145, row148]

def gaps49 : List Row := [row003, row018, row019, row028, row062, row063, row089, row092, row101, row143]

def gaps50 : List Row := [row008, row009, row025, row026, row041, row042, row089, row137, row139, row150]

def gaps51 : List Row := [row021, row026, row032, row064, row068, row089, row095, row097, row150]

def gaps52 : List Row := [row000, row001, row007, row013, row037, row045, row049, row089, row143]

def gaps53 : List Row := [row037, row039, row040, row068, row069, row070, row072, row089, row095, row102]

def gaps54 : List Row := [row016, row017, row028, row030, row031, row056, row067, row089, row133, row139]

def gaps55 : List Row := [row005, row006, row024, row028, row030, row067, row087, row089, row097]

def gaps56 : List Row := [row028, row029, row065, row066, row092, row152]

def gaps57 : List Row := [row028, row029, row054, row055, row116, row125, row126, row127, row152]

def gaps58 : List Row := [row022, row023, row028, row029, row147, row152]

def gaps59 : List Row := [row085, row086, row142, row143, row144, row152]

def gaps60 : List Row := [row043, row044, row046, row091, row092, row131, row132, row150, row152]

def gaps61 : List Row := [row077, row078, row079, row088, row089, row090, row116, row117, row151, row152]

def gaps62 : List Row := [row099, row100, row103, row113, row114, row116, row137, row138, row152]

def gaps63 : List Row := [row037]

def gaps64 : List Row := [row036, row037, row038, row150]

def gaps65 : List Row := [row037]

def gaps66 : List Row := [row109]

def gaps67 : List Row := [row108, row109, row110, row152]

def gaps68 : List Row := [row109]

def gaps69 : List Row := [row109]

def gaps70 : List Row := [row012, row037, row061, row109]

def gaps71 : List Row := [row109]

def kind0 : Pattern := ⟨(0, 9), row253, 0⟩

def kind1 : Pattern := ⟨(1, 10), row192, 2⟩

def kind2 : Pattern := ⟨(2, 11), row222, 1⟩

def kind3 : Pattern := ⟨(3, 7), row265, 0⟩

def kind4 : Pattern := ⟨(3, 9), row020, 0⟩

def kind5 : Pattern := ⟨(3, 11), row084, 1⟩

def kind6 : Pattern := ⟨(4, 8), row093, 1⟩

def kind7 : Pattern := ⟨(4, 10), row128, 2⟩

def kind8 : Pattern := ⟨(4, 12), row221, 1⟩

def kind9 : Pattern := ⟨(5, 7), row002, 0⟩

def kind10 : Pattern := ⟨(5, 13), row245, 0⟩

def kind11 : Pattern := ⟨(6, 8), row213, 1⟩

def kind12 : Pattern := ⟨(6, 14), row187, 2⟩

def kind13 : Pattern := ⟨(7, 13), row170, 3⟩

def kind14 : Pattern := ⟨(8, 14), row161, 4⟩

def kind15 : Pattern := ⟨(9, 11), row158, 5⟩

def kind16 : Pattern := ⟨(10, 12), row154, 6⟩

def coedges : List Pattern := [kind0, kind1, kind2, kind3, kind4, kind5, kind6, kind7, kind8, kind9, kind10, kind11, kind12, kind13, kind14, kind15, kind16]

theorem all_pivots : coedges.all (fun p => decide (p.weights p.pivot * p.weights p.pivot = 1)) = true := by decide +kernel

end AbelianVoltage.H15
