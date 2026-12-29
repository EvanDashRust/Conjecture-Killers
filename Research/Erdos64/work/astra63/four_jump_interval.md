# Four short jumps concentrate a whole interval at boundedly many exact sites

29 December 2026 UTC. The finite order argument uses only a gap below a simple terminal path. The degree consequence uses [gap isolation](gap_isolation.md).

Take a simple path P of length m with fixed ends in any finite graph. Its sites have coordinates \(0,\ldots,m\). Suppose no simple path between those ends has length strictly between \(m-g\) and m, with \(g\ge\eta m\) and \(0<\eta\le1\). A shortcut is a path joining two sites of P, internally off P and shorter than its P span. Its span is at least g plus its own length. Set
\[
                  k=\lceil100/\eta\rceil,\quad
                  \rho=1/(1000k^2),\qquad h=\rho m/20.
\]

**Finite statement.** There is a closed interval J of real P coordinates of length \(m/(10k^2)\) and a set H of at most k actual P sites outside J such that every shortcut of length at most h with a tip in J has its other tip in H. Moreover
\[
                    d_{G-H}(v,w)\ge\min\{|v-w|,h\}
                          \quad(v\in J,\ w\in P-H).
\]
The sites in H are exact, with no allowance of a neighborhood.

## Two jumps in a target bin

Use k equal bins in order, left closed, right open except at m, indexed \(0,\ldots,k-1\). In source bin i take its closed central half \(W_i\). Among shortcuts of price at most h starting in \(W_i\), choose a maximal family with distinct targets and starts mutually at least \(\rho m\) apart.

In one or two consecutive source windows any two chosen shortcuts have disjoint interiors. Otherwise joining the starts up to a first interior meeting gives a proper ear of length at most \(2h\). Their starts are at least \(\rho m\) apart, including across windows, and less than \(2m/k\) apart. The positive saving would be below g. Also no target lies in either of the two source bins by the minimum span.

Suppose every window has at least \(k+1\) chosen shortcuts. In each take two targeting the same bin. Their targets strictly decrease in order of their starts. Otherwise the four distinct tips interlace. Taking the two shortcuts and the reversed P segment between the inner tips gives a simple path saving the sum of the two within-bin separations minus the two ear prices. This is positive by start separation and below g by bin widths. Strict target order uses **distinct actual targets**.

## Three possible orders for four jumps

For source i lift its chosen target bin index to \(t_i\), adding k if that bin is earlier than i. Suppose these numbers strictly increase at two consecutive windows. Name the selected starts \(x_1<x_2<y_1<y_2\) and their two target pairs \(a_1<a_2\), \(b_1<b_2\) in increasing physical order. The jumps are
\[
         x_1a_2,\quad x_2a_1,\quad y_1b_2,\quad y_2b_1.
\]
Their interiors are mutually disjoint as above. The strict increase uses two different target bins. The only possibilities for the eight-tip order and the order on the new path are as follows.

| P order of pairs | Rerouted order between unchanged ends |
|---|---|
| X Y A B | \(x_1,a_2,b_1,y_2,a_1,x_2,y_1,b_2\) |
| A B X Y | \(a_1,x_2,y_1,b_2,x_1,a_2,b_1,y_2\) |
| B X Y A | \(b_1,y_2,a_1,x_2,y_1,b_2,x_1,a_2\) |

In every row keep the old prefix and suffix and all three P sections between successive pairs. The new simple route uses the four jumps and omits just the four short P intervals inside the pairs. Its saving lies between \(2\rho m-4h>0\) and \(4m/k<g\), impossible. Therefore \(t_i\) is nonincreasing, contradicting \(t_0<k\le t_{k-1}\).

In some \(W_i\) the maximal family consequently has at most k members. Let H be their targets. Remove the closed intervals of radius \(\rho m\) about their starts from \(W_i\). At least \(m/(2k)-2k\rho m\) total real length remains in at most \(k+1\) intervals. One of these contains a closed interval of length \(m/(10k^2)+2h\). Any additional shortcut of price at most h starting there must end in H by maximality. Trim h from each end to get J. For a path in \(G-H\) of length below h from J to another P site, split at successive P contacts. No portion can cost less than its span while its start is in the original untrimmed interval. A first exit would already cost at least h. Summing the span bounds proves the distance assertion.

## A necessary large degree

Assume now the hypotheses of [gap isolation](gap_isolation.md#statement): simple 2-connected dyadic-free G of order at most N, with \(p\to\infty\) its maximum terminal price, \(o(p)\) bivalents and P of price m immediately above a gap \(g\ge\eta p\) in the actual spectrum. Thus \(m=\Theta(p)\), and \(c(G)\le2p\). In this setting
\[
                             \max_{y\in H}\deg_G(y)=\Omega_\eta(p).
\]
In particular such gaps are impossible when the degrees on P are uniformly \(o(p)\).

Indeed suppose that maximum is \(o(p)\) along a subsequence. Choose \(k+1\) subintervals of J of lengths and mutual separations \(\Omega_\eta(p)\). Each has a shortcut of price \(o(p)\) by [gap isolation](gap_isolation.md#3-no-isolated-interval-on-the-original-path). Thus two starts x,z in different subintervals reach the same \(y\in H\). Their arms meet only at y, since an interior meeting would give a short proper ear between x and z with positive saving below g. Together with the P segment between them they form a simple cycle C of length \(\Omega_\eta(p)\).

Keep \(G-H\) and restore y with only the two arm incidences. This deletes \(o(p)\) edges from G if the rest of H is kept isolated. Take the 2-connected block B containing C. It has \(o(p)\) bivalents by [the block estimate after deletion](short_generators.md): a bivalent full in the remaining graph has a component hanging from it with a separate deficient site by the one-defect comparison.

For v in the middle half of the P segment of C, a B path of length below \(\epsilon p\) cannot reach either arm, including x and z, when the positive constant \(\epsilon\) is sufficiently small. At the first hit append the arm portion back to x or z. That would give a walk in \(G-H\) of cost \(\epsilon p+o(p)<h\), contradicting the distance bound since x,z have linear separation. A first hit cannot be at y, which has just the two arm incidences. For any w on C a path of cost below \(\epsilon p\) to it therefore stays in \(G-H\), ends on P and costs at least \(|v-w|\). Thus on an arc of length \(\Omega_\eta(p)\),
\[
                       d_B(v,w)\ge\min\{d_C(v,w),\epsilon p\}
                                   \qquad(w\in C).
\]
As \(c(B)\le2p\), this contradicts [the one-sided stretch conclusion](gap_isolation.md#4-a-one-sided-stretch-consequence).

This last deduction does not assume that arbitrary vertex deletions preserve full stars. If a member of H has degree of order p, the sparse-edge estimate is unavailable.

The [wiring controls](check_four_jump_interval.py) and [receipt](check_four_jump_interval.txt) independently trace all six cyclic placements, check the signed length change, and compare the bin lift against the three listed orders. They do not verify the asymptotic inputs.
