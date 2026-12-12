"""Verify every jump query with physical insertions for both rows of searches."""
import ctypes as ct
import functools
import pathlib
import subprocess
import tempfile

import check_disjoint_positive
import check_critical_join


@functools.lru_cache(maxsize=200)
def matrix(graph):
    n = len(graph)
    return (ct.c_int*(n*n))(*(int(j in row) for row in graph for j in range(n)))


def audit(graph, i, j, fc, fd, x, w, visits):
    mask = method(len(graph), matrix(graph), i, j, fc, fd, x, w, int(visits))
    return [t for t in range(63) if mask >> t & 1]


if __name__ == '__main__':
    assert __debug__
    with tempfile.TemporaryDirectory() as folder:
        dest = pathlib.Path(folder) / 'paths.so'
        subprocess.run(['g++', '-std=c++17', '-O3', '-shared', '-fPIC',
                        'physical_ears.cpp', '-o', str(dest)], check=True)
        method = ct.CDLL(str(dest)).admissible
        method.argtypes = [ct.c_int, ct.POINTER(ct.c_int)] + [ct.c_int]*7
        method.restype = ct.c_uint64
        check_disjoint_positive.run(audit)
        check_critical_join.run(audit)
