# Positive density of bad folded blocks on the skeleton scale

This deduction uses [the packing transfer](packing_interval.md) of [the folded interval result](folded_interval_reduction.md), and hence their written dependencies. It is a uniform necessary condition for large skeletons in the fixed-slot class. It imposes no a priori bound on the orders of the child bodies.

## Conclusion

Fix the real-slot constants J and \(\delta\), any positive fraction \(\xi\), and any fixed positive integers R,d. Then there are constants \(\alpha>0,B<\infty\) and a lower order threshold, depending on these choices, with the following property for every sufficiently large n-site opened logical skeleton of a full physical body below N in this class.

There are at least \(\alpha n\) terminal blocks with the privacy, genuine exit slots and successful folds of [the rank setup](folded_rank_cut.md#setup), with all the following properties together. The size of a block counts its vertices and its retained slot interiors. One can count both real labels as well.

1. Each block has physical order at most B including the two exit slots, maximum folded price \(M>R\), and **no** interval of excess at least \(\xi M\) in that spectrum.
2. Closed blocks including their entries are pairwise disjoint and avoid every selected label. Each selected unordered pair of actual labels occurs at least d times within the family at one common dyadic scale of an arm price including its access. The exponent may differ between groups.
3. The family comes with simultaneous private approaches from a system of disjoint paths, with the labels on those paths. One can include the individual connecting approaches with their whole slots in the physical size bound B. They miss the closed blocks except at the indicated entries. One can also omit the assertion about the paths and accesses and just keep the physical records.

No fixed lower bound on \(\alpha\) as R,d increase is being asserted. Neither similarity of the two labels nor equality of the spectra of records at a repeated pair is assumed.

## Keeping repeated pairs at the path scale

First work with the linear family in units of m from the packing theorem, with folded maxima tending uniformly to infinity and labels in a set Y of \(o(m)\) path sites. Write F for the total maximum access cost and c for the logical circumference of B. In this paragraph we can take c tending uniformly to infinity. Indeed attachments with an exit slot costing more than \(L(c+2)\) number at most \(|Y|\) by [the forest argument](folded_spacing.md#loss-budget-and-preparation). With both exit slots bounded in this way a fixed upper bound on c would bound M.

Let D be the dyadic floor of \(F+M\). We may take \(D=O(m/h)\) after dropping negligible records as in [the packing price bounds](packing_interval.md#charging-large-approaches). For either choice of label y write b for the maximum access price to y, including the exit. We have
\[
                      b\ge F+c/2,\qquad M=O(c^2),
\]
since an internal logical path has at most \(c^2\) steps and its maximum total physical price is \(O(c^2)\). For the latter bound use [the tree cost lemma](path_forest_cost.md) with one path **inside B**, all of whose cycles satisfy the original bound. Thus \(b\gtrsim\sqrt{D}\). Even using the elementary \(O(c^3)\) bound instead would suffice with a cube root.

At any one D the simple graph of available label pairs has degeneracy \(O(\log^2(2D))\). This is [the actual-label projection](median_reflection.md#the-two-incidence-bounds), which uses just full three-socket stars and the upper price bound there. In detail the label-to-label maximum is at most \(2M+O(1)\) by the detour triangle inequality. For this projection the entry may be used internally, as no path turns are required. The unit change, damaged margin, and [logarithmic amplification](logarithmic_amplification.md) bound the circumference in each sufficiently large dyadic maximum class H by \(O(\log(2H))\). At the finitely many smaller maxima use the bounded unit projection. Restrict to any label subset before applying the bounds. Thus there is an orientation with that outdegree.

Delete the records belonging to pair classes of multiplicity below the fixed d at their D. We show these cost \(o(m)\) in total. Orient each of the deleted records toward the head of its oriented pair and use the tail y for the main arm. At dyadic floor E of b, the possible D satisfy \(E\le D\le O(E^2)\). Thus one y is used at most \(O_d(\log^3(2E))\) times at E. Separate the designated labels from the opposite ones by one random coloring across all scales. At each E split into that many classes with private y. The other label z offers two alternative passages with sum at least b and each of cost \(O(b)\) by [the exit cap and common-cycle arc](folded_spacing.md#capturing-both-labels). Its span to the source is at least \((F+c/2)/K\gtrsim\sqrt E\) where K bounds comparison weights.

The [oriented three-tip count](adjacent_weak.md#two-counts-for-the-long-side) applies with [the packing changes](packing_interval.md#order-comparisons-and-genuine-lengths). For precision, outside both bins use logarithmic exponent seven, and use the geometric saving on light pairs. When z is in the source bin, the within-E fine-bin overlay at a small dyadic multiple of \(\sqrt E\) costs \(O(m/\sqrt E)\) per class. All are summable with the logarithmic factor. When z is in the main label bin, orient the inside-bin overlay from y toward the private source, using y sites themselves across all classes and scales. The heavy labels cost a summable \(O_d(m\log^3(2E)/E)\) per scale. Only this final global overlay pays \(O(|Y|)\), once. In the weighted tests take small enough bins that the opposite arm alone pays both gaps. This proves the asserted discard. It keeps or deletes **whole** pair classes at each D.

## Passing to n

For each G let t be the maximum number of disjoint records satisfying the conclusion with threshold R and multiplicity **twice** d, temporarily **without** the upper bound B. Allow any system of disjoint logical paths for the sources and labels, including different numbers of paths. The scale uses the total maximum on the specified access and the folded maximum. No optimality of that particular system is required in the definition of t. If \(t=o(n)\) on a sequence, apply the packing theorem at \(h=t+1\). We have \(m/h\to\infty\). Retain the repeated pairs just proved at multiplicity \(2d\) on the resulting subsequence. There are \(\Omega(m)\) such records with diverging M and hence more than t with \(M>R\), a contradiction. Thus \(t\ge c_* n\) eventually with a fixed positive coefficient.

The sum of all maximum slot prices on the parent is at most \(2Ln\) by logical sparsity, absence of bridges and even-set averaging. The selected blocks, exit slots and accesses use different slots across records. Remove records whose sum of maximum prices exceeds \(8L/c_*\), losing at most one quarter. These bounds on individual prices bound the physical order of each used slot by [the depth-first argument](maximizing_routes.md#at-the-actual-minimum), and the number of slots is bounded since their prices are positive. Thus one obtains a uniform B including the accesses. Remove the surviving members of any pair-and-scale class now below d. In each such class fewer remain than were discarded. Hence a linear number survive. Fixing \(\alpha=c_*/2\) proves the result.

## Review boundary

The [independent audit](weighted_line_audit.md) checks the line normalization, packing transfer and the two uses of density against the cited inputs. Run `python -B check_weighted_line.py` to reproduce [the finite flank and packing controls](check_weighted_line.py) and compare [the saved output](check_weighted_line.txt). These exercises do not prove any of the limit steps.

## Recursive consequence

Take a family of lowest violations at a fixed route threshold A and \(\xi=\gamma/4\) as in [the route conclusion](folded_interval_reduction.md#when-the-parent-is-a-lowest-route-violation). For any fixed larger threshold \(A'\), choose R sufficiently large for the uniform interval theorem at \(A'\). Each bounded selected physical completion must itself violate at its root at \(A'\). All inherited children are controlled at A. There are therefore linearly many private smaller lowest violations at the original threshold, measured in **original logical sites**, with arbitrarily prescribed fixed lower price, upper order depending on that prescription and repeated true exterior label pairs. This is stronger than a decrease along one unspecified branch.

The constants are qualitative. A strict decrease of this auxiliary order is not a reduction preserving the one-defect budget. The bounded-size conclusion at fixed R does not supply a family with R tending to infinity at fixed positive density.
