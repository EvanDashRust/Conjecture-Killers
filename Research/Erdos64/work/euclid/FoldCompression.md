# How much of an all-family fold obstruction is local?

2 January 2027 UTC. Exact finite implications. Dependencies are the original one-defect comparison, the definition of a proper path in [V867](../../Vivian_Campaign_2026-12-25/Pass-867.md) and the compatibility and loss convention in [V868](../../Vivian_Campaign_2026-12-25/Pass-868.md). See [the ledger](ConstraintLedger.md) for the pins. No price estimate or Broken Chain implication enters.

## 1. A five-child search is complete

Let k true boundary vertices be the labels. The open components are called children. Use only edges touching their ordinary vertices. At a selected family F, an active label has at least one incidence in F. Assign it a single color 0 or 1. A candidate must give each color at least three **active labels**. In addition impose the following path rules.

* Separate the ends of every proper path of price two (a shared foot) and every proper path of price a power of two at least four.
* For any two proper paths summing to a power of two at least four with disjoint ordinary interiors, forbid both pairs of ends being separated.

All paths are simple, use two distinct true labels and have nonempty interior in the selected ordinary sites. Repeated true labels across records have just one color, even in different children. The records need no coordinate order on a spine. If the original test is dyadic-free then the rules characterize precisely a degree-preserving, dyadic-free two-color quotient among assignments meeting the quota. Indeed a proper price two is exactly the duplicate-edge danger. In a simple quotient every new cycle visits one or both merged vertices. Splitting there gives the one-path or two-path rule, since a single visit with the same true label would be an original cycle. Conversely the prohibited paths project to simple cycles when conflicts are separated.

**Selection theorem.** If a feasible family exists, there is a feasible family of at most six children. If each child has at least two distinct true labels, five suffice. Both bounds are sharp for general finite inputs with the specified arity.

Choose three witnesses per color and one incident child for each. Restricting to these children keeps the witnesses and can only delete path rules. For the improvement take an inclusion-minimal feasible family under this fixed coloring, with active counts r and s. Each child must own privately at least r−2 labels of the first color or at least s−2 of the second color, since otherwise its removal preserves the quotas. Count each child on one such side. Private sets on a given side are disjoint. As r/(r−2) is at most three and strictly below three at r>3, six children would require r=s=3. Each of the six labels would then be private to a different child, impossible when a child uses at least two labels. In a full strict test in a 2-connected host the second arity condition holds whenever the rest contains another vertex besides a proposed sole attachment.

For the six-child example take six private singletons each seeing just one separate label. For five, take one central label and five others, joining each to the center by a separate three-edge path. All five are necessary to meet the quotas. There are no powered paths or powered sums and no conflicts. These are finite sharpness examples without a full degree claim. The result bounds a search for **existence** of some feasible family. It does not bound the contact count of one child or imply that a specific large family's minimal inconsistent subformula is small.

## 2. Two-tip obstruction and equal-length pairs

Suppose two proper paths of the same price p, with disjoint ordinary interiors, have p=2 or p a power of two at least four. Each requires separation, yet together they forbid simultaneous separation because their sum is 2p. Their endpoints can overlap. If both true pairs coincide there is already an original cycle of length 2p, an excluded case. Otherwise the two separation rules alone are consistent, and together with this single pair rule form an inclusion-minimal inconsistent system before quotas. In particular every selected family with two distinct triangle tips is blocked regardless of the placement of those tips or their membership in one or two children. Powers of different sizes do not give this argument.

[The explicit six-label instance](two_tips.json) has three tips. Two suffice for an inconsistent core, also with the quota in force. [The certificate](two_tips.drat) checks with [rup.py](rup.py) without importing a SAT solver. A dyadic in this quotient need not lift.

**Physical negative control.** In [positive_bank.json](positive_bank.json), Q=0,...,6 with tips 7,8,9 on edges 12,34,56 respectively. The genuine exterior goes from 0 to 10 by a one- or two-edge arc and from 10 to 6 by a two- or four-edge arc, with disjoint open supports. Thus d=6, [l,u]=[3,6], E=0, W=3, T=3, B=3. Internal cycles in the receiver or the bank have length three or six. Every crossing cycle has length from 9 to 15. No high vertices are adjacent. Every one of the three excursions consumes its own one-unit tip option, so every subset has total gain equal to lost options. Every prefix is eligible. The only family reaching six contacts uses all three tips, and is blocked by the two-tip clauses. The true common vertices of the corresponding quotient four-cycle are the merged colors. No four-cycle exists in the input.

This simultaneous survival is Level 4. The open ordinary sites 7,8,9 all have degree two and the exterior has low sites too. In particular there is no assertion of a full-star one-defect minimum. A proof eliminating this kind of Boolean core must use more than a geodesic, a genuine bank even at saturation, no high-high edge, and the loss budget.

## 3. A stronger comparison in the actual minimum

Let H be vertex-minimum in the one-defect class of order N. Assume the original strict test including labels has order less than N, and the ordinary stars are all retained. Call a child clean if all its ordinary vertices have degree at least three. Let I denote the **number of edges** from a chosen clean family to all its labels. No maximum degree is assumed.

**Incidence theorem.** If I≥5 then the path rules alone, even without either quota, have no satisfying assignment on this family. If an assignment fails because of the two-path rule those two ordinary supports are simultaneously disjoint.

Indeed, under the conflict inequalities, splitting the incidences by color among at most two merged vertices preserves simplicity and each ordinary degree. The larger color has at least three distinct ordinary neighbors. Omit an unused second color. A second color of degree two is the only possible bivalent. If its degree is one, delete it, leaving its single ordinary neighbor with degree at least two and no other damage. In every case this is a nonempty strict one-defect comparison. A dyadic in the pruned graph is still a dyadic in the quotient. Section 1 now supplies the violation. The same argument works for I=4 unless the two incidence degrees are 2 and 2. With only one color, I≥2 suffices on a clean family. A family containing the true defect must retain it in the degree count.

Thus **any three clean children** with at least two labels each already have an obstruction on their own, for all colorings. An arbitrary family with at least six labels either contains a quota-free obstruction on at most three clean children, or has at most two clean children with total clean incidence count at most four and possibly one exceptional child. In the latter assertion, if there is one clean child with five incidences or two totaling five, use those directly. The exceptional child can still be arbitrarily large. This does not assert a bound on the length of a signed circuit or the number of true labels occurring in a minimal path core.

The proof also licenses a **separate** comparison in which the two colors are assigned to boundary incidences individually. No colored hub may receive two edges at the same ordinary foot. A lifted one-hub cycle arriving twice at the very same old label is already an old dyadic and cannot occur. A two-hub traversal between incidences of the same old label can occur in the split comparison, so V867's distinct-label pair clauses cannot simply be reused there.

## 4. Simultaneous three-child consequence

Take any three clean children with exactly two labels each in such a strict test. Write A_i for the *whole actual* proper menu of child i. Independently send one label of each child to each of two common vertices, even when labels belonging to different children had the same original name. Ordinary supports are disjoint and no incidences within one label are split. The two new vertices each have degree at least three. No single-child path can make a new cycle at just one hub. A cycle visiting both hubs using only one child is an old cycle of that same child, since its two labels are still distinct there. Consequently for some distinct i,j
\[
                    (A_i+A_j)\cap\{4,8,16,\ldots\}\ne\varnothing .
\]
This gives a graph on any list of r such children with an edge for each powered sum. Its independence number is at most two, hence it has at least \(\binom r2-\lfloor r^2/4\rfloor\) edges by the triangle-free bound on its complement. There is no need to send all children to the hubs at once. Two children with identical original labels form a nonedge by original avoidance.

Every edge record must be tested on its original contacts. For disjoint Q intervals use the original gains and actual tip losses. For interlaced or nested contacts use two disjoint real connector segments only when they form a single simple cycle. An edge is not a dyadic cycle certificate in H. The same conclusion applies to any prescribed three such bodies with independent interiors and total order after gluing strictly below N. If one body has two incidences at one terminal, the corresponding **two** clean bodies already suffice by the one-bivalent allowance.

## Audit

The small graphs in [check_fold.py](check_fold.py) check the search, quotas and core extraction. [check_bank.py](check_bank.py) independently builds the actual paths for each allowed prefix on its domain. Counts are in [ComputationalChecks](ComputationalChecks.md). Sections 3–4 use actual degree and minimality, which the toy examples do not simulate. Neither gives the original conjecture or an order bound. The unresolved case includes a single high-arity child whose individual incompatible path clauses use overlapping supports, and pairs of disjoint powered paths whose actual exterior cost moves the sum away from the forbidden power.
