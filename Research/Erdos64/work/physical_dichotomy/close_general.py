"""Small complete closure calculation for ordinary and twisted prism cores.
The input is the arbitrary-weight local language. The unrolled twisted
column word reappears with its two rail weights interchanged after k columns.
"""
import json
from collections import Counter,defaultdict
from itertools import product
from all_prisms import alphabet,follows
from prisms import HERE, dyadic
from winding_intervals import advance


def swap(w):
    return tuple((r,b,a) for r,a,b in w)


def cycle_metrics(word, twist):
    k=len(word)
    ext=word+(swap(word) if twist else word)
    if any(dyadic(ext[i][0]+ext[j][0]+sum(a+b for r,a,b in ext[i:j]))
           for i in range(k) for j in range(i+1,i+k)):
        return 'rectangle'
    st=(1,0,0,1)
    for l in word:
        st=advance(st,l)
    bits=(st[1]|st[2]) if twist else (st[0]|st[3])
    if any(bits&(1<<z) for z in (4,8,16,32,64,128,256)):
        return 'winding'
    if twist and dyadic(sum(a+b for r,a,b in word)):
        return 'both_rails'
    # Color the upper vertex of column 0 with 0. Local parity guarantees
    # the lower color after each gap. Both terminal identifications must hold.
    c=0
    pop=[0,0]
    for r,a,b in word:
        for vertex_color,w in [(c,r),(c,a),(c^(r%2),b)]:
            for j in range(1,w):
                pop[vertex_color^(j%2)]+=1
        c^=a%2
    if c!=(word[0][0]%2 if twist else 0):
        return 'not_bipartite'
    if any(x%2 for x in pop):
        return 'odd_port_count'
    weights=Counter(v for col in word for v in col)
    if weights[3]>weights[1]:
        return 'bondy_locke_excludes'
    return 'survives_strict' if weights[1]>weights[3] else 'survives_equality'


def main():
    lang=json.loads((HERE/'all_prism_language.json').read_text())
    rows=[]
    for twist in (False,True):
        g=defaultdict(list)
        for w in lang['recurrent']:
            word=tuple(map(tuple,w))
            g[word[:-1]].append((word[1:],word[-1]))
        forbid={tuple(map(tuple,w)) for w in lang['minimal_rejected']}
        for k in range(2 if twist else 3,13):
            counts=Counter()
            residual=[]
            def finish(w):
                typ=cycle_metrics(w,twist)
                counts[typ]+=1
                if typ.startswith('survives'):
                    residual.append(w)
            if k>=5:
                for first in g:
                    end=swap(first) if twist else first
                    def visit(s,w):
                        if len(w)==k:
                            if s==end:finish(w)
                            return
                        for t,l in g[s]:visit(t,w+(l,))
                    visit(first,())
            else:
                def small(w):
                    if len(w)==k:
                        w2=w+(swap(w) if twist else w)
                        if not follows(w2[k-1],w2[k]):return
                        if any(w2[i:i+d] in forbid for i in range(k) for d in range(2,k+1)):return
                        finish(w)
                        return
                    for l in alphabet:
                        if not w or follows(w[-1],l):small(w+(l,))
                small(())
            rows.append(dict(twisted=twist,k=k,counts=counts,residual=residual))
            print(twist,k,dict(counts),flush=True)
    (HERE/'small_closure.json').write_text(json.dumps(rows,indent=1)+'\n')


if __name__=='__main__':
    main()
