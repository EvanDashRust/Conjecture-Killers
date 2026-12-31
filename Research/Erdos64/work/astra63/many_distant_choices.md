# Too many different distant choices at the same stations force a progression

31 December 2026 UTC. This is an auxiliary path lemma for [the degree argument](repeated_receiver_degree.md). The number of menus needed for [bookend interpolation](bookend_interpolation.md) depends on the density of two end sets. One cannot choose more and more labels by successive pigeonhole losses in the density of the starts. Instead the first four useful labels will be kept fixed in the selection, and the other labels are allocated only after localizing the positions.

## 1. Setting

Let M tend to infinity. Take two disjoint rails X,Y, oriented from the ends of an omitted marker e toward the ends of a real reserve g. Restoring g gives a terminal path. Any two disjoint through paths in either pairing from the e ends to the g ends can use the same real reserve. All these end prices are available up to a common translation in an integer set of longest consecutive width \(o(M)\). The reserve independently offers consecutive runs of diverging width. Use held physical prices on both rails totaling \(O(M)\).

At distinct sites x of X there are records. Each record allows several alternative proper transits to labels on X or Y. An actual use of a record joins just its two specified rail tips, with no other rail or reserve visit. All choices on different records are private off the rails and mutually independent whenever the tips and rail paths fit. No label is a station. A transit can be used in either direction. At a single station different alternatives need not be disjoint.

The following simultaneous conditions are **impossible**, even allowing different subsequences of the setting for each fixed integer r.

* For arbitrarily large fixed r there are at least \(\alpha M\) records, \(\alpha>0\) independent of r. Every record has r different available labels in one direction. This means either all labels before their starts on X, all after their starts on X, or all on Y, the same case for the list. For labels on X each must be at physical distance at least \(\lambda_r M\) from its own start for some fixed \(\lambda_r>0\).
* In total use just boundedly many labels, with the bound allowed to depend on r. Every chosen transit costs \(o(M)\) uniformly for fixed r. Only one price per station and label is needed except at **four designated labels common to all these records**.
* For each of those four labels and each record, there is a price menu of maximum p with at least \(c p\) different prices for that transit, \(p\ge1\), with \(c>0\) independent of r. The maxima may differ by record and label and must be uniformly \(o(M)\) as well.

The constant in the \(O(M)\) held rail bill is uniform in r. In this statement all supported edits, including the ones below with a fixed proper transit used as a shortcut or with two as an exchange of tails, have to be genuine terminal templates. In the application these are private paths in a fixed skeleton opening with the two marks.

## 2. A local interval for a finite list of types

Choose a sufficiently large fixed k depending only on \(\alpha,c\) and the uniform rail bound; its required lower bound is justified in §5. Use \(r\ge 10k+10\). Give each of the selected starts a type recording its r labels by their rail indices in the list of possible labels, including the four designated ones. Thus there is a finite alphabet at this fixed r, however large.

Find a contiguous portion of X of length \(\Theta_{r,k}(M)\), shorter than \(\lambda_r M\) in the same-rail case. Split it into \(q=4(k+2)+2\) consecutive cells of equal physical size, up to integer rounding. There is a family of types present in **every** cell, having at least \(\theta B\) starts in each cell in total, where B denotes cell size and \(\theta>0\) is independent of k,r. This assertion needs no regularity of station placements.

Here are details. Rescale physical coordinates by M and pad to a fixed interval \([0,C)\) containing the rail. Subdivide repeatedly into q equal parts. Take a subsequence with limits of all individual type counts divided by M at every fixed subdivision depth. Divide these limits by cell length to get vectors of densities. Their entries are nonnegative with sums at most one, by distinct integral starts. Parent vectors are averages of child vectors. At each depth take the average squared Euclidean norm of these vectors. This is at most one and increases by the average squared distance of a child from its parent. Thus the increases tend to zero.

At every depth a fixed positive proportion of parents has total density at least \(\alpha/(2C)\). Choose a sufficiently fine depth that some such parent has **every** child vector within \(\alpha/(16CJ)\) in each entry of its own vector, where J denotes the finite alphabet size. Indeed the fraction of parents violating this requirement is at most q times the average squared increase divided by the squared tolerance. Choose this depth also so the parent is shorter than \(\lambda_r\) when needed. Keep types of parent density at least \(\alpha/(8CJ)\); their sums in every child are at least \(\alpha/(4C)\), and every retained type occurs at positive density in every child. Passing back to the finite graphs gives the assertion with \(\theta=\alpha/(8C)\). The parent may extend into padding. Use only its rail sites and trim later ranges at genuine rail vertices. All the indicated starts exist. Cell size B is a **fixed positive multiple** of M up to rounding, although this multiple can be very small.

## 3. Making the labels available on one passage

Use the union of the label sets of the kept types. We give up at most two labels to make **all** the others external to an edited path. The path retains \(4(k+2)\) consecutive cells of the parent unchanged and retains g as a separate reserve.

* If the labels are on X after their starts, they are all after the parent by the separation assumption. Take a start in the last cell going to the last label on X. Use this one jump on X, skipping all the earlier labels. Retain the first \(4(k+2)\) cells. For labels before their starts use the analogous jump between the first label and a start in the first cell, keeping the last \(4(k+2)\) cells.
* If the labels are on Y, use a start in the penultimate cell going to the last label on Y in its orientation toward g, and one in the last cell going to the first label on Y. The X prefix continues over the first transit to the Y suffix. The Y prefix goes over the second transit in reverse to the X suffix. These disjoint paths use neither the open Y gap nor the X gap between the starts. Restoring g gives one terminal path containing the first \(4(k+2)\) cells and omitting every nonextreme label.

The necessary starts exist because each kept type occurs in every cell. Fix the prices on these one or two transits. No open record to be used below meets either chosen transit or the fixed path off its own start. The two end sets and the middle bins will now be constructed **on the same held portion of X**.

## 4. Two dense end sets and many signed choices

Make \(k+2\) successive bins of four cells each, trimming to actual rail sites so the bins have disjoint vertex sets. Intervening steps stay fixed. Each bin path length is at most \(4B+O(1)\). Up to two labels were used on the exterior. Use two remaining designated labels, one at each end bin. In such a bin use a fixed fourth-cell start z as anchor to this label, with one fixed transit price. From any kept second-cell station x jump to that label and back to z, using the available prices of the designated arm at x. With an additive constant independent of x the bin prices include
\[
                             \bigcup_x (x+A_x)
\]
where \(\max A_x=p_x\) and \(|A_x|\ge c p_x\). The cardinality is at least \(c\theta B/4\). Indeed take disjoint closed intervals \([x,x+p_x]\) greedily by decreasing length. Their threefold enlargements cover all tested x and cost at most \(4p_x\) integer positions per selected interval. Take the corresponding prices on just the disjoint intervals. All costs are positive integers.

Choose different guard labels for the k middle bins from the unused labels of just one kept type. In each such bin choose a first and a third cell occurrence of this type. Use their guard label as a detour from the first site a to the third-cell site b at fixed price h. Each kept second-cell start still has at least \(9k\) labels available outside all these reservations. Assign every remaining label independently and uniformly to one of the k middle bins. The expected number of second-cell starts that receive no label in their own bin is at most \(k(B+1)e^{-9}\). More precisely, in a bin with m such starts the expected lost fraction is at most \(e^{-9}\). Thus some allocation keeps at least half the tested starts in at least \(k/2\) bins. No independence among the outcomes at different starts is needed.

In each of these bins each retained x may use one such label, with a fourth-cell anchor z of its own type. Keep a fixed price for this jump. Let A be the price menu of the bin using just the following alternatives over all those starts. One can jump from x to z and otherwise go straight. Or one can first go to a, take its guard to b, return along the rail to x, jump to z at exactly the same price and finish. The order \(a<x<b<z\) gives simplicity, since the guard label and moving label are different. Thus
\[
                              2x-a-b-h\in A-A,
                      \qquad |A-A|\ge \theta B/2.                 \tag{1}
\]
Here k is fixed *before* M grows. Since all used jump prices are \(o(M)=o(B)\), both the end menus and all these middle menus lie in \([0,6B]\) for large M. A single option uses at most two jumps. A shared anchor or other station is never needed twice, and different bins have disjoint available labels and disjoint records.

## 5. Interpolation

Each retained middle menu has difference gcd at most \(32/\theta\) by (1) and the bound \(12B\) on its difference range. Choose a common gcd d on a positive fraction of the bins, with coefficient independent of k. Fix the others. In each of the two dense end bins keep a largest residue class modulo d. Translate all chosen menus down to their minima and divide by d. They are in \([0,6B]\), the end sets still have at least \(c\theta B/(4d)\) entries, and (1) still gives the same lower count on the normalized difference sets.

Apply [bookend interpolation](bookend_interpolation.md#1-local-growth) with scale B, height factor six and signed order one. For instance take an interval of length \(30B\) with fewer holes than either normalized end-set size, using the first end set and a bounded number of middle menus. Adding the second end set gives a full interval of width at least B. The number of middle menus needed is bounded solely in terms of the displayed densities, independent of k and r. This justifies taking k sufficiently large at the start. Restore d and all translations, holding unused choices fixed. Since all choices are simultaneous on the edited terminal path, the reserve at g fills the fixed bounded step. This gives an interval of width at least B, contrary to the hypothesis. No two alternative price choices of a record have been used at once.

[Finite checks](check_many_distant_choices.py) and [receipt](check_many_distant_choices.txt) cover the three label positions, simple paths with the same reserve, density refinements and nested thresholds. The limiting and interpolation arguments are mathematical proofs, not finite enumerations.
