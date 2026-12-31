"""Execute the two independent C11 programs with an unmodified byte pipe."""
from pathlib import Path
from subprocess import PIPE, Popen, run
import sys

def verify(producer,checker,n):
    with Popen([str(Path(producer).resolve()),"--trace",n],stdout=PIPE)as process:
        result=run([str(Path(checker).resolve()),n],stdin=process.stdout)
        process.stdout.close()
        if result.returncode!=0 or process.wait()!=0:
            raise RuntimeError("incomplete or rejected proof")

if __name__=="__main__":
    if len(sys.argv)!=4 or sys.argv[3] not in ("1","2","3","4","5"):
        raise ValueError("supply the two executable paths and number of outer sites")
    verify(*sys.argv[1:])
