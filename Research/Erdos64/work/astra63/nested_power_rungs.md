# Nested power-length returns and the exact obstruction to replacing them

Let \(p=2^k\ge4\), \(d=p-1\), and \(t=p/2\). Start from the unit path
with sites \(0,\ldots,d\). For every \(0\le i<t\), add a fresh path of
length \(p\) between \(i\) and \(d-i\). The added paths have disjoint
interiors and distinct tips. The extra path at the two central sites
is distinct from the original unit edge. The resulting graph is
finite, simple, and 2-connected. The original sites \(0,d\) have
degree two, its other original sites have degree three, and all
\(t(p-1)\) new sites have degree two.

There are \(t\) pairwise disjoint external returns of the *same power
price*, serving every original site, and the original path is a
geodesic. Nevertheless the longest simple terminal path has exactly
\(2d\) edges and there is no simple dyadic cycle.

## All physical cycles and terminal paths

More generally replace the extra path at index \(i\) by any private
two-pole between those sites with set \(S_i\) of simple passage lengths,
all at least two. Apart from cycles internal to a single two-pole,
the complete set of possible simple cycle lengths is
\[
  \bigcup_{i<t}\bigl(S_i+d-2i\bigr)
  \ \cup\
  \bigcup_{i<j<t}\bigl(S_i+S_j+2(j-i)\bigr).
\]
The full simple terminal path spectrum is
\[
                  \{d\}\ \cup\ \bigcup_{i<t}(2i+S_i).
\]

For verification view the two halves of the original path as rails,
with column \(i\) consisting of sites \(i,d-i\). Treat the central
unit edge as a further rung at column \(t-1\). Any simple cycle
visiting different columns has to use both rail edges of every cut
between its least and greatest columns. In each strictly intermediate
column both rail incidences are saturated at both vertices, and no
rung can be used there. At each extreme column exactly one physical
rung passage must join its two vertices. A cycle confined to a single
column either stays within a private piece or uses the central edge
and its parallel passage. A terminal path is read by adding an
auxiliary outside rung at column zero and applying the same reasoning
to cycles that use that auxiliary edge. Conversely all the listed
choices use disjoint interiors and form simple cycles or simple paths.

With \(S_i=\{p\}\), the first kind of cycle has length strictly between
\(p\) and \(2p\); the second strictly between \(2p\) and \(3p\).
The longest terminal path has length \(p+2(t-1)=2d\) and the shortest
has length \(d\).

## Varying the menus cannot retain the control under ordinary comparisons

Assume the same original spine is geodesic, the longest terminal
length is at most \(2d\), and none of the listed cycles is dyadic.
Assume each \(S_i\) contains at least one power of two, including two.
Then:

1. Every \(S_i\) contains \(p\) and no other power of two.
2. No \(S_{t-1}\) can contain two consecutive integers.

Indeed geodesicity and the terminal spectrum give
\[
       p-1-2i\le \min S_i,\qquad \max S_i\le 2p-2-2i<2p .
\]
At \(j\le p/4-1\), the lower bound exceeds \(p/2\), forcing \(p\) in
the menu. If some \(S_i\) contained a power \(q\le p/2\), take
\(j=i-(p-q)/2\). The lower bound on \(q\), its evenness and the
integrality of \(i\) give \(j\ge0\); also
\(j\le q/2-1\le p/4-1\). Thus \(j<i\) is one of the forced outer
columns, and its \(p\) with this \(q\) gives a simple cycle of length
\(p+q+2(i-j)=2p\). This proves item 1 without any common-price
assumption.

At the central column every price is at most \(p\). If an even
\(\ell\in[2,p-2]\) occurred there, choose \(j=\ell/2-1\). Its power
passage would close a cycle of length
\(p+\ell+2(t-1-j)=2p\). A price \(p-1\) would close \(p\) with the
central unit edge. The remaining candidates consist of \(p\) and
some odd integers at most \(p-3\), so no consecutive pair exists.

For an ordinary cubic replacement take a connected dyadic-free graph
\(W_i\) with two distinct terminals of degree at least two and every
other degree at least three, using one compulsory join from each
terminal to its respective spine tip. Assume its internal terminal
sites have degree two or higher, so after the joins all sites
of \(W_i\) have degree at least three. Folding the two spine tips
to one new bivalent \(z\) retains those degrees; a dyadic introduced
at \(z\) is exactly a power-length (at least four) passage in \(S_i\).
Assume the folded graph has order smaller than the
[one-defect minimum](terminal_comparison.md), so such a dyadic is
forced. Under the same order bound the [unit-passage theorem](unit_passage.md)
gives two consecutive lengths in \(W_i\), and the two joins preserve
their difference. Thus these genuine modules cannot all replace the
degree-two rungs while retaining the three conditions. The power
argument also works for a component with a shared interior neighbor
of its two feet, by using its actual two-edge passage.

There is a separate strict-detour certificate: in this configuration
the external module at column zero alone joins the original terminals.
Its minimum is at least \(d\), and the [three-edge margin](full_third.md)
on its ordinary interior graph gives its maximum at least twice its
minimum plus one after restoring the two compulsory joins. This
already violates \(b\le2d\). More generally, in a completely served
noncrossing matching of inaccessible ordinary two-foot components on
a cubic geodesic, the maximal matched intervals are disjoint and
cover all sites. Each can gain at least its span plus one by a longest
private passage under the same comparison hypotheses. With \(r\)
maximal intervals there are exactly \(r-1\) intervening unit edges,
so the resulting simple terminal path has length at least \(2d+1\).
Interlacing footprints, additional external feet, or unlicensed
comparisons lie outside this deduction.

## Replay

[The independent checker](nested_power_rungs.py) constructs the full
edge adjacency at \(p=4,8,16\), checks degrees, computes the distance
by breadth-first search, enumerates simple terminal paths, and
enumerates every simple cycle by its smallest physical vertex. It
compares the resulting multisets to the formulas. A separate
constraint propagation applies only the two-rung formula to available
power prices through \(p=256\), then checks the central residual prices
against every dyadic. Run \`python nested_power_rungs.py\` in this
directory. [Recorded output](nested_power_rungs.txt)

The all-orders arguments are written; the replay is a finite check.
No Lean theorem is claimed for these statements. The unsubstituted
family fails the original minimum-degree condition at all new sites.
