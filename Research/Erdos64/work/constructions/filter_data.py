import gzip
import subprocess
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
with (HERE / 'blocks.g6').open('wb') as out:
    for n in range(3,11):
        stem = HERE / f'graph{n}c.g6'
        with (gzip.open(str(stem)+'.gz','rb') if n == 10 else stem.open('rb')) as source:
            proc = subprocess.Popen([str(HERE / 'filter_g6.exe')],stdin=subprocess.PIPE,stdout=out)
            while data := source.read(1<<18):
                proc.stdin.write(data)
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError(n)
counts = Counter((ord(line.split()[1][0])-63,int(line.split()[0])) for line in
                 (HERE / 'blocks.g6').read_text().splitlines())
print(sorted(counts.items()))
