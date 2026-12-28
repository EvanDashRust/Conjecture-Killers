# Single-body replacement with two ordinary leads

Use the [physical grammar](realized_grammar.md) with \(J=1\) and fixed positive rational \(\delta\). As in [Vivian 336](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c4afaa088b53cdff7d71c4111f341f86b11d0aa/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-336.md), any slot other than the bare unit which passes supplies an interval of positive excess. There is an additional finite reduction when the catalogue is stored with constructions.

The independently developed [Pass 337](https://github.com/EvanDashRust/Conjecture-Killers/blob/0783a08998c1d2454e681a72ed1ba48109a78d02/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-337.md) also obtains a single-body replacement criterion. Its generating alphabet uses individually passing children. Here a chain can qualify as a whole even if its constituents need not individually pass. We enumerate all passing slots with recorded physical derivations. Under the stronger empty-round requirements an increase of physical order is allowed as well.

## Substitute while keeping both exterior leads

After the bounded transition enumeration and its prefilter closures, for each surviving L seek **one nonempty chain** of catalogue bodies with ordinary or identified internal joins. With both outside leads ordinary, require the new slot through set A' to satisfy
\[
                      A'\subseteq 2+L,\qquad
                      E(A')\ge\delta\max A',
\]
where \(E\) is the maximum of upper minus twice lower over integer intervals contained in the set. In the basic test require also that the number of open vertices of the slot is at most the stored order of L. In the [larger replacement test](order_free_replacement.md) omit only this last inequality and keep all the additional checks of that test.

This search has \(\max A'\le H+1\) in the grammar notation. It uses no word cap \(b_0\) or \(b_1\) and no slope test against the minimum of the catalogue margins. A menu with \(2+L\) passing already supplies its own replacement. If it fails, a successful replacement necessarily has **strictly smaller maximum**, since a subset at the same maximum cannot increase E. This permits a direct search among rows of smaller maximum. There is no assumption that all of those smaller rows individually pass.

## Why that checks all slots and all closings

Remove the two outside leads of each selected replacement, retaining its two terminal vertices. They are distinct, bivalent inside their chain and still available for any original interfaces. Use these chains in any k-term original word, with all original join flags unchanged. If z of its interfaces are identifications, the new price set and open order are
\[
                    A_{\rm new}=\sum_i A'_i-(k-1)-z,\qquad
                    a_{\rm new}=\sum_i a'_i-z .
\]
The latter equality uses \(a'_i\) for the open order **with** the two ordinary leads, equivalently the order after removing both outside anchors. The terminal-menu containment is immediate from the same formula on \(2+L_i\). There is no increase in open order under the basic test. The full sum of the replacement intervals has excess at least
\[
                 \delta\sum_i \max A'_i+(k-1)+z
                           \ \ge\ \delta\max A_{\rm new}.
\]
Consequently every open word has a passing replacement with the same two contact counts. The physical disjointness and cycle transfer are those of the grammar. These replacements can involve different numbers of inner edges and arbitrary repeated letters.

For a closed chain use the two external ordinary leads at the **same** new q, and retain the same internal choices. Its replacement interval has positive excess and every physical cycle length is at least three. It contains a dyadic. Hence the original closed chain also contains this dyadic. The direct cubic test still runs before any filtering. This proves both requirements for the [finite closing argument](realized_grammar.md#why-success-proves-the-unrestricted-statement) from the single replacement per L.

## Scope

The two ordinary leads in the test matter. With an identification on a replacement's outside, removing one unit at that end can be impossible. A single poor row must have a **real** passing chain inside the same price menu for this criterion. Failure of this test alone does not rule out the more general substitutions with different contacts in the grammar.

In [the Python implementation](realized_grammar.py) use `J=Fraction(1)` and `two_leads=True` with an exact rational slope. Use `partial=True, order_free=True` in addition only under the stronger raw regional assumptions. The two ordinary leads can equivalently be recognized by contact counts \((1,1)\) on a nonbare slot. A failure reports an unresolved row, not a purported graph solving the problem. No successful trial at a certified B is known here.

## A nontrivial control

The [literal test](check_realized_grammar.py) uses a C4-free seed with uncharged spectrum \([3,7]\) and an actual octagon. Seven copies with identified internal joins and two leads give prices \([23,51]\). Sixteen copies with all ordinary joins and leads give \([65,129]\). Take two parallel alternatives of the former kind in one body and one of each in another, with respective orders 102 and 180. At \(\delta=1/25\) the first shifted singleton passes and the second fails. Still the first body substitutes for the second, and the [receipt](check_realized_grammar.txt) checks all 448 records of at most six letters in this alphabet, modulo the harmless permutations. These inputs contain C8s and would be rejected by the full grammar. The example verifies the strict enlargement of the arithmetic replacement test on literal C4-free inputs.
