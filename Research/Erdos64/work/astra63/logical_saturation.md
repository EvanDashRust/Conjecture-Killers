# An unbounded detour ratio in the logical metric

Use [the class and conventions](logical_extremal_mesh.md#class-and-two-length-conventions). Each original logical site losing any incidence from the 3-connected host is damaged. Under the written splitting, stationary-line, integer and degree-loss inputs, for terminals at logical distance d tending to infinity the physical maximum b satisfies
\[
                              b/d\ \longrightarrow\ \infty.             \tag{1}
\]
This applies for every fixed \(J_0,\delta_0,C,\epsilon\) there. It does not put the shortest physical price in the denominator.

Suppose the limiting infimum \(\lambda\) of that ratio is finite. On **every** sequence realizing \(\lambda\), we first claim an integer interval of physical terminal prices of length \(\Omega(d)\). Length means the difference of the endpoints. Its position is not prescribed. The argument extends [recursive saturation](recursive_saturation.md) without paying an uncontrolled relative error at every recursive level.

## An interval at an extremizer

Assume the longest such interval is \(o(d)\). Put \(M=d^{1/20},J=d^{2/5}\), and fix \(0<\sigma<1/(100(\lambda+1))\). Use the **original** d throughout. In any collection of simultaneously available W turns with physical maxima \(O(J)\), the sum of their widths must be \(o(d)\). Otherwise each offers a genuine unit change and [logarithmic amplification](logarithmic_amplification.md) gives an interval with endpoint loss \(O(J\log(2J))=o(d)\) with all other prices fixed.

At a node write n for logical distance and m for physical maximum. Each node has \(n\ge J/2\), \(m=O(n)\) and every nonroot has at most three damaged logical sites. At each level the sum of n is at most the sum of m, itself at most b by simultaneous substitution. Start with the original pair. Use the [logical moving split](logical_geodesic_split.md) to its last scale D in \([M,kM)\) with k fixed and \(\log_k3<\min(.01,\epsilon/2)\). Use active sections at and above this scale. Among final survivors also discard those with maximum over the terminal threshold \(D^{1.005}\).

Use [the mixed interval accounting](logical_extremal_mesh.md#the-interval-accounting), without requiring that the active sections already cover most of the geodesic. Remove from V the components meeting the selected returns. Let F be the union of components kept, g the length \(n-|F|\), T the sum of selected hub radii. Count R and A as the total **logical** span of selected free and nonfree records in F, respectively. Count O as the sum of consecutive overlaps there. Thus \(R+A=|F|+O\).

At each free span \(r\ge J\) in F recurse on the actual W turn between u and its assigned inward contact. Its logical distance \(n'\) and physical maximum \(m'\) satisfy
\[
           n'\ge r-O(M^{-.005}r),\qquad m'\le(\lambda+\sigma)r .
\]
The first follows from the \(O(D^{1.005})\) logical lead and \(r>D^{1.01}\) at the record's scale. The other span at that start is at least \(r/(2(\lambda+1))\). Since \(m'\ge(\lambda-o(1))n'\), this implies \(n'\le(1-c_\lambda)n\) for fixed \(c_\lambda>0\). It proves the node bounds and gives depth \(O(\log d)\). At one node the recursed spans sum to at most \(2n\).

## Telescoping in two metrics

Count as U the total logical length of final surviving sections wholly outside V and the returns, at logical distance greater than \(M^3\) from any end of a recursed span. Use \(\eta=1/(1000(1+\lambda)^2)\). By [the one-step bills](recursive_saturation.md#one-step-stopping-the-splitting-at-m), now entirely in logical coordinates,
\[
                     g\le(2+6\eta)T+U+e,\qquad \sum e=o(d).             \tag{2}
\]
The protrusions and cut intervals at the end scale cost \(O_k(nM^{-.01})\), the ordinary split, short-span, partner and hub losses \(O(nM^{-\tau})\) for a fixed \(\tau>0\). This uses link **step counts**, the logical lower spans, and the lower prices \(c/2\gtrsim D^{1.02}\) for simultaneous substitutions. The maximum m paying for substitutions is \(O(n)\). In particular all polynomial losses sum to \(o(d)\), as do the margins of total cost \(O(d\log d\,M^3/J)\).

Let \(R_s\) be the sum of free spans smaller than J. These W turns throughout the tree are simultaneously available. They have physical maximum \(O(J)\) and width bounded below by a positive fraction of their span by (1),(4) of [the mesh](logical_extremal_mesh.md#input-from-the-logical-split). Hence \(\sum R_s=o(d)\). The exact identities and physical lower bound become
\[
\begin{split}
 \sum(g+A+R_s)&=d+\sum_{\rm nonroot}(n'-r)+\sum O
                              \ge d-o(d)+\sum O,\\
 b&\ge\sum\left(g+(2\lambda-3\lambda\eta-\eta)T
                         +(\lambda+\xi)A+\xi O\right).                  \tag{3}
\end{split}
\]
Indeed the shrinking errors on large spans sum to \(O(d\log d\,M^{-.005})\). In the price estimate use the selected chains with the nonfree improvements. Replace each large free turn by its child's realization, placing all true leads, whose costs we may ignore from below. The nonfree improvements never alter a recursed turn. Outside F, credit at least one per logical step and the hub return improvement. The constant \(\xi>0\) absorbs the lower-envelope errors on the nonfree spans, by decreasing the positive bonus there. The fixed slack \(\lambda\eta\) covers them on the hub returns. There is **no** lower-envelope subtraction on large free turns at this stage.

All sums on the right of the lower bound are \(O(d)\), and \(U\le g\). If \(\sum U=o(d)\), then (2),(3) and \((2\lambda-3\lambda\eta-\eta)-(\lambda-1)(2+6\eta)>1\) give
\[
                         b\ge\lambda d+\sum(T+\xi A+\xi O)-o(d).
\]
Extremality forces all these sums and then \(\sum g\) to be \(o(d)\), contradicting the first line of (3). Thus \(\sum U=\Omega(d)\).

## A single common pool

Use [the pooled assembly](recursive_saturation.md#pool-the-remaining-sections-once). Retain just the recursed spans in each cover, taking logical P in gaps and reversing it on remaining overlaps. Removing other spans cannot create any new overlaps. The U-sections lie in the gaps, and their extensions by \(o(M^3)\) logical steps stay inside those gaps, clipping to the corresponding owner's P. Across levels, descendant routes occur within the private W regions. An ancestor's U-section operations stay away from the child's entrance on that ancestor's P. A child's own U-section can include its first endpoint, even when shared with an older P. This is a concatenation endpoint and the two generations have disjoint interiors. Lifting distinct logical edges retains privacy. Thus all retained terminal choices in the pool are simultaneous and their maxima sum to at most b.

Continue the [pooled logical split](logical_geodesic_split.md) in these sections. The estimates use logical spans, labels and losses, with simultaneous maxima bounded above by b. Each owner uses its own P and labels. The initial label-incidence and mark costs, the binwise bills \(O(dD^{-.51})\) and \(O(dD^{-.07})\) for the two label counts and the fixed-scale mark bill \(O(dD^{-.03})+o(d)\) are as in [the uniform bills](recursive_saturation.md#uniform-bills). In that calculation the scale D varies below the initial pool cutoffs in \([M,kM)\). The total spine length to which ordinary losses apply is now \(O(d)\) by (3), without a logarithmic factor. The localized alternative is impossible by the logical localization argument applied to the pooled sections. We obtain disjoint active sections of total logical length \(\Omega(d)\) at uniformly diverging scales D at most \(kM\).

Take one on-P arm per such section where available. Else assign an off-P label at each start and within each owner and level discard singleton occurrences. The bill \(O(dD^{-.07})\) per scale bin, times \(D^{.03}\) sites per lost start, costs \(o(d)\). In each remaining section choose a start and a partner at its off-P label. Use as candidate an on-P ear or a paired return in the indicated owner.

Give each candidate value P' equal to the sum of just its one or two **inner physical maxima** \(B_{uj}\). These satisfy
\[
                   c_1D^{1.02}\le P'\le C_k D^{2.04}=o(J)
\]
by [the mixed bounds](logical_extremal_mesh.md#input-from-the-logical-split). The logical span is at most \(2P'\) for large D. For a pair this uses the two distances to the hub on the owner's distance coordinate, each at most its inner maximum plus \(O_k(D^{1.005})\). No bound on a physical access slot is needed. Greedily select by decreasing P', forbidding closed span overlaps and reuse of a hub in the same owner. A selector of value P' blocks sections lying in a logical interval of length \(O(P')\), by the span bound for overlaps and the distance coordinate for repeated hubs. The section lengths are themselves \(O(P')\). The assigned sections are disjoint. Hence the sum of selected values is \(\Omega(d)\).

The extensions have logical cost \(O_k(M^{2.04})=o(M^3)\), so these choices are simultaneous in the pooled assembly. Use actual fixed passages on every lead and every exit. The inner W turns alone have total width \(\Omega(d)\) by the physical margin and each has a unit change. This contradicts the interval test at the start. Hence every extremizer has an interval of length \(\Omega(d)\).

## Exact closure in the successful fold

By [the two exit estimate](logical_extremal_mesh.md#return-at-the-extremal-pair) we may take an extremizer with an extra actual return of length \(o(d)\) in a dyadic-free fold. Use [the simultaneous passages](logical_extremal_mesh.md#passage-mesh-at-every-extremizer) for this extremizer. Their physical maxima \(B_i\) sum to \((\lambda+o(1))d\), their largest is \(o(d)\), and all real connectors together, including the additional return, cost \(o(d)\). Every combination yields one simple physical cycle in this fold.

Each inner turn has an interval of length at least \(\omega B_i\) for some fixed \(\omega>0\). Otherwise the worst such ratio tending to zero gives a sequence of extremizers of diverging logical distance contradicting the result just proved. For small fixed \(\theta>0\) reserve turns of total maximum \(\theta\sum B_i+o(d)\) and use just those intervals there. Their sum has width \(\Omega_\theta(d)\). On every other turn both physical extremes suffice. Each jump is \(o(d)\), so the translated intervals overlap and increase the width by that entire jump.

All nonreserved turns have \(B_i-2A_i\ge\rho B_i\) for their physical minima \(A_i\). A reserved interval costs at worst \(B_i\) in negative excess, and fixed connectors cost their real price. Thus the cycle interval has excess at least
\[
                 \big(\rho(1-\theta)-\theta\big)\sum B_i-o(d)>0
\]
for \(\theta<\rho/(1+\rho)\). It contains a power of two at least four. This contradicts the **successful fold itself**, with no lift back through a virtual edge. It proves (1).

The argument supplies a qualitative statement for fixed real-slot constants. Even a growing price that comes entirely from a single slot need not imply a growing logical terminal distance. A rate for particular pairs, and an application at a single finite minimum, require separate arguments.

## Finite controls

Run `python -B check_logical_saturation.py` and compare [the saved output](check_logical_saturation.txt). The [control](check_logical_saturation.py) compares actual terminal spectra to independent slot sums on small examples, checks a finite grid of the accounting inequalities and reconstructs the full guaranteed length set in the last interval argument. The mock slot graphs can have dyadic cycles. No asymptotic implication is proved by these checks.
