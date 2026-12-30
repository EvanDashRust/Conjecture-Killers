# Two-ended powers and a test independent of the crossing period

30 December 2026 UTC. Supplement to [one turn](one_turn_correction.md). In the narrow stopping comparison these results concern entire matching families at the strengthened count. The first extends the combinatorial bin statement. The second concerns bounded original crossings, using the reduction at **both** ends.

## 1. No period or size assumption on p in the bin statement besides the bin size

The estimate [one turn (1)](one_turn_correction.md#1-a-three-bin-statement) holds with an absolute implied constant also for a common \(p\le B\) varying with B. We still need the full indicated residues modulo \(4p\) on the actual arm, so in particular the upper-price requirement limits possible p. We do **not** require any equality of coordinates modulo \(2p\).

Repeat the proof through §1, omitting the residue thinning. Keep every gain option of the reserved pair. These changes give every residue modulo \(4p\) by the premise, and all have absolute value at most \(3B\). In §2 the parent lengths need no prescribed residues. Form the same variable progression, keeping one long fixed turn apart, with the final two-link extensions contributing \(2p\bmod W\). This last assertion uses only the incoming coordinate class **modulo W** at each new turn, and the new end list with the same link price p. For the original chain residue b choose the number of extensions to obtain residue a with \(\gcd(a,W)\mid 2p\), by [the prime-by-prime calculation](rooted_residue_cycles.md#3-getting-3-from-a-two-link-extension).

Thin the simple end graph to a common W and a and common coordinate residue at each end bin. There is no thinning by the reserved gains. The same simple graph density \(\gtrsim z^{.066}\) holds, and \(\log_2(2t)\le 2z^{.0001}\) for large B. The [rooted cycle lemma](rooted_residue_cycles.md#1-the-graph-lemma) selects a common chain across cycles attaining all even residues at comparable lengths. Apply its [actual length calculation](rooted_residue_cycles.md#2-the-physical-price-test) with \(A=KD_0\). Its required upper endpoint \(3A/4\) is available in (3)'s proof, since \(K-o(K)\) long turns can pay at least \(D_0-2B\) each and the short baseline is \(o(A)\). Corrections are \(O(B)=o(A)\). Choose the dyadic on the common window, choose the gain on the common chain, then choose the cycle. This proves the extension. It leaves open a route to all of the residues at **growing** p from ordinary runs of uncontrolled size.

## 2. What each bounded end contributes

Use [the bounded first regions](one_turn_correction.md#3-transfer-to-a-long-first-core) in both directions at fixed p, with the indicated simultaneous privacy. We measure station prices as
\[
                    S=X\cup(p+Y)\pmod{2p}
\]
as in [the signed rule](station_price_gcd.md#4-the-full-record-test-in-signed-coordinates). Here the two sets are actual costs to H, from x and y. For every surviving record the first end supplies a residue Q of a power \(Q\ge2\) and the second supplies a residue \(p+Q'\) of the same kind, all bounded before reduction. If the supplied power equals two it can be taken as an **actual two-edge approach at its own tip**.

Indeed a power from [the first inner test](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label) works directly. For the remaining shifted case there is an initial bare edge xu followed by a genuine nonbare slot from u to H with one incidence at that label. It has e terminal leads where \(e=1\) or 2, at least the one at the label. Strip them to give a two-terminal graph with bivalent ports and all other sites full. In the growing denial all fresh finite comparisons below are licensed.

* With one lead add a fresh two-edge path between the ports. The extra site is the only bivalent, so the forced dyadic yields a core price \(Q-2\) for a dyadic Q. Replacing the lead and xu gives Q.
* With two leads, adjacent core ports give core price one and x price four. Otherwise add the direct port edge. The core supplies \(Q-1\) by the resulting forced dyadic. Restoring both leads gives \(Q+1\) at u. Use the approach from y to u along the old crossing, ending with this slot. Its cost is \(p+Q\). Thus it supplies Q in S even though it was approached from y.

All these choices are bounded since the original first region is bounded. For the other tip the same reasoning adds p to the two possibilities, since \(2p=0\) in the group. The roles on a single record need not be compatible as simultaneous traversals. Only one role per endpoint record is deployed, with the spare crossing as in station projection.

## 3. Fewer surviving fixed prices

Write \(r=2^{\nu_2(p)}\). If \(Q\ge r\) its double qualifies for [the test](station_price_gcd.md#1-statement). The same holds for \(Q'\ge r\). If \(Q=Q'=r/2\) the two supplied residues sum to \(p+r\), divisible by \(2r\) and congruent to r modulo the odd part of p, again a recurring dyadic residue. Thus for every fixed p with \(r\le4\) no escape remains. This includes all \(p\equiv4\bmod 8\).

If p itself is a power of two, a price-two approach \(x,v,h\) also suffices. The first edge of that approach lies on a bounded through path from x to the forward separator. Indeed every tip incidence into the open region lies in the through core. Append the old suffix, obtaining an x,y crossing of price \(p'\). The route from y to v on this path and the edge vh together cost \(p'\). Use both actual crossing prices \(p,p'\) in the menu test, whose modulus
\[
                            \gcd(2p,p'-p)
\]
is a power of two dividing \(2p'\). Twice this y cost qualifies. The same test works from the other end. At \(p=8\) this leaves only powers at least four, and the preceding two-power argument finishes the case.

Hence **every bounded set of old prices excluding multiples of eight from sixteen onward** is negligible at count \(m/V_{74}\). Precisely, for any fixed bound J the count for these prices is \(o(m/V_{49})\), since the second bounded-end round costs that amount, and the signed station comparisons have separation parameter \(V_{32}\), price cutoff \(V_{35}\) and labels \(O(m/V_{30})\). This includes all prices one through fifteen, using the [earlier tests](power_prefix_bounds.md#1-conclusion) for prices below four. The statement is uniform for fixed J, without an explicit growing J. Multiple-of-eight prices can require a continuation beyond both first pieces, and growing prices remain a separate case.

[Local checks](check_two_bounded_ends.py) and [their receipt](check_two_bounded_ends.txt) exercise the signed identities and small-prime conditions. [Rooted cycles](check_rooted_residue_cycles.txt) have separate finite controls. Neither is a formalization.
