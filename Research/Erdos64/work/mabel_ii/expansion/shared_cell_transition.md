# Shortening across shared labels and changing actual contact sites

2 January 2027 UTC. This extends [the circuit transition argument](port_transition.md) to an incidence graph of disjoint open regions and connected sets of shared labels. The selected passage in an open region can **change its two actual end sites**. To obtain one physical interval, vary a nonconsecutive list of passages, include both neighboring connectors in each varying price, and use one genuine minimum over the whole circuit as the baseline. All the other passages can be held at that same initial choice.

## 1. Setup and finite price data

Take a connected simple dyadic-free X of order \(n\le2N\), with the numerical comparison strict below N. Require bisection and full short span at \(n^{o(1)}\) scales in X. Use a partition into connected induced sets of two types, \(U_i\) and \(B_j\), with no edges between two sets of the same type. Use the **simple** bipartite graph F of adjacencies. The \(B_j\) act as connected sets of labels. In the direct incidence case they are single sites. We require each \(B_j\) to have at most \(n^{o(1)}\) inside sites adjacent to the exterior.

For every turn \(B_v,U_i,B_w\) on a simple circuit of F, use all proper passages through \(U_i\) from an actual neighbor in \(B_v\) to an actual neighbor in \(B_w\). They have nonempty open part entirely in \(U_i\), with the two crossing edges counted. Write \(A_i(v,w)\) for their lengths and \(d_i,p_i\) for the extrema at the turn. Use these two conditions:

1. At a **single actual pair of end sites** there are two prices differing by one. The pair may depend on the turn.
2. Uniformly, \(|A_i(v,w)|-1\ge p_i n^{-o(1)}\).

Every present use has distinct v and w. The small number of actual inside sites of a \(B_j\) is independent of their degrees. No bound on the number of times a site belongs to other regions' label lists is imposed.

Here are sufficient physical hypotheses for 1 and 2. Let \(Y_i\) be **all** exterior labels of \(U_i\) and \(Z_i=Y_i-(B_v\cup B_w)\). Let \(z_i\) be the original X-low count in \(U_i\). Suppose

* every site of \(U_i\) lies on some proper passage between different members of \(Y_i-Z_i\),
* \(|U_i|>C_*(1+|Y_i|+z_i)\) at the fixed threshold of [the private network lemma](finite_private.md#1-local-lemma),
* \(z_i+(1+|Z_i|)\ln(2n)=o(p_i)\) whenever \(p_i\) is polynomial in n at any fixed positive exponent.

For the first requirement, 2-connectivity of \(U_i\) and a choice of distinct feet in it suffice. In general identify the two classes of \(Y_i-Z_i\) separately and add a marker edge between their two names. This test on \(U_i\) and the two names is 2-connected, since every surviving component after deleting one ordinary site still reaches at least one class, and the open set is connected before deletion. Thus each ordinary site is on a proper **transverse** passage by taking a cycle through the marker and that site, then restoring the actual incidences. For condition 1 apply the private lemma with the true \(Y_i\) and original lows marked as in [the unit test](shared_cell_compact.md#2-a-unit-on-the-same-actual-pair). The bounded network obtained is visited by such a transverse passage and its changed options retain both actual labels. Condition 2 follows from [the simultaneous proper count](shared_cell_count_global.md#1-strengthened-count-and-transverse-version). At subpower \(p_i\), condition 1 already gives the needed density. Equivalently a failure of uniformity in 2 would give a sequence with a fixed power gap in cardinality and hence a polynomial maximum.

## 2. Baselines and the conclusion

Suppose \(1\le A\le n^{O(1)}\). We require the following baseline bounds on every simple circuit C of F of length l, with the sums over its \(U_i\) turns.

\[
             \sum_{i\in C}d_i\le(l+A)n^{o(1)},\qquad
                           \max_{i\in C}d_i\le A n^{o(1)} .     \tag{1}
\]
Then
\[
              \boxed{\text{every simple circuit of F has length }
                                        \le A n^{o(1)}.}        \tag{2}
\]
In particular if every \(U_i\) is adjacent to just two label sets, (1) holds with \(A=1\). Indeed on any occurrence on a circuit there is a true exterior connection between the two sets. Each is internally connected. A short generator with odd parity on the incidences into one of the sets gives a transverse passage of cost at most the generator bound s. Such a generator exists by closing a crossing with the rest of the circuit and using the full short span. There are **no other labels** at that opening. With additional labels one may use any estimate giving (1), including [the shared distance bound](radial_shared_prices.md#1-settings-and-joint-bound) on the relevant components of each circuit, with its actual loss charge and superseding its notation A. A sparse set of label names alone need not give (1) at every pair.

Fix a simple C. Between any two required end sites inside a label set \(B_j\) of C, use a shortest internal connection, trivial when the two sites coincide. Each such price is at most \(D_0=n^{o(1)}\) by [the port distance estimate](cell_turns.md#1-the-interior-distance-at-actual-ports). Indeed the two ends are connected outside \(B_j\) along the rest of the circuit, using the two neighboring chosen passages and arbitrary proper choices and connections elsewhere. For two label sets and two regions this gives a genuine cycle as well, since the two different open parts are nonempty and disjoint.

Each assignment of passages gives one simple physical cycle, with one connector per label set. Let \(B(C)\) be the least total price over these choices. In particular
\[
                 l\le B(C)\le \sum_{i\in C}d_i+l D_0.
\]
At a minimizing assignment every selected passage costs at most \(d_i+2D_0\), by changing just it and its two connectors. The minimizing actual labels have not been fixed between circuits.

## 3. An interval near the actual minimum

Fix \(\epsilon>0\), and let \(l\ge A n^\epsilon\). Of the \(l/2\) open regions on C choose at least \(l/6\) with no two consecutive in their cyclic order. Keep every other passage fixed at the minimizing assignment. For each chosen i, form the menu \(M_i\) of its passage **including both** connectors into the neighboring fixed passages. Both connectors can depend on the chosen price and endpoint labels. The resulting menus are independent because their connector sets are disjoint. The untouched connectors stay at their original prices. The sum of the minima in \(M_i\), with all fixed costs added, equals \(B(C)\), by the initial minimization.

Each \(M_i\) still contains a unit pair by condition 1. Its count is at least \(|A_i(v,w)|/(1+2D_0)\), since one adjusted price can come from at most \(1+2D_0\) integer unadjusted prices. Its maximum \(m_i\) is at most \(p_i+2D_0\). Thus \(|M_i|-1\ge c m_i\) at a common \(0<c\le1/2\) with \(1/c=n^{o(1)}\), including small lists. No comparable density is claimed at one preassigned pair of individual labels.

Use bands of ratio \(1+c/2\) and the [finite overlap lemma](price_overlap.md#1-equalizing-the-short-windows-of-unequal-menus) with \(\theta=n^{-\epsilon/4}\) as in [the count on fixed pairs](shared_cell_count.md#7-an-overlap-charge-without-any-metric-hypothesis). Indeed every largest gap is at most \((1-c)m_i\), at most the smallest maximum in its band. The number of bands is \(n^{o(1)}\). At most \(n^{\epsilon/4+o(1)}=o(l)\) occurrences are in bands smaller than the threshold \(O(c^{-2}/\theta)\). Keep them at their minima.

Let P be the sum of the retained maxima. The retained integer intervals are nonempty since \(m_i-\min M_i\ge c m_i\) and \(\theta=o(c)\). In fact each band gives width at least half the sum of the individual widths less two by rounding, and those individual widths are at least one. The total interval I on the actual cycle, with all remaining costs included, satisfies
\[
 \begin{split}
        B(C)&\le\min I\le B(C)+\theta P+n^{o(1)},\\
        \max I&\ge (1-\theta)P-n^{o(1)},\qquad
                          \max I-\min I\ge l/20 .
 \end{split}
\]
Dyadic exclusion gives \((1-3\theta)P\le 2 B(C)+n^{o(1)}\). Thus \(P\le l n^{o(1)}\) by (1), proving \(\min I=B(C)+o(l)\). Each individual target uses just one placement of the two contacts of every varied region.

## 4. Baseline edits

Take a shorter simple circuit \(C'\) with
\[
           u=|E(C)-E(C')|,\quad v=|E(C')-E(C)|.
\]
Then
\[
                     |B(C)-B(C')|\le (u+vA)n^{o(1)}.            \tag{3}
\]
To check this first compare the sums of the d terms. Decompose the symmetric difference into simple circuits, at most \(v+1\) in number, since all but at most one use a new edge. Here \(v\ge1\). At a cell where just the two old incidences remain in the difference, with no new one, the old turn occurs in its own right in one such circuit. Thus the sum of the minima on these disappearing turns is at most \((u+vA)n^{o(1)}\) by the first part of (1), since the summed lengths of those circuits are \(u+v\). Every other changed turn lies at an endpoint of a new edge, so their old and new minima together cost \(vA n^{o(1)}\) by the second part of (1).

For \(B(C')\) use the minimizing choices on C at every unchanged turn, reversing orientation as needed. At changed or new turns take their true minima. Only \(O(u+v)\) connector costs need be reconsidered, since even a changed passage with both neighbors retained has just two such costs. The same transfer back from the minimum on \(C'\) to C uses the priced disappearing turns just estimated. This proves (3). The use of an even subgraph in this argument is only to charge prices. All intervals in §3 are on a single lift at a time.

Now F has bisection at subpower cost by the [projection lemma](shared_power_cut.md#1-a-projection-lemma), since the whole connected partition was used. At any length \(l\ge A n^\epsilon\), [asymmetric shortening](port_asymmetric.md#1-statement) with \(\delta=\epsilon/20\) gives \(u\le l n^{-\delta}\), \(v\le n^{5\delta}\). Thus (3) costs \(o(l)\) and the circuits have comparable lengths. Their intervals from §3 overlap while both are above the threshold. The last circuit above it has length at most \(2A n^\epsilon\), hence has interval beginning below \(A n^{\epsilon+o(1)}\). If the starting length exceeded \(A n^{2\epsilon}\) their union would contain a power of two, on one of the actual lifts. This contradiction proves (2) by taking arbitrarily small fixed \(\epsilon\).

## 5. A useful relaxation at fixed feet

For a direct incidence test with \(B_j\) singletons one can instead choose **one actual foot in each open region per incident label**, and only allow this incidence. Assume distinct feet at the two labels for every turn used. Under the same uniform count and unit hypotheses for these restricted passages, it suffices to have the **first** part of (1). Indeed the minima with their two end edges removed are a metric on the chosen feet. At an old and new cycle incident at the same U the change of this metric cost is paid by the pairings in the symmetric-difference decomposition.

* With exactly one common incidence, use \(|d(a,b)-d(a,c)|\le d(b,c)\) in the intrinsic metric.
* With four different incidences, if the two old and new pairs are kept separately, charge their sum. Otherwise use \(|d(a,b)-d(c,d)|\le d(a,c)+d(b,d)\), exchanging c,d if needed.
* With a visit on only one circuit, the same pair occurs in the difference.

All crossing-edge costs can be restored by charging one per changed edge. This proves (3) directly for the sums of the fixed-foot minima, using only the aggregate bound on the difference circuits. The metric statement need not hold for minimum distances between **sets** of possible feet.

When U is 2-connected, sufficiently large compared to the number of true labels and original lows, with both counts subpower, the unit and count hypotheses hold at any chosen different feet. For the unit mark the feet too, apply the physical private input on U with its true labels and use a path in U between those feet through a selected ordinary site. For counting add two pendant sites at the chosen feet as active labels and take all true labels as Z in the [unrestricted tally](shared_cell_count_global.md#1-strengthened-count-and-transverse-version). This purely combinatorial test adds two to the price and creates no cycle. It requires no physical order test on that enlargement. If original low counts in U are subpower, a maximum not polynomial again needs only the unit. Every word counted in this application is a path inside U with the actual two end incidences restored.

At subpower \(A\) and a subpower maximum number of distinct actual neighboring labels per open region, (2) gives the same subpower separator as in [the incidence proof](shared_cell_portals.md#4-a-physical-separator). In the general bag version include all inside boundary sites of each named \(B_j\) instead of one name, assigning the bag's weight to its own vertex of F. When a named \(U_i\) is separated, delete its actual exterior contacts. The surviving exception components are confined to one \(U_i\) or one \(B_j\). No vertex is charged repeatedly for occurrences in different label lists.

[Finite tests](shared_cell_transition_check.py) and [receipt](shared_cell_transition_check.txt) cover the moving endpoints, independent connector choices and the metric shortcut inequalities.
