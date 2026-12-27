from check_joined_triangles import graph,menu,cycle_lengths
from itertools import combinations
assert __debug__

# Internal price lists after omitting A in the ten-site configuration.
donor=graph(8,[(0,4),(0,5),(1,2),(1,6),(2,7),(3,6),(3,7),(4,5),(4,7),(5,6)])
old=graph(10,[(0,1),(1,2),(2,3),(2,4),(3,6),(4,7),(5,6),(6,7),(7,5),(0,5),
              (3,8),(8,9),(9,4)])
assert tuple(map(len,donor))==(2,2,2,2,3,3,3,3)
assert cycle_lengths(donor)=={3,5,6,7}
active=[1,8,9]
print('active B,P,Q attach at 0,1,2, remaining defect at 3')
for i,j in combinations(range(3),2):
    small=menu(donor,i,j)
    large=menu(old,active[i],active[j])
    print(i,j,sorted(small),sorted(large))
    assert small<=large
print('OK')
