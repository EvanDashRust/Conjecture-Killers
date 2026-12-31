# Almost all plain steps lie in uninterrupted runs longer than the square-root scale

31 December 2026 UTC. A new obstruction in the [remaining superlinear-price row](half_linear_prices.md#5-a-single-nearly-uninterrupted-segment). [Vivian 618 §6](https://github.com/EvanDashRust/Conjecture-Killers/blob/574908a0/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-618.md) tests the correction budget between a larger power and its paired neighbor. Here we instead test the same center against **both** distant primary images. This needs neither a third exterior term nor a near equality for adjacent price counts. The spacing conclusion concerns every nonplain interruption, including those at which parity is optional.

## 1. Setting and conclusions

Use n plain steps with \(n\to\infty\), summed maxima of all intervening nonplain advances \(o(n)\), and all but \(o(n)\) of the opposing maxima bounded by \(H=o(n)\). Use exactly the real substitution tests and the cap hypotheses of [plain parity images](plain_parity_images.md#1-data-and-claims). On every intervening nonplain step there is a pair differing by one or two, by [the movement calculation](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). No interpolation between prices is assumed.

Define a run by splitting at **every** nonplain step. Its size h is the number of plain steps in it, including any unserved ones. Write \(h_i\) for the run size at position i. For all but \(o(n)\) positions, simultaneously,
\[
          h_i/\sqrt n\longrightarrow\infty,\qquad
             Q_i=o(h_i)\quad\text{for every }Q_i+1
             \text{ price with }Q_i\ge2\text{ a power}.          \tag{1}
\]
All limits here allow diagonal choice of the vanishing exceptions. At least one such odd price exists at each of these positions and its Q tends uniformly to infinity after the previous image exclusions. This strengthens [the block entropy estimate](plain_block_entropy.md) and replaces its blocks by genuinely uninterrupted runs.

In fact write \(d_i\) for the minimum real price in a cap, including the two leads when present. For any positive thresholds Y,V with
\[
                         Y(V+1)=o(n),
\]
only \(o(n)\) positions have **both** \(h_i\le Y\) and \(d_i\le V\). The same estimate holds if we test the existence of any price at most V. It is uniform along sequences of such thresholds. It does not assert a pointwise lower bound on the product of two site-dependent quantities.

## 2. Two frames and small odd prices inside a run

Use first the parity frame of [the previous proof](plain_parity_images.md#2-nearly-full-images), taking an even intervening price whenever possible and otherwise the larger of a pair differing by two. Retain its \(n-o(n)\) nonunit sites with even powers \(P_i\). Form a second frame by taking the **larger** price of a chosen pair differing by one or two at every interruption. Its assignments apply even when an even price is available. On every segment with at least two interruptions a reduction by two is then possible. More generally in any segment with r interruptions every even reduction through \(2\lfloor r/2\rfloor\) is possible, by grouping unit reductions in pairs and using the two-step reductions singly.

In either frame write x for the cumulative coordinate, and
\[
              F=\{x_i+P_i\},\qquad G=\{x_i-P_i\}.
\]
They have \(n-o(n)\) entries each. Indeed the like-sign collision gives twice a true power using the two distinct caps. Choose a dyadic \(S>10(H+1)\) with \(S=o(n)\), say the first such value. Then F and \(G+S\) are disjoint, since otherwise two cap prices with their intervening moves give S. These two sets fit into a common integer interval of length \(2n+o(n)\), where we include all shifts of coordinates by up to \(2S+2H+10\) in either direction. Denote its unused positions by Z, so \(|Z|=o(n)\). The sets and their errors are frame-specific.

For any retained i and available \(Q_i+1\) put
\[
                           t_i=x_i-Q_i-1+S .
\]
It cannot meet F, by the power-S test using this actual odd price. If it equals \(x_j-P_j+S\), the difference is
\[
                         x_j-x_i=P_j-Q_i-1 .
\]
The case \(j>i\) gives a dyadic \(2P_j\) directly. In the case \(j<i\) the pair gives \(2Q_i+2\), so a permitted reduction by two contradicts the power test. In the parity frame this reduction always exists, since the difference is odd. Hence \(t_i\in Z\) in the parity frame for **every** such choice.

In the second frame a collision with \(G+S\) is possible only across exactly one interruption, since inside a run x has constant parity. If this occurs \(Q_i\ge2P_j\), by the dyadic ordering, and \(x_i-x_j\ge Q_i/2\). For each nonempty run J of length h, let
\[
                  B_J=2h+2h_-+D_-+4 ,
\]
where \(h_-\) is the preceding nonempty run size, \(D_-\) the total intervening nonplain maximum between them, using zeros if there is no predecessor. Then \(\sum_J B_J=O(n)\), and every such collision from J requires \(Q_i\le 2B_J\).

In that second frame charge one choice with \(Q_i>2B_J\) at each site having one. Each gives an element of Z. If \(t_i=t_j\) for \(j<i\), then \(x_i-x_j=Q_i-Q_j\), and the reference cost of their two odd prices is \(2Q_i+2\). So there is at most one interruption between them. Within one run at a fixed image t the possible powers lie in an interval of width less than \(2h\) and exceed \(2B_J\), hence at most one is possible and its site is unique. This bounds the multiplicity by two. Thus \(o(n)\) sites have such a large choice.

Return to the parity frame. For any fixed C the sites in runs with \(B_J>Ch\) number \(O(n/C)\). Elsewhere fix \(\epsilon>0\) and test \(Q_i\in[\epsilon h,2Ch]\). There are \(O_{\epsilon,C}(1)\) powers in this interval, so at least a constant fraction of the violating sites in any one run give different images in its parity-frame Z. They lie in an interval of length \(O_C(h)\) containing the translate of the entire run by S. If the run has at least \(\alpha h\) violations for fixed \(\alpha>0\), that interval has a positive density of Z. The union of all such intervals has \(O_{\epsilon,C,\alpha}(|Z|)\) sites by the one-dimensional maximal estimate (select disjoint intervals greedily by length and use their threefold enlargements). Distinct translated origins are distinct. The remaining runs cost at most \(\alpha n\) violations. Send n to infinity, then \(\alpha\) to zero and C to infinity. This proves the odd-price part of (1) at arbitrary fixed \(\epsilon\).

## 3. The middle gap forced by corrections on both sides

Use only the second frame. There is an elementary way to count the positions with cheap prices and short runs. Fix a small constant \(\delta>0\), and now choose a power S in \([\delta n,2\delta n]\). In particular \(H=o(S)\). Let the coordinate range be \([0,X]\) with \(X=2n+o(n)\), translating the start if needed. In every integer subinterval of this range of length l, the number of retained origins differs from \(l/2\) by \(o(n)\), uniformly. Indeed they have separation at least two and their total number is \(n-o(n)\). The same local estimate holds for F and G by bounded displacement H and injectivity. Thus
\[
                 F\quad\text{and}\quad G+2S
\]
are disjoint and leave only \(o(n)\) holes in the interior overlap \([2S,X]\). This time the total overrun on the **outside** of the overlap is not small, and is not used.

Consider an origin \(x=x_i\in[2S,X-2S]\) with an actual price \(a\le V\), where we can assume \(V=o(n)\) and \(Y\ge1\). Put \(\sigma=0\) if a is even and 1 otherwise. Suppose that each half-window \((x-S/2,x)\) and \((x,x+S/2)\) contains at least \(V+2\) intervening nonplain steps, counted only when their whole advance belongs to that half-window. Then
\[
                              x+\sigma+S                         \tag{2}
\]
is a hole of the two sets in the overlap.

* If (2) equals \(x_j+P_j\), then j is to the right beyond \(x+S/2\). The cost of a at i and \(P_j\) at j with their intervening reference choices is \(S+a+\sigma\). Reduce by the even number \(a+\sigma\) to get S.
* If (2) equals \(x_j-P_j+2S\), then j is to the left beyond \(x-S/2\). The corresponding cost is \(S+a-\sigma\). Reduce by the even number \(a-\sigma\).

Both reductions are possible by §2, with no use of a cap at a site other than the two being tested. The holes (2) for different i are different since origins have separation at least two. Thus only \(o(n)\) of the indicated interior positions can have both correction supplies.

To count the others, partition the coordinate range into \(O(1/\delta)\) bins of width at most \(S/3\). Within a bin order the nonempty runs that have a site there. Apart from the first and last \(\lceil V\rceil+4\) such runs, each site has enough interruptions on both sides in the bin. Indeed consecutive runs are separated by at least one complete nonplain advance, and we may omit transitions incident to the site or the two bin edges. Each exceptional run has at most Y tested sites. The total loss is \(O_\delta(Y(V+1))\). Positions within \(2S\) of the ends cost \(O(\delta n+1)\). Taking limits in that order proves the joint threshold assertion.

Finally, if a fixed positive fraction had \(h_i\le C\sqrt n\), §2 and the actual availability of \(Q_i+1\) give \(d_i\le V=o(\sqrt n)\) uniformly on a positive fraction, by a diagonal selection. Take \(Y=C\sqrt n\) in the joint threshold result. This contradiction proves (1).

## 4. Scope

One may therefore keep all but \(o(n)\) plain sites in a union of \(o(\sqrt n)\) **actual uninterrupted runs**, each of diverging length relative to \(\sqrt n\). In particular any solution excluding this many long aligned rows at their own cap scales would remove the superlinear-price escape. This conclusion is a count by sites. Arbitrarily many short runs can still occur in the discarded part. The argument does not restrict the total physical order to be polynomial.

The same proof applies to the long descents in [power chains](power_chains.md), but the extra fixed odd step is unnecessary here. In that note the shifted disjoint pair uses \(G+S+2\) for a reference cost that can decrease by two, as corrected in 63e0f1de. All present comparisons use this direction for reductions.

The [controls](check_square_root_runs.py) and [receipt](check_square_root_runs.txt) cover the two-frame exceptions, parity of the central holes, simultaneous correction arithmetic and the bin losses. They do not establish the asymptotic graph inputs.
