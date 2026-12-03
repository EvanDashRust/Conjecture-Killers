"""Write the 341-vertex one-pole and its literal four-block rooted example."""
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def one_pole():
    base = json.loads((HERE.parent/"physical_dichotomy"/"completion_results.json").read_text())[-1]["result"]
    a,b = base["M"][0]
    edges = [(i,(i+1)%5) for i in range(5)]
    colors = [0,1,0,1,0]
    wires = []
    for s,t in ((0,1),(2,3)):
        mid = list(range(len(colors),len(colors)+8))
        wire = [s,*mid,t]
        colors.extend(colors[s]^(j%2) for j in range(1,9))
        edges.extend(zip(wire,wire[1:]))
        wires.append(wire)
    cap = [e for e in base["T"]+base["M"] if e!=[a,b]]
    caps = []
    for wire in wires:
        for j in (1,3,5,7):
            u,v = wire[j:j+2]
            lo = len(colors)
            flip = 1^colors[u]^base["color"][a]
            colors.extend(flip^c for c in base["color"])
            edges.extend((lo+x,lo+y) for x,y in cap)
            edges.extend(((u,lo+a),(v,lo+b)))
            caps.append([lo,u,v])
    return dict(edges=edges,colors=colors,wires=wires,caps=caps,port=4)


def main():
    pole = one_pole()
    r = 4
    colors = [i%2^b%2 for b in range(r) for i in range(12)]
    edges,cycle,attachments = [],[],[]
    for block in range(r):
        lo = 12*block
        edges.extend((lo+i,lo+(i+1)%12) for i in range(12))
        edges.extend(((lo,lo+6),(lo+9,12*((block+1)%r)+3)))
        cycle.extend(lo+i for i in [3,2,1,0,6,7,8,9])
        for i in (1,2,4,5,7,8,10,11):
            offset = len(colors)
            flip = colors[lo+i]^1^pole["colors"][pole["port"]]
            colors.extend(c^flip for c in pole["colors"])
            edges.extend((offset+u,offset+v) for u,v in pole["edges"])
            edges.append((lo+i,offset+pole["port"]))
            attachments.append([lo+i,offset])
    data = dict(blocks=r,edges=sorted(tuple(sorted(e)) for e in edges),colors=colors,
                attachments=attachments,pole=pole,root=[0,6],rooted_cycle=cycle)
    (HERE/"all_optima_root_10960.json").write_text(json.dumps(data,separators=(",",":"))+"\n")
    print(len(colors),"vertices",len(edges),"edges",len(cycle),"rooted cycle length")


if __name__=="__main__":
    main()
