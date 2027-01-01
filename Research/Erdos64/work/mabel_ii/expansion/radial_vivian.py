"""Replay the pinned Vivian computations. Requires Git, Node.js, Python 3.12.

No working-tree file from the source campaign is run. The specified commit
can be fetched from the original project's main branch. All production
counts in the primary report are checked below, including bounds on every
production against the final depth vector.
"""
from pathlib import Path
from tempfile import NamedTemporaryFile
import argparse
import json
import os
import subprocess

PIN = "2aecaa89e4b484338410a10fb93d8075d47c7c0d"
BASE = "Research/Erdos64/Vivian_Campaign_2026-12-25/"
HERE = Path(__file__).resolve().parent


def blob(name):
    return subprocess.check_output(["git", "show", PIN + ":" + BASE + name],
                                   cwd=HERE)


def run(name, *args):
    node = subprocess.run(["node", "-", *map(str, args)], input=blob(name + ".js"),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=HERE,
                          env={**os.environ, "TIME_CAP_MS": "14400000"})
    if node.returncode:
        raise RuntimeError(node.stderr.decode()[-3000:])
    return node.stdout.decode().replace("\r", "").strip()


def tally(label, got, **want):
    for key, val in want.items():
        assert got[key] == val, (key, val, got[key])
    print(label, " ".join(f"{k}={v}" for k, v in want.items()), flush=True)


def geometry():
    for i in [782, 783, 784, 785, 791, 792]:
        name = f"check_pass_{i}"
        got = run(name)
        receipt = blob(name + ".txt").decode("utf-8-sig").replace("\r", "")
        assert got in receipt, (i, got[:500], receipt[:500])
        print(f"Pass {i} matches archived output", flush=True)


def parse_closure():
    data = json.loads(run("TriangleFreeTreewidthSixComplete"))
    d, opt = data["closure"], data["fixedPoint"]
    tally("primary", d, complete=True, states=6174, expanded=6174, winner=None,
          steps=2548613, accepted=11510, joinPairs=19056051, countRejects=18609217,
          strongJoins=4934, starNew=2214, joinNew=3959)
    tally("depths", opt, settled=True, iterations=16, maxInterior=18)
    dep = opt["depths"]
    prod = d["productions"]
    assert dep[0] == 0 and len(dep) == 6174 and min(dep) >= 0 and max(dep) == 18
    assert len(prod["stars"]) == 9924 and len(prod["joins"]) == 4934
    assert all(dep[x]+1 <= dep[y] for x, y in prod["stars"])
    assert all(dep[x]+dep[y] <= dep[z] for x, y, z in prod["joins"])
    print("Verified fixed-point inequalities for every recorded star and join", flush=True)
    return data


def literal(data):
    def replay(name, source, *args):
        # The original scripts require a filename as process.argv[2].
        with NamedTemporaryFile(dir=HERE, prefix="radial_", suffix=".tmp",
                                delete_on_close=False, mode="w") as h:
            json.dump(source, h)
            h.close()
            return json.loads(run("TriangleFreeTreewidthSix"+name, h.name, *args))
    cp = data["closure"]["checkpoint"]
    bank = replay("LiteralAudit", cp, 0, 6174, "--root")
    tally("physical", bank["stats"], checked=6174, records=2069379, maxOrder=24)
    tally("deficit-four", bank["root"], cases=8470, winner=None)
    for role in ("star", "join"):
        obj = replay("TransitionLiteralAudit", cp, role, 0, 6174)
        assert obj["expanded"] == obj["states"] == 6174 and not obj["stopped"]
        assert obj["starNew"] == obj["joinNew"] == 0
        if role == "star":
            tally("literal stars", obj["stats"], candidates=2548613,
                  accepted=11510, records=1579697)
        else:
            tally("literal joins", obj["stats"], joins=4934, records=2171454)
    independent = replay("IndependentJoinAudit", data, 1, 6174)
    tally("independent joins", independent["stats"], pairs=19056051,
          countRejects=18609217, orbits=6379, accepted=4577, rejected=1802,
          records=2032367, maxOrder=23)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    p = argparse.ArgumentParser()
    p.add_argument("--full", action="store_true")
    args = p.parse_args()
    print("Commit", PIN)
    geometry()
    if args.full:
        literal(parse_closure())
