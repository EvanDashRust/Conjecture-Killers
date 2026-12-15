"""Join two actual positive four-socket pieces by two unit links.

Inputs are the cubic cores and four subdivisions in multiport_core_test.
Keep pairings of joining sockets only if the union avoids EVERY internal
dyadic. Profile via true simultaneous paths. No host-minimality assumption.
"""
from itertools import combinations, permutations
from multiport_core_test import cores, graphs
from multiport_even_states import profiles,summary
from multiport_kill_test import score, has_dyadic


def inputs():
    table={}
    for n,edges in cores():
        for adj in graphs(n,edges):
            small=score(adj)
            if not small or small[0]+small[1]<=0:
                continue
            ports,states,cycles=profiles(adj)
            # Canonical profile over all labellings; retain one physical representative.
            def signature(order):
                listed=[]
                for i,j in combinations(range(4),2):
                    pair=tuple(sorted((order[i],order[j])))
                    listed.append(tuple(sorted(x[0] for x in states[pair][(pair,)])))
                full=states[ports]
                for j in range(1,4):
                    p=tuple(sorted((order[0],order[j])))
                    q=tuple(sorted(order[i] for i in range(1,4) if i!=j))
                    key=tuple(sorted((p,q)))
                    listed.append(tuple(sorted(v if p==key[0] else v[::-1] for v in full.get(key,[]))))
                return tuple(listed)
            key=min(map(signature,permutations(ports)))
            table[key]=(adj,ports,small[0]+small[1])
    return list(table.values())


def run():
    reps=inputs()
    tested=avoiding=0
    least=None
    tight=0
    genuine_holes=0
    zero_geometric_debit=0
    worst_hole=None
    penalties=0
    def loss(adj, inside):
        _, full, _, sets=score(adj,require_clean=False)
        crossed=[vals for mat,vals in sets.items() if vals and inside not in mat]
        return full-max(max(s)-2*min(s)-2 for vals in crossed for s in [{i+j for i,j in vals}])
    def geometric_debit(adj, inside, A):
        _, _, _, states=score(adj,require_clean=False)
        straight=[sum(v) for mat,vs in states.items() if inside in mat for v in vs]
        cross=[sum(v) for mat,vs in states.items() if inside not in mat for v in vs]
        return max(0,max(straight)-max(cross)-2*A) if straight else 0
    for i,(a,pa,sa) in enumerate(reps):
        for b,pb,sb in reps[:i+1]:
            for u,v in combinations(pa,2):
                for x,y in permutations(pb,2):
                    cut=[s.copy() for s in a]+[{i+len(a) for i in ns} for ns in b]
                    for j,k in [(u,x+len(a)),(v,y+len(a))]:
                        cut[j].add(k)
                        cut[k].add(j)
                    tested+=1
                    r=score(cut,require_clean=False)
                    pi,pj=tuple(sorted((u,v))),tuple(sorted((x,y)))
                    A=score(a)[2][pi][0]+score(b)[2][pj][0]+2
                    old_losses=[loss(g,p) for g,p in [(a,pi),(b,pj)]]
                    geometric=[geometric_debit(g,p,A) for g,p in [(a,pi),(b,pj)]]
                    debit=sum(old_losses)
                    zero_geometric_debit+=sum(geometric)==0
                    assert r[0]+r[1]>=sa+sb-sum(map(min,zip(old_losses,geometric)))
                    assert r[0]+r[1]>=sa+sb-debit
                    tight+=r[0]+r[1]==sa+sb-debit
                    penalties+=debit>0
                    if has_dyadic(cut):
                        continue
                    avoiding+=1
                    inner_left=score(a)[2][u,v]
                    inner_right=score(b)[2][tuple(sorted((x,y)))]
                    inner_g=inner_left[-1]+inner_right[-1]-2*(inner_left[0]+inner_right[0])-2
                    if inner_g>0 and debit>0:
                        genuine_holes+=1
                        if worst_hole is None or inner_g>worst_hole[0]:
                            worst_hole=inner_g,debit,inner_left,inner_right,r[0]+r[1]
                    out=r[0]+r[1]
                    if least is None or out<least[0]:
                        least=(out,sa,sb,sorted((i,j) for i in range(len(cut)) for j in cut[i] if i<j))
    print("profiles",len(reps),"labelled choices",tested,"dyadic-free outputs",avoiding,"zero geometric debits",zero_geometric_debit,"positive prescribed debits",penalties,"bound equalities",tight,"clean positive hole and debit",genuine_holes,worst_hole,"least clean numerator",least)


if __name__=="__main__":
    run()
