# A matching of identical chambers and the positions of all forced turns

This is a separate consequence for the matching scenario. Use the actual [one-defect minimum](terminal_comparison.md#exact-reduction) H of order N. Suppose a matching of vertex-disjoint closed chambers is already supplied. Each chamber F has two nonadjacent bivalent terminals, every other site has degree at least three with its whole H star retained, and no chamber contains the old defect q. Both terminals are at least cubic in H. Assume the chambers are isomorphic with their terminal pairs and omit at least two host sites apiece. They need not be maximal among bodies. No estimate for extracting the matching is needed here.

Write L for their common internal terminal prices. As in [terminal comparison](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths), the differences in L have gcd one. In particular this uses the comparison below N, which is available for F itself. A shared exponent for different offers is not assumed.

## Choosing the adjustable ends

Use a fixed value \(\sigma\in\{0,1,2\}\) of the number of terminals cubic in H. Limit attention to a subfamily with no single exterior edge between its chosen chambers' terminals. This last restriction is inexpensive if necessary. The graph of such conflicts has every induced subgraph with at most twice as many edges as vertices. Indeed the high terminals are independent and each cubic terminal has just one exterior incidence. Hence five colors suffice by successive removal of vertices of degree at most four. One may leave every unchosen chamber fully in the exterior.

At a cubic terminal include its single exterior edge in the link and put the attachment at its outside endpoint. At a high terminal use the terminal itself. The two attachments of one link are distinct. A common outside endpoint at two cubic ends would give a two-edge return, contrary to the fresh-marker test (1) of [the simultaneous link reduction](shore_links.md). For a single cubic end coincidence would require the terminal edge, excluded here. Distinct links can meet at attachments, including repeated outside sites. No interior site of a link is used by another. The whole link menu is
\[
                     A=L+\sigma,\qquad a=\min A,\quad b=\max A .
\]
Use the real exterior with all link interiors omitted. A potential cycle is one exterior system together with one traversal per used link, yielding one simple cycle. Equivalently replace links by marked edges for recording, allowing a marked edge parallel to an ordinary edge at this stage. A two-edge circuit in the record is allowed when its two true passages form a simple cycle. All choices of actual passages are independent. The order comparison below is on simple physical graphs, not on this recording multigraph.

## Independent smaller comparisons

For \(\sigma\ge1\), at **each** link independently contract any number \(s_i\in\{0,\ldots,\sigma\}\) of its included exterior edges. The total order decreases by \(\sum s_i\). At a common attachment one may contract several such edges. No loops or parallel edges arise after the contracted edges themselves are removed. The contracted cubic terminal had only that one edge off the chamber, no two terminals of a chamber can land at the same outside site, and all its true interior neighbors are private. At the attachment each contraction increases the degree by one. Even if q is an attachment the minimum requirements still hold. Every nonzero assignment is therefore a strict comparison and forces a dyadic cycle.

For \(\sigma=0\), independently retain each chamber or replace it by an identification or a single edge. All poles are high and distinct. There is no exterior common neighbor of any identified pair, by the same fresh-marker test, and no ordinary edge between any two selected poles. The [zero-contraction proof](shore_contraction.md) applies to these disjoint pairs without any maximality assumption. Each changed high end loses at most one incidence before the optional contraction. Every nonidentity assignment again gives a smaller simple one-defect comparison.

A forced dyadic opens to a simple cyclic record C of the original graph. In the positive-\(\sigma\) case the contracted exterior links only moved the attachment of a private chamber. A crossing cycle must still take one entire terminal passage. An internal chamber cycle lifts without alteration and so is never the witness. In the zero-\(\sigma\) case insert the formal zero step whenever two different labels of an identification were used on entering and leaving it. An identified site is visited only once, so this is again simple. The unit changes use actual single edges. In both cases restoring all original interiors supplies one simple cycle for **every** choice from A on the used links.

## Exact restriction to a bounded neighborhood of the two extreme prices

Use ordinary integers. Set
\[
        \Delta=A-a,\qquad h=b-a,\qquad C_0=h^2 .
\]
Let an opened witness use t marked links and have exterior length d. For \(\sigma\ge1\), put \(r=t\) and let j be the sum of the contracted charges \(s_i\) on these t links. For \(\sigma=0\), let r count the retained chambers on them and put \(j=\sum(a-c_i)\) over the others, where \(c_i\in\{0,1\}\) is the replacement price. In both cases \(j>0\) and for the actual dyadic D one has
\[
            D=d+ta-j+u,\qquad u\in r\Delta,\qquad
                         u-j\notin t\Delta .                     \tag{1}
\]
The convention is \(0\Delta=\{0\}\). The exclusion is exact physical avoidance in H.

For completeness, \(t\Delta\) contains every integer between \(C_0\) and \(th-C_0\). The residues modulo h are generated by \(\Delta\) since its gcd is one. In the directed residue graph from zero, a shortest representative of any residue uses at most \(h-1\) increments and costs at most \(h(h-1)\). Use these, then enough copies of h to reach the target, then zeros. The upper bound on the target ensures room for those copies. This works also for \(h=1\).

Consequently every single witness obeys at least one of the following two options.
\[
 \begin{array}{ll}
 \text{lower end:}&u<j+C_0,\\
 \text{upper end:}&(rh-u)+(t-r)h+j<C_0 .
 \end{array}                                                     \tag{2}
\]
In the first case fewer than \(j+C_0\) of its retained transit choices exceed their own minima. In the second case fewer than \(C_0\) fall short of their maxima. These are restrictions on the actual cycle, not just comparisons with the full range of possible lengths. For a change of one chamber, j is bounded solely by A. For **any** collection of changes with \(j\ge C_0\), the upper option disappears.

There is a further semigroup restriction on the upper option. Put \(\Delta^*=b-A\). When \(t\ge C_0\), this option requires that **j be a gap of the additive semigroup generated by \(\Delta^*\)**. Indeed the old deficit from the top is
\[
                          (rh-u)+(t-r)h+j .
\]
The first two summands belong to that semigroup. If j also belongs, the whole deficit is a nonnegative integer below \(C_0\) in the semigroup, so it can be made with at most t summands by omitting zeros first and then padding. This contradicts (1). In particular \(b-1\in A\) rules out the upper option for these t. At the lower end, if \(a+1\in A\) and \(t\ge C_0\), one must have \(u<j\), since any nonnegative \(u-j<C_0\) is then obtainable. Thus when both immediate neighbors are present at the two ends, any comparison with \(j=1\) forcing a cycle with at least \(C_0\) marked links forces **every retained chamber transit to have its true minimum price** after restoring the contracted attachment edges.

## What this comparison leaves open

Neither the matching nor (2) places a lower bound on t for the chosen dyadic. A witness can use very few other chambers, or use many at prices concentrated at an extreme. Ignoring the upper option when \(b-1\) is missing would be unsound. Linear supply of one bounded type does not by itself justify replacing the witness by one meeting a positive fraction of that supply.


The companion `check_shore_identities.py` checks the interval and the two end restrictions on small integer sets with normalized widths up to eight, including the upper gap test for up to three different positive shifts at each t. The [receipt](check_shore_identities.txt) records the 25,428 set-size instances. This is a control of the arithmetic and uses no graph-order search.
