"""Full one-mate tracker terminal spectra and direct exact transfer to a cap."""
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def main():
    data=json.loads((HERE/"six_port_barrier.json").read_text())
    adj={}
    for e in data["edges"]:
        a,b=e["ends"]
        mate=(1 if a.startswith("X") else 2) if e["mate"] else 0
        for u,v in ((a,b),(b,a)):
            adj.setdefault(u,[]).append((v,e["length"],mate))
    menus={1:set(),2:set()}
    path_counts={1:0,2:0}
    short_repairs={}
    def visit(u,seen,length,which,walk):
        if u=="Y0":
            if which in menus:
                menus[which].add(length)
                path_counts[which]+=1
                target=length+16
                if target&(target-1)==0 and (which not in short_repairs or target<short_repairs[which][0]):
                    short_repairs[which]=[target,walk.copy()]
            return
        for v,l,mate in adj[u]:
            if v not in seen and not (mate and which):
                visit(v,seen|{v},length+l,mate or which,walk+[v])
    visit("X0",{"X0"},0,0,["X0"])
    catalog=json.loads((HERE/"hard_cap_menus.json").read_text())
    caps=[r for r in catalog if not r["opposite"]]
    profiles={}
    for row in caps:
        costs=row["lengths"][0]
        result={}
        for which,menu in menus.items():
            matches=sorted((p+c+2,p,c) for p in menu for c in costs if (p+c+2)&(p+c+1)==0)
            result[which]=matches[0] if matches else None
        profiles[str(row["deleted"]),row["color"]]=result
    S=set(next(r for r in caps if r["deleted"]==0)["lengths"][0])
    assert S=={4,6,10,14,16,18,20,22,24,26,28,30,34,38}
    assert S==set.intersection(*(set(row["lengths"][0]) for row in caps))
    assert all({192,240}<=menu for menu in menus.values())
    assert {a+b for a in S for b in S}==set(range(8,77,2))-{70,74}
    crossing_route="X0 X0_1 X0_3 X0_6 X0_12 Y0_10 Y0_5 Y0_2 Y0_1 Y0".split()
    route_length=0
    assert len(set(crossing_route))==len(crossing_route)
    for a,b in zip(crossing_route,crossing_route[1:]):
        length,= [l for v,l,mate in adj[a] if v==b and not mate]
        route_length+=length
    assert route_length==63 and {24,38}<=S and 63+24+38+3==128
    outcomes={str(k):v for k,v in profiles.items()}
    universal_gaps={which:[q for q in range(2,40,2)
                           if all((p+q+2)&(p+q+1) for p in menu)] for which,menu in menus.items()}
    print("one-mate path counts",path_counts,"distinct physical lengths",{k:len(v) for k,v in menus.items()})
    print("hard equal-terminal cap states",len(caps),"states admitting both distinct rooted repairs",
          sum(all(r.values()) for r in profiles.values()))
    print("even complementary lengths from 2 to 38 failing to repair each root:",universal_gaps)
    print("with the same 14-edge exterior route, dyadic lengths",{k:v[0] for k,v in short_repairs.items()})
    print("a 63-edge crossing tracker route with a 24- and a 38-edge crossing cap route gives C128 at m=2")
    (HERE/"seam_transfer.json").write_text(json.dumps(dict(paths=path_counts,lengths={k:sorted(v) for k,v in menus.items()},
        cap_minima=outcomes,unserved_even_lengths=universal_gaps,repairs_with_14=short_repairs),separators=(",",":"))+"\n")


if __name__=="__main__":
    main()
