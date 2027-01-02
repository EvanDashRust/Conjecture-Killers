# Opposite-rail exits and a price interval on a real return

2 January 2027 UTC. The [activation rank test](shared_anchor_rank.md) can charge the two directions to the same exterior list. One exterior link alone can also be woven through many genuine changes. We keep track of the location of the resulting prices. They may be below the original band, a distinction that matters for the use of this test.

## 1. One alternative per outside bin

Use A,B in P order, the matched active ears \(E_i\), their ranks and \(d=\eta m/100\) as in [the rank calculation](shared_anchor_rank.md#1-physical-data-and-rank). Thus \(a_i\) increase, \(b_i\) decrease, each ear has k independent unit changes, and the whole support of each is private. Let R bound the actual prices on those ears, \(R\le d\). A link is simple, otherwise off P, and costs at most d in the working graph. In particular the marker, if present, is unavailable on a link. Ordinary links do not have to be adjustable.

Take any exterior interval C of coordinate diameter at most d disjoint from A and B. Use all links from **either** rail at ranks between 6 and \(l-6\) into C. Then either their starting ranks lie in one integer interval of diameter at most six, or all their arrivals in C coincide at one actual P vertex.

It suffices to exclude a vertex-disjoint pair of such links. Two on the same rail were excluded by [the four-link test](shared_anchor_rank.md#3-outside-destinations-in-one-direction). Suppose one starts on each rail.

* If C follows both rails in P order, take five candidate matched ears earlier in both rank orders than the given starts. Keep one missing the two links, possible by angular separation. Its tips are first in A and last in B among the six tips. Its matching edge is \((1,4)\), and the other two go from 2 and 3 to 5 and 6 in either order.
* If C precedes both rails, reflect the argument.
* If C is between A and B, take five later candidates instead and again keep one. Its tips are second in A and first in B. Its matching edge is \((2,5)\), and the other two connect 1 and 6 to 3 and 4 in either order.

In all cases the matching with the retained pairs \((2,3),(4,5)\) is connected. The actual path with its old outer tails uses all three links and can install all k adjustments on the selected matched ear. The omitted intervals together cost at most \(3d\) and the additions at most \(3d\), contrary to the denial.

If two starting ranks differ by more than three, an open meeting would give a connection of price at most \(2d\), contrary to [the ordinary link bound](shared_anchor_rank.md#2-every-short-ordinary-link-pays-rank-displacement). Such starts must therefore have the same actual target. When the rank range exceeds six, use its extreme ranks to see that every start has that target.

Consequently the outside deletion in [the movement result](shared_anchor_rank.md#4-movement-against-unrestricted-ambient-routes) needs just H sites and \(7H+12\) marked ranks, where H counts the outside bins. Also if a given landing h on either rail at a tested rank receives links from two different C sites, **every** tested landing of either rail from C lies within three ranks of h.

## 2. One actual exit carries many adjustments on a terminal path

Suppose there is even one link from a rail position of rank r to an outside position. Write \(x<y\) for the two link tips in P order, interchanging the whole orientation as needed in the proof. Write w for its actual price. Put \(t=\min(r,l-r)\). For **any even** positive j with
\[
                           j\le t-2,\qquad jR\le d
\]
there is an actual terminal path with jk independent changes, all resulting prices in
\[
              \boxed{\big[m-(y-x)+w-d,\
                            m-(y-x)+w+2d\big].}                \tag{1}
\]
Thus its price differs from the single-link price by at most \(2d\), with no dependence on the size of the omitted middle of P.

If the exterior site precedes both rails, all matched ears strictly preceding the starting rank interleave the given link. For one after both rails reverse the entire order. If the site is between A and B, use the matched ears strictly following that rank, orienting P from the nearer rail in the sense of its order. This gives at least \(t-1\) interleaving matched ears, allowing for a possible equality at the starting tip. At most one meets the given link on its open part. In the resulting orientation our j selected ears have tips
\[
                      x<c_1<\cdots<c_j<y<e_j<\cdots<e_1.
\]
All the \(c_i\) lie in one rail and all the \(e_i\) in the other. Follow P up to x and the exit to y. Go forward to \(e_j\), take that ear to \(c_j\), go backward to \(c_{j-1}\), take its ear to \(e_{j-1}\), and continue alternating in decreasing order of indices. Since j is even the last landing is \(e_1\), from which use the final P tail. This is the [nested weaving operation](radial_nested_volume.md#1-rank-on-any-nested-matching) with an explicit band calculation. It also allows a trivial initial or final P tail.

The alternating joins on each rail are disjoint, and every open support is private from all other pieces. In comparison with the direct exit route, the path forgoes at most d steps of the y-to-end portion, all between \(e_j\) and \(e_1\). It adds at most d P steps inside \([c_1,c_j]\), together with at most \(jR\) in the selected openings. This proves (1). Each of the j networks allows its k unit changes, independently of all the others.

In particular if there is **no** interval of width jk anywhere through \(m+3d\), every position of rank between \(j+2\) and \(l-j-2\) has no such link to the exterior. The movement proof on that range then uses **no deletion**. The location requirement in this inference is stronger than the absence of one useful occurrence close to m.

## 3. A repeated outside site closes a long list on one cycle

Suppose two links to a common exterior h start on either rail at ranks \(r_1<r_2\), with \(r_2-r_1>3\). The links are private off h, by the open meeting argument of §1. For any positive j at most \(r_2-r_1-4\), of even parity when the starts are on the same rail and odd parity otherwise, we can use j matched ears on a genuine simple cycle through h. If \(jR\le d\), all its prices are at most \(5d\) and include an interval of width jk.

Take matched indices strictly inside the two ranks, omitting one further rank if necessary for a tip equality, and discard the at most two open conflicts with the links. There are at least \(r_2-r_1-4\) usable indices. From h go to the first start and travel in increasing rail rank, switching rails at the chosen indices in their increasing order. End on the required rail by the parity choice, continue to the second start and return to h. The two rail orders, privacy, and strict margins at the starts make this a simple cycle. At most \(2d\) steps lie on the rails, \(2d\) on the two outside links and \(jR\) in changed ears. The price interval is independent of any activation on the links themselves. This is a width conclusion and by itself need not put a power of two inside the interval.

[Finite checks](shared_anchor_return_check.py) and [receipt](shared_anchor_return_check.txt) cover the opposite-rail layouts, price preservation on nested returns, and both endpoint parities on the cycle.
