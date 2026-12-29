# An unbounded-price finite screen for the abstract model

29 December 2026 UTC. Finite computational result for simple undirected graphs with independent unit or \([l,2l+1]\) slots. Every simple cycle must avoid all powers of two at least four at every choice of prices. The [separate label reduction](abstract_prices.md) gives an explicit finite bound for existence on any fixed topology. The screen here uses residues, without trying that bound.

* No nonempty graph of minimum degree at least two with at most two bivalents admits this model through order **16**.
* Within maximum degree three the same exclusion holds through order **20**.
* Among connected subcubic graphs with exactly three bivalents and everyone else cubic, the only possible topologies through order **17** are the triangle, two graphs of order seven and one of order fifteen. All four work with only bare edges. Their graph6 encodings are in [the receipt](check_abstract_screen.txt). This is a topology conclusion. Their other possible labelings were not classified.

For instance, consider a finite leaf in the bounded all-pairs argument. Give each armed vertex a single chosen external edge to one common apex. If there are at least two such vertices, this is a simple graph of minimum degree two with at most two bivalents, namely its apex and possibly the leaf joint. Its order must exceed 16. The construction uses the actual independent **pair** tests, including all simple paths with two arms. Having only tested some short paths does not suffice.

## Graph generation

If the first assertion failed, take a counterexample of least order, then least size. It is connected. No two vertices of degree at least four are adjacent, since one could delete their edge. The entire graph cannot have minimum degree three, since deleting any edge would give at most two bivalents. No proper nonempty subgraph can have minimum degree three by order or size minimality. Thus the graph is 2-degenerate and has at most \(2n-3\) edges. The lower bound is \(\lceil(3n-2)/2\rceil\). No four-cycle is possible, as a bare square hits four and an active square has signed cost at most two. The orders below four are impossible directly.

The generator is [nauty geng 2.9.3](https://pallini.di.uniroma1.it/) with connectedness, no four-cycle, minimum degree two and this entire edge range. The screen discards graphs with more than two bivalents or adjacent high vertices. These are exactly the preliminary filters for the first rows. The subcubic rows continue at even orders with exactly two bivalents. In a subcubic minimum of order above the initial range, one bivalent is impossible because deleting it leaves exactly two bivalents and everyone else cubic. A cubic minimum was already excluded by deleting one edge. Thus the subcubic extension is exhaustive for the claimed implication. In the three-bivalent calculation the output count is for connected inputs. No high-vertex filtering can discard a subcubic input.

## The relaxation

An active \([1,3]\) may be made bare when testing existence. On each remaining active edge write \(x=l-1\ge1\). A logical cycle with \(k\) slots, \(a\) active, offers the full interval \([k+S,k+2S+2a]\) for \(S=\sum x\). Avoidance implies \(k-2a\ge3\) and the preceding power is \(S+h\) for some
\[
                   \lfloor k/2\rfloor+1+a\le h\le k-1.
\]
The code represents an edge by the bare state or one of 16 possible residues of a positive \(x\). The preliminary table for a nonempty active support retains every sum residue \(-h\bmod16\) from the displayed range and the extra possibilities \(P-h\ge a\) for \(P=2,4,8\). Every true assignment is retained. A bare cycle is tested directly.

For \(k\le8\) at most two edges can be active. Enumerating the possible active positions and compatible residue pairs therefore gives a sound domain restriction on every edge. Iterate until stable or infeasible. Next consider all listed cycles. If the currently forced active positions alone cannot pass the residue test, at least one further position on that cycle must be active. The disjoint branches select the first such edge. This first stage can also reject early on the list of short cycles alone.

For a final check try setting all optional edges bare and use the least positive representative \(1,\ldots,16\) of a selected residue on each forced active edge. Write \(T\) for their sum on a cycle. For a genuine solution either \(S+h<16\) and \(S=T\), or \(S+h\) is divisible by 16 and so is \(T+h\). A necessary condition is therefore that the interval for \(T+h\) contain a power below 16 or a positive multiple of 16. If it fails, branch on a nonsingleton domain in that cycle, splitting the selected value from all alternatives. If none remains, the branch fails. A success in this relaxation would require further verification. In the exclusion runs there were none, and in the three-bivalent run every survivor was independently verified at bare prices by a separate Python DFS.

## Reproduction

Compile [the filter](abstract_screen.cpp) with a C++20 compiler. Run [the driver](check_abstract_screen.py) under Python 3.10 or later with the two executable paths, for example

~~~sh
c++ -std=c++20 -O2 -o abstract_screen abstract_screen.cpp
python -B check_abstract_screen.py --geng geng --screen ./abstract_screen
~~~

Compare with [the receipt](check_abstract_screen.txt). The general order-16 row alone generated over 346 million graph6 inputs. The driver permits individual groups and a smaller order limit. The graph generation reference is [McKay and Piperno, Practical Graph Isomorphism II](https://doi.org/10.1016/j.jsc.2013.09.003). The computation is a finite program check. It gives no all-order proof or upper bound on the number of vertices.
