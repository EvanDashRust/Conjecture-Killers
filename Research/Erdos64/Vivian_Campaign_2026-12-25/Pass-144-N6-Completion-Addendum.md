# Pass 144 addendum — The infinite N6 ring control cannot be completed by adding edges on its existing sites

**Restricted exact obstruction, not a general solution.** The explicit 14-vertex N6 module in Pass 144 has designated ring ports 0,1 and four other labelled exterior ports 2,3,4,5, all on distinct physical vertices. Direct simple-path enumeration on its actual graph gives exactly two kinds of residual turn:
```
A = {2,3,4,10,11,12}       for pairs (2,3) and (4,5);
B = {5,6,7,8,9,10,11,12}   for each of the four other pairs.
```
See [N6CompletionObstruction.js](N6CompletionObstruction.js), using the actual [Square22PoleWitness.json](Square22PoleWitness.json). The same menus were checked individually by native exact physical DFS.

Consider any collection of independent copies of this particular N6 module whose ports 0,1 have already been consumed, e.g. by the infinite dyadic-free ring construction of Pass 144. Suppose the only further changes are to add edges between the four remaining exterior stubs per copy to make all vertices cubic. Then:

1. No new edge can join two residual ports of the same copy: if their turn is A there is a path of length3, closing C4; if B there is a path of length7, closing C8.
2. No two new edges can join the same two copies. Each copy uses two distinct residual labels. For A/A choose lengths 4 and 10; A/B choose 2 and 12; B/B choose 7 and 7. Adding the two new connectors gives a physical C16 in every case. The local paths are simple in distinct modules.
3. Therefore the new-edge projection on the independent copies is a simple 4-regular graph. It has a simple cycle of length k>=5: an endpoint of a longest path has all four distinct neighbors on that path; the farthest neighbor closes a cycle of length at least five.

Crossing the chosen projected cycle uses once each of k distinct modules, and one new connector per module. Its exact length menu is the sum of k sets of the following kinds:
```
A+1 = {3,4,5,11,12,13};
B+1 = [6,13] intersect integers.
```
If at least one turn is B, start with its contiguous interval of width7. Every other menu has maximum successive gap at most6, so adding it preserves contiguity and adds its true extreme endpoints. With s type-A and t type-B turns, the length interval is [3s+6t,13(s+t)], whose margin upper−2lower=7s+t>0. Thus it contains a power of two >=4. If all k turns are A, the exact sum is the union of intervals [3k+8j,5k+8j] for j=0,...,k. For k>=4 these intervals overlap or are adjacent, so the sum is the full interval [3k,13k], also containing a power of two. In either case the choices lift independently to a physical simple cycle because the modules on the projected cycle are distinct. No preexisting ring connector is needed for this argument.

**Conclusion:** none of the infinite family of high-only N6 ring controls can be completed to a dyadic-free cubic graph solely by pairing its remaining exterior stubs on its existing vertices, regardless of the ring length or the arrangement of the new edges. More generally no network of these fixed N6 copies with four residual ports each can be completed by edges between those ports alone. This is stronger than testing individual candidate added edges: exact pair scans of rings of length4,8,16 found no allowable edge at all, but length32 already has permissible individual cross edges (relative offsets 6 and 26), and longer rings have many. The 4-regular projection argument disposes of all such edge completions simultaneously.

The obstruction does not cover completions by additional vertices, different module types, changed internal edges or arbitrary degree-preserving surgery. It provides an actual outer structural constraint that explains why this local negative control does not immediately supply a counterexample. The unrestricted Erdős problem remains open.
