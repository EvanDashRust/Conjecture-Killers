# Equal-cost exits forced by a crossing in the original metric

2 January 2027 UTC. The [movement test](shared_anchor_rank.md) works after a bounded deletion. Here a single ordinary return forces an ordinary outside exit in **each** sufficiently long rank interval it crosses. The price threshold on the output is exactly the same as the input. We use the metric of the original X throughout.

## 1. The finite statement

Use the [physical setup](shared_anchor_rank.md#1-physical-data-and-rank) on the m-edge path P, with no useful activation inside its relative band of tolerance \(\eta\), \(0<\eta<1/4\), and \(d=\eta m/100\). The working graph can be the ordinary graph, the prescribed-edge graph avoiding its marker, or the full two-contact opening with P's two contacts as the only possible exits to its exterior. Use \(\ell\) private active ears between disjoint P intervals A and B of lengths at most d, A first. Include all k changes on each, at prices at most \(R\le d\). With A forward and B backward the matched tips increase strictly on both rails. The rank \(r(x)\) counts tips strictly preceding x on its own rail in those orientations. Either tip of ear i has rank \(i-1\).

An ordinary link is an allowed path with different tips on P and no other P visits. Allow ordinary P steps as well for the displacement and exit counts. Assume that each point of every X geodesic is within distance T of every path between its ends, with integral \(T\ge1\). Set
\[
                  S=4T+2,\qquad 2S\le D\le d .
\]
An exit from a rank interval is an ordinary link of length at most D from a rail position with rank in that interval to P **off both closed rails**.

Fix integers r,L with
\[
               L\ge16(S+1),\qquad [r-L,r+L]\subseteq[6,\ell-6].
\]
Divide P at this rank band.

* The outer pieces comprise the P tails before A and after B, together with all rail sites of rank at most \(r-L\).
* The inner piece comprises the P portion between A and B, together with all rail sites of rank at least \(r+L\).

**If an ordinary link E of cost at most D joins either outer piece to the inner piece, there is an exit from \([r-L,r+L]\).** In particular, absence of such exits precludes every such E at full price D, also when it uses a rail tip. The choices \(D=1000(T+R),\ L=100D\) work whenever \(D\le d\), with harmless integer rounding. There is no requirement \(D\ll L\) beyond the displayed hypotheses.

## 2. Two metric facts

Map X into a rooted tree by choosing any vertex o and putting in one node all sites at level j connected by paths whose sites have levels at least j, with levels given by distance from o. The parent of a positive-level node is the class one step up a shortest ascent from any of its members. This is well-defined since the two first steps back to the root from two members are connected at level at least \(j-1\). Adjacent X sites map to equal or adjacent nodes, using the same test. Denote this map by \(\pi\).

Two sites x,y mapping to the same node are at X distance at most S. This holds via o at level below \(T+1\). Otherwise take the point p after \(T+1\) ascending steps from x. Use a high path to y and an ascent from y to o, erasing loops, as the other path from x to o. A point within T of p is too low to lie on the high path and lies at most \(2T+1\) steps up the second ascent. Thus the total distance is at most \(T+1+T+2T+1=S\).

Use [the ordinary-link rank calculation](shared_anchor_rank.md#2-every-short-ordinary-link-pays-rank-displacement). One ordinary link of price at most \(2d\) between rail sites changes rank by at most three, even for two different rails. Ordinary steps change rank by at most one.

Suppose there is **no** exit from the given band. Put \(b=8(S+1)\). Starting at any rail site of rank within b of r, a walk of at most S steps in X cannot hit a P site off the rails. Before any first such visit, all P visits have ranks within \(b+3S<L\) of r by the preceding bound, splitting at those visits and erasing loops. Therefore it cannot yet have reached a terminal of P, including a terminal on a rail since those have extreme ranks. In the two-contact case it has not left the working open set, and in the specified-edge test it has not used the marker. A first outside P visit would now give an actual exit from the band by using the piece from the last rail hit, impossible. All the rail visits on this walk differ from its first rank by at most \(3S\).

## 3. One physical return and the two ends of E

Use the rail A if E has its outer end at A or on the preceding tail. Otherwise use B, reversing P in the description. On this rail take a segment Q with end ranks \(r-b,r+b\). There is a connected return F between these ends consisting of the rail and P back to the outer tip of E, E itself, then the inner portion of P back to the other Q end. The inner tip of E can even be on the other rail at rank at least \(r+L\). All P sites of F are off the rails or have ranks outside \((r-b,r+b)\).

No site of Q of rank within \(3S\) of r has image in the subtree \(\pi(F)\). Indeed a shared image would give an X path of length at most S from that site to F. A P site on F is impossible by §2 since \(6S<b\). If the path reaches an open site of E, continue on E to its **nearer end** in steps along E. The resulting walk costs at most
\[
                               S+|E|/2\le D .
\]

All rail visits before the final leg have rank within \(6S\) of r. If the chosen end is off both rails, trimming from the last rail visit gives a prohibited exit, erasing loops if necessary. If it is on a rail, that final ordinary leg changes rank by at most three. But the end rank is at least L away from r. This proves the assertion. The extension cost was paid by one end of E, without assuming a small cost to any one prescribed end.

## 4. The excursion in the tree

Choose any Q site of rank r. Its image is in a component of the tree off \(\pi(F)\) with a unique attachment node in that subtree. The projected Q visits this same node before and after the chosen point, since its two ends project into \(\pi(F)\) and each step goes between equal or adjacent nodes. Take corresponding positions u and v of Q, in order. We have \(d_X(u,v)\le S\) by the fiber bound. The second fact of §2 applies, so their ranks differ by at most \(3S\). Those two ranks bracket r by monotonicity along Q. Both are therefore within \(3S\) of r, contradicting §3. This proves §1.

The geodesic estimate in [metric damage](metric_damage.md#4-application-to-damage) supplies \(T=O(z+n^c)\) for every fixed \(c>0\) or \(T=O(z+\Psi(n))\) with its quantitative inputs. This branch uses no rank assumption on a graph after deletion.

## 5. Repeated real landings

Partition the part of P outside the two rails into H bins of diameter at most d as in [the directional argument](shared_anchor_rank.md#3-outside-destinations-in-one-direction). Take any consecutive run of M ranks in \([6,\ell-6]\). Suppose one ordinary link E of price at most D connects the outer side of the entire run to its inner side as in §1. Then **every** subrun of \(2L+1\) ranks has an exit at the same threshold. This also applies to a single exit from a rail rank into P outside both rails: for every run strictly between that rank and the corresponding exterior side, the exit itself serves as E.

Take alternate complete subruns of length \(2L+1\) and one exit from each. They are private off their exterior endpoints: an open meeting would give a path between their starting sites of price at most \(2D\le2d\) and rank change greater than three. For \(M\ge100(H+1)L\), some one bin receives at least \(M/(10HL)\) of these exits. There is a bin since there is an exit. Their arrivals are at a **single true vertex** h by [the opposite-rail test](shared_anchor_return.md#1-one-alternative-per-outside-bin), even for starts on different rails. The start ranks of the extreme two of them differ by at least \(M/(10H)\), by the subrun spacing.

Consequently [the landing obstruction](shared_anchor_landing.md#2-application-at-an-old-matching) is available with many spare matched indices, subject to the survival of its indicated rail portions and backup. And [the activated cycle](shared_anchor_return.md#3-a-repeated-outside-site-closes-a-long-list-on-one-cycle) exists with j of its networks for any positive
\[
           j\le M/(10H)-4,\qquad jR\le d,
\]
of the indicated parity for those two extreme starts. This gives a genuine interval of width jk on one cycle. It alone does not put the interval across a power or inside the required terminal price band.

[Finite checks](expander_rank_exits_check.py) test the tree attachment, nearest-end price and rank budgets. [Receipt](expander_rank_exits_check.txt).
