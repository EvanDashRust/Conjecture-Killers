"""Optional certificate regeneration with python-sat 1.9.dev28.

The proof replay does not import a SAT package. Solver traces may differ
on another system. No deletions are needed for reverse unit propagation.
"""
from pathlib import Path
from gzip import GzipFile
from pysat.solvers import Solver
from grid_formulas import Grid,CASES


def derive():
    with GzipFile(filename="grid_proofs.drup.gz",mode="wb",mtime=0) as fp:
        for case in CASES:
            g=Grid(*case)
            with Solver(name="glucose4",bootstrap_with=g.cnf,with_proof=True) as solver:
                assert not solver.solve()
                proof=[l.strip() for l in solver.get_proof() if not l.startswith('d')]
            if not proof or proof[-1]!="0":
                proof.append("0")
            assert "0" not in proof[:-1]
            print(case,len(g.cnf),len(proof))
            fp.write(("\n".join(proof)+"\n").encode("ascii"))
    print(Path("grid_proofs.drup.gz").stat().st_size)


if __name__=="__main__":
    derive()
