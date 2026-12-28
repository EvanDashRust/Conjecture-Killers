# Independent four-edge passages at one physical cycle

With [every feasible pairing](every_feasible_steps.md) one may now keep the existing pairing throughout. The following more general installation procedure uses the [minimum matching theorem](minimum_matching.md). This closes the two-visit compatibility question in [Vivian's Pass 315, section 3](https://github.com/EvanDashRust/Conjecture-Killers/blob/d508e16/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-315.md). There is a finite price test as well as a diversity conclusion. Neither one requires that a first cycle already be close to a dyadic to obtain the independent choices.

## Keeping one circuit

Take disjoint connected induced shores in a simple graph, each with exactly four edges leaving at four distinct ports. Each port has degree two inside and every other site has degree three inside. Assume each shore is 2-connected and has no square or octagon, and every nonempty set in it avoiding the ports has at least three edges out. We may additionally mark disjoint 2-connected three-edge shores with three different bivalent ports, all other sites cubic inside and no square.

Suppose an actual simple cycle visits k of these shores, lying wholly inside none. Keep precisely its selected edges outside all marked interiors, including every selected cut edge. A cut edge shared between two marked shores is retained just once. A visited shore has either two or four edges selected. In the first case its internal section can be replaced independently by any simple path between the two actual ports. It need not avoid unused ports, which have no selected exterior edge. Its price menu contains two entries differing by one or two by [the fixed-pair theorem](fixed_two_spare_step.md).

In the second case remove the two internal paths of **just this shore** from the current cycle, keeping their four endpoints. The remaining paths pair the four ports, with no other site inside the shore. This is the forbidden pairing. Either different internal pairing gives one circuit with the exterior because two distinct perfect matchings on four points alternate in one cycle. Choose a good different pairing, even choosing a minimizer of this split if desired. Its two internally vertex-disjoint paths give a new simple cycle. Count the full lengths of both paths.

Repeat at each doubly visited shore. At every step the exterior pairing is read from the *current* cycle. The two-path choice at any earlier shore keeps its pairing throughout. A later switch does not change the set of selected cut edges anywhere and does not affect any other internal path. After the final step every visited shore has one fixed menu whose difference gcd is 1 or 2. **Every simultaneous choice from these menus gives one physical simple cycle.** Indeed each chosen linkage uses exactly the installed pairing. Replacing its two paths preserves all connections outside it. This works equally when the visits of two shores alternate on the original cycle.

One cannot simply prescribe all the pairings to be the cheapest ones independently at the start. A choice coinciding with its exterior pairing would make two cycles. Similarly an absent pairing need not be realizable, and the new theorem gives no closeness of the chosen maximum to a maximum from some different pairing.

## A finite target test

Write \(A_i\) for the chosen menu with its least entry subtracted, \(w_i=\max A_i\ge1\), and \(L\) for the total at the minima including **all** selected exterior edges. Let \(V=L+\sum_i w_i\). If all realized cycle lengths are odd, this fixed family supplies no dyadic. Otherwise put \(b=\max_i w_i\) and \(C=8b^2\). If \(k\ge C+1\), every even integer in
\[
                       [L+C+b,\ V-C-b]
\]
is realized. In particular if this interval contains a dyadic the physical graph already has that cycle.

Here are the details of the price statement, in the spirit of [the chain proof](bounded_four_assembly.md#sums-along-a-chain). If L is odd, fix an odd entry of one increment menu and discard that menu. It exists by the parity premise and loses at most b at either end. Call the resulting even baseline \(L'\). There remain at least C menus.

Some maximum q occurs at least \(8b\) times. Reserve \(3b\) copies offering 0 and q. Start with residue zero modulo q, repeatedly adding one unreserved menu when this strictly enlarges the available residues. At most \(q-1\) additions occur and there is at least one unused menu. At termination each unused menu's increments act on the attained set by translations into itself, hence onto itself. They generate a subgroup containing 2 since their gcd divides 2. Consequently every even residue has a representative realized by the used menus in \([0,(q-1)b]\). The reserved copies now give all even totals in
\[
                      [(q-1)b,\,3bq].
\]
The width after rounding inward to even ends is at least \(2b\). Take every remaining even maximum as an optional jump, and pair odd maxima to give optional even jumps of at most \(2b\), dropping at most one. They extend the even interval without a gap. At the lower end the loss from zero is at most \((q-1)b+1\). At the upper end the loss from the true maximum is at most \((q-1)b+b+1\), charging all previously used unreserved menus and the possible dropped jump. Both bounds are below C. This proves the claimed inclusion.

For a test with unbounded shore orders one may select any finite submenus having difference gcd one or two and use *their own* spans, minima and maxima. The proof uses no bound on the absolute values of the selected prices. It also applies on a subset of visited shores holding every other route fixed. This is a finite criterion. Gcd alone gives no upper bound on b or guarantee that the indicated interval straddles a power.

## An odd-part consequence in the cubic case

Let G be simple, cubic, 3-connected, and free of 4- and 8-cycles. Let \(m\ge2\) be the size of a family of disjoint connected induced shores of boundary size 3 or 4, each containing at least three vertices. All the hypotheses above can be met by shrinking shores if necessary.

For a nontrivial three-edge shore, the inward ports are distinct by 3-connectivity, since two sites covering its boundary could be removed to isolate the rest. It has no bridge, as each component of an internal bridge deletion would require at least two boundary edges by 3-edge-connectivity. It is therefore 2-connected by subcubicity. For a four-edge shore, if a port has two outgoing edges, delete this internal leaf. The remaining connected shore has three outgoing edges and order at least three by degree parity. Otherwise the four ports are distinct. If there is an internal bridge, each side has exactly two of the original ports and hence three outgoing edges. Neither side is a singleton since the four-port graph has minimum degree two inside. Keep one such side instead. A bridgeless four-edge shore is 2-connected by subcubicity and has the port-free cut condition from G. The original two-site edge with four outgoing edges was deliberately excluded.

Give one anchor per retained shore weight one and every other site weight zero. [Liu, Yu and Zhang, Theorem 1.1(a)](https://arxiv.org/html/1708.08865#S1.Thmtheorem1) gives a simple cycle visiting \(k\ge\lceil m^{4/5}\rceil\) anchors by choosing any two adjacent edges. There is no 2-edge cut. The cycle meets at least two shores and so lies wholly inside none. Retain only the visited shores bearing these visited anchors for the passage argument. The anchors themselves need not be visited by the replacements.

Install the independent menus as above. Use every largest price to make a cycle of length V, and choose \(\lfloor k/2\rfloor\) shores with smallest largest prices. Their total is at most half the sum of the internal prices, strictly less than \(V/2\) because some cut edges are used. Switch those shores one at a time to their least prices. The resulting
\[
                       1+\lfloor k/2\rfloor
\]
lengths are distinct and all belong to \((V/2,V]\), so their odd parts are distinct. In particular if the total number of odd parts is at most s then \(m\le(2s-1)^{5/4}\). A standard dyadic-annulus cap s may instead be used with 2s in this last inequality.

This is a necessary spectrum condition on arbitrary such graphs, including the defect-free branch of an actual one-defect minimum. It uses no asymptotic comparison or growth of that minimum. No claim is made that all such graphs have many disjoint qualifying shores, or that this count alone implies a dyadic.

## Controls

Run `python -B check_minimum_matching.py` and compare [the receipt](check_minimum_matching.txt). The code verifies the minimum-matching proof's local calculation after removing the congruence at inverted rungs. It checks all 28 labeled Hamilton examples on 14 positions with 0 a port under the stated hypotheses. In each it enumerates actual simple disjoint routes on every fixed pairing. The 14-cycle with chords \((3,7),(12,10),(4,2),(8,6),(13,1)\) has ports \(0,5,9,11\) and has no disjoint linkage for \(0\!-\!9,5\!-\!11\). Both other pairings give every integer from 6 to 12.

A bipartite example is the 46-cycle with added edges \(2i,(2i+9)\bmod46\) for \(2\le i\le22\). Its ports are \(0,2,9,11\). Every pairing has even total by bipartiteness, and each has a witnessed difference of two. Thus gcd two really occurs. The cut check is exact on these Hamilton examples, since a port-free set with at most two crossing edges would have to be a cyclic interval.

Finally the checker constructs two separate square- and octagon-free 20-site two-poles as the vertical connections of two rails of length one. This 44-site example is 2-connected, yet the only disjoint left-right linkage is the original two rails. Either vertical two-pole is a forbidden port-free two-edge cut. The latter two examples test their indicated structural assertions only and may have larger dyadics.
