"""Finite image-pair arithmetic for clean_band.md."""
from itertools import product

images = [(x,y) for x in range(3) for y in range(1,4)
          if abs(x-y) in (0,3)]
assert images==[(0,3),(1,1),(2,2)]


def square(a,b):
    return any(x==y and i!=x for i,(x,y) in enumerate(zip(a,b),start=1))


def crossing(a,b):
    # Paths P0--u--Qx with P1--Qy and their reflections at P3.
    return (a[0]>b[0] and 1+a[0]-b[0]<3 or
            a[1]<b[1] and 1+b[1]-a[1]<3)


total=0
for a,b in product(images,repeat=2):
    assert square(a,b) or crossing(a,b) or crossing(b,a)
    total+=1

print("Images allowed by the local heights",images)
print("Ordered double choices eliminated",total)
