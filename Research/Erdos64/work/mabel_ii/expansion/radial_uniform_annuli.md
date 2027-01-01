# A geometric sequence of annular cuts recovers the full exponent

1 January 2027 UTC. This sharpens [the first activation test](radial_uniform_burst.md) and [the all-root bridge bill](radial_uniform_bridges.md). The cut in the **next** annulus pays all possible low sites of the graph retaining the current paths. If this price rises quickly, the graph already has many more disjoint paths. No sum of successive cut costs is billed against a single vertex. In particular every completed radius in the 3-edge-connected minimum branch admits a power law, with two separate exponents according to the inputs.

## 1. A common cut choice

Use a 2-connected simple dyadic-free H of order \(n\le2N\), at most one original low site. Take \(0<\delta\le1/4\) from [the guarded all-scale path bound](radial_uniform_all.md#1-statement-and-order-convention), and
\[
        p=\frac1{1-\delta},\quad q=1+p,\quad
        F(L)=L^q/\ln^p(2L),\quad b=p/q .
\]
Write \(B_r,S_r\) for balls and spheres about a fixed root. Take integers \(T\ge0,L\ge8\), with \(w=|B_{T+L}|\). Suppose for every \(T\le r<s\le T+L\) the minimum size of a vertex separator in \(B_s\) from \(B_r\) to \(S_s\), allowing terminal deletions, is at least \(d\ge1\).

There are two main ways to meet this condition.

* At \(T=0\) every completed L qualifies with \(d=1\), by connectedness.
* At a first activation T as in [the burst proof](radial_uniform_burst.md#1-one-activation), either \(w\ge c F(T)\) for a fixed sufficiently small c, or take \(d\asymp T\) by [its cut lemma](radial_uniform_burst.md#2-a-small-cut-would-preserve-the-activation). Every separator here retains the activated \(B_T\) on restoring the separator. Similarly a joint activation imposing D cyclic edges at rank h permits \(d\asymp D\) until the saturation volume of [the combined calculation](radial_uniform_burst.md#4-combined-activation-bills).

Choose nested radii
\(T=r_0<r_1<\dots<r_j\le T+L\), with increments \(\ell_i=r_i-r_{i-1}\). Let \(k_i\ge d\) be the corresponding minimum separator sizes. A minimum separator for cut i can be chosen on levels \(r_{i-1}\) through \(r_i\), since trimming any path at its last visit to \(B_{r_{i-1}}\) gives a path in that slab. A minimum cut exists with terminals allowed by vertex Menger.

For **two** consecutive cuts keep the components of \(B_{r_{i+1}}\) off the second separator \(Z_{i+1}\) meeting \(B_{r_i}-Z_{i+1}\), and restore all of \(Z_{i+1}\). Induce the actual graph X there. It contains the whole of \(B_{r_i}\), not just its surviving portion after deletion. Every site of X missing an H incidence is in \(Z_{i+1}\), since the retained components cannot meet the outer sphere. These sites are at depth at least \(r_i\). In particular X has at most \(k_{i+1}+1\) low sites.

By cut i there are \(k_i\) disjoint actual paths in \(B_{r_i}\) from \(B_{r_{i-1}}\) to \(S_{r_i}\), each with at least \(\ell_i\) edges after trimming at its last inner visit. They are all in X. If \(k_{i+1}\le C_0 k_i\) at some fixed \(C_0>1\), the number of marks including their ends in X is \(O_{C_0}(k_i)\). This assertion does not depend on the size of either sphere, nor the multiplicity of any one boundary star.

## 2. Superquadratic growth or a larger global volume

Without assuming order minimality of H,
\[
       \boxed{\quad w\gg d L^p\qquad\text{or}\qquad n\gg d F(L).\quad}  \tag{1}
\]
Take \(\ell_i=\lfloor L/2^i\rfloor\) up to the last \(j\) with \(\ell_j\ge8\). For bounded L the disjoint paths already give the first assertion. Assume \(w<d L^p\). Some \(i<j\) then has \(k_{i+1}\le16k_i\). Otherwise \(w\ge k_j\ge16^{j-1}d\gg L^4 d\), impossible for large L. At the first such i we have \(k_i\ge16^{i-1}d\).

Apply the following argument in the X of §1. If half the length-\(\lfloor\ell_i/2\rfloor\) prefixes belong individually to nonbridge blocks of X, their total order is at least a constant times \(k_i\ell_i\). The path bound in X gives
\[
                    k_i\ell_i\ll w^{1-\delta}k_i^\delta,
       \qquad\text{so}\qquad
                    w\gg k_i\ell_i^p\gg d L^p .
\]
This last improvement uses the real second separator for the low count, with no averaging of an outside level.

Otherwise take one internal transition per remaining prefix between two different blocks in X. Its vertex \(x_a\) is outside the connected inner source ball. The successor components \(D_a\) of \(X-x_a\) miss that ball, and are disjoint as in [the branch proof](radial_uniform_burst.md#3-either-long-paths-remain-in-blocks-or-many-branches-separate). Indeed another chosen vertex can be reached along its own disjoint path from the source, without using \(x_a\), hence cannot lie in \(D_a\). Intersecting successor components would contradict this by connectedness. Every \(x_a\) lies at depth at most \(r_{i-1}+\ell_i/2\). Any cycle of H using one incidence there into \(D_a\) and one outside has to leave X through \(D_a\), because inside X it could only go back to \(x_a\). Before it can leave it reaches a vertex missing an H incidence, necessarily at depth at least \(r_i\). This costs at least \(\ell_i/2\) edges in X, disjointly chargeable across the \(D_a\) including the first edges.

Take the joint quotient for the corresponding parity functionals in H. They are nonzero by connectivity off each \(x_a\). As in [the support argument](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host),
\[
            k_i\ell_i\ll 1+n((k_i/n)\ln(2+n/k_i))^b .
\]
If \(n/k_i\ge\ell_i^q\) or by inversion otherwise, \(n\gg k_i F(\ell_i)\). Since \(q<4\) and \(k_i\ge16^{i-1}d\), this gives \(n\gg d F(L)\). This proves (1).

At the first active radius T the result is
\[
    |B_{T+L}|\gg\min\{F(T),T L^p\}
                    \quad\text{or}\quad n\gg T F(L).
\]
In particular
\[
      \boxed{\quad |B_{2T}|\gg T^q/\ln^p(2T)
                   \quad\text{or}\quad n\gg T^{1+q}/\ln^p(2T).\quad}   \tag{2}
\]
The two exponents are strictly above two and three respectively. Independently \(|B_{2T}|\gg T^2\) by the one-cut argument. At an arbitrary root with \(T=0\) we obtain \(|B_L|\gg L^p\) or \(n\gg F(L)\). Thus no premise with exponent below \(\delta\) is needed for this two-way alternative.

## 3. A local all-root bound in a genuine minimum

Now require H to attain the ordinary or the one-defect order minimum. Let M be the greatest number of actual edges of a single ambient series class contained in \(B_{T+L}\), with \(M\ge1\). For any pair of successive cuts with \(k_{i+1}\le2k_i\), apply [the bridge bill](radial_uniform_bridges.md#1-the-finite-quantities) to the actual paths in X, using the marks of §1. With \(\mu=\delta/(2-\delta)\), its weaker form gives
\[
             \ell_i\ll(w/k_i)^{1-\mu}
                            +M^\delta(w/k_i)^{1-\delta}.          \tag{3}
\]
With the additional [fixed-ratio input](radial_uniform_detour.md#1-statement-and-additional-finite-data) and [the serial neighborhood calculation](serial_neighborhood.md#3-a-dichotomy-for-all-constituent-prices), its stronger form gives
\[
             \ell_i\ll(w/k_i)^{1-\delta}+M.                       \tag{4}
\]
Both estimates use the actual denominator w, allowed since the selected subgraph has order at most w. Indeed at most \(O(k_i)\) chain classes contribute and each provides at most M joining edges. A recognized chain of one block contributes at most its genuine maximum, already paid in the local bill.

Here choose the widths in advance to allow for **any** sequence of cut sizes. Put \(Y=w/d\ge1\), and \(J=\lceil\log_2(2Y)\rceil+1\). For (4) use
\[
                  \ell_i=\left\lceil C\big((Y/2^{i-1})^{1-\delta}
                                              +M\big)\right\rceil
                                      \qquad(1\le i\le J)
\]
with C larger than the implicit coefficient in (4). If the sum of these widths fit inside L, every next cut would have more than twice as many sites as the preceding one. Indeed at the first failure of doubling, \(k_i\ge 2^{i-1}d\), contrary to (4). But \(2^{J-1}d>w\). Thus L is smaller than the sum of the displayed widths. Summing the geometric part gives
\[
                 \boxed{\displaystyle
                       L\ll Y^{1-\delta}+M\ln(2+Y).}            \tag{5}
\]
For (3) use instead the two powers of \(Y/2^{i-1}\) in (3), multiplied by a sufficiently large constant and rounded upwards. The ceiling costs \(O(\log(2+Y))=O(Y^{1-\mu})\), so
\[
                  L\ll Y^{1-\mu}+M^\delta Y^{1-\delta}.         \tag{6}
\]
These schedules are tests against the observed w, with no assumption that the lower bound d on the first cut remains sharp on subsequent cuts.

At \(T=0,\ d=1\), (6) gives
\[
      |B_L|\gg \min\{L^{(1+p)/2},\, L^p/M^{p-1}\}.
\]
Indeed \(1/(1-\mu)=(1+p)/2\). In particular every completed ball at **any** root of a 3-edge-connected order minimum satisfies this first power lower bound with \(M=1\), without the fixed-ratio input. Under the stronger inputs, (5) gives
\[
           \boxed{\quad |B_L|\gg L^p\qquad\text{or}\qquad
                             M\gg L/\ln(2+L).\quad}             \tag{7}
\]
Inverting (5) uses \(\ln(2+w)\ll\ln(2+L)\) when \(w\le L^p\). At a 3-edge-connected order minimum the power p applies to every root. In the unrestricted case all balls violating a sufficiently small fixed multiple of \(L^p\) contain at least a constant times \(L/\ln(2+L)\) **distinct actual edges of one ambient series class**, hence at least a constant times \(L^2/\ln^2(2+L)\) actual two-edge cuts there. No bounded-degree or triangle-free hypothesis is present. At an ordinary cutvertex one may take a subball of comparable radius in a genuine one-defect lobe as in [the lobe comparison](radial_uniform_turn.md#6-disjoint-and-mixed-radii). A two-edge cut there remains a two-edge cut in the full graph.

## 4. The stronger local obstruction at activation

In (5) at a first activation T take \(d\asymp T\) and \(L=T\) unless already \(|B_{2T}|\gg F(T)\). If the latter volume conclusion fails at a sufficiently small fixed threshold, necessarily \(w/T\ll T^p\), and (5) yields \(M\gg T/\ln(2+T)\). Together with (2) the escape therefore requires **both** a large global volume and many localized physical two-edge cuts, while the activated neighborhood already has order \(\Omega(T^2)\). Formula (6) also applies here independently of the fixed-ratio step.

No argument here excludes a first long series class or forces a specified activation to occur early. In particular a lower bound on ball order is distinct from a uniform expansion lower bound on every vertex subset.

## 5. Many distinct long classes at one activation

There is a useful stronger count in the second case of §4. At a 2-connected actual minimum, with the stronger inputs of (4), suppose
\[
                          |B_{2T}|<c_1 F(T)
\]
for a sufficiently small fixed \(c_1>0\). Then the ball contains
\[
      \Omega(T)\ \text{different ambient series classes, each with}\
                      \Omega(T/\ln(2+T))\ \text{edges there}.     \tag{8}
\]
It follows that the number of real two-edge cuts on those edges is \(\Omega(T^3/\ln^2(2+T))\). The long classes can be seen on disjoint physical outward paths, with no use of a virtual matching.

First note an order-free property. In a bridgeless connected graph let A be connected and let \(\mathcal P\) be pairwise edge-disjoint simple paths starting in A and avoiding A at every further vertex. At most **two paths** in \(\mathcal P\) use an edge of any one ambient series class C. For a singleton this is immediate. Otherwise contract the components off the edge set C. The resulting multigraph is a cycle with edge set C, including a possible parallel pair, by [the series projection](turn_nesting.md#3-two-edge-shores-and-physical-series-classes). The projection of A, keeping just edges actually contained in A, is connected. Its complement in the cycle edges is empty or a path segment, including the possibly whole cycle when A projects to a single site. Internal vertices of that segment are outside the projected A. Every first use of C on one of the paths starts in the projected A since preceding non-C edges stay at its initial contracted vertex. It cannot use a C edge already present in A. Thus at most two actual C edges are available for first use. Distinct paths cannot use the same one.

Now take \(J=\lceil10\log_2(2T)\rceil\) successive annuli of common width \(\ell=\lfloor T/J\rfloor\) beyond T. Their cuts have size at least \(d\asymp T\). At some i the next cut has size at most twice the current \(k_i\), since \(2^{J-1}>|B_{2T}|\). In the resulting X truncate each of the \(k_i\) disjoint paths at exactly \(\ell\) edges after its last inner-ball site. Mark the actual losses, the one possible old low site and all path ends. The number of marks is \(O(k_i)\). Since \(w=|B_{2T}|<c_1F(T)\),
\[
                      w^{1-\delta}k_i^\delta
                       \le C c_1^{\,1-\delta} k_i\ell .
\]
Use (2) of [the bridge bill](radial_uniform_bridges.md#1-the-finite-quantities) and choose \(c_1\) so small that the first term pays at most half the total length. At least a fixed fraction of \(k_i\ell\) genuine edges must be the counted bridges, in \(O(k_i)\) series classes. By the first-use property at most \(2\ell\) such edges belong to any one class. Dropping classes with fewer than a sufficiently small fixed multiple of \(\ell\) edges therefore leaves \(\Omega(k_i)\) classes. This gives (8).

Moreover the charged bridges in this use can be restricted to the bounded catalogue chains. At cost \(O(k_i)\) exceptional blocks and splits one may also cut at all identifications and all [admissible unit increases](radial_uniform_serial.md#3-two-elementary-changes-giving-unit-gain). This leaves \(O(k_i)\) genuine bridge-joined words of total joining-edge count \(\Omega(k_i\ell)\). Discard the short words at another sufficiently small fixed fraction of the threshold \(\ell\), then keep one surviving word per distinct class. There are still \(\Omega(k_i)\) distinct classes by the same \(2\ell\) upper bound. Each word is in its actual position on one chosen path. This refinement charges shared terminals by the physical incidence trees in the bridge proof.
