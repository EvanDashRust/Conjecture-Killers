"""Verify the short regular-cover implications from their actual Heawood walks."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
from check_cyclic_punctures import geometry, triple_orbits


HERE=Path(__file__).resolve().parent
def read(f):return json.loads((HERE/f).read_text())
def edges_of(c):return {tuple(sorted((a,b))) for a,b in zip(c,c[1:]+c[:1])}
def shifted(c,v):
    i=c.index(v)
    return c[i:]+c[:i]+[v]
def concat(*paths):
    w=list(paths[0])
    for p in paths[1:]:
        assert w[-1]==p[0]
        w.extend(p[1:])
    assert w[0]==w[-1]
    return w[:-1]


def negative(i,j,D,degree,six,adj):
    a,b=six[i],six[j]
    if not set(a).isdisjoint(b):return False
    for x in a:
        for y in b:
            for mid in (set(adj[x])&set(adj[y]))-set(a+b):
                p=[x,mid,y];u=shifted(a,x);v=shifted(b,y)
                rect=concat(u,p,v,p[::-1],u[::-1],p,v[::-1],p[::-1])
                if sum(rect.count(k) for k in D)>=degree:continue
                # Gauge each lobe at its last positive edge and the stem at zero.
                def check(w, weights, closure, allowed_gaps):
                    phase=(0,0);seen={}
                    for u0,v0 in zip(w,w[1:]+w[:1]):
                        assert v0 in adj[u0]
                        for h in seen.get(u0,[]):
                            assert tuple(a-b for a,b in zip(phase,h)) in allowed_gaps
                        seen.setdefault(u0,[]).append(phase)
                        add=weights.get((u0,v0),(0,0))
                        phase=tuple(a+b for a,b in zip(phase,add))
                    assert phase==closure
                ea=tuple(u[-2:]);eb=tuple(v[-2:])
                weights={ea:(1,0),ea[::-1]:(-1,0),eb:(0,1),eb[::-1]:(0,-1)}
                gaps={(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)}
                assert len(rect)==32
                check(rect,weights,(0,0),gaps)
                for s in (-1,1):
                    weights={ea:(1,0),ea[::-1]:(-1,0),eb:(s,0),eb[::-1]:(-s,0)}
                    small=concat(u,p,(v if s<0 else v[::-1]),p[::-1])
                    check(small,weights,(0,0),{(-1,0),(1,0)})
                    assert len(small)==16 and all(2*small.count(k)==rect.count(k) for k in set(rect))
                return True
    return False


def check_boolean():
    edges,adj,_=geometry(); reps=triple_orbits(edges)
    geo=read('heawood_rectangles.json');data=read('hexagon_implications.json')
    six=[c for c in geo['cycles'] if len(c)==6]
    assert six==geo['cycles'][:28] and all(len(set(c))==6 and edges_of(c)<=set(edges) for c in six)
    eights={frozenset(edges_of(c)):c for c in geo['cycles'] if len(c)==8}
    assert all(len(set(c))==8 and len(w)==8 and w<=set(edges) for w,c in eights.items())
    assert sorted(tuple(r['marks']) for r in data['bounds']['5'])==reps
    stats=Counter()
    for D,deg,record in [((),1,data['base'])]+[(tuple(r['marks']),5,r) for r in data['bounds']['5']]:
        forward,back=record['contradiction']
        assert forward[0]==back[-1]==-forward[-1]==-back[0] and forward[0]>0
        for path in (forward,back):
            for h,k in zip(path,path[1:]):
                assert h*k<0
                i,j=abs(h)-1,abs(k)-1
                if h<0:
                    a,b=edges_of(six[i]),edges_of(six[j]); overlap=a&b
                    middle_vertices={v for e in overlap for v in e}
                    assert len(overlap)==2 and len(middle_vertices)==3
                    assert middle_vertices==set(six[i])&set(six[j])
                    ring=eights[frozenset(a^b)]
                    assert sum(v in ring for v in D)<deg
                    stats['positive_literal_implications']+=1
                else:
                    assert negative(i,j,D,deg,six,adj)
                    stats['negative_literal_implications']+=1
        stats['contradictory_path_pairs']+=1
    return dict(stats)


def check_three():
    data=read('check_cyclic_punctures.json');edges,_,chords=geometry(); reps=triple_orbits(edges)
    assert list(map(tuple,data['chords']))==chords and list(map(tuple,data['projection_orbits']))==reps
    words=data['used_words']; descriptors=[]
    for word in words:
        increments=[];times={}
        for i,(a,b) in enumerate(zip(word,word[1:]+word[:1])):
            e=tuple(sorted((a,b)));assert e in edges
            times.setdefault(a,[]).append(i)
            increments.append((chords.index(e),1 if a<b else -1) if e in chords else (0,0))
        allowed=sum(1<<i for i,D in enumerate(reps) if sum(word.count(v) for v in D)<3)
        descriptors.append((len(word),increments,list(times.values()),allowed))
    stats=Counter()
    for labels in product(range(3),repeat=8):
        if not any(labels) or next(k for k in labels if k)!=1:continue
        missing=(1<<len(reps))-1
        for n,inc,times,allowed in descriptors:
            needed=missing&allowed
            if not needed:continue
            sheets=[0]
            for e,d in inc:sheets.append((sheets[-1]+d*labels[e])%3)
            if sheets[-1] or any(len({sheets[i] for i in occurrences})!=len(occurrences) for occurrences in times):continue
            stats[n]+=needed.bit_count();missing^=needed
            if not missing:break
        assert not missing
        stats['covers']+=1
    assert stats['covers']==3280 and stats[8]+stats[16]==29520
    return dict(stats)


if __name__=='__main__':
    result=dict(boolean=check_boolean(),degree_three=check_three())
    print(json.dumps(result,indent=1))
    (HERE/'verify_hexagon_clauses.json').write_text(json.dumps(result,indent=1)+'\n')
