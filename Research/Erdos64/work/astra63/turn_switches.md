# Two choices at four contacts, with the connected lengths determined exactly

This gives explicit lengths for single physical cycles from changes of the boundary matching. Use a connected loopless Eulerian carrier as in [pairing orders](pairing_orders.md#physical-data-and-the-connection-space), with degrees two and four. The four contacts of a degree-four site have **two different pairings** available, each by a pair of vertex-disjoint internal paths, with specified total prices. They need not have any price in common. At a degree-two site use a fixed internal path. All connector costs and fixed transits are included in the base count. The results refer to these specified choices, so extra routes do not hurt.

Call the less expensive pairing at each four-contact site state 0 and the other state 1, breaking ties arbitrarily. Write \(w_i\ge0\) for the difference at site i. Each assignment gives a circuit partition of the carrier edges. Connected means that this partition has exactly one circuit. As before that gives a simple physical cycle by disjointness within each site and between sites. This hypothesis is stronger than a list of individual paths between two ports.

The proof uses the circuit-nullity idea of [Cohn–Lempel and Traldi](https://arxiv.org/abs/0903.4405) and the binary structure related to [ribbon graph delta-matroids](https://pure.royalholloway.ac.uk/ws/portalfiles/portal/34389673/bcc_v3.pdf#page=35). The required forms are proved here.

## The two extrema

For a transition assignment form its touch graph. Its vertices are the circuits of the assignment. Each four-contact site i gives an edge of weight \(w_i\) between the circuits of its two passages, allowing a loop. This graph is connected since the carrier is connected, and two circuits can meet only at four-contact sites.

Let \(A,B\) be the total physical prices of the all-zero and all-one assignments, respectively. These assignments need not themselves be connected. Write \(c_0,c_1\) for their numbers of circuits, \(T_0,T_1\) for their touch graphs and \(\tau(T)\) for the weight of a minimum spanning tree in T. Then the minimum and maximum **connected** prices are exactly
\[
                            A+\tau(T_0),\qquad B-\tau(T_1).      \tag{1}
\]
Indeed changes from a fixed assignment must span its touch graph to connect all circuits. Conversely switching any spanning tree, in any order, merges two different current circuits at each step. Both alternatives to the current pairing join those two into one. Inductively the current circuits correspond to the components of the already switched forest. Applying this at each extreme proves (1).

There is a useful bound on the gaps between successive connected prices. They are at most the sum of the largest two differences, using zeros if needed. Given two connected assignments, change a differing site toward the target. If it splits the circuit in two, some remaining differing site must link those two, since otherwise the target would be disconnected. Change that site as well to restore connectedness. Repeating reaches the target, always changing at most two coordinates per step and never changing back. Apply between the two extreme connected states. Even without monotonicity, every gap is crossed in some step.

For example, if independent adjustments at degree-two sites fill all increments from zero to s and their baseline is used in A and B, the physical simple lengths fill
\[
                       [A+\tau(T_0),\,B-\tau(T_1)+s]
\]
whenever \(s+1\) is at least the sum of the two largest differences. A dyadic in this interval now suffices. All statements are finite.

## The exact list for one common difference

Suppose all n four-contact sites have a common difference d. The attainable connected counts of sites in state 1 go from
\[
                          a=c_0-1 \quad\text{to}\quad b=n-c_1+1 .
\]
This follows from (1) with unit differences. There is an orientation test on the edges of the carrier. Require each permitted transition pair to consist of one incoming and one outgoing edge, simultaneously for **both** states at each site and for the fixed turns elsewhere.

* If there is such an orientation, the exact counts are \(a,a+2,\ldots,b\).
* If there is none, the exact counts are \(a,a+1,\ldots,b\).

The exact price list is A plus d times those counts. With one additional independent unit increment even the first case with \(d=1\) fills the whole resulting interval. No nonzero affine rank or common price for the two pairings is required.

### Circuit count from a binary matrix

Start with the all-zero configuration and switch a spanning tree of \(T_0\). It gives a single oriented reference tour with a sites in state 1. Hold the tree sites at one. At the \(m=n-a\) other sites record the two visits in the cyclic tour. Form a symmetric binary matrix M on those m sites. Distinct entries are one exactly when the two pairs of visits alternate in cyclic order. Put a one on the diagonal when the other state joins the two incoming edges to each other and the two outgoing edges to each other, relative to the reference tour.

For any set S of the m sites switching exactly S gives
\[
                       1+\operatorname{nullity} M[S]             \tag{2}
\]
circuits, with the nullity over the binary field. To verify this, assign a bit to each carrier edge, requiring constancy along each resulting circuit. On the reference tour the change bit at the two visits to a switched site i must be the same \(x_i\), because the four bits there sum to zero. At unchanged sites use change zero. Thus an initial bit and the \(x_i\)'s prescribe all edge bits, consistently on returning to the initial position since each change occurs twice.

The incoming bits at the two visits to i differ by \(x_i\) plus the sum of x over sites alternating with i. If the switch joins opposite incoming and outgoing visits, that difference must equal \(x_i\). If the switch joins the two inputs, the difference must vanish. These equations are also sufficient and are precisely \(M[S]x=0\). There is one free initial bit. This proves (2).

Switching all m optional sites gives \(c_1\) circuits, so M has rank \(m-c_1+1=b-a\).

### Which principal orders occur

For a symmetric binary matrix of rank r there is a nonsingular principal matrix of order r. Project coordinate vectors to the quotient by the radical and take a basis among those images. Their principal matrix is nondegenerate. Its form is alternating exactly when the original form is alternating.

One can always reduce a nonsingular symmetric block of order at least two by two and keep a nonsingular principal submatrix. In its inverse some two-by-two principal minor is nonsingular. Otherwise its entries would satisfy \(m_{ij}=m_{ii}m_{jj}\) for all i,j, giving rank at most one. Delete these two indices from the original block, using the complementary-minor identity. For clarity, an inverse principal block on I is singular exactly when a nonzero vector supported on I maps under the inverse to one vanishing on I. This is equivalent to singularity of the complementary principal block in the original matrix.

A nonalternating nonsingular block also permits one initial deletion of a single index. Its inverse is congruent to it and so has a nonzero diagonal entry. Thus in the nonalternating case every order from zero to r occurs, while in the alternating case all even orders occur and only those, by the even rank of alternating forms.

If M has diagonal zero then both states respect the reference orientation even at tree sites. Indeed reverting just one tree site would split the reference tour into two circuits, by the spanning-tree construction. A split pairs inputs to outputs. Conversely a simultaneous orientation must orient the single reference tour consistently, agreeing up to reversal, so implies zero diagonal. In this oriented case any one switch transposes two successors in the permutation of directed carrier edges, changing the parity of the number of circuits. All connected assignments, including those changing the tree choices, therefore have the same count parity. Applying (2) to the nonsingular principal submatrices proves the asserted exact lists.

## Binary orders from joint switches

One can get a positive binary order even when each piece has exactly one price on each of its two allowed pairings. Individually such a piece has no positive order in the [connection space](pairing_orders.md). Here suppose \(w_i>0\). Take the **unused third pairing** at every four-contact site to make a formal partition of the carrier. Write T for its touch graph, with new weights
\[
                            d_i=2^{\nu_2(w_i)}.
\]
The third pairings do not need any physical realization.

If T has an odd number of minimum-weight spanning trees, the set of physical connected lengths has binary order \(\tau(T)\) available in the sense of [the price test](binary_prices.md#the-test). Thus the forbidden-index test applies to this order, and it can be added to independent external choices. In particular this deals with unequal differences without replacing all gaps by the worst one.

To prove this take the polynomial summing the weight monomials over **all connected choices**, in characteristic two. The local rows \(b_0,b_1,b_2\) sum to zero. Factoring out the base monomial, use at each site
\[
               b_0+z^{w_i} b_1=b_2+(1+z^{w_i})b_1 .
\]
This identity is in the connection space, so it can be applied simultaneously, as proved by the multilinear argument in [pairing orders](pairing_orders.md). A term of the expansion on the right can connect all circuits of the formal partition only by using a spanning set of touch edges for its switches to state one. Its order at \(z=1\) is the sum of the corresponding \(d_i\)'s. At the minimum possible order, all such sets are minimum spanning trees since costs are positive. Every tree works by the merging argument. Each has leading coefficient one. Thus parity of the minimum trees proves the claim. If the count is even the leading terms cancel and this argument alone gives no nonzero order certificate.

## An immediate pentagon application

Suppose a connected nonempty 4-regular carrier uses four distinct sockets at each of n pentagons, with single-edge seams. There are exactly two local systems covering these four sockets by disjoint internal paths, obtained by taking alternate gaps around the pentagon. One costs two and the other three. Thus the connected physical lengths using all selected seams are the integers from
\[
                         4n+c_0-1\quad\text{to}\quad5n-c_1+1
\]
with only every other integer starting at the lower endpoint in the oriented case. If these lengths include a power of two, a physical dyadic follows. This remains valid as a test on a subgraph with additional incidences ignored. The [pentagon-factor proof](pentagon_factor.md) instead forces a dyadic with no carrier given for its specified cubic class.

## Reproduction

Run [check_turn_switches.py](check_turn_switches.py) with Python 3.10 or later, assertions on. The checker uses labelled half-edge pairings directly. It compares the bounds and exact lists with all assignments on small carriers, including the two orientation cases. For unequal weights it enumerates the formal minimum trees and the connected price polynomial separately. See the [receipt](check_turn_switches.txt). There is no claim that a carrier passing a power test is forced in a general graph.
