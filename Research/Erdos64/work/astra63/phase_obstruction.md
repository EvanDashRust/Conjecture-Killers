# Unbounded exceptional passages in the weak interval model

The [mixed aperture bound](mixed_aperture.md) cannot generally omit the \(M/P\) term or obtain a uniform bound on all cross contacts from their own relative gap and margin tests. Here M is logical circumference and P the common preceding power. This example satisfies **all independent simple-cycle tests** at every menu entry. It has many bivalents and the active slot is numerical. It does not give a genuine physical counterexample or a 3-connected completion.

Fix any power \(P\ge 2^{24}\) and \(n\ge3\). Take n private u,v arms of seven logical edges each. The first edge from u is bare. In each corresponding six-edge suffix one edge is active, with menu
\[
                 [P-4,2P-7]\ \cup\ [3P-4,4P-7] .
\]
All other steps cost one. Take the first interval as the chosen weak interval. It has upper twice lower plus one. The full maximum p and minimum d satisfy \(p-2d=2P+1\ge p/2\), and all consecutive differences are at most their earlier price, including the gap \(P+3\le2P-7\). The chosen whole-arm interval is \([P+2,2P-1]\), missing all powers. The suffix choices from the site just after u are
\[
                 [P+1,2P-2]+\{0,2P\}.
\]

Connect these first sites in linear order by private chains of exactly \(2P\) bare logical steps per connection. All of these contacts are unregulated by both tests. Deleting u and v gives a tree, so every simple cycle uses at least one of them.

* A cycle through u and avoiding v has price \(2mP+2\) for an integer \(m\ge1\).
* A cycle through v and avoiding u has an interval of prices in
\[
                  2mP+[2P+2,4P-4]
\]
for each choice of the two suffix translations. Here m counts contact-chain segments and the number of upper translations.
* A cycle through both vertices uses exactly two complete suffixes, two bare edges at u and whole contact-chain segments, paying
\[
                  2mP+[2P+4,4P-2]
\]
with the same convention, now allowing \(m=0\). This covers every visit pattern by simplicity and the two pole degrees on the cycle.

All these prices lie strictly between successive multiples of \(2P\) and exceed \(2P\). Thus no dyadic can occur. Logical circumference is
\[
                       M=2P(n-1)+12 .
\]
The path of contact chains and the two outermost suffixes give that cycle. The u-only alternative uses just two extra steps, and a cycle through both poles uses fourteen extra steps but at most \(n-2\) contact segments, since the two connecting paths between poles use disjoint nonempty sets of first sites.

One path avoiding u,v therefore visits all n arms, with \(n=\Theta(1+M/P)\). The available unregulated transitions have a vertex-disjoint packing of size \(\lfloor n/2\rfloor\). This demonstrates the need for topology, active-slot realizability or some control of the exceptions. Independent arithmetic with bounded gap ratios and positive margins alone leaves this obstruction intact.

## Finite check

Run `python -B check_phase_obstruction.py` and compare [the receipt](check_phase_obstruction.txt). The control enumerates crossings after suppressing only the degree-two chains of the numerical fixture, separately paying the logical counts and exact price intervals of those chains. It also checks the unexpanded [common-hub ladders](ladder_cut_obstruction.md) for connectivity through all two-site deletions after completion, the opening degree and peeling requirements, diameter from the original hub, and target counts on all through paths of a block. These are arithmetic and topology checks only.
