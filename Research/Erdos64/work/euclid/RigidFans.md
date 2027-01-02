# Counting actual contacts at a repeated hub in a rigid skeleton

2 January 2027 UTC. This removes dependence on the largest unused child price in [RigidPrices](RigidPrices.md). The gain in the recursion is recorded in [CleanRate](CleanRate.md).

## 1. The hub bound

Use a simple 3-connected skeleton R and parent edge e between x and y. Expand its other edges by private two-terminal networks as in RigidPrices, with positive lengths. Fix k bounding the cardinality of the x,y price set in the full opening. Omit optionally one edge f and its open expansion. Fix **any** skeleton x,y path in the remaining graph with any one choice in each of its links, and write P for its physical realization, of length u. Its skeleton sites are anchors with coordinates in \([0,u]\). Put
\[
                \mathcal D=\{u-|Q|: Q\text{ a full physical
                                    through path}\}.
\]
Zero belongs to this set of at most k integers. Negative values are allowed. Neither cleanliness nor longestness is required yet.

A support for a link between anchors means one chord, or one component of R off all the anchors together with its links to the anchors. In this paragraph use **full** R for these supports, restoring f if omitted, but never using the parent marker e for a link. Links have no internal visit to P, and different supports are private off P. A link with tips a,b and price l has signed saving \(|b-a|-l\) in \(\mathcal D\), by substitution on P.

Fix an anchor h. From each of a list of distinct other anchors take one link to h. Suppose they are on different supports. There are at most \(100(k+2)^4\) such donors.

**Proof.** Consider donors strictly before h, and let b be their last coordinate. Deal directly with a list of size at most one. In the portion of P strictly before h take all chord spans and for each other support take a link joining the two extreme contacts of that support strictly before h, whenever it has two. These spans cover strictly every anchor strictly spanned by any link with both tips before h.

Let t be the last anchor before b that is not strictly covered; x is available. If t is not x, connect b to x in \(R-\{t,h\}\). Starting at b, take the first exit from the anchors of the open interval \((t,h)\) to another anchor outside this interval, ignoring off-path sites and looking at successive anchor visits. The exit cannot go to the left of t by the choice of t. It must go from \(w\in(t,h)\) to \(v>h\). It cannot use e, whose two ends are outside the interval. Use this actual link, with f allowed, at an arbitrary physical price.

Discard the at most one donor on its support. For any two remaining donors \(i<j\le t\), take the passage in order
\[
                             x,\ i,\ h,\ j,\ w,\ v,\ y
\]
using both fan links, the P portion j to w, the exit and the outer tails. Coincidence with a path endpoint gives a trivial tail. This path is simple. Its signed saving is
\[
                        D_i+D_j+D_{wv}-2(h-j).
\]
Consequently \(2(h-j)\in3\mathcal D-\mathcal D\), which gives at most \(k^4\) values of j after fixing the first i. There are at most \(k^4+2\) donors at or before t, including the case \(t=x\).

All anchors strictly between t and b are strictly covered. Take an inclusion-minimal sublist of the indicated spans covering these anchors strictly. If nonempty it is one overlapping chain, with both left and right ends increasing strictly and interval j ending at or before the start of interval \(j+2\). Indeed if two consecutive spans failed to overlap strictly, the right endpoint of the earlier one would be an uncovered anchor strictly between t and b. A span must cover some needed anchor to have been retained. If nonconsecutive intervals overlapped strictly all anchors strictly covered by the intervening one would already be covered. This also proves the ordering by removing redundant containments.

At a fixed parity of index, the members of nonzero signed saving can be installed independently on P. Spans may share a common endpoint without sharing edges, and all off-P supports are different. A sum of l nontrivial two-element integer sets has at least \(l+1\) elements, irrespective of signs. Hence there are at most \(2(k-1)\) nonzero members in the chain.

For two consecutive zero-saving members with spans \([a,c],[b',d']\), \(a<b'<c<d'\), the reversal using both gains \(2(c-b')\). This gives a nonzero signed change on their union. Among consecutive zero pairs with starting indices in any fixed class modulo three the unions have disjoint open intervals. All of them can be used independently. Hence there are at most \(3(k-1)\) adjacent zero pairs. Counting zero runs, the entire chain has at most \(7(k-1)+1\) members. These arguments are in the full graph. No used link is repeated, including one containing f.

For one span \([l,r]\) of this chain, all donors i strictly inside it except possibly one have private links with respect to the span. The two-link reversal at \(l<i<r<h\) puts
\[
                          2(r-i)\in \mathcal D+\mathcal D-\mathcal D.
\]
So at most \(k^3+1\) donors are strictly inside that span. Add the donor b and reflect the whole argument for the other side of h. This gives the assertion.

The bound uses consecutive stretches of **strictly covered anchors**, not a presumed ordering of all the links in the entire skeleton. No color, maximality or degree restriction was used.

## 2. Paying for physical path sites

Now use the hypotheses of [MarkedClean §1](MarkedClean.md#1-statement) on the expanded F, including at most d exceptional interior sites and up to two blocked poles. Let P be longest after the optional omission, write m for the original maximum, and suppose \(u\ge m/2\). There is no cap on any child maximum. Put
\[
                        K=k+d+10,\qquad
                        r=\lfloor u/(10^6 K^5)\rfloor.
\]
On P call a traversed link charged if its true price set has at least two elements, its interior contains an exception, or it touches a blocked pole. Write W for the sum of their actual prices on P. Then
\[
                  \boxed{u\le 4 W+10^{45}K^{40}.}              \tag{1}
\]
For \(r=0\) this holds directly.

Use the short positive cover of [RigidPrices §3](RigidPrices.md#3-short-positive-savings) in the remaining graph. It charges at most \(50rK^5\) bad positions, using the threshold \(2r\). Use the long matching of §4 **including chords as well**, taking any choice of price above r, distinct tips and at most one from each remaining support. A chosen chord uses one skeleton edge and the selected choices on different edges are private. The same weighted Locke estimate gives at most \(L=10^{30}K^{20}\) members. It applies in full R at its full weights even if P was chosen without f.

Every remaining support has at most \(k+1\) P contacts by the pendant argument and longestness. A full support before omitting f can be split into at most two of the remaining off-anchor components, or lose one contact to an anchor, or itself be a chord. Thus at most \(2(k+1)+2\) different contacts of that full support need ever be counted. At each selected tip h take all possible different donor sites for long links to h. They number at most \(100K^4(2k+4)\), by choosing one per full support and applying §1. More explicitly assign each donor any one full support and take one donor from each nonempty class. By maximality, every long link off the chosen supports has a selected tip. Thus **all** endpoints of long links can be paid at cost at most
\[
                        L(k+1)+2L(1+100K^4(2k+4)).
\]

Exclude also the \(2r\) end margins, the terminals, the omitted edge's ends, and the possible contaminated components and chords of [MarkedClean §3](MarkedClean.md#3-rigid-estimate-with-exceptions), at cost at most \(4r+10+(d+2)(k+1)+3d\). For \(r\le3\) the estimate is immediate anyway. At an unpaid internal anchor all P links now cost at most r. If it has a component Z there are at least three tips by 3-connectivity when there are three or more anchors. Every other tip is within r of the anchor, because a short link with larger span would have positive saving. Every Z passage between those tips then costs at most \(2r\), and a positive saving even at these neighboring tips would have charged the considered anchor. Equality on every pair contradicts the pendant-leaf identity. If there are only two anchors, P is a single expanded link and is either charged in W or a path of at most three edges. This separate case also covers the possibility of having just one traversed edge.

The remaining unpaid internal anchors need exact chords. Their expansions are clean paths of three edges as in RigidPrices §6. To check the pole condition, an exact chord to a pole from outside the \(2r\) margins would have cost above r. Charge separately all interior sites on the counted traversals of W. All other internal nonanchors are bivalent on unblocked constant links. As in the triple argument of RigidPrices §6 at least one physical site in each run of three is paid. Multiplying the payments by three and absorbing the short-cover terms gives (1).

This argument treats the number of **distinct sites** on a fan. The number of repeated realizations of an edge at the same pair is not bounded by §1.
