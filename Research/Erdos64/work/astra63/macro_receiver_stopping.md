# Stopping at a marked linkage with submacroscopic private prices

31 December 2026 UTC. This combines [the macroscopic receiver calculation](macro_receiver_degree.md) with [the lexicographic marking and the three-contact depth bound](large_three_socket_descent.md). In particular one need not assume that a later occurrence again has a positive fraction of macroscopic components. No fold has to be a new width failure for this stopping argument.

## 1. Statement

At the lowest macroscopic opening of a width failure use the notation, comparison and score of [long marked linkage](long_marked_linkage.md#1-results). Suppose
\[
                             \Delta(R)=o(M^2).
\]
After passing to a subsequence, there exists a choice of reserve g with diverging maximum, either the standard or the lexicographic linkage, and a consecutive portion I of one of its rails with \(|I|=\Omega(M)\), to which the sparse bins and [the local service bound](large_three_socket_descent.md#4-transfer-of-the-linkage-estimates) apply. On this choice, for every fixed \(\delta>0\), only \(o(M)\) **different fresh sites in I** touch components W of the sparse cut with \(b_W\ge\delta M\).

Here \(b_W\) is the **whole proper maximum**, allowing any two actual contacts. One can thus put \(b_W=o(M)\) uniformly after \(o(M)\) losses in the fresh sites. In particular the necessary linear bank of W with different assigned fresh sites in I may be taken with
\[
                            b_W\to\infty,\qquad b_W=o(M).
\]
We do not count the number of W reusing just one fresh contact. The bound is at one stopping linkage, not necessarily at a prescribed initial pair.

## 2. A macroscopic list yields three admissible children

Take either the starting opening or a parent U of [the three-contact descent](large_three_socket_descent.md#3-a-linkage-inside-a-chosen-large-region). At a parent include all its external contacts in the sparse sets and take I strictly inside U as there. In a linear list of distinct fresh sites in I with some W of price at least \(\delta M\) each, take one witness per site and thin to different W at cost at most four by the sparse bins. Their assigned sites x are distinct. Each W is inside U, since the boundary sites were omitted in forming components. Drop all W having any edge to an external contact of U. Their number is at most four by the total incidence bound, not by the degrees of the contacts. At the top use the ordinary maximum-score objective instead.


Every selected W supplies a proper x-to-contact price at least \(\delta M/2\), by reaching a longest proper passage from x at a first internal hit and taking the longer half if necessary. The individual slot reduction and the bounded-list argument of [macro receiver degree §§1–2](macro_receiver_degree.md#2-reducing-to-boundedly-many-high-labels) apply unchanged. To check the optimization hypothesis, the only use of maximality in those paragraphs is to bound starts going to a **common off-track** site with score \(\Omega(M)\). The site and the arms through the two W, and the joining portion of I, are all inside U. Replacing this portion through that site alone would improve the first objective if it gained score. Consecutive stations with these arrivals are thus separated by \(\Omega(M)\) score on I; there are only boundedly many for each such site. The number of off-track sites in the sparse cut is sublinear. This works at every fixed positive threshold, including the smaller one used to define the low contacts. The on-track list uses only the arbitrary-path bound in the original opening.

Consequently, on thinning further we have a common actual track receiver y for the macroscopic prices. Each proper x,y passage gives an actual terminal path in the original opening, regardless of lexicographic optimality. The degree alternative is impossible. Thus [the long last sections](macro_receiver_degree.md#3-the-long-last-section-and-the-incidence-count) give a linear list of three-contact regions D with a second fixed actual track label z and a joint v per D. All the slots touching these regions have maximum \(o(M)\), and each D has a macroscopic proper passage. These are genuine subregions of the original R.

Here are the neighbor checks on choosing any three of these D's.

* The joints are different and the open regions are disjoint and nonadjacent. A joint belongs to its own W or is that W's distinct assigned start x. Neither y nor z is a joint since starts in the bounded list of high labels were omitted. At an internal joint the true x-to-low core path through it has two different neighbors outside D. If one is a low label, the actual edge to that label is restored; the artificial sink never counts as a neighbor. A joint equal to x has two neighbors on the rail. None of these neighbors lies in another of the selected D's.
* The incidences into y and z are single. Each of these labels has arbitrarily many distinct neighbors from the other retained W's, so at least two untouched neighbors even after the simultaneous compressions. Each D has at most four exterior incidences in all. All its contacts and its interior are within U at a nontop step.
* The original marker ends are not in the open D's. They cannot be the common y or z at large order by their degree, and the assigned starts are fresh.

These are exactly the hypotheses on children in [the bounded-depth theorem](large_three_socket_descent.md#2-bounded-depth), including the conditions after simultaneous compressions. No bound on the price between two **fresh** contacts was used.


## 3. Stopping quantifiers

Begin with the initial opening. On each node being considered fix the reserve, the linkage and its sparse bins and portion I before testing the conclusion. If at every fixed threshold the asserted count is sublinear, stop. Otherwise retain a subsequence and a fixed threshold where the count is linear, with coefficients allowed to depend on this node. Section 2 supplies three children in the same R. Apply the same test inside each child using its own lexicographic objective as in [the original stopping rule](large_three_socket_descent.md#5-stopping-rule). At any stage a stop suffices, and we keep the relevant linkage and assignments on the retained subsequence. A finite number of choices already made is preserved by further subsequences.

If there were no stop, we could thus build the prohibited ternary tree of the fixed depth in that theorem. This is the contradiction. At a stop a diagonal choice of \(\delta\) decreasing slowly to zero proves the uniform version. The local version of [long private service](long_private_service.md#1-statement), with the lexicographic transfer cited in §1, still requires linear many assignments with \(b_W\) diverging, even after this sublinear loss. Hence that assertion and the upper bound apply together.

The argument does not rule out a quadratic-degree opening. The constant depth comes from the earlier genuine independent price choices, even for unequal scales among different leaves. There is no claim of a predetermined lower coefficient at subsequent nodes.
