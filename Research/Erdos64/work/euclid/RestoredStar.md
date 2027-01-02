# Restoring the hub forces divergence at every pair on it

2 January 2027 UTC. **Conditional structural theorem.** This removes both possible ratio exceptions of [StarGeometry](StarGeometry.md), strengthens the normalization and has a shorter proof with fewer inputs. It extends the divergent-star conclusion of [Vivian 973](https://github.com/EvanDashRust/Conjecture-Killers/blob/ff4e8daa99a5c1179c7a0be3bdfd5c01e8b9bd32/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-973.md) to an arbitrary original low scale. It needs no short connection in the old hull, no relation between m and D, no upper bound on arity and no maximum assumption in the damaged core. The application concerns a single genuine physical owner.

## 1. The improvement

Use [StarSpread §1](StarSpread.md#1-variables-and-statement), in particular \(B\le cD\) with fixed \(0<c<(1+\gamma)/(3+\gamma)\), \(D=m-a\to\infty\), x the selected old hub and L the at least two other actual contacts. Recall \(D_{xy}=m-\tau_{xy}\), \(H_{xy}=P^Z_{xy}-D_{xy}\), \(B=\max_{y\ne w\in L}H_{yw}\). T is the least genuine x-arm minimum, \(J_x=\max_{z\in L}D_{xz}\). Then
\[
       \boxed{\quad
        \frac{\min_{z\in L}P^Z_{xz}}{T+J_x}\longrightarrow\infty ,
               \qquad
        \min_{z\in L}\frac{P^Z_{xz}}{d^Z_{xz}}\longrightarrow\infty .
              \quad}                                         \tag{1}
\]
In fact even the least incident maximum divided by the **greatest** incident minimum tends to infinity. Every statement means that each fixed target constant is attained for all sufficiently large D with the comparison guards. All proper extrema retain their original actual labels. One and the same owner satisfies these necessary conditions at all labels at once.

The only analytic inputs are [Mabel label_detour §1(2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/0223c16d0f8f2c198509ddf2dc437da146c014e6/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input) on connected strict subgraphs and [radial_uniform_detour §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/0223c16d0f8f2c198509ddf2dc437da146c014e6/Research/Erdos64/work/mabel_ii/expansion/radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) on nonbridge blocks, including their stated finite and uniform dependencies. The block proof is related to [the frozen-site proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/0223c16d0f8f2c198509ddf2dc437da146c014e6/Research/Erdos64/work/mabel_ii/expansion/radial_joint_cut.md#2-the-prescribed-cut-result-with-frozen-sites) but changes what is done at the frozen blocks. Neither RemoteBlock nor the two-level packing is required here.

## 2. An avoidance lemma with a cost for shortening

In a connected simple dyadic-free graph W of order strictly below N let s,t be distinct, d,p their full distance and maximum path price, r the number of sites below degree three. Let X be any set of h other sites. Suppose there is a simple s,t path avoiding X. Write \(d_0,p_0\) for the extrema avoiding X. For every fixed \(\epsilon>0\),
\[
          \boxed{\quad p_0-d_0\ge (1+\gamma)d
                          -\epsilon p-C_\epsilon(1+r+h).\quad}   \tag{2}
\]
There is also a full interval \([l,u]\) in the avoiding menu with
\[
                   u-2l\ge \gamma d-(d_0-d)
                                 -\epsilon p-C_\epsilon(1+r+h). \tag{3}
\]
The distinction between d and \(d_0\) matters. An arbitrarily costly fixed avoiding route at X would not give (3).

**Proof.** Take the s,t block chain of W. All choices between successive chain entries and exits are independent, with sums of minima and maxima d,p. A simple path cannot use a hanging part. The number of low sites on retaining the chain is at most \(2r\). Each extra damaged joint has a hanging part containing an original low site, disjointly for different joints. Otherwise the hanging part with joint restored, pruning the joint if it is a leaf, contradicts the strict one-defect comparison. Include a bridge as a block.

Set aside the chain blocks containing any member of X, at most \(2h\). A chain articulation between two of its blocks would be obligatory, so cannot itself be forbidden. Group all other blocks into at most \(2h+1\) consecutive runs. The summed low counts on the runs and set-aside blocks are at most \(2r+O(1+h)\), by charging endpoints at each split. On a set-aside nonbridge with unrestricted extrema \(a,b\) and low count j, the arbitrary-terminal input gives \(a\le\nu b+C_\nu(1+j)\) for fixed \(\nu>0\). A bridge costs one. The sum f of the **unrestricted minima** on the set-aside blocks thus satisfies
\[
                          f\le \nu p+O_\nu(1+h+r).
\]
On each remaining run use the connected signed interval input at tolerance \(\nu\). The sum interval on these runs has lower endpoint at least \(d-f\) and excess at least \(\gamma(d-f)-\nu p-O_\nu(1+h+r)\), using the zero interval if there are no runs.

Now use on the set-aside blocks the portions of a single **minimum avoiding** path. Their sum is \(f+d_0-d\), since the unmarked runs are unrestricted and may be minimized independently. All intervals of the other runs concatenate with those fixed portions while still avoiding X. The resulting excess is at least \(\gamma d-(1+\gamma)f-(d_0-d)-\nu p-O_\nu(1+r+h)\). Take \((2+\gamma)\nu\le\epsilon\) to prove (3). Its length difference is at least its excess plus \(d_0\), giving (2). This last estimate is insensitive to the penalty \(d_0-d\).

## 3. The true three-contact test

Use any A in StarSpread §4, either the whole K for \(|L|=2\) or any private branch of y in the return core K for \(|L|\ge3\). Write \(d_A,P_A\) for its prices. For later use define
\[
                  M_A=\max\{(D-B)/2,\ d_A-B\}.
\]
Then \(d_A\ge(D-B)/2,\ P_A\le d_A+B,\ d_A=O_c(M_A)\).

Restore **all** original x arms whose ordinary joint is internal to this A. Retain their actual x as one physical site if any are used. Denote this connected test by W. Every open site of A now has its entire original star. Its true poles, x and the original possible defect account for at most four low sites. The graph is strictly below N. The through menu avoiding x is **exactly** the A menu, since each added arm can otherwise return only to its one joint. If there is no restored arm just take \(W=A,\ X=\varnothing\).

The full distance in W between the two A poles is at least \(M_A\). Indeed the common nonexpanding tree map on the actual owner gives this lower bound. For \(|L|=2\) the tree distance is at least D and at least \(d_A-B\). Otherwise one pole is y and the other is a site w on the remaining-label core \(K_y\) inside K. The image of w is within \(B/2\) of an other-label segment missing y's pendant in the L tree. Thus its distance from y is at least \((D-B)/2\). Also any A transit can be continued at w to a true other label b, giving total cost at most \(D_{yb}+B\). The continuing part costs at least the tree distance from the image of w to b. The triangle inequality gives \(d_A\le\operatorname{dist}_{\rm tree}(y,w')+B\), with \(w'\) that image. This proves the bound also for paths through x.

Fix **any** \(z\in L\), writing \(P=P^Z_{xz}\). We claim that the full maximum in W between the A poles satisfies
\[
                                  p\le P_A+2P .                \tag{4}
\]
If x is present, regard the three true contacts of W as x,s,t. For two old labels in the core let \(s=z\). In a private y branch put \(s=y\) when \(z=y\), and \(s=w\) otherwise. Then every proper x,s path in W costs at most P. In the case \(s=w\) extend by a fixed w,z path on ordinary sites outside the branch, with z its first label, available by the connectivity of the ordinary complement at that one joint. This extension misses all restored arms. The other cases already give actual proper x,z paths.

The ordinary interior of the three-contact W is connected. Consequently the maximum proper x,t price is at most \(P+P_A\), by the maximum triangle of V973 §1. Approach any x,t proper path from s at its first ordinary hit and take each continuation separately. Both are proper. Splitting an actual s,t path using x at its sole visit now gives (4). In particular a terminal tail inside a compressed two-contact piece has not been charged merely at that piece's through maximum.

## 4. Uniformly over branches and hub labels

For any fixed \(R\ge1\), a single pair of choices A,z with \(P^Z_{xz}\le R d_A\) is impossible at large D. By (4), \(p=O_{R,c}(M_A)\). Apply (2) with \(X=\{x\}\) if present, and no forbidden site otherwise. As \(r+h\le5\), we obtain
\[
        B\ge P_A-d_A\ge(1+\gamma')M_A
                           \ge(1+\gamma')(D-B)/2
\]
for any fixed \(0<\gamma'<\gamma\) at sufficiently large D. First choose \(\gamma'\) with \(c<(1+\gamma')/(3+\gamma')\), then take the tolerance in (2) sufficiently small for the fixed maximum coefficient. This contradicts \(B\le cD\). Thus
\[
                   \min_{z\in L} P^Z_{xz}\ \big/\ \max_A d_A
                               \longrightarrow\infty .         \tag{5}
\]
The maximum here runs over the specified true branches. The argument does not sum different trials.

## 5. Pay the common tree scale as well

Use \(F=\max_{y\ne w\in L}\operatorname{dist}(x,[y,w])\) in the access tree and \(S=\max(T,F)\). Choose an attaining y,w and one corresponding y branch A, or K itself for two labels. Then all actual x arms meeting internal joints of this A have \(d_i\ge(1-c)S\), by the fixed y,w extension of [StarGeometry §1](StarGeometry.md#1-a-common-larger-normalization).

Suppose \(P^Z_{xz}\le R S\) for some z. Every such arm has \(P_i\le P^Z_{xz}\) by a fixed ordinary continuation to z in K, hence bounded ratio. If A contains at most one distinct internal arm joint, its own low count is at most four. The connected signed bound directly gives \(P_A-d_A\ge(1+\gamma')d_A\), since \(P_A/d_A\) is bounded. This is the same contradiction as in §4. Otherwise two distinct joints have K distance at least \(\gamma(1-c)S/2\), by their independent signed arm intervals as in StarSpread §3. They are connected inside A at cost at most \(2P_A\), by separate through witnesses to one pole and loop erasure. Thus \(S=O_c(d_A)\), with dependence on the signed coefficient understood. Now (5) is impossible. We have proved \(\min_z P^Z_{xz}/S\to\infty\) independently of MarkedSpread.

Finally \(J_x\le\max_A d_A+F+B/2\). For two labels in L this follows from \(D_{yw}\ge D_{xy}-F\). Otherwise take y attaining \(J_x\). In the L tree its pendant length is the minimum distance to a segment joining two other L labels. Every such segment comes no nearer to y than \(D_{xy}-F\), since it is contained in the union of the two paths from x to those labels and each shares at most F of the path from x to y. Thus \(d_A\ge J_x-F-B/2\) in any private branch at y. Together with (5) and \(B\le 2cS\) this proves the first limit of (1). The inequality \(d^Z_{xz}\le D_{xz}+2T+B\) of StarGeometry §2 gives the second and the stated stronger comparison.

## 6. Why this is a guard change

V973 proves divergence of the incident maxima relative to D under \(a=o(D)\). The restored argument also covers \(a/D\to\infty\) and arbitrarily tall label trees, without using any exterior of length \(o(D)\) or proving the entire minimum small. It is the actual degree restoration that controls the two blocks at the one forbidden site. At no point is a new one-defect minimum defined on A or W.

The remaining alternatives include a genuine high-ratio arm, or continuations through K of diverging relative price. [ArmMajority](ArmMajority.md) already excludes reliance on the latter alone when B is sufficiently small in terms of D. The result does not assert a bound when several old pairs outside the star carry large excess.
