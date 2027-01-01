# Size of a congruent two-terminal network, including the square exception

1 January 2027 UTC. This uses the reduced decomposition and the bands of [clean strands](../astra63/clean_strands.md#decomposition-and-clean-pieces) with [the two-difference identity](../astra63/two_differences.md). We impose no order comparison. Squares and octagons are allowed unless indicated.

## 1. A linear bound

Let X be a simple two-terminal network with poles x,y, 2-connected on adjoining xy, or one actual edge. Suppose all its simple x,y path lengths agree modulo \(H>2\). Let d count its bivalent sites off the poles and \(a=|V(X)|-2\). If \(a>0\), then \(d\ge1\). Moreover
\[
 \begin{array}{ll}
                   a\le15d-10 & \text{if } H\ge5,\\
                   a\le11d-8  & \text{if X has no square}.
 \end{array}                                                     \tag{1}
\]
In particular the second line works for H three or four. A bivalent is a site of degree exactly two in X. The nontrivial open part is essential when asserting \(d\ge1\).

Use the reduced tree at the distinguished extra edge xy as in the cited decomposition. A single actual edge is a unit, with no node. A node is a series path S of at least two links, a parallel list P of at least two alternatives, or a simple 3-connected skeleton R opened by removing its marker. Consecutive S or consecutive P nodes have been merged. The links that are not units are children. Write k for the number of children at a node. Congruence is inherited by substitution in a fixed outside context, since each link lies on a terminal route. For a one-child node write u for its own residue and v for that of the child.

* At S let j count the internal joints of consecutive units. Precisely these joints are bivalent. Indeed a nonseries child has at least two incidences at either pole. At most \(2k+j\) new sites occur. When \(k=1,j=0\), the child has at most one unit on either side, so \(u=v+1\) or \(v+2\) modulo H.
* At P there are no new sites, at most one unit by simplicity and at least one child. With one child \(u=v=1\).
* At R each band of the interior has at least two sites and induces a connected graph. Every internal band link of true representative length w satisfies \(H\mid 2w\) by the incidence identity. Thus each is a child. There are at most \(2k\) new sites and \(k\ge1\). None of the new sites are bivalent. For \(k=1\) there is one band with two sites and their one internal link. The completion is \(K_4\). Its other four real links are units forming an **actual square**. Comparing the two-link passage and the one crossing the internal link gives \(u=2,\ v=0\).

Assign \(j=0\) elsewhere. Every bivalent is introduced once, so \(\sum j=d\). Every leaf is S with \(j\ge1\). This proves the first assertion without any restriction on squares.

Call a node charged if \(k\ne1\) or \(j\ge1\). There are at most \(2d-1\) charged nodes since there are at most d leaves, at most \(d-1\) nodes with two or more children and at most d nodes with positive j, including the leaves. The sum of k over the branching nodes is at most \(2d-2\) by the tree identity.

Along any sequence of consecutive uncharged nodes there is at most **one** nonseries node under either hypothesis of (1). Between two successive nonseries nodes there can be one S or none. In the case \(H\ge5\) the inner node contributes residue one or two, plus zero, one or two from the possible S. This cannot give zero required at an outer R. To give one at an outer P requires an inner P with no intervening S, excluded by reduction. Without squares the R possibility has already disappeared. Between two P nodes there must be an S with advance one or two, nonzero at every \(H>2\).

The uncharged runs number at most the charged nodes, including a possible initial run. Hence there are at most \(3d-2\) nonseries nodes altogether, since each charged nonseries node branches. Summing k over S costs at most this many, as every S child is nonseries. Summing k over R costs at most \(2d-2+2d-1\), or just \(2d-2\) in the square-free case. Now \(a\le d+2\sum_{S,R} k\) proves (1).

## 2. Long networks at moduli three and four

For \(H=3,4\) start with a path of length H. At a step take its current two poles c,d and two new distinct sites a,b, and insert the four unit edges between \(\{a,b\}\) and \(\{c,d\}\). Add in total \(H-2\) outer leads, one at a and, for \(H=4\), one at b. The new poles are their tips, using b itself for the second pole at \(H=3\). This has a 2-connected completion by the elementary series and parallel composition, or by checking a deletion in the square with the earlier network between opposite sites. In the latter check a surviving part of the inner network reaches a surviving old pole, and after deleting a new site the square minus that site still connects the others. A new lead at a deleted outer joint remains attached to the other end by the completion.

The entire transit list at depth j is exactly
\[
                          H,2H,\ldots,(j+1)H .
\]
Indeed between a and b use one of c,d or cross the earlier network between them. The new square is real. Each step adds H sites, leaves exactly \(H-1\) internal bivalents from the base path and creates no others. A former pole receives two extra edges. The order is \(H+1+jH\). Thus a linear bound independent of j is impossible at either exceptional modulus without another restriction.

## 3. An obstruction at the expansion scale

For each \(H=3,4\) there are growing 2-connected graphs with bounded degrees, vertex expansion \(\Theta(1/j)\), and only \(\Theta(n/j)\) bivalents, in which every cycle of length greater than \(H+1+jH\) is divisible by H. One can take \(j=\lceil\ln m\rceil\) on m original sites, so \(t^3\ln^3(2n)=o(n)\) with \(t=\Theta(j)\).

Here is an elementary supply of original graphs. On m sites take a spanning cycle and its distance-two edges. Add undirected edges of twenty independent uniform permutations, dropping loops and duplicate edges. This graph is 2-connected with minimum degree at least four and maximum at most 44. There is a choice of expansion at least \(1/2\). For a set of r sites, \(r\le m/2\), failure would place all twenty images in its union with a chosen \(\lfloor r/2\rfloor\) exterior sites. With \(x=r/m\) the union bound on failure at size r is at most
\[
 \binom mr\binom m{\lfloor r/2\rfloor} (3x/2)^{20r}
     \le \left[(e/x)(2e/x)^{1/2}(3x/2)^{20}\right]^r
     < (1/10)^r .
\]
The middle bound uses monotonicity of \((em/k)^k\) up to m, and the last expression in brackets increases up to \(x=1/2\). Summing gives the desired choice.

Replace every original edge by a separate depth-j network from §2. Pole completion, 2-connectivity of the original graph and the ability to bypass any one original edge prove 2-connectivity after expansion. If an original vertex is deleted every incident open part reaches its surviving end, and if an internal site is deleted each surviving part of its network reaches an original end. Orders and maximum degrees give \(n=\Theta(mj)\) and bounded maximum degree. There are \(H-1\) bivalents per original edge. A simple cycle that uses more than one network must go between distinct poles each time by privacy and simplicity. This proves the divisibility claim. For example arbitrarily long even prices not divisible by H can be missed within a range from a fixed multiple of \(t^2\ln^2(2n)\) up to a sufficiently small fixed multiple of \(n/t\).

The open interior of one replacement gives the expansion upper bound. For the lower bound assign its internal sites to one incident original vertex. Each resulting bag is connected of size at most \(Cj\) with a bounded number of external incidences, and every original edge is represented between its bags. For a set S of size at most half, write b for its outside vertex count. At most b bags split because each split bag is connected. If \(b< |S|/(2Cj)\), both the all-inside and all-outside lists have at least \(|S|/(2Cj)\) bags. Apply original expansion to the smaller list. Its neighboring bags outside the list are split or account for at most a constant times b incidences across the boundary, since each outside bag has boundedly many exterior edges. This gives \(b=\Omega(|S|/j)\) in all cases.

These examples have squares. They concern prescribed multiples and are not examples of dyadic avoidance.

[Finite controls](check_congruent.py) and [receipt](check_congruent.txt) enumerate admissible networks on the graph atlas, calculate actual terminal lengths, test unary transitions, and check the nested examples and their physical simple cycles. The asymptotic expansion examples use the written argument of §3.
