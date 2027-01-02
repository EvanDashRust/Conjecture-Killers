# A tripod or a unit at a supplied incidence

2 January 2027 UTC. This removes the dependence on the label count and the external degrees in the gcd restriction of [Vivian 872](https://github.com/EvanDashRust/Conjecture-Killers/blob/dfc6ea45/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-872.md). The finite result concerns actual **proper** prices. The arms in the first alternative give three separate pair comparisons. They are never required on a cycle through a common site.

## 1. Finite alternatives

Take a simple dyadic-free physical graph H which is 2-connected. Let U be a nonempty connected induced open set, with its entire actual list Y of at least two exterior neighbors. Keep all edges meeting U. Assume at most one ordinary site of U is below degree three in H. The least price of a proper path (different Y ends and nonempty open part wholly in U) is at least three. Under the [fixed two-spare test](../../astra63/fixed_two_spare_step.md) alone, the gcd of all proper prices divides two. With the [one-spare unit test](../../astra63/spare_unit.md) on the strict comparison order, the following stronger alternative holds at **each** incidence \(xv\) with \(x\in Y,\ v\in U\) of degree at least three in H.

* There are different labels \(x,y,z\), with proper prices \(a_{xy},a_{xz},a_{yz}\) obeying
\[
                   a_{xy}+a_{xz}-a_{yz}=2.                     \tag{1}
\]
Both prices from x use the indicated incidence.
* For every other label y there is a consecutive pair of actual proper prices from x to y. In this alternative the first incidence need not be prescribed.

Require \(|U|+|Y|<N\) for the unit version. For the fixed two-spare version the second alternative gives two prices differing by one or two. The first alternative is unchanged.

## 2. Proof

Suppose first \(|Y|\ge3\). From v seek two paths disjoint off v to different sites of \(Y-\{x\}\) in U with just those possible last incidences restored. If present, the lengths of the three arms are \(1,p,q\) at x,y,z, respectively. The pair lengths \(1+p,1+q,p+q\) prove (1). Otherwise by the vertex fan theorem there is one ordinary site \(w\ne v\) separating v from every other label except x. Use an extra sink joined to all allowed labels, with no internal transit through a label required. A single deleted label cannot suffice since U is connected and at least two labels are allowed.

Let C be the component of \(U-w\) containing v. Its actual exterior is exactly x,w. In the two-label case take w to be the other label and C equal to U instead. Form K from C and its incidences to x,w, without any edge between x,w. Every component of K after deletion of one vertex contains a surviving end, since otherwise it would be separated off in H after that deletion. Thus adding the edge xw gives a 2-connected graph, and all vertices of K lie on its x,w block chain. Indeed any limb off the chain would have only its root as an exit. The same argument excludes a limb at an end.

This chain contains a nonbridge block, since v has degree at least three in K and a chain of bridges alone is a path. In each nonbridge block the passage ends have degree at least two and every interior vertex keeps its entire H star. There is at most one bivalent among those interior vertices. Use the stated test on one such actual block and concatenate with arbitrary fixed routes in the other blocks. This gives two x,w prices with the required difference. No dyadic exclusion is applied after adding the fictitious edge xw.

When w is ordinary, any other label y has a true incident foot in \(U-C\), and that foot connects to w outside C in U. Append one such fixed w,y path, so both prices are true proper x,y prices. This proves the alternative. A proper minimum of at least three excludes an ordinary neighbor shared by different labels. Hence among the used label incidences one has a full ordinary end, since only one ordinary defect was allowed. Relation (1) or the second alternative proves the gcd assertion, including at \(k=4\) and with arbitrarily many single-incidence labels.

In particular any modulus admitting the price data at this incidence must respect the displayed subtraction. No price of two has been inferred by concatenating the three tests.

## 3. At growing minimum, a true unit across every cut

With the [local private-section input](finite_private.md#1-local-lemma), assume \(|H|\le2N\). At every prescribed positive integer j, for the proper minimum D sufficiently large in terms of j alone, **every bipartition** of the actual labels into two nonempty sets has some pair across it on which j independent unit changes are available. In particular the proper price gcd is **one**. This also gives the same conclusion after lifting the choices to high prices in the parent [by two fixed approaches](leviathan_high_band.md#3-two-fixed-links-for-every-new-pair).

Indeed each label has at least one incident foot in U. Two chosen feet for different labels are at distance at least \(D-2\) inside U. Radius \(\lfloor(D-3)/2\rfloor\) balls there are disjoint and each contains at least \(\lfloor(D-3)/2\rfloor+1\) sites by a shortest path to another foot. Thus \(|U|\gtrsim D|Y|\), with no restriction on repetitions of a high label. Mark all labels and the original low site if present. In the actual graph of edges meeting U, the local lemma gives a private bounded open set contained in U with the j independent choices.

For any requested cut, group the opposite classes at two artificial ends and insert a marker edge between them, preserving the actual incidence records. This graph is 2-connected. Removing an end leaves all of U connected and the other end attached. Removing an ordinary site leaves each remaining component of U with some actual label incidence, by 2-connectivity in H. The marker joins the two end sites. Take a cycle in this graph through the marker and one internal-to-U edge incident to the private set. Such an edge exists by connectivity and the bounded size of the private set. Opening gives a simple path between actual different labels. It traverses the private set properly. Make the replacements **after** opening and with the true exterior contacts, preserving its two actual ends. No exclusion statement is used in the artificial graph.

In fact choose the private support repeatedly before receiving the cut requests, marking previous open sites and their contacts. At least \(\Omega_j(|U|)\) disjoint bounded open sets are obtained, since the initial mark count is \(o(|U|)\) and every extraction adds boundedly many marks. Each support separately works on every cut by the same argument. The real label pair can depend on the support and cut. The graph on Y of pairs with an available j-step interval is therefore connected. At a high-band transfer only the actual chosen pair and its fixed approaches are used, so the corresponding high-only price list at the original labels also contains j consecutive unit increments. There is no claim that all the chosen supports are jointly traversable.

[The finite check](leviathan_turn_check.py) tests actual fan identities, ordinary separators, nonbridge fallbacks and ordinary edge coverage for every bipartition in the indicated synthetic hosts. [Receipt](leviathan_turn_check.txt). It tests graph geometry without claiming that the fixtures also satisfy the forbidden-cycle and low-degree hypotheses.
