# Absolute half-density loss controlled by circumference plus width

31 December 2026 UTC. A short counting argument using [width rank](width_rank_budget.md) and [the ordinary pole geometry](general_pole_geometry.md). It applies even at an unqualified root. It is useful when the body's own scale is much smaller than the common scale of a larger opening.

## 1. Formula

Work strictly below the one-defect minimum N. For an actual ordinary raw, or an actual nonbare serial slot with genuine leads and identifications, write A for the true terminal prices, \(p=\max A\), w for its largest consecutive integer interval width (difference of endpoints), and L for the maximum marker-free logical circumference in its own derivation, increased to three. Then
\[
                     |A|-1\ge p/2-C(L+w) .                      \tag{1}
\]
Both the width and logical scale in (1) are local. They can be replaced by any respective upper bounds. More generally for a list of independent actual raws with nonnegative spacer count u, r raw terms and simultaneous summed menu \(A=u+\sum A_i\), the right hand side may be reduced by \((u-r-1)_+/2\). In particular no factor \(\log p\) multiplies the loss in (1).

## 2. Expansion at the actual width

Use [the independent list test](width_rank_budget.md#1-bounded-rank-along-a-descent) with this w. Whenever a collection of true raw menus adds up to translation inside A, there are only constantly many members of maximum above w and the sum of all other maxima is \(O(w)\). Indeed they have the uniform linear excess cardinality and unit changes by [ordinary terminal counting](linear_terminal_unbounded.md) and [unit passage](spare_unit.md). This count uses no closing choice on the outside of A.

Choose a maximizing traversal throughout. Expand each raw occurrence with maximum greater than w on **one** such traversal, expanding only those children with maximum above w, until there is no such child. Regard the original serial list as one formal root, using a one-term list even for a single raw if desired. Only nonbare child occurrences on the chosen traversal participate in this tree.

* The unexpanded small terms of maximum at most w across the entire frontier have summed maxima \(O(w)\). They are mutually independent by construction, and fixing every other price places their sum in A up to translation. In particular their total number is \(O(w)\).
* The leaves of the expanded raw tree, meaning expanded raw occurrences having no expanded child on their chosen traversals, have count \(O(1)\). The **whole menus** of these leaves add up to translation inside A by fixing everything outside them. This is a different test from the previous one. Hence there are only \(O(1)\) branching vertices in the tree, counting the formal root as needed, and \(O(1)\) chains of unary steps between these special vertices.
* On each such chain, among nonplain steps with exactly one expanded child, the sum of movement maxima t over \(t\le w\) is \(O(w)\), and only \(O(1)\) others occur, by [width rank (1)](width_rank_budget.md#1-bounded-rank-along-a-descent). Use the argument with the external width cap w even if a smaller entry width would be available. Explicitly the independent unit-pair list test uses this cap on the whole descent, and the bounded two-step movements combine with a final raw unit pair under this same cap. For each unary node on the maximizing traversal the movement maximum is the difference between parent and selected child maxima, since the whole outside movement is compatible with the chosen child. A plain step is exactly the case of two unit leads and one continuing raw in a parallel alternative.

For a leaf, a branching step, or a remaining unary nonplain step of movement maximum above w, the number of bare edges in the chosen **logical** terminal traversal is \(O(L+w)\) by [width rank (5)](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw). The same bound of course holds for the whole logical length and for a parallel decision. At each of these boundedly many steps, a nonbare slot with r' raw terms contributes at most \(r'+1\) real unit edges. Summing these r' costs over just the indicated steps is \(O(w+1)\): small frontier occurrences were counted above, and the total number of expanded children of the indicated steps is bounded by the tree count. Thus all true unit costs on these steps total \(O(L+w)\). The initial formal root adds at most \(r+1+(u-r-1)_+\) units and r is bounded by the small-term and expanded-child counts at that root.

It follows, writing a for the total number of plain steps in this tree, that
\[
                  p\le 2a+O(L+w)+(u-r-1)_+ .                  \tag{2}
\]
All charges other than plain steps and the formal root are upper bounds on costs already on the particular traversals. There is no payment here for the sizes of the unused alternatives.

## 3. Counting the plain gains

At a plain step the continuing raw contributes its whole menu translated by two. The other alternative either is a direct unit or has a true power price P by [the cap comparison](interrupted_alignment.md#4-application-to-actual-nested-steps). A unit is outside the translated continuation. Equality there with a power \(P\ge2\) would give the dyadic \(2P\) by traversing the two separate alternatives, impossible. Thus at this step the excess cardinality (cardinality minus one) increases by at least one over the continuing raw.

At all other steps, including the formal root, the excess cardinality is at least the sum of the children's excess cardinalities by ordinary addition in the integers on a single fixed parent traversal. This argument counts all the individual plain gains in the tree, so \(|A|-1\ge a\). Equation (2) proves (1). If no raw was expanded, the small frontier and units already prove (2).

In particular, in the [lowest macroscopic opening of a width failure](width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure) the **absolute** loss from half in every one of its nonbare slots is \(o(M)\), uniformly, even when the individual maximum exceeds M by an unbounded factor. Indeed each menu translates into the top menu on a suitable traversal, so its width is bounded by the common \(o(M)\) cap. All its lower logical circumferences are uniformly \(o(M)\). No claim about interval starts or prefixes follows just by discarding the high end of the menu.
