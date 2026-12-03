# Reproduce the order-81 bipartite computation

The mathematical reductions, finite search invariants and sources are in `balanced_parity_bounds.md`. All commands below run in PowerShell from the project root with the pinned Lean 4.33.1 Windows toolchain and Python 3. The main census and its independent half-path control use Python's standard library. The optional nauty comparison additionally uses nauty-geng in WSL and python-igraph.

```powershell
$audit = "work/reviewer"
python "$audit/balanced_root_census.py" 21 16 --build | Tee-Object "$audit/balanced_root_21_full.log"
4..20 | ForEach-Object { python "$audit/balanced_root_census.py" $_ ([Math]::Max(0, $_ - 5)) } | Tee-Object "$audit/balanced_root_4_20.log"
22..24 | ForEach-Object { python "$audit/balanced_root_census.py" $_ ($_ - 5) | Tee-Object "$audit/balanced_root_$_.log" }
python "$audit/balanced_root_census.py" 25 6 | Tee-Object "$audit/balanced_root_25_e6.log"
python "$audit/balanced_root_census.py" 26 3 | Tee-Object "$audit/balanced_root_26_e3.log"
python "$audit/balanced_root_census.py" 27 0 | Tee-Object "$audit/balanced_root_27_e0.log"
python "$audit/balanced_root_alternate.py" 21 16 9 --build
python "$audit/balanced_root_alternate.py" 25 6 17
python "$audit/balanced_root_controls.py" 5 6 7 8 9
python "$audit/balanced_root_audit.py" --save
```

The two C source templates used to regenerate the checked C are `work/structural/2026-11-28_root_seed.c` and `work/structural/2026-11-28_root_mitm.c`. The controls import `two_defects.py` for separate graph6 decoding and cycle detection. Original and half-path checkers both gave 28,211,636 recursive states at (25,6,17). Quick replay of all saved audit logs gives balanced 80 and all bipartite 81.

For the size inequality at the smaller bipartition class, write its order as a and select a+1 vertices on the other side. Three incidences chosen at each selected midpoint give 2(a+1) binary variables. The degree-2a polynomial over the branch constraints has even sum, whereas its constant assignment contributes one, so a nonempty solution exists. A pair of coincident routes gives a physical square. Otherwise the routed graph has maximum total degree 2(a+1) and minimum degree three, giving order at most floor(2(a+1)/3). This is at most 40 when a≤60. An unbalanced graph of order at most 122 has a≤60. For the balanced proof and the relevant published bounds see `balanced_parity_bounds.md`. The primary sources are [Ducoffe and Dumitru](https://arxiv.org/abs/2609.28594), [García](https://arxiv.org/abs/2609.04686), and [Tranquilli](https://arxiv.org/abs/2608.02675).
