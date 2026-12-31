# Two reflection tests at complementary distances from a power

31 December 2026 UTC. This uses the endpoint layers of [Vivian 620 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b9d86fe2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-620.md) differently at the lower and upper reflecting powers. In the upper test, small distances that cannot be reflected are **not charged as individual errors**. We count the centers within those distances by the lower test. The new loss is linear in the suffix deficit up to logarithms.

## 1. Finite theorem

Take distinct integer positions \(x_i\) in an interval of length P, a power of two. At i use any menu \(A_i\subseteq[1,r_i]\) with maximum \(P\le r_i<2P\). Suppose for every \(i<j\) in position order
\[
                   (A_i+A_j+x_j-x_i)\cap\{4,8,16,\ldots\}
                                      =\varnothing .
\]
Assume every suffix of \([1,r_i]\) with t integer sites has at least \(t/2-D\) entries of \(A_i\), where \(D\ge1\) is independent of i. Then the number of positions is
\[
                         O(D\log^2(2+P/D)).                       \tag{1}
\]
No assertion about simultaneous choices at three positions is required. Assume \(P>1000D\), as otherwise spacing suffices.

## 2. One interval of heights

For \(Q=P\) or \(2P\) set
\[
          B_i=A_i-x_i,\qquad C_i=2Q-A_i-x_i .
\]
For \(x_i<x_j\), \(B_i,C_j\) are disjoint in their common coordinates. If \(r_i,r_j\le2Q-1-(x_j-x_i)\), the overlap of their two ambient intervals is
\[
                      [2Q-r_j-x_j,\ r_i-x_i] .
\]
Whenever nonempty, this is a suffix on each original axis, reversing the second, so at most \(2D\) integer positions in the overlap are in neither set. Equivalently, writing \(w\) for the reflected coordinate, \(Q-w\) is in that overlap when
\[
                     x_i+(Q-r_i)\le w\le x_j-(Q-r_j).          \tag{2}
\]

Here is the reflection rule we will use. In a list with first and last positions \(x_-,x_+\), color w by membership of \(Q-w\) in \(B_-\). For an interior position \(x_j\) compare \(w_1=x_j-d,w_2=x_j+d\) with \(d>0\). If (2) holds at \(w_1\) for the pair \((-,j)\), and at \(w_2\) for both \((j,+),(-,+)\), the two colors differ apart from at most \(6D\) exceptional values of d per center. Indeed the complementary membership of \(C_j\) at the left point tests the very same j price as \(B_j\) at the right point. The other two comparisons identify the B colors there. The three exceptional sets each have size at most \(2D\).

For three centers i,j,k the three integers \(x_i+x_j-x_k,\ x_j+x_k-x_i,\ x_k+x_i-x_j\) have pairwise midpoints at precisely the centers. The distances to the corresponding midpoints are the pairwise differences of the other two centers. When all three comparisons are licensed, one of these distances is exceptional, since three colors taken from two possibilities cannot be pairwise different. In a group of m centers there are at most \(O(Dm^2)\) such triples: at any given center and exceptional distance, the other two positions have prescribed separation and at most \(2m\) ordered choices. Hence if a fixed positive proportion of all triples are licensed then \(m=O(D)\).

## 3. The lower half of the price band

Take \(r_i<3P/2\) and divide the positions into a bounded number of windows of width \(P/8\). Use \(Q=P\). Every ordered pair in a window meets the two upper bounds on r required for (2). As \(r_i\ge P\), for interior centers every positive d that keeps the two points between the extreme positions of the window list is licensed.

Partition the interior of that position range by nearer-end distances in doubling layers, resolving the central tie once. On each side a layer has diameter at most the distance of its nearest site to that end, hence to both ends. Thus all triples of centers in it are licensed. Each layer has \(O(D)\) centers. The layers at distances at most D together cost \(O(D)\) by spacing. Including the extremes gives \(O(D\log(2+P/D))\) centers in this part.

## 4. The upper half near the next power

Take \(r_i\ge3P/2\), and group by \(h_i=2P-r_i\).

### Very short missing tails

When \(h_i\le 8D\), use \(Q=2P\) on all such positions at once. The required endpoint upper bounds hold even across the whole range P. In (2) the loss needed at either end is at most \(8D\). Restrict the coloring interval to \([x_-+\lceil8D\rceil,x_+-\lceil8D\rceil]\). For any center and argument pair in it, only distances \(d<8D\) need be added to the exceptional count. This and the two discarded edge strips cost \(O(D)\) per center or in total, respectively. As in §3 the endpoint layers now give \(O(D\log(2+P/D))\) sites. Short or empty intervals of this kind are covered directly by the strip bound.

### A doubling group of missing tails

Now take \(H\le h_i<2H\) for a dyadic \(H\ge 4D\), restricting to \(h_i>8D\). First use \(Q=P\). In **any** interval of length \(H/4\), the endpoint upper bounds hold since \(h_i\ge H\). Moreover \(Q-r_i\le-P/2\), so (2) has a margin of at least \(P/2\) beyond each compared position. Every triple of interior centers is licensed: its arguments are at distance at most \(H/4\le P/8\) from their respective centers, and each of the three required pair inequalities holds even at the closest possible ends. Thus any such interval contains only \(O(D)\) sites, including its own two extremes. In particular any interval of length \(8H\) also costs \(O(D)\) sites.

Next use \(Q=2P\) on the whole doubling group. Remove two strips of width \(2H\) from the extreme positions, leaving \([x_-+2H,x_+-2H]\). Each strip has only \(O(D)\) sites by the lower test just proved. On the remaining interval use doubling layers from each nearer endpoint as in §3. A layer has diameter within the margin needed to keep the reflected arguments in the interval. Within each layer, **every triple whose pairwise distances are at least \(2H\)** is licensed by (2). Each center has \(O(D)\) possible neighbors at distance below \(2H\) by the lower test, irrespective of the layer's width. Among m centers at most \(O(Dm^2)\) triples are therefore excluded. The licensed triples also number \(O(Dm^2)\) by §2, so the layer has \(O(D)\) sites.

Layers of width at most \(2H\) cost only \(O(D)\) together at each end by the same lower test, and there are \(O(\log(2+P/H))\) larger layers. Thus this doubling group costs \(O(D\log(2+P/H))\). Summation over H proves (1).

## 5. An almost single-logarithm bound for the whole physical price

In the notation of [the interior count](interior_holes.md), use \(D=L+w+1\) multiplied by a fixed sufficiently large coefficient for the suffix estimate there. In any one dyadic cap scale \(P\ge D\), a specified boundary can be crossed by images from only \(O(D\log^2(2+P/D))\) sites. Indeed the origins are in a bounded number of P windows, where (1) applies. Smaller scales together cost \(O(D)\) by spacing alone. The omitted positions at cap scale at least a fixed fraction of n cost \(O(D\log^2(2+n/D))\) as well, with only a bounded number of scales. Thus we can take
\[
                     E=O(D\log^3(2+n/D))
\]
for every boundary loss in [the two interior slices](interior_holes.md#3-two-interior-counts). This is \(o(n)\) in the regime \(n/D\to\infty\) as required there. Those slices give
\[
                   n\le C D\log^3(2+n/D)\log(2n).
\]
Put \(r=n/D\). The function \(r/\log^3(2+r)\) is eventually increasing, and comparison at a sufficiently large constant times \(\ell(n)\ell_2(n)^3\) gives \(r=O(\ell(n)\ell_2(n)^3)\), with \(\ell(x)=\log_2(2x)\), \(\ell_2(x)=\log_2(2+\ell(x))\). This implies \(n\le D^2\) eventually, allowing D inside the logarithms. Recalling \(p=\Theta(n)\) in that argument gives
\[
                  p=O\big((L+w+1)\ell(L+w+1)\ell_2(L+w+1)^3\big).
\]
No exterior of the starting menu is needed for this last bound.

By [the full-price half branch](half_branch.md) a violation of the following bound would give a proper raw of price \(\Theta(R)\), \(L\le M,\ w=O(K)\), impossible:
\[
       \boxed{\displaystyle R=O(K\ell(K)\ell_2(K)^3)
                            =O(M\ell(M)\ell_2(M)^3).}
\]
As usual R counts the maximum sum of slot maxima on one actual logical circuit anywhere in the derivation, and K uses slot minima. The worst multiplicity of odd power images remains logarithmic in their allowed height. No bound here gives \(R=O(K)\), or an absolute ceiling on M.

[Finite controls](check_two_reflection_scales.py) and [receipt](check_two_reflection_scales.txt) test the three overlaps, complementary licenses, and arithmetic at the upper/lower split. The actual graph input and the large-scale dependencies are written results.
