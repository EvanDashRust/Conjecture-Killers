# A quadratic spread estimate with an additive damage term

2 January 2027 UTC. This elementary finite bound is sufficient for the exit calculation in [MovingSlabs](MovingSlabs.md). It uses the powered path count of [Vivian 833](https://github.com/EvanDashRust/Conjecture-Killers/blob/a6354acc1a720dfe6d444aa6a77fdf3d1a7019e1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-833.md), with an additional simultaneous argument for different assigned leaves. No asymptotic signed comparison or ordinary linear count is used.

## 1. Statement

In a connected simple dyadic-free graph of order at most the one-defect cutoff N let z count the sites below degree three. Fix two different sites, with least and greatest terminal prices d and m (unit edges), and write \(k=m-d\). Then
\[
                              m\le128(k+1)^2+5z .                \tag{1}
\]
Here k is the numerical spread, not the cardinality excess. There is no degree bound or minimum requirement on the graph being tested.

## 2. Number of components and chords

Take a longest path P of length m. If \(m=1\) the assertion holds. Every component off P containing no low site has at least two contacts: a sole contact would give a strict comparison on retaining just the component and this contact, pruning the contact if a leaf. Such a component supplies one true passage of power price between two contacts, allowing two. Use an open site adjacent to two contacts, or identify all contacts at one site within the component test. In the latter case this gives a smaller simple graph with all open degrees full and at most one bivalent. The forced dyadic uses the new site and two different old labels since the original graph is dyadic-free.

Keep one chosen passage per full component, and every chord. These together number at most \(12k^2\) by the interval count of V833 §§2–3. To recall the proof, their savings from P are positive, since equality for a powered passage doubles to a forbidden power. In any sublist with attainable saving count \(r+1\), \(r\le k\), two records with equal saving cannot be nested. The inner replacement gives an outer return of precisely the outer power; the chord case follows from simplicity and its shortest possible span for that saving. At any cut edge the records of one saving strictly interlace. Use the first record with each later one in a two-link reversal. The distinct overlaps give distinct savings, so the total cut load is at most \(r(r+2)\le3r^2\), and at most r starts coincide. At a median start in a minimal violating list of size \(n>12r^2\), the wholly left and wholly right sublists each have more than \(n/4\) members. They have saving excesses summing to at most r by independent addition. The two smaller bounds give sum strictly above \(2\sqrt{n/48}>r\), impossible. The cut is between the median start and the next site. The proof uses only the selected private paths, so internal low sites in other components do not affect it.

Charge all chord ends and internal low P sites, costing at most \(24k^2+z\) positions. Assign every remaining internal position to a single adjacent component. At most \(12k^2+z\) components receive any assignments.

## 3. The five-leaf groups

In each component choose a tree with the assigned contacts appended by individual pendant edges. For each pair of these tips the tree distance gives a true substitution in P. The saving is nonnegative and at most k. For three tips in increasing order the saving for the two extremes exceeds the sum of the other two savings by at least two, twice the positive middle leg. Thus at most \(k+2\) tips were assigned to any one component.

Form disjoint groups of five successive assigned tips in each component, leaving at most four others. Call the first, middle and last in one group \(l,x,r\). The outer interval \([l,r]\) and both intervals \([l,x]\), \([x,r]\) have positive savings. All assigned positions across all groups are different.

For any two strictly interlacing tree intervals from **different** components, the overlap is at most k. Indeed using both routes and traversing the overlap backwards produces a simple terminal path whose saving is the sum of the two savings minus twice the overlap. This cannot be negative by longestness. Also any family of edge-disjoint intervals from different components of positive saving has at most k members by simultaneous substitution.

Among the remaining groups take one whose outer interval has the earliest right end w. Discard all groups of that component and every group whose outer interval intersects the chosen interval. Repeat. The chosen groups number at most k by the preceding independent test. At each step discarding the whole chosen component costs at most \(k+2\) groups. All other groups discarded at that step contain w in their outer interval. In particular they use different components from one another, since groups in one component have disjoint outer intervals.

At most \(2k+1\) of these groups have middle tip within k of w. For the others to its left take two with \(x<x'<w-k\). Necessarily \(r>r'\), since \(r<r'\) makes \([l,r]\) cross \([x',r']\) with overlap greater than k. And \(l'>x\), since otherwise \([l',r']\) crosses \([x,r]\) with overlap greater than k. Thus all the left half intervals \([l,x]\) in this list are disjoint. Their savings are positive so there are at most k. By reflection the same holds on the right. This pays at most \(5k+3\) groups per step, including the chosen component.

Summing all payments gives
\[
             m-1\le 24k^2+z+4(12k^2+z)+5k(5k+3),
\]
which implies (1). The linear coefficient on z will be used even when z is the size of an unknown cut. No arbitrary family of paths through one tree was counted as simultaneous.
