from pole_covers import graph6,LIB
from quotient_network import path_list
from itertools import combinations
g=graph6(LIB['A7'])
for u,v in combinations(range(3),2):print(u,v,{len(a)for a in path_list(g,set(range(7)),u,v)})
