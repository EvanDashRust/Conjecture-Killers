# Pass 247 addendum — Bounded runs of adjacent triangle tiles

Independent replay of the Dreamer's extension of [Pass 246 §4](Pass-246.md). This is a separate mixed wiring class, not the complete triangle/pentagon coverage theorem. Credit to the Dreamer for the arithmetic regime and first calculation; this addendum checks the bank and constructs an explicit physical cycle visiting adjacent triangles.

Consider a physical module partition as in Pass 246. Allow the graph induced in the loopless quotient by its triangle modules to have connected components of order at most **r**, for r=2 or3 (parallel edges allowed). Other modules are taken from the six-port length-menu bank. On a vertex-simple quotient circuit with t triangle visits and k nontriangle visits and k>0, the triangle runs have order at most r, hence t<=rk. A wholly triangular circuit must have 2<=t<=r and its physical interval [2t,3t] contains 4 or8. Thus it suffices to handle the mixed circuits.

Require each permitted nontriangle turn menu A to have augmented slack max A-2 min A>=r. The actual bank has maximum gap eight. For t>=7, the triangle sum [2t,3t] has enough width to absorb all remaining menus by the interval lemma; final slack at least rk-t>=0 ensures a dyadic. For t=0,...,6 seed from the triangle interval and extend sorted multisets of eligible nontriangle menus. Prune when a sum contains an integer interval of width at least seven and upper endpoint at least twice its lower. All future extensions remain certified. On unseeded multisets with t<=rk and t+k>=2 test the actual sumset; all counts below are complete hereditary closures, not depth caps.

For r=2 there are 142 eligible types. Unseeded counts by t from k=1 until closure:
* t=0: 92,178,37,7,1,0
* t=1: 65,77,10,1,0
* t=2: 40,77,1,0
* t=3: 37,52,0
* t=4: 33,14,0
* t=5: 32,29,0
* t=6: 34,84,0.

Precisely three eligible sums miss a dyadic, all t=1: singleton [3,4,8,9,11,12], two copies of [2,5,6], and two copies of [4,5,11,12,13,14]. Remove those three types. Each exception contains copies of just one nontriangle type, so all three exclusions are necessary for this particular universal arithmetic assertion. Rebuild the local groups using connected components of the newly forbidden-pair graph, so different classes always have a permitted augmented menu. By the local-colour theorem of Pass 245, quotient 3-edge-connectivity with groups of size at most two (triangles singleton classes) forces a compatible simple quotient circuit. This covers **14 cubic and 72 higher-degree full six-port templates**. With 2-vertex-connectivity and at least two groups per nontriangle module, **22 cubic and 113 higher-degree templates** qualify. Unlike Pass 246, adjacent triangle pairs are permitted.

For r=3, the complete independent replay admits 135 eligible types initially and finds the short exceptions t=1 with [3,4,8,9,11,12] alone or two [4,5,11,12,13,14], and t=3,k=1 menus for which [6,9]+A misses a dyadic. Delete all 16 menu types in the receipt. Cap-two counts become 10 cubic, 54 higher-degree, and the at-least-two-class counts 22 cubic, 105 higher-degree. Three adjacent triangle modules in a run are allowed. The stronger slack requirement naturally trades off template counts.

[Source](AdjacentTriangles247.js) independently recomputes the two-port menus by direct physical DFS on the same exact fragment bank, reruns both finite arithmetic closures and grouping counts, and constructs an explicit quotient with two adjacent triangle modules and four six-port modules. Its simple quotient circuit 0,1,4,2 visits both adjacent triangles and two six-port modules, realizes the augmented prices (2,2,7,5), and gives a single physical 16-cycle, with every edge and vertex-distinctness checked. [Receipt](AdjacentTriangles247Results.json).

These conditions do not establish module supply in an unrestricted least counterexample; no unrestricted proof or Lean certification is claimed.
