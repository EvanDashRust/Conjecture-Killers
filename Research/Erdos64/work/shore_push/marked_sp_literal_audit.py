"""Independent literal-graph replay of the marked series-parallel grammar.

States are discovered by constructing disjoint physical graphs, adding actual
edges to the apex when a bivalent site is forgotten, and DFS to depth eight.
The computation does not use the boundary-word transition implementation.
"""

from collections import defaultdict, deque


def graph(size, edges):
    result = [set() for _ in range(size)]
    for u,v in edges:
        result[u].add(v)
        result[v].add(u)
    return tuple(tuple(sorted(neighbors)) for neighbors in result)


def key(host, single, check_sites):
    # The only new cycles in a glue meet the identified physical sites or apex.
    for origin in check_sites:
        stack=[(origin,0,1<<origin)]
        while stack:
            current,step,seen=stack.pop()
            if step in (3,7) and origin in host[current]:
                return None
            if step<7:
                for neighbor in host[current]:
                    if not seen & (1<<neighbor):
                        stack.append((neighbor,step+1,seen | (1<<neighbor)))
    paths=defaultdict(int)
    for origin in range(2):
        stack=[(origin,0,1<<origin,(origin,))]
        while stack:
            current,step,seen,ports=stack.pop()
            if step and current<3 and current>origin:
                paths[ports] |= 1<<step
            if step<8:
                for neighbor in host[current]:
                    if not seen & (1<<neighbor):
                        sequence=ports+(neighbor,) if neighbor<3 else ports
                        stack.append((neighbor,step+1,seen|(1<<neighbor),sequence))
    if single:
        assert not host[1]
        return min(3,len(host[0])),paths[0,2]
    labels=((0,1),(0,2),(1,2),(0,2,1),(0,1,2),(1,0,2))
    return (min(3,len(host[0])),min(3,len(host[1])),*(paths[port] for port in labels))


def join(first, second, how):
    if how=='parallel' and 1 in first[0] and 1 in second[0]:
        return None
    interfaces={
        'parallel': ((0,1,2),(0,1,2)),
        'series': ((0,3,2),(3,1,2)),
        'graft0': ((0,3,2),(0,1,2)),
        'graft1': ((1,3,2),(0,1,2)),
    }[how]
    total=1+max(max(ports) for ports in interfaces)
    edges=[]
    for old,ports in zip((first,second),interfaces):
        mapping=list(ports)+list(range(total,total+len(old)-3))
        total+=len(old)-3
        for u,neighbors in enumerate(old):
            for v in neighbors:
                if v>u:
                    edges.append((mapping[u],mapping[v]))
    if how=='series' and len(first[1])+len(second[0])==2:
        edges.append((3,2))
    new=graph(total,edges)
    signature=key(new,False,set(interfaces[0])&set(interfaces[1]))
    return None if signature is None else (signature,new)


def close(host,root):
    forgotten=1-root
    if len(host[forgotten])<2:
        return None
    # Leave boundary 1 empty. Keep the forgotten site in the real graph.
    mapping=[0 if i==root else (3 if i==forgotten else (2 if i==2 else i+1))
             for i in range(len(host))]
    edges=[(mapping[u],mapping[v]) for u,row in enumerate(host) for v in row if v>u]
    if len(host[forgotten])==2:
        edges.append((3,2))
    new=graph(len(host)+1,edges)
    signature=key(new,True,(2,3))
    return None if signature is None else (signature,new)


def longest(all_edges):
    # Kahn order and direct longest-path recurrence, independent of recursive DFS.
    indegrees=defaultdict(int)
    for start,ends in all_edges.items():
        indegrees[start]+=0
        for end in ends:
            indegrees[end]+=1
    queue=deque(s for s,v in indegrees.items() if v==0)
    depth=defaultdict(int)
    seen=0
    while queue:
        start=queue.popleft();seen+=1
        for end in all_edges.get(start,()):
            depth[end]=max(depth[end],depth[start]+1)
            indegrees[end]-=1
            if not indegrees[end]:
                queue.append(end)
    assert seen==len(indegrees)
    return max(depth.values())


def run():
    base=graph(3,[(0,1)])
    clean=[base]; labels={key(base,False,())}; position=0
    while position<len(clean):
        current=clean[position]; position+=1
        assert close(current,0) is None and close(current,1) is None
        for other in clean[:position]:
            for first,second,how in ((current,other,'parallel'),(current,other,'series'),(other,current,'series')):
                result=join(first,second,how)
                if result is not None and result[0] not in labels:
                    labels.add(result[0]);clean.append(result[1])
    print('literal complete zero-defect signatures',len(clean),flush=True)
    # Three private dead-end stubs at each true hole pole saturate its degree,
    # and introduce no route to another pole or to the apex.
    initial=graph(9,[(0,3),(0,4),(0,5),(1,6),(1,7),(1,8)])
    initial_one=graph(6,[(0,3),(0,4),(0,5)])
    work=deque([(key(initial,False,()),initial),(key(initial_one,True,()),initial_one)])
    visited={sig for sig,_ in work}; transitions=defaultdict(set); tested=0
    while work:
        prev,current=work.popleft()
        if len(prev)==2:
            results=[join(current,child,how) for child in clean for how in ('graft0','graft1')]
        else:
            results=[close(current,0),close(current,1)]
            for child in clean:
                results.extend((join(child,current,'series'),join(current,child,'series'),
                                join(current,child,'parallel')))
        tested+=len(results)
        for result in results:
            if result is None:
                continue
            out,real=result
            transitions[prev].add(out)
            if out not in visited:
                visited.add(out);work.append((out,real))
    print('literal attempted contexts',tested)
    print('literal reachable states',len(visited),'longest zero-cost run',longest(transitions))


if __name__=='__main__':
    run()
