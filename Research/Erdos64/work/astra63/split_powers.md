# Power prices on both sides of a four-edge cut

This is an exact finite use of the [power-ear comparison in Vivian 318](https://github.com/EvanDashRust/Conjecture-Killers/blob/422d197/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-318-Addendum.md) and [its one-incidence avoidance in Vivian 319](https://github.com/EvanDashRust/Conjecture-Killers/blob/c28e0ac/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-319.md). It also uses simultaneous physical passages in a four-port body. All prices count edges. Call \(1,2,4,\ldots\) powers, and only \(4,8,\ldots\) dyadic cycle lengths.

Let H have an actual four-edge cut with sides X and Y. Suppose H is simple and dyadic-free, with all degrees at least three, and each of the four inward ports distinct on either side. Use indices 0 through 3 consistently across the four real cut edges. Require the [one-defect comparison](terminal_comparison.md#exact-reduction) through order \(\max(|X|,|Y|)+1\), inclusive. This holds in the **defect-free** branch at the actual one-defect order minimum N. It would also apply in any other occurrence satisfying the explicit order and star conditions. To apply the comparison only on one shore, it suffices that this shore have the stated full degrees counting the cut and order plus one below N. An old defect on the tested side is not automatically admissible.

## Result

Except for the specific alternative below, H contains a simple physical cycle across this cut of length
\[
                            P+Q
\]
where P and Q are powers and one entire summand is paid on each shore, including a distribution of the actual cut edges. The cycle meets the cut either twice or four times. The two-power certificate records **actual port roles** and simultaneous interior disjointness. Equal powers immediately give the forbidden dyadic. Under the avoidance hypothesis these powers must always be different.

For a shore U and a pair ij of its ports, let \(S_U(ij)\) be the subset of \(\{0,1,2\}\) of shifts t such that an actual simple i,j path has price \(\ell\) with \(\ell+t\) a power. Let \(T_U(M)\) consist of the shifts in \(\{0,1,2,3\}\) where **two vertex-disjoint paths** forming the fixed matching M have total price plus that shift a power. A missing matching has empty T. The simultaneous alternative is allowed to change with the shift.

The only alternative to the asserted compatible power payments is the following, up to relabeling.

* On X the three pairs 03,12,23 offer **all three** single shifts and the other three pairs offer none. On Y the three pairs 01,02,13 offer all shifts and the others none. These two support graphs are complementary four-vertex paths.
* On **both** shores, for each shift \(1,2,3\), the matching \(01|23\) offers this paired shift. Neither other matching on either side offers any of those three shifts. Thus the two powered matching menus agree in the **one way that would leave two separate circuits**.
* Every pair with no single shifts has distance at least five, or is disconnected. On any side whose inward ports are bivalent, **no two ports are adjacent**.

This alternative asserts the absence of a common compatible payment from the tested masks. It does not claim that the masks are realizable by actual shores.

## One-label tests with independent lead choices

On a tested shore U omit any one of the four ports, marking its other three. Give each marked port i a charge \(\epsilon_i\) of zero or one independently. At charge zero identify the port with a new center z. At charge one add an edge to z. Every nonport keeps its old degree, each incident port not identified now has degree at least three, and the omitted port is at least bivalent. The center has degree at least three unless an adjacency collision has occurred.

If two identified ports were adjacent, their old unit edge already has charged price one. Two identified ports sharing a neighbor have charged price two through it. A newly added edge parallel to an existing edge gives two using that old edge between a zero and a one. In all other cases the comparison is simple and has at most \(|U|+1\) sites. Any dyadic must pass through z. If both incidences represented the same marked port by an identification this was already a physical cycle. Otherwise the opening gives a simple internal path plus exactly the prescribed charges at its ends. We have proved, **on each triple and for all eight assignments**,
\[
              \exists i\ne j:\quad
                        \epsilon_i+\epsilon_j\in S_U(ij).          \tag{1}
\]
In particular one may keep a zero-charged third port from occurring internally on such a path. The all-one instance is the fault-tolerant apex comparison.

## Tests using two marked joins

Let L be any partition \(ij|kl\). Give these two pairs costs \(t,u\in\{0,1,2\}\), forbidding \(t=u=2\). Cost zero identifies the two ports, cost one adds their edge, and cost two joins them via a fresh bivalent. When
\[
                     t\notin S_U(ij),\qquad u\notin S_U(kl)
\]
the two individual comparisons would not give powers. In particular no zero pair is adjacent or has a common neighbor, and no cost-one edge is already present. Simultaneous zero pairs might make two old edges parallel. These edges were disjoint by the common-neighbor test and give an actual opposite matching of total price two. No other duplicate or loop is possible.

In the simple case every nonport stays full. A cost-zero joint has degree at least four, each other port is full, and at most one new bivalent occurs. The comparison has at most \(|U|+1\) sites. Any forced dyadic must use both new joins since a single one was excluded. At each cost-zero joint a traversal incident twice to the same original port would lift with that join unused, contrary to the same single-join or old-cycle exclusion. Cutting at both joins therefore gives two simple vertex-disjoint physical paths with the four distinct endpoints. Their matching differs from L because the original comparison cycle was one circuit. We obtain the implication
\[
        t\notin S_U(ij),\ u\notin S_U(kl)
            \quad\Longrightarrow\quad
            t+u\in T_U(M)\ \hbox{for some } M\ne L.                \tag{2}
\]
In particular (2) has no unsupported two-bivalent comparison at total charge four.

## Complementing prices

A t in \(S_X(ij)\) with \(2-t\in S_Y(ij)\) gives the desired cycle at once. Restore both cut edges, paying t on X and the other \(2-t\) on Y. A t in \(T_X(M)\) with \(4-t\in T_Y(M')\), \(M'\ne M\), gives one simple cycle using all four cut edges. Indeed the two distinct matchings alternate in a single circuit. Each shore realization is internally disjoint, and the shores are disjoint. Only \(t=1,2,3\) are used in this latter test.

Suppose both complementary tests fail. For each pair write a three-bit mask W of its **permitted** shifts on X. On Y permit precisely the complementary reversed mask. Since the actual single-shift sets have no complementary intersection, one may distribute unused bits arbitrarily between these two sides while retaining every true offer. Relaxing the single masks only weakens the antecedents of (2). Require (1) on both sides.

For every \(b\in\{1,2,3\}\) write \(\mathcal F_X(b)\) for the set of splits L for which the antecedent in (2) holds at some total b with these permitted masks. Define \(\mathcal F_Y(4-b)\) similarly. If both sets are nonempty then both actual matching sets for those charges are nonempty. To avoid a complementary hit they must both consist of the same singleton M. Therefore
\[
              M\notin\mathcal F_X(b)\cup\mathcal F_Y(4-b).
\]
In particular the union cannot be all three matchings.

The [binary checker](check_split_powers.py) tries all \(8^6\) allocations in pair order \(01,02,03,12,13,23\). There are 486 meeting the single-label tests on both sides. The last condition leaves exactly 12 allocations, the relabelings of
\[
                         (0,0,7,7,0,7).
\]
All are complementary paths and every allocated pair mask is empty or full. Thus no unused bit was present in the original data, since allocating it to the other side would also have passed and made a partial mask. In the displayed case the missing split in X is \(02|13\) and the missing split in Y is \(03|12\), at each of the three tested totals. This leaves exactly \(01|23\) for the common singleton. This proves the price claims.

The empty single mask excludes distances one through four by adding zero or one. For an active edge ij on the four-vertex path there is a vertex k such that, up to exchanging i,j, the pair ki is active and kj is inactive. Suppose the ports are bivalent in U and i,j are adjacent. Choose a k,i path of price \(P-1\) using the available shift one. If it avoids j, append ij to get price P at kj. If it visits j, it must finish by ji since j is bivalent and i cannot have been visited earlier. Then its prefix to j has price \(P-2\), also forbidden.

## How to use the dichotomy

An orientation for which either complementary test succeeds with an equal exponent on both sides forces an actual dyadic, without demand that the two arms inside one four-pole can be used separately. At a pair of complementary triggers with different powers \(P<Q\), any independent shortening of exactly P on the Q passage preserving its used port roles gives a dyadic of price Q. A fixed-pair interval or progression used for such shortening must be based at that actual payment. An unrelated pair of neighboring prices would not suffice.

The reduction strengthens isolated four-site star tests by using single and double visits on both sides simultaneously. A trivial numerical example with all six single masks full at power eight on one side and full at power 32 on the other passes all these local requirements yet separates the exponents. Thus a proof of synchronization still needs geometry. The example is a price assignment only.
