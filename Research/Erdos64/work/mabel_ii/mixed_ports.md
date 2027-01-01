# A necessary triangle budget for a mixed triangle–pentagon factor

1 January 2027 UTC. A finite result allowing arbitrary triangle-to-triangle seams. It uses [the rank identity](../astra63/dyadic_slack_rank.md), [shortcuts on a cycle](triangle_gap.md#6-a-disjoint-family-of-chord-shortcuts), and [narrow distance bands](narrow_bands.md). This counts how many triangles are possible. It does not exclude all mixed factors. For additional exclusions see [independent triangles](../astra63/independent_repeats.md) and [pentagon contact loss](../astra63/pentagon_contact_loss.md).

## 1. Statement

Let a finite simple cubic graph avoiding simple dyadic cycles have a spanning factor of t triangles and p pentagons. For pentagon i let \(h_i\) count its seams to the chosen triangles. Put \(k_i=1\) if **two adjacent corners** there send such seams, and zero otherwise. Define
\[
        b=\sum_i(h_i-2k_i),\qquad K=2^{4096}.
\]
Then
\[
       \boxed{\quad t\le9p-10,\qquad
               (1+1/(512K))t\le 3b-6\le9p-6 \quad}                 \tag{1}
\]
for \(t>0\). In fact the first bound holds also for \(t=0\), since there must then be at least two pentagons. For \(t\ge2\) we have \(t\le 3b-10\). In particular \(n=3t+5p\le32p-30\). These are unconditional restrictions on this class of graphs, with no minimum-order test.

## 2. A subcubic graph with independent choices

Leave one vertex per triangle, retaining every seam between two of them. At each pentagon with \(k_i=1\), choose just **one** indicated adjacent pair. Insert an edge between the two supplying triangles, using the two seams and either the one-edge or four-edge arc. No pentagon supplies two edges. Other pentagon material is unused.

There is no loop. Two corners of one triangle meeting adjacent corners of a pentagon give a square, and a direct loop is impossible by simplicity. A double direct edge gives a square. A direct and a supplied edge between the same triangle sites give eight using the two-edge transits at the triangles and the short pentagon transit. Two supplied edges give eight using all short transits. In each case the triangle corners are distinct since every corner has only one external incidence. Thus the new graph H is simple and subcubic, with total degree deficit b. No pentagon diagonal is a seam because of square exclusion. As three distinct vertices of a pentagon always contain an adjacent pair, \(h_i-2k_i\le3\).

For a simple H cycle with j vertices and y supplied edges the physical lengths include **every** integer in
\[
                             [2j+2y,\ 3j+5y] .                   \tag{2}
\]
Use the independent one- or two-edge turns at its triangles, one seam per ordinary edge and three or six edges per supplied edge. The width j from the triangles covers the step three of every supplied choice. Each possible length uses a simple cycle. Write \(w(C)=j+y\), meaning weights one on direct edges and two on supplied edges. In particular \([2w(C),3w(C)]\) is available, so
\[
                        d_C<w(C)<4d_C/3                         \tag{3}
\]
for the previous power of two \(d_C\), with strict lower endpoint.

## 3. A rank inequality

Let c be the number of components of H, including isolates, and let \(r=(t-b)/2+c\) be its rank. When r is positive, consider
\[
                         \sum_F x^{\sum_{C\in F}(w(C)-d_C)}
\]
over vertex-disjoint cycle families including the empty one in characteristic two. Use the [same deletion argument as for triangles](triangle_gap.md#1-result-and-abstraction), now with principal edge exponents one and two. The correction order is \(d_C\), since \(1+x^{d_C}=(1+x)^{d_C}\). For \(a_C=4d_C-3j-5y\) we have \(a_C\ge1\) by (2). Therefore
\[
 \begin{split}
      4\deg &=\ell(F)-y(F)-a(F),\\
      4\operatorname{ord}_1 &\ge
        3r+(r-\lambda(W))+3(\ell(W)-\lambda(W))+5y(W)+a(W)
 \end{split}
\]
for a top family F and some correction family W. Here \(\ell\) counts sites, y counts supplied edges and \(\lambda\) is the rank loss on deleting the indicated edges. The order inequality holds also if W is empty. The polynomial has constant one and vanishes at one, so F is nonempty.

Put \(E=t-3r\). This proves
\[
            E\ge t-\ell(F)+y(F)+a(F)+1,\qquad E\ge2.
                                                                    \tag{4}
\]
In particular \(t\le3b-6c-4\). If \(r=0\), then \(b=t+2c\), giving the same bound for \(t\ge2\). The exceptional \(t=1\) still satisfies \(t\le9p-10\). Indeed p is positive by the rank inequality when there are only triangles, and a single pentagon with a single triangle is impossible because all five pentagon corners would need to contact the triangle. This proves the first bound and will also exclude a saturated chord interval below.

## 4. Nonlocal contacts of long parents

Here and below H can be **any** simple subcubic graph with direct and supplied edges obeying the cycle tests (2), without the polygon assumption. Take any vertex-disjoint parent cycles in H of lengths at least \(16K\), in numbers of vertices. There are fewer than \(t/256\) contact sites of the following two kinds together.

* Edges between two different parents.
* Chords with shorter cyclic distance at least K on one parent.

We provide the constants. At a dyadic scale R, subdivide a parent of order at least R into consecutive sectors of at most \(\lfloor R/256\rfloor\) vertices, using at most \(512j/R\) sectors. Between any two disjoint sectors of size at most R on the same or different parents, the number of links is at most \(2^{14}R^{2\theta}\), where \(\theta=\log_2(45/32)\). Use cumulative minimum coordinates with edge weights one and two. For two links of one weight, the two intervening segments and the links give one simple cycle of weight \(a+b+c\), where a,b are their coordinate gaps and c is two or four. The two weight classes separately satisfy [the narrow-band bound (2)](narrow_bands.md#2-ordered-and-reversed-visits) at span \(2R\). The tips are all distinct by maximum degree three. Also \(2\theta<1-1/64\) since \((45/32)^{128}<2^{63}\).

For different parents charge to R when the smaller order lies in \([R,2R)\). There are at most \(2^{33}t/R\) occupied sector pairs. To see this repeat [the sector selection](triangle_gap.md#3-how-many-different-pairs-of-sectors-can-occur) with the above subdivision, retaining one representative per occupied pair. Require the smaller parent to be red, choosing the role consistently in ties, and the other blue, with independent fair colors. Allow one uniformly chosen sector on each red active parent of order below \(2R\). Survival probability is at least \(2^{-12}\). On red active parents and blue sectors the simple projection has at most \(513t/R\) vertices. A cycle through \(k\ge1024\) red parents is impossible. Use short turns on the blue sectors and initially short turns on the red. The resulting cycle has total weight at most \(k(4R/256+4)\le kR/32\), including the seams between sectors. Change each red turn to the complementary arc in succession. The weight increases by at most \(4R\) per step and each red long turn costs at least \(0.9R\). The intervals from twice to three times the weight therefore overlap from the tenth change on. The first of those low endpoints is at most \(kR/16+80R\), whereas the last high is at least \(2.7kR\). A power is attained on a single lifted cycle. Thus each subgraph of the projection has a vertex of degree below 2048. Taking the expectation gives the stated sector pair count.

For the chords charge to R when their shorter distance lies in \([R,2R)\). There are at most \(2^{10}t/R\) occupied sector pairs for them. Here use a separate partition of each involved parent into \(\lceil2j/R\rceil\) sectors, sizes as equal as possible, between \(R/3\) and R and strictly smaller than R. A chord reaches another sector at distance at most \(2R\), leaving fewer than twenty sectors as possible partners for any one. This proves the count.

Sum the two pair bounds times the multiplicity estimate and twice for sites. Since \(\sum_{R\ge K}R^{-1/64}<128K^{-1/64}\) over dyadic R, the number of contact sites is less than \(2^{56}tK^{-1/64}=t/256\).

## 5. Local chords force enough unpaired sites

Use the family F in (4). Let J be the sum of the orders of its cycles of size at least \(16K\). We have
\[
                                  t-J\le16K E.
\]
Take one of these long cycles C of order j. Retain its chords of shorter cyclic distance below K and let q count sites that are not their ends. We claim \(q>2j/5\).

A retained chord replaces a short arc of g edges, saving at least \(5(g-1)/6\) in w. For an ordinary chord, or a supplied chord with a supplied edge on the deleted arc, the saving is at least \(g-1\). Otherwise the small closed cycle has \(g+1\) vertices and one supplied edge. For \(2\le g\le6\), (2) hits eight or sixteen. Thus \(g\ge7\), giving the required saving since it is \(g-2\). Each saving is at most \(2K\).

No disjoint set of such closed short arcs can save \(w(C)-d_C\) or more. If it could, stop on first reaching that saving. The new weight is at most \(d_C\) and at least \(d_C-2K>2d_C/3\) by (3) and \(j\ge16K\). This gives a forbidden dyadic by the interval from twice to three times the weight. We keep one actual simple cycle since the substitutions are on disjoint closed arcs. In particular the total number I of open sites on any such disjoint list satisfies
\[
            (5/6)I<w(C)-d_C=(j-y(C)-a_C)/4\le j/4 .
\]

The [circular interval count](triangle_gap.md#6-a-disjoint-family-of-chord-shortcuts) rules out covering the circle, since a minimal cover needs at least three members and gives \(I\ge j/3\). On the line no component of the union can be fully paired by retained chords. Otherwise its path and all those chords form a connected subgraph of H of order z with rank \(z/2\), contradicting (4) applied there. Thus the line count gives \(2I\ge j-q\) on some disjoint list. This proves the claim.

The unpaired sites are accounted for by total degree loss b, at most \(3(t-J)\) edges going to sites outside the long parents, and §4. Consequently
\[
             2J/5\le b+3(t-J)+t/256,
          \qquad b=t/3+2E/3+2c .
\]
Each component supplies a different member of F or at least one uncovered site. Thus \(c\le a(F)+t-\ell(F)\le E\). Substitution gives
\[
       (1/15-1/256)t\le(8/3+(17/5)16K)E,
       \qquad E\ge t/(1024 K).
\]
This also holds when r is zero, without using F. Since \(3b-6c=t+2E\) and \(c\ge1\) when \(t>0\), this proves the second assertion of (1).

The argument does not require an order comparison and places no restriction on the graph of seams among the triangles. Its limitation is quantitative. A mixed factor with fewer triangles and many unpaired pentagon corners is not excluded by this budget alone.
