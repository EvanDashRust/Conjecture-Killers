# A sharp bound for power-of-two cycles in graphs of pathwidth at most five

Conjecture Killers project · Research draft · 20 December 2026 · Revised 21 December 2026

The main theorem applies to nonempty finite simple graphs of minimum degree at least three. The local theorem concerns any ordered list of vertices of degree at least three whose prefixes each have at most five external neighbors. The proof of the upper bound uses the explicit-graph certificate. No GitHub access or third-party modules are needed to check it.

Devine's [treewidth-five preprint](https://doi.org/10.5281/zenodo.25435344) gives a bound of 32 for a broader class. For pathwidth at most five we obtain the sharp bound 16 and a local forcing threshold of 31. The revision adds this comparison. The proof and certificate are unchanged.

## Downloads

- [Five-page paper (PDF)](Erdos64_Pathwidth5.pdf)
- [Complete reproducibility package (ZIP)](Erdos64_Pathwidth5_Source.zip)

The ZIP includes the binary proof certificate and the same source files. Extract it before running the verification commands or checking SHA256SUMS.

## Check the proof

Extract the ZIP first. From the extracted directory use Python 3.10 or newer. A nonzero exit or an interrupted run is a failed verification. All proof checks remain active under python3 -O.

```sh
python3 verify.py > replay.txt
diff -u frontier.txt replay.txt
python3 prefixes.py
python3 witness.py
python3 check_layout.py
```

The first command writes the layer counts to standard output and the final success message to standard error. The expected message is

> Verified 11655315 extensions using 1895765 explicit cycles and 238626 permutations.

The Python check took about 17 seconds in the drafting environment using Python 3.12.16. The exact time depends on the machine. The last nonempty layer has four states. All 584 possible extensions from those states are eliminated. The next layer must be empty. The other scripts check the three sharp local examples in prefixes.json, the 42-vertex graph and its path decomposition, then the figure edges, order, cycle and aggregate counts in the LaTeX source. The example scripts can be run independently of verify.py. Each graph in prefixes.json uses labels starting at zero. Process the initial segment in numerical order, leaving the last three, four or five vertices outside it.

## Certificate specification

Read proof.bin sequentially. All numbers are unsigned single bytes. There are no headers, separators or padding. The verifier determines all record lengths. The only graph stored initially is the empty graph with empty boundary.

1. For each depth from 0 through 30, process the set of pairs (b, rows) in lexicographic order. Here b is the number of boundary vertices. Each row is an integer with bit j set if and only if the row vertex has neighbor j. The boundary is numbered 0 through b−1. Write n for the current order.
2. Choose x from 0 through b−1 and then n. The latter is a new vertex. Set R equal to the old boundary less x. For each increasing bit mask on the first b positions excluding x, let S be the selected vertices. Use each increasing integer k from max(0, 3−deg(x)−|S|) through 5−|R|, inclusive. The fresh x has degree zero. Create k new leaves after the old vertices and any fresh x. Join x to S and to those leaves. The new boundary consists of R and the leaves.
3. Keep a list of blocking sets for this parent and x only. If some recorded set is contained in S, discard the extension without reading a byte. The previously checked cycle still exists, since it does not use any new leaf. Otherwise read a tag.
4. Tags 4, 8 and 16 are followed by that many distinct vertex indices in cyclic order, starting with x. Check all edges including the closing edge. Add to the list the subset of the two cycle neighbors of x that required new edges. Discard the extension.
5. Tag 0 is followed by a permutation of all vertex indices of the extension in the new order. Its first |R|+k entries must be exactly the new boundary. Fail if that size is below three. Reconstruct the whole adjacency matrix in this order and add the pair (new boundary size, new rows) to the next set. Equality of full pairs is the only merging criterion. No other tags are valid.
6. Require the layer after depth 30 to be empty, require the claimed final depths at each boundary size, and check end of file. The terminal depths and totals are conclusions to test, never caps for pruning branches.

The generator searches for cycles and chooses efficient labels. Its correctness is unnecessary for soundness of an accepted certificate. A missed cycle would leave an extra state for the verifier to expand. Failure to detect an isomorphism could increase the size of a layer. Neither can remove a valid branch. The Python checker and the mathematical reduction in the paper still require scrutiny. This is a computational proof, with no claim of kernel verification.

## Regenerate the certificate

Use a C++20 compiler. Run the generator in a separate empty directory, as it writes proof.bin in its working directory. The commands below assume the starting directory contains this README.

```sh
mkdir regen
g++ -O3 -std=c++20 generate.cpp -o regen/generate
(cd regen && ./generate > generated.txt)
cmp proof.bin regen/proof.bin
diff -u frontier.txt regen/generated.txt
```

The generator refines the initial boundary and interior color classes by neighbor counts. It individualizes tied vertices recursively. A leaf gives a relabelled adjacency matrix and a permutation. Lexicographic comparison picks a representative. No digest is used to merge states. The largest possible attempted graph in this run has 31 processed vertices and at most five boundary vertices.

## Independent comparison

The original project code uses a different representation. It records degrees capped at three and the possible total lengths below 16 of disjoint path families, grouped by endpoint matching and occupied internal boundary vertices. This supplementary comparison does not enter the certificate argument.

```sh
g++ -std=c++20 -O3 crosscheck/width_dp.cpp -o crosscheck/dp
./crosscheck/dp 5 16 0 > dp.txt
diff -u crosscheck/expected.txt dp.txt
```

This run closes with 70,798 states and 235,018 transitions. The three boundary maxima are again 15, 23 and 30. Counts of states and moves differ because the representation and introduction rules differ. The explicit enumeration stores 76,021 nonempty keys and the initial empty key.

## Sources and integrity

The PDF is included with Erdos64_Pathwidth5.tex and half.tex. Run pdflatex twice on Erdos64_Pathwidth5.tex with a standard TeX Live installation. Use sha256sum -c SHA256SUMS to check the distributed files on systems with GNU coreutils.

The original dynamic program and the 42-vertex graph come from EvanDashRust/Conjecture-Killers, commit c777f0696de3a74cf68abf2c30322f4db5f01f59, directory Research/Erdos64/work/astra63 (width_dp.cpp, width_dp.md, partial3_sharp_42.json). This package contains the code and graph data needed for all the above checks. No access to the research repository is assumed. The explicit-graph enumeration and its byte-certificate verifier were written for this draft.
