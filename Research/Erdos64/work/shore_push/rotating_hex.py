"""Check physical folding of oriented hexagonal tiles without chosen edge colors."""
from collections import Counter, defaultdict, deque
from itertools import combinations, product
from hex_chart import theta_chart


def face(i,j):
    return [(0,i,j),(1,i+1,j),(0,i+1,j),(1,i+1,j+1),(0,i,j+1),(1,i,j+1)]


def patch(faces):
    adj = defaultdict(dict)
    for i,j in faces:
        vertices = face(i,j)
        for a,b in zip(vertices,vertices[1:]+vertices[:1]):
            if a[0]:
                a,b = b,a
            d = ((0,0),(1,0),(0,1)).index((b[1]-a[1],b[2]-a[2]))
            adj[a][d] = b
            adj[b][d] = a
    return adj


def conflict(adj,a,b,rotation):
    # Equality of the images with this frame change propagates to the
    # respective neighbors. Rotations agree at both ends of a traversed edge.
    seen = {(a,b)}
    queue = deque([(a,b,0)])
    while queue:
        u,v,steps = queue.popleft()
        if u == v or set(adj[u].values()) & set(adj[v].values()):
            return steps
        for d,uu in adj[u].items():
            vv = adj[v].get((d+rotation)%3)
            if vv is not None and (uu,vv) not in seen:
                seen.add((uu,vv))
                queue.append((uu,vv,steps+1))
    return None


def verify(faces):
    adj = patch(faces)
    sites,_ = theta_chart()
    failures = []
    steps = Counter()
    for a,b in combinations(sites,2):
        if a[0] != b[0]:
            continue
        for k in (1,2):
            radius = conflict(adj,a,b,k)
            if radius is None:
                failures.append((a,b,k))
            else:
                steps[radius] += 1
    return failures,steps


if __name__ == '__main__':
    tiles={(0,0),(1,0),(0,1),(0,2)}
    for name,fs in [('theta',tiles),('box',set(product(range(2),range(3)))),
                    ('extra ring',set(product(range(-1,3),range(-1,4))))]:
        fail,steps = verify(fs)
        print(name,len(fs),'failures',len(fail),'first',fail[:1],'propagation',dict(steps))
    assert not fail
