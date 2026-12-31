# Disjoint paths reaching a sparse set by power or variable arms

31 December 2026 UTC. This concerns **actual common end sites** in a finite simple dyadic-free graph. It uses [the thin-pair trace bound](thin_tuple_trace.md) for a triangle with two low-multiplicity pairs. High multiplicities permit a different operation, rearranging visits among many labels. The construction requires no minimum-order comparisons.

## 1. Statement

Let H have k sites, and let \(\mathcal P\) consist of t mutually vertex-disjoint simple paths outside H with n sites in total. At some distinct positions on them put arms to H. Each arm has one specified end label in H and a nonempty menu of **positive integer** prices, realized by simple paths between that position and the specified label. Every such path misses all of \(\mathcal P\) and H internally. Arm supports are private outside H, with no edge in two different supports. Choices in one menu need not be compatible with each other. Repeated end labels are permitted.

Take an integer \(B\ge4\). Cut each path into intervals of at most B sites, using the minimum number of intervals. Let \(1\le P\le B\) be an integer. Use just the arms with a sublist of prices in \([1,P]\) having **gcd of the prices** a power of two, including one. This permits a single power price. Let s be the sum, over these intervals, of the numbers of different such end labels. There is an absolute bound
\[
 s\ll (n/B+t)P^4 B^{2/3}+B^9 k\log^{14}(2+k).                 \tag{1}
\]

In particular let the ambient graph have order N', with \(k+t=O((N')^{1-\epsilon})\) for a fixed \(0<\epsilon\le1\). If every assigned arm has a menu of true price gcd a power of two and the labels are different within each path, the number of assignments is
\[
                          O_\epsilon((N')^{1-\epsilon/500}).       \tag{2}
\]
Here and below the constants also use the constant in the input bound on \(k+t\). Indeed take \(B=\lceil(N')^{\epsilon/12}\rceil,\ P=\lfloor B^{1/32}\rfloor\). Arms with maximum above P cost \(O(N'/P)\) by the private interiors. The other two costs in (1) are \(O(N' B^{-1/8})\) and \(O((N')^{1-\epsilon/4}\log^{14}(2+N'))\). For a direct edge P can just be one. Even without distinctness on one path, (2) bounds the sum of the numbers of **different** assigned labels there. The conclusion is also valid for arbitrary assignments choosing at most one eligible arm per position. It does not count all incidences at one arbitrarily high-degree site as separate positions.

## 2. Simple cycles when each edge has different menu increments

Here is the auxiliary link estimate. Let a simple graph on at most k actual labels have an independent private link for each edge, with interiors off all labels and disjoint across links. Each link offers the same base price \(1\le a\le3B\), and any of its own additional increments from a set including zero, with one common positive member b, all in \([0,2B]\) and of common gcd h. Thus the sets themselves can differ. Assume \(\gcd(a,h)\) a power of two. Then the graph has
\[
                             O(B^4 k\log^2(2+k))                \tag{3}
\]
edges.

We recall a trace argument on the simple label graph. If it has minimum degree \(\delta>2r^2\) and even \(r\ge4\log_2(2+k)+2\), it has a simple r-cycle. With D the degree matrix and A the adjacency matrix let \(M=D^{-1/2}AD^{-1/2}\), \(T=\operatorname{tr}(M^r)\ge1\). The diagonal at a vertex v satisfies \((M^2)_{vv}\le1/\delta\). For \(2\le j\le r\), expand in an orthonormal eigenbasis, take absolute eigenvalues and interpolate by Hölder to give
\[
 (M^j)_{vv}\le
 ((M^2)_{vv})^{(r-j)/(r-2)}
 ((M^r)_{vv})^{(j-2)/(r-2)} .
\]
A repeated label at two different cyclic times distance j apart contributes zero for adjacent times. Otherwise the closed-walk weight of this collision is
\[
 \sum_v(M^j)_{vv}(M^{r-j})_{vv}
 \le \delta^{-r/(r-2)} k^{2/(r-2)}T^{1-2/(r-2)}
 \le 2T/\delta .
\]
Summing over pairs of times leaves positive weight on a simple cycle.

Put \(R=\lceil 256B^2\log_2(2+k)\rceil\). Choose the first power D' at least aR. Take the largest even r satisfying
\[
                 D'-ra\equiv0\pmod h,\qquad D'-ra\ge4B^2 .
\]
Such a residue exists since \(\gcd(2a,h)\) is dyadic. Consecutive eligible even integers in this residue differ by at most \(2h\), so
\[
                    R/2\le r\le2R,\qquad
                 4B^2\le D'-ra\le16B^2 .
\]
On any r-cycle reserve \(\lceil16B^2/b\rceil\) copies of the common increment b. On at most \(b/h-1\) other edges we can correct to any multiple of h modulo b. Indeed after division by h each addition uses a set containing zero and generating the full residue group, so every proper nonempty sumset grows by at least one. There are enough edges for both operations by the bound on r. The correcting price is at most \(4B^2\). The reserved copies of b now give the exact remaining increment to \(D'-ra\), and zero can be used elsewhere. This contradicts dyadic avoidance by lifting on the r distinct links.

If the edge count exceeded \(2r^2 k\), peeling vertices of degree at most \(2r^2\) would leave a nonempty minimum degree above this threshold. This proves (3).

## 3. Removing intervals with rare pairs

Choose one eligible position per label in each interval and choose a witnessing sublist there. Classify it by its minimum p and the gcd h of differences from p, taking \(h=0\) on a singleton. Within each interval subdivide each such class according to the position modulo p, and also modulo h when h is positive. This gives at most \(O(P^4)\) lists per interval. Positions are in the order on their path. In a list any two positions at distance d provide a link between the **actual** labels of base price
\[
                                   a=d+2p.
\]
Take the two arms and the intervening line segment. Their combined available increments are nonnegative, include zero, and have gcd h in the variable case. In that case \(\gcd(a,h)\) is dyadic since \(h\mid d\) and \(\gcd(p,h)\) is dyadic.

Use the following data for each such unordered pair of actual labels.

* When \(h>0\) use \(a,h,b\), where b is the least positive increment on this link.
* When \(h=0\) use \(p,d\) with the singleton flag.

Declare the pair here thin when **at most B distinct intervals** in the whole collection witness this pair of actual labels in a single list with these same data. Each interval contributes only once for that pair, since we chose one position per label there.

In the case \(h>0\), remove any interval exhibiting a thin pair. Keep one witnessing pair per such interval. Group by \(a,h,b\) in \(O(B^3)\) classes. In each class the multigraph of these pairs has multiplicity at most B. Keep one representative of every pair at cost at most this factor. Its actual link is private from the others outside H since no interval was used twice. By §2 we pay \(O(B^4 k\log^2(2+k))\) for the simple graph in each class. The number of removed intervals is therefore \(O(B^8 k\log^2(2+k))\).

For \(h=0\) use the \(p,d\) test of thinness. Here p itself is a power. Remove any interval with three positions in one list exhibiting **two** thin pairs. Keep one such triple, in increasing order, per removed interval of this type. It gives three available prices
\[
                      2p+d_1,\quad 2p+d_2,\quad 2p+d_1+d_2 ,
\]
for the two successive gaps and their sum. The gcd divides \(2p\) and so is dyadic. Group by \(p,d_1,d_2\) and the choice of two thin pairs, in \(O(B^3)\) classes. In each use [the thin-pair estimate](thin_tuple_trace.md#1-scope) on three roles with multiplicity B on the chosen two pairs, which form a tree. Its price cap is \(3B\). The records are private between intervals, and the three individual link choices inside one record are never required together. This again costs \(O(B^8 k\log^{14}(2+k))\) intervals using the explicit fourth power of the price cap there.

Discarding all removed intervals loses at most B positions apiece. Thinness was defined before discarding. In a surviving list the thin pairs form at most a matching, so keep at least half its labels with no thin pair. For **any cyclic order on any subset of this reduced list having at least three labels** every edge can be made on a private link of the specified base length, with increments of gcd h if positive. Indeed at most B edges are requested and each has more than B witness intervals, so choose a different interval for every edge. This allows arbitrary changes on that edge's two arms at their fixed actual labels, even if the witnessing list occurs in a different order or at different positions than in the original interval.

## 4. Rearranging the visits of thick pairs

Suppose the reduced list has \(u>256 B^{2/3}\) labels. Write their coordinates, after subtracting the first and dividing by p, as \(0=c_1<\cdots<c_u\le B\). Base prices divided by p now have the form
\[
                             2+|c_i-c_j|.
\]
Only the arithmetic uses these scaled positions. The realized prices will be in original units, and the participating intervals can all be different.

Reserve the last \(\lceil u/2\rceil\) coordinates. Start a cyclic visiting order in the first half, using several quartets as follows. Break \([0,B]\) into consecutive integer intervals of \(\lfloor u/8\rfloor\) sites at most, using the minimum number. There are at most \(20B/u\) such intervals. Within **each** use as many of the first \(\lfloor u/2\rfloor\) coordinates as possible in a whole number \(4v_j\) of positions. Read the first \(2v_j\) of them as successive pairs \((l_i,x_i)\), and the other \(2v_j\) as successive pairs \((y_i,r_i)\), all increasing. Make the quartets in this indicated order separately in every interval, then list all quartets in interval order. In total \(v=\sum v_j\ge u/16\), since at most \(60B/u\) coordinates were omitted for divisibility. Put
\[
               D_0=\sum_i(y_i-x_i),\qquad S_0=\sum_i(r_i-l_i).
\]
An inner gap in interval j has at least \(2v_j-1\) steps, so
\[
               D_0\ge\sum_j v_j^2\ge u^3/(5120 B)>32B .
\] Also \(S_0\le D_0+B\) since the two lists of outer short gaps are disjoint.

Visit the quartets in order. Use \(l_i,x_i,y_i,r_i\) for odd i and its reverse for even i. The baseline travel inside them is \(S_0\). Within each interval successive quartets join on the same side, so these connectors together cost at most \(2B\) in travel over all intervals. Between intervals the connectors move to the right, with at most another B in travel. Follow by the first and last of the reserved coordinates, then close back to the initial site. These last three travels cost at most \(3B\). Add two per visited site, at most \(2B\) more. Thus the initial cost in physical units is at most
\[
                                   p(D_0+9B).
\]
The base contribution of the circuit is always divisible by \(2p\), since total travel on a line in a closed order is even.

Keep the following two choices independent of each other.

1. In any quartet we may interchange its two middle visits, increasing the cost by \(2p(y_i-x_i)\). All these increments in units of \(2p\) are at most \(u/8\).
2. Insert any number of remaining reserved coordinates, in increasing order between the first and last reserved positions. This adds no travel and costs \(2p\) per insertion. There are at least \(u/4\) available.

The resulting base costs therefore include the initial cost plus **every** multiple of \(2p\) between 0 and \(2pD_0\). Indeed each new shift in the first operation is smaller than the initial interval in the second. The orders use each chosen label exactly once regardless of the swaps.

When \(h=0\), \(2p\) is dyadic. Otherwise \(g_0=\gcd(2p,h)\) is dyadic. Take a power D strictly above the initial cost plus \(4pB\), and at most twice that quantity. Thus D exceeds \(2p\) and
\[
                   D\le\text{initial cost}+2pD_0 ,
\]
using \(D_0>32B\). The difference from the initial cost is divisible by \(g_0\) when \(h>0\), or by \(2p\) when \(h=0\).

There is one compatibility detail when \(h>0\). We choose any \(2p\) **fixed connectors** between successive quartets. These exist since the positions before rescaling were p-separated, so \(p\le B/(u-1)\) and \(v-1\ge 2p\) at the above threshold. Their two terminal labels do not change in any of the visiting orders. Choose different physical witness intervals for these edges first. Their increment sets each contain zero and generate all multiples of \(g_0\) modulo \(2p\), by the specified gcd h. As in §2 they suffice to correct exactly the required residue, with total physical correction at most \(4pB\). In the singleton case take correction zero.

Now choose the swaps and insertions giving D minus that correction. Realize the remaining links greedily in unused witness intervals, which still exist since the final cycle uses at most B intervals. No additional increments need be taken. A lifted circuit is simple since each actual label occurs just once in the order, interiors miss H and the witness intervals have disjoint private supports. We have obtained a forbidden dyadic.

Thus every reduced list has at most \(256 B^{2/3}\) labels. Undo the factor two, sum the lists and intervals, and add the discard cost of §3. This proves (1).

## 5. Scope of the arm condition

A uniform odd common divisor can block the conclusion even for simple private wires. For example take r disjoint paths and the same k actual labels off them. On each path choose k positions at spacings three. Join each to its own label by a distinct path of length three, using the same label order on every path and no other edges. The graph is a subdivision by three of each edge of a simple graph and has no dyadic cycles. With \(r=k\), the label and path counts are of order the square root of the graph order while there are order rk assignments. The new degree-two sites matter in a full-star application.

The [finite arithmetic and layout check](check_sparse_reachers.py) and [receipt](check_sparse_reachers.txt) illustrate both cases of §4 and the varying increment choices in §2. These controls do not test the full thin-pair trace proof.
