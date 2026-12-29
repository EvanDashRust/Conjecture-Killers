# Pass 437 addendum — Triangle caps eliminate the unsigned two-lead exception

29 December 2026 UTC. This strengthens Section 4 of [Pass 437](Pass-437.md). The earlier qualification about direct two-lead arms is replaced by a bounded negative offset. All prices below are actual simple paths, not interval substitutes.

## The triangle comparison

Let \(K\) have exactly two bivalent roots \(a,b\), with all other vertices of degree at least three. It is simple, connected and dyadic-free; it need not be 2-connected. Assume \(|K|+3<N\). Add three new vertices \(u,v,w\), joined in a triangle, and the two edges \(au,bv\). Both original roots and \(u,v\) now have degree three; \(w\) is bivalent. The new graph is simple and is below the one-defect minimum, so contains a dyadic.

A cycle either is old, is the internal triangle, or uses both attaching edges and one true \(a\)-\(b\) path in \(K\). The two possible cap passages from \(a\) to \(b\) have lengths exactly three and four; they cannot be combined in a simple cycle. Thus the raw menu \(A(K)\) satisfies
\[
          A(K)\cap \bigcup_{j\ge2}\{2^j-3,\ 2^j-4\}\ne\varnothing.
\tag{1}
\]
Only positive path lengths count. Both cap options are available, not fictitious shifts.

Now apply this to a direct nonbare slot from a core site to a label in a rigid opening, with two leaf leads. Remove those two leaves, leaving \(K\) with precisely two bivalent terminals (the physical block-chain decomposition). The entire \(K\) is in the open interior of this one slot. At least four skeleton vertices, including the external slot ends, are not in \(K\), since the marker completion is simple 3-connected. So \(|K|+3<|P|<N\) in the containing body \(P\). Even with arbitrarily many series children and internal identifications, the two outer leads contribute exactly two edges. Equation (1) therefore supplies an actual access of price \(2^j-1\) **or** \(2^j-2\). This is not an assertion of consecutive prices near the power.

Combining this with the whole-star fold lemma of Pass 437 gives, for every unflagged successful terminal base, a true access that is the unit or has price \(2^j-\delta\), where \(\delta\in\{1,2\}\). A nonunit choice has \(j\ge2\). The \(\delta=2\) case only needs consideration for the direct two-lead class. This conclusion uses no V interval, no maximum-degree bound, and no assumption about the size of the chosen power versus the logical rim.

## Two simultaneous local fan bounds

Take the clean core of Pass 437 using \(r\ge4\), and let \(k'=\lfloor\log_2(P_{\max}+2)\rfloor\), with the same actual physical-path upper bound. Choose one unit or offset witness per successful base, recording its \(\delta,j\) when nonunit. At any unflagged core vertex:
* among terminal neighbors reached by a bare edge, there are at most \(k'+1\) having a unit or \(\delta=1\) witness;
* among distinct \(\delta=2\) bases reached by bare two-edge paths from that vertex, pairwise disjoint except at the vertex, there are at most \(k'\).

In the first count, two units close a four-cycle and two equal negative-one exponents close a cycle of length \(2^{j+1}\). In the second count the two private paths concatenate to a bare four-step path between the two distinct bases, and
\[
                 (2^j-2)+4+(2^j-2)=2^{j+1}.
\]
All these paths avoid flags by hypothesis. The two arm regions are private and lie off the core, so no new overlap is introduced. A pair with the same actual label would already be a real cycle; differing labels produce one of the flagged openings. These bounds are separate at their two actual radii. It is not justified to charge a \(\delta=2\) direct neighbor as if its path to the center had length two.

This replaces a previously unbounded-price exceptional family by two finite offset types, with a remaining geometric problem: force enough private two-step returns for the second type, or obtain an independent signed-price route payment. In particular it does not yet exclude a huge collection of \(\delta=2\) one-edge neighbors at one site.

## Exact new failure-menu test

There is also a useful direct use of the cap that does **not** assume a below-\(N\) comparison. For any actual body reconstructed by the Pass 436 first-severe-event grammar, if its raw menu avoids every \(2^j-3\) and \(2^j-4\), the cap itself produces an explicit one-defect witness of order \(|K|+3\). This holds even when the ordinary two-edge closure \(A(K)+2\) contains a dyadic and therefore fails to produce a witness. Double the capped graph at its bivalent triangle corner, as in the one-defect equivalence, to obtain a genuine minimum-degree-three counterexample of order \(2|K|+5\), not necessarily minimal. The full menu and actual reconstruction are essential.

Thus if the least severe event \(F_V\) returned by the unevaluated finite procedure is a raw failure rather than a cubic witness, one can perform this additional exact test on each minimum-order failing menu. A cap failure to produce a witness imposes (1) on that menu; a successful dyadic-free cap decides the original conjecture negatively. Neither success nor universal failure of this new test is asserted for the as-yet unevaluated catalogue.

The finite replay checks the two possible cap shifts for every fixed-root labeled graph through six vertices, not just body candidates. The theorem is written and uses the previous comparison; no new global ceiling or Lean certification is claimed.

## Additional seven-vertex cap

An explicit second cap has vertices \(0,\ldots,6\) and edges
\[
02,\ 05,\ 06,\ 13,\ 14,\ 16,\ 23,\ 25,\ 34 .
\]
Its only bivalent vertices are \(4,5,6\); all other vertices are cubic. Its simple cycle lengths are \(\{3,5,6,7\}\), and its simple 4-to-5 path lengths are exactly \(\{3,4,5,6\}\). The eight paths, written as vertex strings, are 413205, 41325, 416025, 41605, 4316025, 431605, 43205, 4325. Thus attaching \(a\) to 4 and \(b\) to 5 leaves sole defect 6 and offers actual cap lengths \(5,6,7,8\). There are no internal dyadics. If \(|K|+7<N\), this forces \(A(K)\) to intersect \(\bigcup_{j\ge2}\{2^j-5,2^j-6,2^j-7,2^j-8\}\). Without the order assumption, avoidance of this union produces a direct counterexample by the same capping and wedge operation (order at most \(2|K|+13\)). It is a separate test from the triangle cap. For either test the entire exact raw menu is used.

In particular a two-lead direct slot in an attaining opening with \(M\ge8\) omits at least eight skeleton sites from its trimmed \(K\), so has *in addition* an actual price of form \(2^j-\delta\) with \(\delta\in\{3,4,5,6\}\). Such offsets yield equal-exponent pair tests along bare paths of \(2\delta\) edges, now in radii 6, 8, 10, 12. This adds further finite types but does not yet organize them into a global routing contradiction. The displayed single cap and exact paths suffice; no claim about all three-defect graphs of order seven is needed.
