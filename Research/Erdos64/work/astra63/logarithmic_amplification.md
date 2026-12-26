# A logarithmic number of physical menus suffices

The signed estimate in [one logarithm](linear_signed_count.md) concerns a sumset with repetitions. There is no physical implementation of those repetitions in this proof. The argument below uses the estimate to force growth of an **ordinary** sum of different menus, each used just once.

## The integer argument

Start with integer sets \(A_j\), translated to minimum zero, with gcd one, widths \(w_j\in[H,2H]\), and
\[
               |3A_j-A_j|\ge H/T,\qquad
               1\le T\le H/4.
\]
Use large integer H. We will need only
\[
                     O(T+\log\log(4H))
\]
summands for an interval of length at least \(2H\). Logarithms are natural unless a base is shown.

Put \(t=\lceil T\rceil\). For any sum B of r of the sets, \(1\le r\le t\), we have
\[
                         |3B-B|\ge r^2 H/(4t).                \tag{1}
\]
Indeed add the signed sets \(3A_j-A_j\) in order of increasing diameter, translating to zero. They have gcd one and diameters in \([4H,8H]\). At step i the increase in cardinality is at least
\[
           \min(4H,1+\textstyle\sum_{j\le i} (|3A_j-A_j|-2))
                \ \ge\ iH/(2t)
\]
by [Lev, Theorem 5](https://arxiv.org/pdf/0806.4580#page=4), with the first set counted directly. This proves (1). For any finite nonempty integer set Z,
\[
              |Z+B|\ \ge\ |Z|^{3/4}|3B-B|^{1/4}               \tag{2}
\]
by [Plünnecke–Ruzsa as stated by Petridis, Theorem 1.2](https://arxiv.org/pdf/1101.3507#page=2). In particular (2) applies to the *ordinary* sum Z of the menus already used.

Starting with \(\{0\}\), add \(u=\lceil 8\log\log(4H)\rceil\) fresh single menus. Iterating (2) gives cardinality at least \((H/t)^{1-(3/4)^u}\ge H/(2t)\) for large H. Next, with fresh menus each time, add blocks of sizes \(1,2,4,\ldots,2^{\lfloor\log_2 t\rfloor}\). Just after a block of size r the sum has at least
\[
                       c\,r^2 H/t,\qquad c=1/256
\]
elements. For the first block use the seed. For the induction step use (1), (2) and
\((c/4)^{3/4}(1/4)^{1/4}=c\).
If \(u\le t\), the result has at least \(ctH/4\) elements in an interval of width at most \(6tH\). Otherwise use \(t'=\max(t,u)\) in place of t in the whole argument, which only weakens the input bound and still has \(t'\le H/4+1\). In either case, with this larger t, a block of at most \(3t\) menus has positive absolute density in \([0,6tH]\).

Repeat with a sufficiently large absolute constant number of disjoint such blocks. Each resulting ordinary sum still has gcd one. Apply [Lev, Corollary 1](https://arxiv.org/pdf/0806.4580#page=4) at \(\ell=6tH,\ n=\lfloor ctH/4\rfloor\) with more than \(2\lceil(\ell-1)/(n-2)\rceil\) blocks. This gives consecutive integers over length greater than \(2H\). Every unused menu of width at most \(2H\) now extends the interval by its whole width, using the two endpoints. All input cardinality and gcd checks here precede the application of the corollary.

## Physical conclusion with arbitrary sizes

Take independent spectra of terminal pairs in finite simple dyadic-free graphs of order at most the [one-defect minimum](terminal_comparison.md), each with at most a fixed z vertices of degree below three. Require gcd one of the price differences in each spectrum. No assumption of equal graphs or bounded maximum degree is made. The application uses three-contact spectra of order strictly below N with the unit comparison. Translate each minimum to zero. Let \(W=\sum w_i\) and assume \(w_i\le H\). Then the sum of spectra contains a full integer interval with total endpoint loss at most
\[
                                C_z H\log(2H).                 \tag{3}
\]
If this exceeds W use a singleton. The statement concerns a simple physical path or cycle whenever there is a fixed simple assembly for **every** selection. It does not assert such an assembly for overlapping graphs.

Here is the grouping check. For an individual spectrum A of width w and maximum unshifted length m, the signed savings of [one logarithm](linear_signed_count.md) have the same cardinality as \(3A-A\), by reflection and translation. Therefore
\[
                     |3A-A|-1\ge c_z\, w/\log(2w).
\]
For large m use \(m\ge w\) and monotonicity of \(x/\log(2x)\) for \(x\ge2\). For bounded m the nonzero width suffices. Group menus into packets by stopping when total width first reaches H, allowing one short leftover. Each packet has gcd one and width in \([H,2H]\). Its signed set is exactly the sum of the individual signed sets as an integer identity, so its excess cardinality is at least \(c'_z H/\log(2H)\) by elementary addition. Apply the first part with \(T=O_z(\log(2H))\) to \(O_z(\log(2H))\) packets. The total width used for this seed is \(O_z(H\log(2H))\), then every other menu extends fully. With too few packets the same bound covers W by increasing the constant. Bounded H follows by using one sufficiently large fixed parameter in its place.

## Consequences for the extremal folded return

Apply this to the simultaneous passages of [the mesh](extremal_mesh.md) on the v,w pair with its additional dyadic-free two-edge return. No signed sum is a physical step in the assembly. The total movable width is \((\lambda-1+o(1))d\) and the largest width is \(o(d)\).

For **every** \(H=o(d/\log d)\), the passages with \(w_i\le H\) have total width \(o(d)\). Otherwise (3) on them alone gives an interval of linear width with loss \(o(d)\). Every remaining width is \(o(d)\), so its extremes extend the interval by that width. Adding back all fixed prices and the two-edge return would give all integers from \(d+o(d)\) to \(\lambda d-o(d)\), including a dyadic since \(\lambda\ge3\). In particular after ordering the passages by decreasing width **any** \(\omega(\log d)\) prefix accounts for all but \(o(d)\), by bounding the next width by the average in that prefix. The width and the span are asymptotically proportional.

A quantitative tail version is useful. If a subfamily has total width \(W_0\) and maximum width h, then
\[
                  W_0\le C_z h\log(2h)+o(d).                 \tag{4}
\]
Let C be the loss constant of (3). If \(C h\log(2h)\ge(\lambda-2)d/4\), the total width bound proves (4) after enlarging its constant by a factor \(8(\lambda-1)/(\lambda-2)\). Otherwise \(W_0>C h\log(2h)+\epsilon d\) along a subsequence would give at least \(\epsilon d\) consecutive width. Every other menu extends it fully. Total endpoint loss at most \((\lambda-2)d/4\) leaves a right endpoint strictly greater than twice the left after adding back the fixed prices. This proves (4).

This is a written conditional narrowing of a finite-ratio obstruction. It leaves open the scale range between order \(d/\log d\) and \(o(d)\), and it gives no finite exclusion by itself.
