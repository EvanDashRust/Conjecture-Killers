# When long excursions are sparse there is no finite-band escape

1 January 2027 UTC. This changes the conclusion of [width credit §3](credit.md#3-a-finite-band-or-descending-alternative) under an assumption on disjoint logical paths. A linear upper bound on logical order is one sufficient condition. The entire argument below is at a **qualified** macroscopic opening. No minimum-order computation or growth-rate assumption below the opening is used.

## 1. A prefix of arbitrary length on a single arm

First we give a physical lemma outside the ordinary derivation. Use the [two-rail layout](two_rails.md#1-result) with paths of length at most L and maximum arm price \(p_i\le C L\). Alternatively use a single cycle of L physical steps in the [trivial stem layout](shared_stems.md#1-layout) with the same cap. Assume \(p_i\to\infty\) uniformly, \(\min A_i=o(p_i)\), \(|A_i|-1\ge c p_i\) and a unit difference. The menus are true lengths on arms private off their two contacts, with distinct starts, the other tips allowed to repeat. No dyadic cycle is present.

**If each arm has any integer \(b_i\to\infty\) uniformly, \(b_i\le p_i\), with**
\[
                              |A_i\cap[1,b_i]|\ge b_i/2-o(b_i),              \tag{1}
\]
**the number of starts is \(o(L)\)**. In particular the test does not need \(b_i\asymp p_i\). The low part of the arm need not supply a unit pair, and its actual maximum need not equal \(b_i\).

Here it matters that the entire price set is available *on this particular arm*. At a single label use [the count on independent radii](count_fan.md#3-one-count-at-each-independent-radius) on its truncated sets. In the [several-label hypotheses](several_hubs.md#1-statement), with prices at full maxima, every start counted in a subinterval of d sites with \(p_i\le d\) has \(b_i\le d\). For \(d\ge L\) use the full cap \(C L\). At ordered contacts use the same count in cumulative x plus oriented y on the entire list, since contacts on the second rail are actual sites and a turn at a repeated end costs zero. These are the only uses of near-half counts. Use the full menus for the disjoint replacements, early intervals, projection, and the inversion cycle in [two rails §§2–4](two_rails.md#2-a-return-that-leaves-the-other-tips-free). They have precisely the required small minimum, unit step and linear cardinality. All the local one-label applications have \(p_i\) bounded by a fixed multiple of the local length and therefore give the same bound on \(b_i\). The arbitrary-order result follows. Finally for the cycle apply [the chord proof with an opening edge](shared_stems.md#4-chords-on-one-rail). Use the new two-rail bound on the disjoint pieces for its local comparable-distance count. The interval and sweep proofs just cited use full menus and no other density assumption. The opening edge is retained in simultaneous substitutions of disjoint spans. This proves §1, including for a count on a proper subset of the tested full price set.

## 2. Whole paths forced into a strict deficit

Now take the ordinary hypotheses of [the arm theorem](arms.md#1-data-and-conclusion), using a real simple cycle of \(\Theta(M)\) logical steps at a qualified opening. Suppose there are \(\Omega(M)\) private proper logical ears with distinct starts, potentially repeated ends, and with
\[
                    p_i=\sum_{e\in Q_i}p_e\to\infty,\qquad
                    q_i=|E(Q_i)|=o(p_i)
\]
uniformly. Write \(A_i=\sum_{e\in Q_i}A_e\) for the whole independent choices on each **single** logical projection.

There are fixed \(\eta>0\) and \(H<\infty\) such that on a linear sublist
\[
                    |A_i\cap[1,b]|<(1/2-\eta)b
                               \quad\text{for every integer } b\ge H.     \tag{2}
\]
One can keep all but any previously specified small fraction of M with constants depending on that fraction, passing to a subsequence if necessary. Indeed [arms §2](arms.md#2-two-reductions-on-the-price-of-one-path) bounds \(p_i/M\) outside such a small fraction and gives \(\min A_i=o(p_i)\) by the positive-excess charge. Each menu has a unit difference and linear excess cardinality from ordinary slot addition, since the bare bill is \(o(p_i)\). The rim at its true minima has length between fixed multiples of M. If the quantitative assertion failed one could choose a positive-density list, \(H\to\infty,\eta\downarrow0\), and a violating b at every retained arm. If \(b>p_i\), decrease it to \(p_i\), retaining the lower count. This contradicts §1. No fixed lower density on any of the original menus was assumed.

One may take a largest slot f on each arm. On a further linear list we have
\[
       p_f\asymp p_i,\quad u_i=\sum_{e\in Q_i-f}d_e=o(p_i),
       \qquad w_f=o(p_f),\qquad L_f\asymp p_f.                        \tag{3}
\]
For the first two parts use [arms (3)](arms.md#2-two-reductions-on-the-price-of-one-path). For the width use [the wide-slot exclusion](arms.md#4-which-moving-estimates-are-really-needed), whose mesh and small-span arguments do not use a count premise on narrow slots. For the last part note that
\[
        |A_f\cap[1,t]|\ <\ (1/2-\eta)(t+u_i)\qquad(t+u_i\ge H).            \tag{4}
\]
Indeed \(u_i+A_f\subseteq A_i\) by actual independent choices. At \(t=p_f\) this gives a fixed relative shortage. The [signed absolute count](signed_half.md#1-statement), with \(E_f^+\le w_f\), gives \(L_f\gtrsim p_f\). Conversely a constituent's terminal maximum is at most \(p_f\), and two disjoint approaches to an internal cycle give a passage of at least half its length. This proves (3). In (4), all \(t\ge\max(H,u_i/\eta)\) in particular have a fixed relative shortage of at least \(\eta/2\). For a direct slot \(u_i=0\).

## 3. The geometric alternative

Use any maximum mixed-score rim C of [marked rim access](../astra63/marked_rim_access.md#1-an-alternative-in-the-original-finite-graphs), hence length \(\Theta(M)\). Assume that for every \(\alpha>0\) there is a fixed t for which eventually fewer than \(\alpha M\) vertex-disjoint logical paths start on C and continue through at least t vertices outside it. This is a tightness condition on excursions. It holds in particular if the number n of logical sites is \(O(M)\), since those paths use disjoint off-rim sites. No bound on the physical expansion volume is assumed.

By [the occupied-label consequence](../astra63/marked_rim_access.md#8-consequence-with-the-marked-ladder-forest), on a growing subsequence there are \(\Omega(M)\) private arms from distinct starts to \(o(M)\) sites of C with uniformly diverging offered physical price. Choose just a realizing projection for this price at each arm. Their interiors are disjoint. Their selected projections are proper ears. By the tightness hypothesis we can keep \(\Omega(M)\) with a **fixed bound on logical lengths**, deleting final edges into receivers before using vertex disjointness if necessary. Use whole slots on those projections, even if the auxiliary change in the original arm was realized on a different path. Their maxima still diverge. Single-edge arms are allowed at repeated labels. Thus §§1–2 apply.

The remaining label set can still be taken of diverging individual multiplicity by omitting the arrivals at labels of low multiplicity, increasing the cutoff slowly. Different slots f in (3) have disjoint open parts. They have distinct reachable ends on paths from their assigned starts disjoint up to those ends, by stopping on the near side of f. The other ends can coincide. Every f is adverse to fixed positive interval excess at its true price, regardless of the inexpensive alternatives it might supply. Each supplies a constituent with unbounded internal circumference and relative width tending to zero, at the scale of (3). There is a fixed fractional shortage on **every** prefix of its arm above H, and on every slot prefix subject to the explicit offset in (4). The constants are simultaneous on this linear sublist.

In particular, in this qualified, tight-excursion setting one can eliminate the low finite-band hypothesis if every sequence of diverging slots with \(w_f=o(p_f)\) and \(L_f\asymp p_f\) has at least one prefix of length comparable to \(p_f\) meeting half up to a vanishing relative deficit. That hypothesis contradicts (4). A uniform positive lower bound on \(w_f/L_f\) alone also suffices under tight excursions. We have not proved tightness in general or this automatic price condition. Without tightness the surviving alternative, on a subsequence, is a linear family of disjoint paths visiting uniformly many logical vertices off C. The conclusion uses the qualified maximizing rim, unlike [the original-opening alternative](credit.md#3-a-finite-band-or-descending-alternative).
