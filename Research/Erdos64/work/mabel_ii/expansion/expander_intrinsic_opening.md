# Opening each lower block at its own inverse expansion

2 January 2027 UTC. The [all-scale edge count](expander_all_scale_returns.md) extends to the actual low count of a retained block. It gives a return bound in terms of the **child's own expansion**. The physical exterior for all of its remaining components can be installed at the same power saving in total order. In particular the short individual incidences, the contact lists and the prices for closing the passages outside their own open regions hold together.

## 1. The edge count in a damaged block

Use K simple, 2-connected and dyadic-free on \(v\le 2N\) sites with \(z\le\sqrt v\) sites below degree three. These are the true degrees **in K**. Use the strict numerical test below N, the input hypotheses of [the individual-turn proof](expander_hub_moment.md#1-the-result), and the [local restart bound](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), for instance at \(Q=4\). Let
\[
                        p=1/(1-\delta)>1
\]
as in [the guarded path theorem](radial_uniform_all.md#1-statement-and-order-convention). At every integer \(R\ge1\), there is a list of
\[
              \boxed{\displaystyle O(1+z+v/R^p)}                \tag{1}
\]
actual edges such that every other edge is on a common simple cycle in K of length at most R with one of them. For **any** marking containing the list's endpoints, all edges meeting the remaining open part are therefore on proper passages at that cap. The passages include the designated edges and use distinct marked ends.

Here are the changes in [the turn proof](expander_hub_moment.md) verifying uniformity in z. Write \(q_*=1/(1-\beta)>2\) as there. At its short-turn class threshold t the quotient rank k satisfies
\[
                 k\ll z\ln(2t)/t+v t^{-4}\ln^A(2t).
\]
Use its common representative argument at free scale \(l=\lfloor t/\ln(2t)\rfloor\) rather than t. The cyclic edges cost
\[
             O\big(kl+1+z+v l^{-3}\ln^B(2l)\big)
                             = O(1+z+v t^{-q_*}).                \tag{2}
\]
The discarded \(O(kl)\) steps surrounding segment ends in the support proof are important. Using t there directly would retain an avoidable log factor on z. The displayed estimate applies for large t, and bounded thresholds use linear edge count.

Use \(t\asymp R/\ln(2R)\) and the other scales of [the turn proof §2](expander_hub_moment.md#2-the-short-turn-classes). The partition charge at cutoff \(W=R^{12}<v\) is still \(O(vR^{-4}\ln(2R))\), since
\(z(v/W)^{1/6}\le v^{2/3}W^{-1/6}\le v W^{-1/3}\).
In §4 there, the disjoint path count at radius r is \(O(1+z+v/r^p)\), by separating counts above and below \(1+z\). The [signed input after deletion](signed_power.md#1-result) incurs z once, plus the costs of the disjoint cuts. Thus the m isolated records there obey
\[
                mr\ll 1+z+v/r^p+v^{1-\beta}m^\beta .
\]
Equations (1) and (5) there, for the **counts** of large-turn vertices and of separated records at an arbitrary vertex set Y, hold with respective bounds
\[
        O\big(1+z+v(\ln(2R)/R)^{q_*}\big),\qquad
        O\big(1+z+|Y|+v(\ln(2R)/R)^{q_*}\big).
\]
No corresponding moment assertion at arbitrarily large z is needed.

Apply the [packing argument](expander_all_scale_returns.md#1-a-uniform-scale-bound). The number of confined classes is bounded by (2) at \(t=\lfloor R/100\rfloor\), with no new degree charge. Centers whose chosen cycle meets a large turn are covered by the last two bounds. The remaining cycles are vertex-disjoint, so opening each gives at most \(O(1+z+v/R^p)\) such centers. Since \(q_*>p\), the log in the large-turn terms is harmless. Thus any R-separated list has size as in (1). Extend one to a maximal list and split each witness cycle at the markings as in [the undamaged cover](expander_all_scale_returns.md#2-genuine-covers-including-after-adding-marks).

## 2. Intrinsic scale and simultaneous price bounds

Take \(1/2<a<1\) and fix
\[
           0<\sigma<\min\{\delta,(2a-1)/a\}.
\]
Suppose \(v^a\le t\le v\), put \(k=v/t\), and let B be any prescribed set of \(O(k)\) sites containing all the z low sites. This is a scale condition and need not assume an expansion theorem. For the application set \(t=1/\alpha(K)\), using actual outside vertex expansion. Define
\[
                  R=\lceil t^{1-\delta}\rceil,\qquad
                  D=\lceil t^{1-\sigma}\rceil .
\]
There are sets \(B\subseteq B'\subseteq V(A)\) in K, with A induced and 2-connected, such that
\[
         \boxed{\displaystyle
             |B'|\ll k,\qquad |A|\ll v t^{-\delta}.}             \tag{3}
\]
They have the following properties.

* At B' and at **every** larger marking in K, each edge meeting an unmarked site belongs to a proper passage of price at most R between two different marked sites.
* For every component U of \(K-V(A)\) with its true contact list M, we have
\[
                 \operatorname{diam}_K(U\cup M)\ll D,\qquad
                           \operatorname{diam}_A M\ll D.         \tag{4}
\]
Consequently every pair of its labels admits a fixed external path of cost \(O(t^{1-\sigma})\), missing the whole open component. In particular one can close the first bullet's R-passages at the marking \(V(A)\) into genuine simple cycles of price \(O(t^{1-\sigma})\). Every price of any one proper menu at these same labels can use the same external path.
* For any chosen fixed \(\epsilon>0\), \(d_A(u,w)\le (1+\epsilon)d_K(u,w)+O(D)\) on A, and \(d_K(x,A)\ll D\) on all of K. For every site outside A the latter bound also follows with R from the first bullet.

Here the constants can depend on the fixed constants in \(|B|\ll k\). A fixed coefficient in the lower bound on t is harmless.

Take B' to include both ends of the list of (1), and add two distinct sites if needed. Since \(v/R^p\le k\), the size bound follows. All subsequent uses of the cap R are valid by the marking property. Begin with an induced 2-connected graph containing B', using one cycle and at most one ear per further B' site. Its order is \(O(v^{1-\delta}k^\delta)=O(vt^{-\delta})\) by the uniform path estimate.

Apply [the connected enclosure construction](expander_sparse_enclosure.md#2-sampling-the-actual-level-tree) in K at D with **no prescribed sites**. The metric inputs there hold, for example, at \(Q=4\) by [the fixed-power extension](expander_sparse_enclosure.md#6-all-fixed-powers-and-a-2-connected-graph-at-the-original-size). Indeed
\[
       z\ll v/t\le t^{(1-a)/a},\qquad
             (1-a)/a<1-\sigma,\qquad a(1-\sigma)>1/4 .
\]
Thus D absorbs the low count and the fixed logarithms. There are j nonroot samples in its level tree. Their **actual length charge** satisfies
\[
         jD\ll v^{1-\delta}(1+z+j)^\delta,\qquad
                           j\ll k,\quad jD\ll v t^{-\delta}.
\]
For the second estimate first use \(j\ll1+z+v/D^p\) from that proof, then substitute back. A term \(zD\) from simply multiplying that rough count by D is unnecessary.

The installed pieces for all these samples are the union of \(O(1+j)\) paths of total length \(O(1+jD)\), including the root. With no sample the root and a single neighbor suffice. Add both ends of each piece to the starting 2-connected graph by actual returns of price at most R, using a return through the indicated site if still missing. These returns can first be taken to the starting graph and all installed as ears. Then include the pieces themselves, splitting them at consecutive visits. As in [the connected case](expander_sparse_enclosure.md#6-all-fixed-powers-and-a-2-connected-graph-at-the-original-size), the union remains 2-connected and we may induce. This costs \(O((1+j)R+1+jD)=O(vt^{-\delta})\) extra sites, also when \(k\) stays bounded. The [constant-factor augmentation](expander_sparse_enclosure.md#5-preserve-the-paths-while-enforcing-2-connectivity) through the installed connected enclosure restores (4) and the intrinsic metric inequality at this order. This proves all assertions.

## 3. Through the nested lower alternatives

Use [the actual nested blocks](nested_lower.md#1-physical-statement-and-the-returned-alternative), under the additional hypotheses of [terminal retention](mass_terminals.md#2-lift-through-an-actual-block) excluding a return at \(a=A>1/2\). Keep \(\gamma,\mu,\nu,M\) there. On each retained child K of order v of a parent at order m, write \(B\) for its actual marks and let \(t=1/\alpha(K)\). Uniformly on the growing children,
\[
        v^a\le t\ll m^{a-\gamma}v^\gamma,\qquad |B|\ll v/t .
\]
The left inequality holds eventually by the bounded-ratio exclusion at the child's **own** order: otherwise its low ratio tends to zero, its defect count is \(O(\alpha v)\) and its expansion reaches the excluded rate. The remaining two inequalities are part of the nested selection. Also \(t\le v\) by connectedness. For bounded exceptions increase the initial threshold. Thus (3)–(4) hold there. The new marks B' still satisfy \(|B'|\ll\alpha(K)v\). In fact \(|B'|=o(v^{1-a})\) by the same exclusion for every fixed positive expansion coefficient.

At one parent these are separate local markings **after** the choices of its children. They need not meet the stronger bound \(m^{-\nu}\) on their individual relative sizes, and we do not pass them down to the next refinement. Their total size, as well as the total order of all A, can be paid directly across the entire tree. In a parent band \(l\le m<2l\) the child order sum is \(O(n)\) by the [incomparable-parent accounting](nested_lower.md#3-all-levels-of-the-loss-estimate). Since \(v\ge l^\mu\) and \(t\ge v^a\), the sum of orders of A in this band is \(O(n l^{-\mu a\delta})\). Thus through all the first children below M,
\[
                         \sum_K |A_K|
                               \ll n M^{-\mu a\delta}.           \tag{5}
\]
A site surviving privately off the old exceptional list and these A therefore has the new return and exterior conditions **at every retained step**, at a total extra loss (5). Every such ordinary site has its actual X star in its block. Its current open component has the same actual outside neighbors in K and X, as all missing X incidences of K were marked originally. The return bound at the step is
\[
                       R\ll m^{(a-\gamma)(1-\delta)}
                                 v^{\gamma(1-\delta)}.
\]
The ratio \(R|B'|/v\ll t^{-\delta}\) is paid against the actual child rate. This does not bound the number of ordinary sites that may use one prescribed pair of B' labels, or guarantee a disjoint closing for two different demands at once.

## 4. Arbitrarily slow price scales in the original minimum

There is a global conclusion even when the desired prices are **smaller than every fixed power** of n. Assume the nested and lower-exclusion inputs of §3 on the original 2-connected minimum X, or on one true minimum lobe, of order n. Fix the constants of that selection with
\[
   1/2<\nu<\mu<(a-\gamma)/(1-\gamma),\qquad
                  1/\nu<J<1/(1-a).
\]
One may and will take \(J<3\). There is \(\xi>0\) such that for every integer \(1\le R\le D\le n\), there are actual vertex sets \(T\subseteq Y\) satisfying
\[
 \boxed{\displaystyle
       |T|\ll 1+n R^{-p},\qquad
                   |Y|\ll n\big(D^{-\xi}+R^{-p\delta}\big).}      \tag{6}
\]
All constants are uniform in both R and D. They give the following physical assertions.

1. Every edge meeting \(X-T\) belongs to a proper T passage of price at most R. The same holds at every marking containing T.
2. Every component U of \(X-Y\) has order at most \(D^J\), ambient diameter \(O(D)\), and its **whole label set** M lies in one induced 2-connected subgraph of \(X[Y]\), with all those labels at intrinsic distances \(O(D)\) in that subgraph.
3. In particular every edge meeting U is on a proper passage across U of price at most R whose two ends admit a simultaneous outside closing in \(X[Y]\) of price \(O(D)\). Any pair in M, even without a prescribed quick passage, has the same exterior guarantee. The full X incidence list of an ordinary site of U is present in \(U\cup M\).

We may include the original low site, if present, in both T and Y. For bounded parameters increase the constants and use \(Y=V(X)\) if needed. For large parameters take T to contain all endpoints of the global cyclic R-cover of [the uniform packing bound](expander_all_scale_returns.md#1-a-uniform-scale-bound); no use of a conditional estimate at the order of a retained subgraph enters this first step. It uses the original order n. This gives assertion 1.

Set \(d=\min(D,n^{1/J})\) and use [the nested selection](nested_lower.md#1-physical-statement-and-the-returned-alternative) with \(M_0=\lfloor d^J\rfloor\). Keep the **first children below \(M_0\)**, at possibly different depths. Call each K of order v and with marks B of size b. Their interiors off B are disjoint in X and have full X stars. Their summed orders are \(O(n)\) since \(b/v=o(1)\). The number of vertices not in any such unmarked interior is \(O(n d^{-\xi_0})\) at some fixed \(\xi_0>0\), by the total loss of the nested result. The lower return in its alternative is excluded by hypothesis.

The parent of each K has order at least \(M_0\). Thus
\[
  c d^{J\mu}\le v\le d^J,\qquad
  z_K\le b\le v^{1-a}\le d^{J(1-a)},\qquad
                              b/v\ll d^{-J\nu}.                 \tag{7}
\]
The two strict inequalities \(J(1-a)<1<J\nu\) are used for **different purposes**. In the connected enclosure of [§§2–4 there](expander_sparse_enclosure.md#2-sampling-the-actual-level-tree) at \(\lfloor d\rfloor\), the first inequality pays for the intrinsic low count of K and its logarithms. The input \(Q=4\) suffices by \(J<3\), using the [fixed-power extension](expander_sparse_enclosure.md#6-all-fixed-powers-and-a-2-connected-graph-at-the-original-size). The second inequality pays for the **order** of the installed paths with all original sites B prescribed. We get a connected graph \(S_K\) containing B with
\[
                |S_K|\ll v\big(d^{1-J\nu}+d^{1-p}\big)
                                \ll v d^{-\xi_1}
\]
at some fixed \(\xi_1>0\). The term d alone is paid since \(J\mu>J\nu\).

Use [the 2-connected enlargement](expander_sparse_enclosure.md#5-preserve-the-paths-while-enforcing-2-connectivity), also prescribing **every site of T** in \(K-B\). Write \(t_K\) for the number of these sites. Their total is at most \(|T|\), regardless of repetitions at the marks. The enlargement \(A_K\) has order
\[
            O\big(v^{1-\delta}(1+z_K+|S_K|+t_K)^\delta\big)
\]
and preserves the contact and diameter bounds at \(O(d)\). Hölder gives
\[
              \sum_K |A_K|\ll n d^{-\xi_1\delta}
                                  +n^{1-\delta}|T|^\delta .
\]
This step lets R be much smaller than D. We never charged D separate steps at every marker.

Put into Y the sites outside the unmarked interiors and every \(A_K\). Formula (6) follows using \(d\ge D^{1/J}\) and decreasing \(\xi\) also below \(\delta\). Every remaining component is in exactly one \(K-A_K\), with all outside neighbors in \(A_K\), since its sites have their full X stars in K. This proves 2. Split the passages of 1 at consecutive Y visits to obtain 3. The chosen cycle closes at its actual two labels in \(A_K\); there is no contracted vertex in this comparison.

In particular one may fix any \(0<\rho<1\) and take \(R=\lceil D^\rho\rceil\), paying a fixed power saving in D in (6). One may instead let both scales grow independently and arbitrarily slowly, retaining \(|Y|=o(n)\). These are simultaneous small-volume and return statements for the original minimum, not lower bounds on the expansion of the exposed open components. A large fraction of their edges could still use the very same exterior names.
