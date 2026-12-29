# Trimming the true prices on a circuit without a relative gap bound

This is a finite restriction on actual ordinary slots in a least failed [weak singleton](bounded_gap_singleton.md). It also applies to every opening in its actual derivation. It uses the [ordinary margin](ordinary_margin.md), [signed count](linear_signed_count.md) and [absolute prices](absolute_prices.md) with their respective written and computational dependencies. The interval loss below is explicit. The common charged margin is not evaluated.

Let \(M\ge3\) be the largest logical circumference. There is an absolute C such that on **each** simple logical circuit of j edges one can omit the \(C\log^2(2M)\) largest true slot maxima and have
\[
                       \sum_{\rm remaining} p_e\le Cj.            \tag{1}
\]
One omits at most the number present. No assumption on the relative gaps is used. The analogous right side on a logical terminal path in any opening is \(C(j+M)\), or \(C(j+1)\) at the root. For a score clipped at T the omitted terms cost only \(CT\log^2(2M)\). In particular on **any** family of circuits with minimum length growing faster than \(\log^2(2M)\) the omitted density tends to zero. The omitted sets are chosen per circuit. We do not infer this density for a family of arbitrarily short circuits.

## An explicit interval loss

Here is a quantitative specialization of [logarithmic amplification](logarithmic_amplification.md). For an integer \(H\ge1\), put
\[
     \ell(H)=1+\lceil\log_2(H+1)\rceil,\qquad E(H)=2^{38}H\ell(H).
\]
Take independent real ordinary slot menus \(A_i\) of true maxima \(p_i\le H\), including all actual joins. Each nonbare menu contains a unit step. Its physical graph has at most two sites below degree three, is dyadic-free, and is below the one-defect minimum N. Then the ordinary sum contains an integer interval with **total endpoint loss** at most \(E(H)\) from the sum of the full hulls. The same holds for independent raw ordinary menus with a unit step. The empty sum is \(\{0\}\).

Translate each menu to minimum zero and drop constants. Write \(w_i\) for the translated maximum. By the [signed count](linear_signed_count.md), \(q_i=|3A_i-A_i|-1\ge1\) satisfies
\[
                w_i\le p_i\le 100000\ell(H)q_i+11.
\]
Only cardinalities of signed sets enter. Actual passages use distinct menus once apiece.

Put \(t=2^{20}\ell(H)\). For \(H<4t\), reserve at most H menus using an adjacent pair on each. If more menus remain, add their two extreme prices successively to the interval of width H. This costs at most \(H^2\le E(H)\) in endpoint loss.

For \(H\ge4t\) make packets by stopping as soon as their total width reaches H. Each complete packet has width in \([H,2H]\). Its ordinary sum B contains adjacent integers and
\[
                  |3B-B|-1\ge\sum_{i\ {\rm in\ packet}} q_i
                                     \ge H/t
\]
by elementary addition. For the ordinary sum U of r complete packets, \(1\le r\le t\), we have
\[
                        |3U-U|\ge r^2 H/(4t).
\]
Indeed order the signed packet sets by diameter. Their diameters lie in \([4H,8H]\), and all have difference gcd one. By [Lev, Theorem 5](https://arxiv.org/pdf/0806.4580#page=4) the increase at packet i is at least \(\min(4H,1+i(H/t-1))\ge iH/(2t)\). The first packet can be counted directly.

For any nonempty finite integer set Z the [Plünnecke–Ruzsa inequality in Petridis, Theorem 1.2](https://arxiv.org/pdf/1101.3507#page=2) gives \(|Z+U|\ge |Z|^{3/4}|3U-U|^{1/4}\). Start at \(\{0\}\) and add t fresh packets separately. Their sum has at least \((H/t)^{1-(3/4)^t}\ge H/(2t)\) elements. For the last inequality use \((3/4)^t\log_2 H\le1\), which follows from \(t\ge4\ell(H)\) and \((3/4)^4<1/2\).

Now add fresh packet blocks of sizes \(1,2,4,\ldots,2^{\lfloor\log_2 t\rfloor}\). Just after the block of r packets the ordinary sum has at least \(r^2H/(256t)\) elements. For the first block the seed suffices. For the induction use \((1/1024)^{3/4}(1/4)^{1/4}=1/256\) with the bound for \(|3U-U|\). Thus fewer than \(3t\) packets give an ordinary sum in \([0,6tH]\) of cardinality at least \(tH/1024\) and gcd one for differences.

Make \(2^{15}\) such disjoint groups. Put \(a=\lfloor tH/1024\rfloor\). Since \(a-2\ge tH/2048\), the number of groups exceeds \(2\lceil(6tH-1)/(a-2)\rceil\). By [Lev, Corollary 1](https://arxiv.org/pdf/0806.4580#page=4) their ordinary sum has an interval of width exceeding \(2H\). Every remaining individual menu now extends the interval by its whole width. The total width of the used groups is at most \(6\cdot2^{15}tH\le E(H)\). With too few complete packets the unused short packet has width below H and \(6\cdot2^{15}tH+H\le E(H)\) covers the entire width. This proves the loss.

## Price sums charged to an actual interval test

For \(0<\gamma\le1\) use the [slot margin](first_body_pressure.md#a-simultaneous-small-term-allowance)
\[
             p_e-2d_e\ge\gamma p_e-(1+\gamma),
             \qquad d_e=\min A_e,\quad p_e=\max A_e.
\]
Take j terms as above, not necessarily with comparable maxima. Assume their ordinary sum has no integer interval of excess above B, with \(B\ge0\). Excess means the upper endpoint minus twice the lower endpoint. For arbitrary \(I\subseteq\{e:p_e\le H\}\) use the preceding loss on I. Use the weak intervals of excess at least one on the other nonbare terms and the unit cost on each bare term. Loss of one at the lower endpoint costs two in excess. Hence with \(A=(1+\gamma)j+B\)
\[
                    \gamma\sum_{e\in I}p_e \le A+2E(H).          \tag{2}
\]
The proof needs only simultaneous substitution in this sum.

The following B values are licensed by the actual comparisons.

* On a simple circuit, \(B=0\) suffices since every interval starts at least at three and a dyadic-free interval then has excess at most \(-3\).
* On a simple root terminal route use \(B=2\) by root failure.
* For a proper body Y choose one circuit of length c through its slot in the immediate parent, which exists by 2-connectivity. If there are k bodies in that slot, the \(k-1\) siblings give raw interval excess at least \(3(k-1)\), the ordinary joins cost at most \(k+1\), and the other parent edges contribute at least \(-(c-1)\). Thus **every** raw Y interval has excess at most
\[
                     -3-3(k-1)+(k+1)+(c-1)=c-2k.
\]
Consequently \(B=M\) works for every logical terminal route in Y. For a particular Y one may instead use its shortest such c. These are actual sibling transits and one actual exterior, with the interfaces retained. The argument does not posit failure in the proper body.

For a common price cap P set \(L=\ell(2P)\). Partition prices above any integer \(J\ge1\) into shells \((U,2U]\), starting at \(U=J\) and doubling while \(U<P\). From (2) at \(H=2U\) each shell contributes at most \((A/U+2^{40}L)/\gamma\) indices. Thus
\[
       \#\{e:p_e>J\}\le (2A/J+2^{40}L^2)/\gamma.                 \tag{3}
\]
For \(J=\max(1,\lfloor A/L\rfloor)\) one has \(A/J\le2L\). If \(J>1\), (2) at the cutoff bounds the remaining price sum by \((1+2^{39})A/\gamma\), since \(J\ell(J)\le A\) when \(J\le P\). For \(J>P\) apply (2) with P instead, and for \(J=1\) the remaining sum is at most j. Omitting the largest \(\lceil(4L+2^{40}L^2)/\gamma\rceil\) terms therefore suffices. By [absolute pricing](absolute_prices.md) one may take \(P=2^{139}M^{76}\), proving (1).

## Arbitrary logical paths and packing

Write D for the maximum number of edges of a simple logical path among all actual openings, so \(M-1\le D\le M^2\). Every simple path in any opening has a set of \(O_\gamma(L^2)\) edges whose omission leaves total true price \(O_\gamma(D)\). Apply [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) to this path in the simple 3-connected skeleton with its marker restored. At connectivity three ten cycles cover each path edge at least four times, as in the [earlier audit](untagged_route_audit.md). A cycle using the marker becomes a logical terminal route on removal of the marker. Every other cycle is real in the opening. Apply the estimates separately, discard the union of their exceptions on the path, then sum using nonnegative costs. The marker is never assigned a cost. No circuit in the completed graph using the marker is asserted to give a physical cycle.

For any family of q logical circuits of total length m, adding (1) bounds their total clipped score by \(O_\gamma(m+qTL^2)\), counting occurrences. In particular consider a packing maximizing the sum of scores \(\min(p_e,T)\) over disjoint cycles each of score at least F. Each chosen cycle has at least \(F/T\) edges. Thus whenever \(T^2 L^2=o(F)\), the total score is \(O_\gamma(m)\) and the exceptional edges are \(o(m)\). Taking \(F=\lfloor\sqrt M\rfloor\), \(T=\lfloor M^{1/8}\rfloor\) in an opening attaining M gives score at least M from its longest cycle, hence \(m=\Omega_\gamma(M)\). This is the score estimate used at the start of [bounded-degree loss](gap_marked_loss.md) without the relative-gap assumption, **at this scale**. It does not supply the same estimate for very short cycles in all bounded-order partial tests.

## A simultaneous projection consequence

Let a simple graph on h actual labels be realized by paths of at most b logical edges, with mutually disjoint open interiors missing all the labels, and distinct edge supports. Assume each path contains a slot with \(p_e>J\), where \(J\ge 4(1+\gamma)b/\gamma\). Every projected r-cycle lifts to an actual simple logical circuit of at most br steps. Taking (3) on that circuit gives
\[
             r\le 2(1+\gamma)br/(\gamma J)+2^{40}L^2/\gamma,
             \qquad r\le 2^{41} L^2/\gamma.
\]
A longest-path endpoint in each subgraph has degree at most this last bound, by closing to the farthest neighbor on that path when the degree is at least two. Thus there are at most \(2^{41}hL^2/\gamma\) represented edges. With repeated label pairs this controls the number of **different pairs** by selecting one representative each. It does not bound their multiplicities.

## Why the physical growth input matters

The unit step, weak interval and charged margin alone allow a dense exceptional set even at polynomial prices. Take \(j=5\cdot2^s\), \(s\ge4\), and \(k=j/16\) independent copies of the artificial menu \(\{2,3,4,5,p\}\) on a logical j-cycle, all other terms bare. Put \(B_0=2^{\lceil\log_2(4j+1)\rceil}\), \(p=(2j+1)B_0\). With no high choices the prices lie between \(j+k\) and \(j+4k\), strictly between the powers \(4\cdot2^s\) and \(8\cdot2^s\). With h positive high choices the sum is \(hp+x\) with \(0<x<B_0\). No dyadic lies strictly between consecutive multiples of \(B_0\) above \(B_0\). The menu has the requisite interval and satisfies the margin with \(\gamma=1/4\), but a fixed five-element set has \(|3A-A|\le625\), violating the physical signed count for large s. This is a numerical control, not an ordinary-body realization.

## Scope and checks

Run `python -B check_route_trim.py` and compare the [receipt](check_route_trim.txt). It checks finite sumset losses against exact arithmetic, the charging and trimming calculations, and simple projection on physical path supports. The fixtures are not asserted to be realizations below N. These are written implications and finite controls. No exhaustive cutoff, new Lean certification or unrestricted solution follows.
