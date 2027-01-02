# Prescribed cuts at a fixed power without losing properness

2 January 2027 UTC. Keep all designated sites in a physical block and pay its real low count. Intersecting the two open balls at a closest transverse pair then avoids each other designated site. The argument below includes chains with no block containing marks from different sides.

## 1. A linear cost for the low marks only

Let G be connected, simple and dyadic-free with order \(v<N\), strictly under the numerical one-defect comparison. Mark a set M of at least two vertices and bipartition it into nonempty A,H. A proper path meets M only at its ends. Write
\[
 \begin{aligned}
 D&=\min_{x\in A,\ y\in H}d_G(x,y),\\
 w&=\#\{u\in V(G):\deg_G(u)<3\},\\
 E^\circ_{xy}&=\max\{u-2l:\ [l,u]_{\mathbb Z}
                    \text{ consists of proper simple }x,y\text{ path prices}\}.
 \end{aligned}
\]
Thus D is also the least proper transverse length, since a shortest path attaining D has no internal marked site. Use pairs admitting proper paths for the maximum below. Take \(D\ge2\) if paths must have nonempty open parts. Under the fixed-power inputs of [the connected test](path_signed_scale.md#1-statement) there is an absolute \(a>0\) such that, for **every** fixed \(\epsilon>0\),
\[
            \boxed{\ \max_{x\in A,\ y\in H} E^\circ_{xy}
                        \ \ge\ aD-C_\epsilon(1+w+v^\epsilon).\ }       \tag{1}
\]
With the extra quantitative inputs to that result the loss may be replaced by
\(C(1+w+\exp(C\ln^{3/4}(3v)))\).
Only sites of M low **within G** incur the explicit charge, irrespective of exterior degrees or the number of marks of high degree. When M is an exterior label set on a connected open component, retain just the open stars and genuine label incidences in G. Then \(w\le z+|M|\) for z open lows, even if removing one of those label sites could destroy arbitrarily many open stars.

## 2. The individual block and chain guards

Take either \(S=C_\epsilon(1+w+v^\epsilon)\) or the quantitative loss above, throughout with constants enlarged as needed. In any nonbridge block B the number of lows within B is at most w. Each new one has at least one component attached off B at this site only, with a G-low site off the joint. Otherwise restore the attachment together with the joint and if necessary prune the one leaf at the joint. The result, consisting of actual sites below N, has at most one bivalent and all other degrees at least three. This contradicts strict comparison. Different such joints have disjoint paying components. The same argument applies to any connected chain of whole blocks since each complementary component can use only one site of the chain.

Use [whole-block protected pricing](restart_power.md#4-physical-implications-and-remaining-gap), including its [two-open-ball restriction](aggregate_intervals.md#1-statement-with-a-reusable-input) and [unweighted option](restart_unweighted.md#4-scope-of-the-alternative), at the scale of **B itself**. At intrinsic distance \(d\ge S\) between any two actual vertices the paths in B with interiors inside both open d-balls yield an integer interval of excess at least \(a_0d\), for some absolute \(0<a_0<1\). In fact the protected interval runs from \((1+\omega)d\) through \((2+\mu)d\) up to rounding, with \(\omega<\mu/10\). Use the same quantitative guard as in [the block calculation](path_signed_scale.md#1-statement) for the optional bound. At smaller d including the case of a bridge use just a shortest path of excess \(-d\), which also respects the open-ball condition. Thus in all cases the excess is at least
\[
                                a_0d-2S .                         \tag{2}
\]
Inside a connected chain of any number of whole blocks use instead (1) of the connected test, with the just-verified guard. For any two ends at distance d this gives an interval of excess at least \(a_1d-S\). A zero-length connector at a common site uses the one price zero.

## 3. One mixed block or two separately chosen end blocks

Suppose a block B contains marks of both colors. Choose a closest transverse pair *in B*, at distance \(d\ge D\). No third mark can lie in both open d-balls there, because it would be closer than d to the end of the opposite color. Thus (2) gives a proper interval at this single pair.

Otherwise use the incidence tree with one vertex per block and one per graph vertex including nonjoints, joined by membership. Take a pair of opposite marks minimizing their **tree** distance. Its chain has at least two blocks. Every block strictly between the end blocks has no mark at all, since any such mark has one opposite end and is strictly closer to it in the tree. Neither inward joint of an end block is marked either, by the same tree distance argument on the chain. In each end block all marks have the color of its original end.

Independently at each end choose a mark in that block closest in block distance to the inward joint. If its distance is d, no other mark in that block is at distance below d from this joint. Thus (2) again avoids all other marks. Use the ordinary connected estimate of §2 in the intervening chain with the two inward joints as terminals, or a trivial passage at their common site. There are no marks in this middle part. All these choices concatenate into simple proper paths on **one fixed transverse pair**, since the chain blocks meet only at the true consecutive joints. Their distances sum to at least D. Their integer intervals add with no holes. The resulting excess is at least \(\min(a_0,a_1)D-5S\), proving (1).

In the special case of a free pair one may simply place one specified mark in A and all others in H. This guarantees an end at the specified mark. If the two colors each have several marks the result does not prescribe a pair within the cut.

## 4. Price restrictions and the cost of one failed cut

An equivalent use of (1) is that the graph on M of pairs with proper excess at least u must connect across every cut whose minimum transverse distance is greater than
\[
                     (u+C_\epsilon(1+w+v^\epsilon))/a .
\]
For example when every two marks are at least D apart, \(w=o(D)\) and v is bounded by a fixed power of D, even the graph for \(u=aD/2\) is connected eventually. This does not supply simultaneous paths at its different edges.

For **one** denied cut with \(E^\circ_{xy}<aD/2\) at every proper crossing we obtain \(1+w+v^\epsilon\gtrsim_\epsilon D\), and at \(w=o(D)\) the order v exceeds every fixed power of D. The extra quantitative inputs give \(v\ge\exp(c\ln^{4/3}D)\) there. This is useful even when the transverse maximum is uncontrolled. At a fixed linear ratio w/D it only gives a contradiction if this ratio is sufficiently small relative to the loss coefficient. One must check its dependence on the power before using multiple exponents.

## 5. Shared labels at linear count, using one private joint

For a family one can remove the coefficient problem in §4 even with a fixed linear number of shared labels. Let Z be a pool of \(r=O(D_0)\) actual vertices and \(D_0\to\infty\). For each i take a connected open graph \(U_i\) with its real incidences to one vertex \(v_i\) and to a nonempty subset \(Y_i\) of Z, each contact used. Retain only edges with an end in \(U_i\). The sets \(U_i\cup\{v_i\}\) are disjoint from each other and from Z. Require the **union** of the tests to be simple, dyadic-free and of strict comparison order below N. Define
\[
                 d_i=\min_{x\in Y_i}d_{U_i\cup\{v_i,x\}}(v_i,x)
                             \ \ge D_0
\]
using the specified edges, and let \(n_i=|U_i|+1+|Y_i|\). The number \(z_i\) of sites of \(U_i\) below degree three in the test is assumed to be \(o(d_i)\) uniformly. No upper price or ratio bound is imposed. Suppose for every i and every \(x\in Y_i\) the proper excess obeys
\[
                              E^\circ_{v_i x}<a d_i/2 .            \tag{3}
\]
Then for every fixed \(A>0\)
\[
                       \boxed{\ \#\{i:n_i\le d_i^A\}=O_A(1).\ }  \tag{4}
\]
With the extra quantitative input of §1 we have also
\(\#\{i:n_i<\exp(c\ln^{4/3}d_i)\}=O(1)\)
for a sufficiently small absolute c. Thus an arbitrarily slowly growing number of exceptions suffices for **one** list satisfying all fixed-power conclusions. For example omit that many tests of smallest \(\ln n_i/\ln d_i\), breaking ties arbitrarily, and the bounded quantitative exceptional list when using that input. Even if all individual open graphs have large cardinality, the argument needs just the true order bound on their union.

Suppose instead that the number of exceptions is unbounded on a subsequence for a fixed A or for the indicated quantitative threshold. Choose t such exceptional tests with
\[
           t\to\infty,\qquad t\le\sqrt{D_0},\qquad
                                 t\max_i(z_i/d_i)=o(1).
\]
These requirements can be met by growing t sufficiently slowly.

Independently retain each test with probability p. Consider the rates \(p=2^{-j}\) for \(0\le j\le\lfloor\tfrac12\log_2 t\rfloor\). If a particular label y belongs to m of these tests, its chance of being used by just one or two retained tests sums to an absolute constant over all the rates. Indeed for \(mp\le1\) use the bound \(mp\) and sum a geometric series. At \(mp>1\) for \(m\ge4\) use
\[
                         (mp+(mp)^2)e^{-mp/2},
\]
which is summable by doubling \(mp\) backwards. The cases \(m\le3\) here involve at most two extra terms. In particular the chance of a label being present but of degree below three in the union is bounded by this calculation even with arbitrarily many incidences from one test. There is a rate at which the expected number of such labels is \(O(r/\ln t)=o(D_0)\). The probability of selecting nothing is at most \(e^{-\sqrt t}\). Thus there is a nonempty subfamily with \(o(D_0)\) low shared labels.

Take among its indices i one maximizing \(d_i\), and work in the connected component of its test in this subfamily's union. Its low count is bounded by
\[
                         o(D_0)+t+\sum_{j\ \rm selected}z_j=o(d_i).
\]
All selected open stars are intact. A private joint counted in t need not be full. For the polynomial case its order is at most \(t d_i^A\), bounded by a fixed power of \(d_i\). In the quantitative case it is at most \(t\exp(c\ln^{4/3}d_i)\), which makes the loss in §1 negligible relative to \(d_i\) on choosing c sufficiently small.

Mark all present shared labels and private joints, and take the cut \(\{v_i\}\) against the other marks. Its minimum is **exactly** \(d_i\). Any proper path beginning at \(v_i\) can use only its own \(U_i\) until reaching a shared label, where it must stop. The interval in (1) is therefore at a single true pair of that one original test and consists entirely of actual prices there. This contradicts (3). Using a cut that allowed two shared labels as ends would not justify this last inference, since a union of price sets from different tests could then be seen at one pair.

This proves (4). In particular one need not merge any two labels or count paths opened from a partial fold. An identification leaving several contacts separate could create a new dyadic whose opening visits another retained label internally.

[Controls](shared_proper_power_check.py) and [receipt](shared_proper_power_check.txt) verify the block choices and actual proper lifts including ties in both metrics. The analytic comparisons are separate inputs.
