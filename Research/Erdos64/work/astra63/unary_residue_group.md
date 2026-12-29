# A residue restriction on all surviving direct unary names

29 December 2026 UTC. Written consequence of [anchored unary orders](anchored_unary_words.md) in a one-ended infinite component satisfying the [uniform canopy conclusions](uniform_canopy.md). Assume infinitely many direct-only label names on the bare tree after the bounded exceptions have been set aside. Denote this set by \(D\). Its span has an infinite bare ray. Each direct occurrence has a tree base and a unit spoke. Distances in this note are bare distances, with the two unit spokes included on a link between direct names.

## Prices of open words

A word is an ordered list of different names in \(D\), of length at least two. Its price is the sum of the successive bare link costs. In specifying a link one chooses an occurrence of each endpoint. An internal name may use a different occurrence in its incoming and outgoing link. This is allowed in the [free-role lift](anchored_unary_words.md#a-finite-lifting-rule). Record both occurrences of that one name in the local footprint. In the chain of copies only its actual name must agree as an incoming or outgoing role. Each requested route uses its own occurrence and no other label internally.

A switch is a pair of words with the same ordered endpoint names. Its value is the difference of prices and its support consists of all the names in either word. A finite disjoint collection of switches can be inserted in a larger list by connecting their endpoints in a fixed cyclic order. A gap can contain an activated role. By selecting a single layout on each switch, then applying the lifting rule to that resulting list, all the corresponding sums are attained. Even when the words use different terminal occurrences the joining links have fixed costs, since they can choose their own occurrences of the same names. No lifted cycle revisits any label.

Let \(G\subseteq\mathbb Z\) consist of integers \(j\) for which, **outside any prescribed finite subset of** \(D\), one can choose finitely many switches on pairwise disjoint supports with total value \(j\). The zero value uses the empty set. This is a subgroup, by reversing the two choices or realizing a second collection off the support of a first one.

## A finite exceptional set

Suppose \(G=g\mathbb Z\) with \(g>0\). There is a finite set of names outside which **every** switch value is divisible by \(g\). Otherwise some one nonzero residue \(j\bmod g\) could always be obtained by one switch away from any prescribed finite set. Indeed if every residue could be blocked separately, take the union of those finite blockers. After making the one switch, add the needed signed multiple of \(g\) outside its support to make the total exactly \(j\), a contradiction.

Put \(m=g/\gcd(g,2)\). For three distinct remaining names, write \(p_{uv}\) for the length between any given occurrences of two of them, with both unit spokes included. Then
\[
                     p_{uw}\equiv p_{uv}+p_{vw}\pmod g .
\]
In particular \(2p_{uv}\equiv0\bmod g\) and every link length is divisible by \(m\). The insertion of \(v\) alone gives
\[
             1+\operatorname{dist}(\operatorname{base}(v),
                 [\operatorname{base}(u),\operatorname{base}(w)])
                              \equiv0\pmod m ,                   \tag{1}
\]
where brackets denote the unique tree path. These conclusions hold for all occurrences. When \(g\) is even, the link prices modulo \(g\) are differences of potentials in \(\{0,g/2\}\), by fixing one reference name in the displayed congruence.

If \(G=0\), for every fixed \(M\) there is a finite set of names outside which every nonzero switch value has magnitude above \(2M\), by taking the union of the finite blockers for these individual values. Thus the left side of (1), before reduction, must exceed \(M\). This is a separation from paths between other names, including paths with very distant endpoints.

## Excluding the small moduli

For the activated leaf hypotheses used in the earlier notes one has
\[
                 G\ne0\qquad\Longrightarrow\qquad m\ge5 .
\]
For an actual body one can choose its interval data before taking limits so as to obtain the stronger \(m\ge7\).

Use the infinite bare ray in the span of the direct occurrences. There are terminal leaf joints off it at uniformly bounded logical distance and spacing, by the uniform canopy argument. Each supplies a terminal interval of four consecutive prices to the leaf names, counting the approach. Its low is uniformly bounded. In the bare case this follows from the bounded leaf size and the established physical fold. In the active case choose the particular path containing the active slot as one of the two station arms, with any other name for the second arm, and use [finite two-name rigidity](finite_two_name.md). One may fix a sufficiently large finite number of the positions at a time. Thus for any sufficiently far ray coordinate \(s\) there is an exit, at or after that position, with total costs from the origin containing
\[
                          q+[0,3],\qquad s\le q\le s+F
\]
for a constant \(F\). The name may depend on the price. The origin can be shifted past any fixed collection of positions.

If \(G\ne0\), make \(F+10\) disjoint groups of switches with net increment \(2m\) each, all away from the finite exceptions already removed. Place all switch words in one cyclic list, with just one gap for a mobile activated name. Outside the switches keep fixed endpoint connections. Put the origin on the ray beyond the projections of every fixed role, including all its used occurrences. In the price from which twice the mobile coordinate has been subtracted, arrange an even constant \(C\). When \(g\) is even, all fixed-end word differences are even. Thus by replacing the words by direct links and taking a common occurrence for each direct name for this parity test, one sees the even parity by the tree metric. When \(g\) is odd, prepare an additional disjoint group of increment \(g\) before fixing the origin, and use whichever orientation gives even parity.

The actual prices of the list then include
\[
             C+2q+2j+2mi,\qquad 0\le j\le3,\quad 0\le i\le F+10 .
\]
Choose both incidences of the moving role at the same price on separate copies. The anchored lifting rule applies to each complete choice. If \(m\le4\), the increments after division by two cover \([0,F]\). Taking a large dyadic \(P\) and \(s=(P-C)/2-F\) realizes \(P\), impossible.

For the strengthened choice note that every raw passing interval \([a,2a+3]\) in an actual ordinary body starts at \(a\ge2\). Otherwise the direct edge and a three-edge alternative would give a square. Its width is at least five. The sum of the passing intervals in a nonbare slot retains this width even with the actual external joins, and has upper end at least twice the lower plus one. Select the usual weak interval and record also its first six consecutive values when needed. If the first six extend above twice lower plus one, the lower was bounded, and this is just bounded additional data. At an all-bare leaf the physical fold has the same width-five guarantee. Consequently the interval at the mobile coordinate has \(0\le j\le5\), excluding \(m\le6\) by the same calculation. This choice must be made when transferring the inter-arm and replica tests. It does not infer additional prices from a numerical weak interval alone.

This leaves genuine metric obstructions. The case \(G=0\) allows increasingly sparse whiskers, and \(m\ge5\) permits long branches whose lengths between terminal points have common factors. No implication that either pattern is realizable with full physical stars is established.
