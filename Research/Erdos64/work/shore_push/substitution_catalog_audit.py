"""Compare freshly generated canonical nauty graph classes to the input catalogs.

Requires working geng and labelg executables on the same nauty canonical form.
The audit note gives the actual compiler invocation for this checkout.
"""
import argparse
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[1]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("geng")
    p.add_argument("labelg")
    args=p.parse_args()
    for cubic,orders in ((False,range(4,9)),(True,range(4,15,2))):
        for n in orders:
            path=(ROOT/"reviewer"/f"cub{n:02}.g6" if cubic else ROOT/"constructions"/f"graph{n}c.g6")
            regenerated=subprocess.check_output([args.geng,"-qcld3D3" if cubic else "-qcl",str(n)]).splitlines()
            normalized=subprocess.check_output([args.labelg,"-q",str(path)]).splitlines()
            delta=len(set(normalized)^set(regenerated))
            print("cubic" if cubic else "connected",n,len(normalized),len(set(normalized)),len(regenerated),delta)
            assert len(normalized)==len(set(normalized))==len(regenerated) and delta==0


if __name__=="__main__":
    main()
