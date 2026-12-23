# Simultaneous factorization of two connector turns

Use the step comparison (B) of pole_transport.md, including its disjoint-step and active comparisons. All graphs are finite simple and dyadic-free, of order below the one-defect minimum N. A full pole is connected with distinct bivalent terminals and all other sites of degree at least three. Its gauge is its set of terminal prices translated by one. The zero gauge \(\{0\}\) is allowed.

Let S be a 2-connected side in binary_stationary.md, with side terminal s of degree two, two distinct sockets x,y other than s, and all sites except these three of degree at least three. Degrees at x,y are at least two with **no upper bound**. Write \(d_i,P_i\) for minimum and maximum s-to-i prices, \(w_i=P_i-2d_i\) for \(i=x,y\), and
\[
                     W=1+\max(w_x,w_y).
\]
Both charges are nonnegative by spare_detour.md.

For **each prescribed socket** i there is a gauge \(K_i\) and an integer \(0\le c_i=O(W)\) such that \(c_i+K_i\) consists of actual s-to-i prices. One full pole suffices in each nonempty gauge. Its order is at most \(|S|\), with no degree cap. The constants are absolute. These are separate realizations, not a disjointness assertion between the two turns.

In particular if W is bounded and either turn has unbounded maximum in a sequence, ordinary full poles exist with unbounded distance and bounded additive excess. Indeed when \(K_i=1+\mathcal L(F)\) for a full pole F, we have
\[
   d_F\ge d_i-c_i-1,\qquad b_F\le P_i-c_i-1,\qquad
   b_F-2d_F\le w_i+c_i+1.
\]
An empty gauge already gives \(d_i\le c_i\). Thus **in the absence of such ordinary sequences**, bounded W forces bounded widths. The last proviso is needed for this deduction.

## The common terminal and the two prices

Introduce a formal t with just the edges tx,ty. The augmented graph is 2-connected and its deletion of s,t is connected. Give the terminal edge at i an additive weight \(\lambda_i=\max(d_x,d_y)-d_i\) in minima, and \(2\lambda_i\) in maxima. Thus
\[
               d=\max(d_x,d_y)+1,\qquad b-2d=\max w_i-1.
\]
Possible dyadics using t are immaterial. In the arm pruning of core_detour.md both ends have exactly two marks. The two right arms stay single edges to their **actual** sockets. Indeed any discarded branch missing all surviving left marks would be attached at only one site even in S, contrary to 2-connectivity. A pruned physical left arm has just one incidence at s. Every nonbare private arm and rail in the argument below therefore has physical interior of ordinary degrees and 2-connected completion, hence surplus at least two by full_third.md and the block count. For the right arms the weighted minimum \(1+\lambda_i\) and maximum \(1+2\lambda_i\) have surplus zero. A bare physical edge also has zero surplus.

Use \(a_i,b_j\) for the two sides' arm minima and \(\sigma_i,\tau_j\) for the surpluses. Every core path of length h from a left to a right mark satisfies
\[
    z_{ij}\le h\le 2z_{ij}+W-\sigma_i-\tau_j,\qquad
                       z_{ij}=d-a_i-b_j.                     \tag{1}
\]
This follows by the two arm extensions and uses no comparison on a graph containing the artificial terminal.

With two common marks use the corresponding two left arms alone. With just one common mark v, let i,j be the other left and right marks. Put \(p=z_{iv},q=z_{vj},m=z_{ij}\), so \(m=p+q+\epsilon,\ \epsilon=-z_{vv}\ge0,\ 2\epsilon\le W\). There are v,i,j and v,j,i routes in the indicated orders. Indeed deletion of v leaves a connected graph, since every part must contain both i and j. Inside a common block of i,j use a first entry from v at an internal site and a two-fan for either order. If no internal entry exists, entries at either end exist by the one-deletion property. For multiple blocks approach i avoiding the first junction and use the first block to pass through i to that junction, then continue to j. The symmetric construction works at the other end. These are the block entries of critical_common.md. The two ordered prices each cost at least \(m+1\) and their sum is at most \(2m+2W\) by (1). The initial legs to i and j therefore each cost \(O(W)\). Hence \(p,q\le O(W)\), then \(m\le O(W)\), so any i-to-j route costs \(O(W)\). Take the direct v route for one socket and this i-to-j route with its left arm for the other.

## Disjoint marks

Take the maximal pair chain between the two whole mark pairs. The transfer needs just the 2-connected ordering graph obtained by adjoining the two ordering terminals and their two pairs of incidences. Indeed the core is connected, and after any core deletion every component meets both surviving sides. In disjoint_core.md the local cap for a disjoint interval is 2-connected by applying the one-deletion test in this ordering graph. The two whole sides are the only separators of size at most two by maximality, and the physical interval is connected since otherwise a mixed pair would suffice. In overlap_run.md, off-block portions after deleting the stationary site see it by the same ordering graph test, since no internal vertex is a mark. This same argument verifies the private rail completions and the omission of pair-only resources. At an extreme without a rung, a first private overlap would strand the departing mark with no opposite mark on deletion of the arriving site. Thus there is a first and last listed step, possibly coincident. These observations permit the step calculation even for a pruned core with cutvertices.

Use g given by the actual unweighted distances from s in S. We detail the endpoint arithmetic because the final arms have artificial prices. Denote the sum of g at the two ports by Z, and, in the notation of the transfer, put
\[
 \mathcal S=\max U+\min F,\quad
 \gamma=\min U-\min F,\quad
 \theta=\max U-\max F,\quad
 \mathcal S_I=\mathcal S+\mathbf1_{\theta=0},\quad
 \mathcal S_O=\mathcal S-\mathbf1_{\gamma=0}.
\]
Begin with \(F_i=U_i=B_i\), the left arm maxima. The initial \(\mathcal S_I\) is their sum plus one. At the final interface each unrestricted family independently extends by its own weighted right edge. Hence
\[
          2b\ge \mathcal S_{O,\mathrm{end}}+
                 \max(1,\gamma_f)+\sum_{\rm right} B_j .
\]
Let \(\Lambda\) sum the nonnegative movement errors of (B) and the nonnegative initial errors \(a_i-g_i\). The final errors \(g_i+1+\lambda_i-d\) are exactly zero. Thus, writing m for minima on all arms and moving rails, \(2d+\Lambda=\sum m+\sum A+\sum D\). The step increases of the adjusted \(\mathcal S\)'s are \(2A,2D,0\) on disjoint steps, active steps and rungs respectively, plus their nonnegative errors \(\mathcal E\). A gap adds \(\sum(B_i+1)\) on its movers plus its nonnegative error. Telescoping gives
\[
 \sum_{\rm arms,\ movers}\sigma_i+
 \sum\mathcal E+\max(0,\gamma_f-1)+2\Lambda\le 2(b-2d)+2 .
\]
All physical step hypotheses hold inside S. No square or dyadic exclusion at t entered the comparison.

There are \(O(W)\) nonbare pieces among the arms and moving rails. The potential V in (B) starts at zero and ends at most \(1.1\gamma_f\). Thus
\[
       \sum_{\rm disjoint}A+\sum_{\rm active}D+
                     \#\{\text{bare movers}\}=O(W).           \tag{2}
\]
In particular one need not sum the longest rung prices or all stationary contact maxima.

## Prescribed routing and exact offsets

At each disjoint interval take the two proper paths of its minimum matching, as two individual choices. At each active interval take the moving shortest proper route and the stationary wait. Omit all rungs. Across a gap take both corresponding rails or stationary waits. Match back to the left arms. This is a permutation onto the two actual right sockets. Each route separately is simple by the disjoint open interiors, avoidance of other ports on each movement, and constancy of the position during a wait. In particular the two choices at a disjoint step may meet each other internally. No artificial terminal edge is used.

On either prescribed route vary each ordinary nonbare piece independently. Strip every terminal leaf edge of each such piece and count those edges as fixed. The remaining graph is a full pole by N, since there are no consecutive bridges with an internal bivalent, and the two remaining terminal degrees are at least two. The total fixed length f is \(O(W)\) by (2), the bound on the number of pieces and the bare end edges. For common marks the same conclusion follows from (1) and there is just one initial arm. There is always at least one fixed edge, either a bare first arm or the compulsory leaf edge at s.

If there are no variable pieces take \(K_i=\{0\},c_i=f\). Otherwise identify consecutive terminals of the trimmed poles in series. Their menus sum with **no extra edge**. Copies may be taken before the identifications. The result is simple and connected, its two outside terminals are bivalent, the identified sites have degree at least four, and any cycle lies in one original piece. Its order is at most \(|S|\) since the pieces in the physical route have disjoint interiors and can only meet at successive terminal sites. Thus this gives one allowed full pole F, and we take \(K_i=1+\mathcal L(F)\), \(c_i=f-1\). Every claimed length is realized in the original S by restoring the fixed legs.

## Use in the stationary argument

A singleton side contributes zero price, offset and charge. Combining both sides and the two attachment edges, the added lengths \(A_i\) contain \(c_i+G_i\) with a sum of at most two gauges and
\[
                   2\le c_i=O(1+e_1+e_2).
\]
For binary_stationary.md this is integrable under the fair-child law since \(\mathbb E(e_1+e_2)\le4\). In particular the contribution of the offsets on moves above a width threshold tends to zero in conditional expectation, as required by the cutoff argument. The two charges need not be comparable pointwise.
