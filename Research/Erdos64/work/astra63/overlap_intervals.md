# Counting overlaps without an ambient order hypothesis

**Finite explicit bound.** For any family of chorded hexagons in a finite simple dyadic-free subcubic graph, even with arbitrary overlaps, let F denote the subgraph induced by their union. Write \(B=b(F)\) for the sum of deficits from degree three. Then
\[
                           |F|\le 10^8 B .
\]
This is a deliberately loose constant. The point is to remove the noneffective geometric input from [the overlap theorem](overlapping_chords.md). No claim about the optimal coefficient is made. For disjoint sites the substantially stronger [Vivian 273](https://github.com/EvanDashRust/Conjecture-Killers/blob/9a0404e0232d19790636baa14fefb88dae3061e1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-273.md) bound applies.

The proof keeps even those sites where a compressed cycle would attempt two independent visits. Simply adding the four prices at those visits would not give a physical simple cycle. Two ingredients account for this problem. A split into separate physical circuits limits the penalty of a repeated visit. Two edges can be perfectly correlated in the binary cycle space only at a small cut.

## The two kinds of sites

Use the [overlap decomposition](overlapping_chords.md#pieces), with R a chorded hexagon and L a seven-site piece, of orders six and seven respectively. Denote their counts by n and h. Use the same normal pairings at R and the same marked central socket at each L. Follow the tracks to form the compressed graph K on L. There are \(b\le B\) missing sockets at vertices of K, counting also tracks from L ending in a hole. A track joining two holes contributes nothing to b. Every track has two ends, counting an unused L socket as a degenerate track from L to a hole. It runs only through R sites between those ends. Each R occurs on two different tracks, one making its positive turn a and one making its neutral turn r.

K is simple, since [every circuit there requires at least three noncentral turns](overlapping_chords.md#compressed-graph-and-its-holes). We call such turns side turns. Every subgraph of K inherits this property, viewing removed incidences as holes. We use no parity requirement on the circuits of K.

## A hereditary bound on track intersections

For any family of q tracks, at most \(148q\) sites R occur on **two** of these tracks. This version permits arbitrary other positions along them. To see it, use the [sampling proof](linear_tracks.md) with the deep-position count of Vivian 273. Here are details to specify the restriction.

Call one of the shared sites a target, and count N targets. The two tracks of a target meet at most twice, by [the R argument](normal_tracks.md#two-paths-share-at-most-two-r-sites). Sample each of the q tracks independently with probability \(\rho=1/8\). Keep **all** intersections of pairs of sampled tracks as marks. If m marks are present and u tracks were sampled, the multigraph of consecutive marks on them has at most u bridges by the [forest argument](linear_tracks.md#retaining-all-intersections-of-a-sample). Interiors are private even through positions which were not targets.

For each simple circuit on the marks, count all positive turns a and nonnormal turns s,w in its physical expansion. Then \(2a\le3s+w\), by the [turn penalty](https://github.com/EvanDashRust/Conjecture-Killers/blob/9a0404e0232d19790636baa14fefb88dae3061e1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-273.md). Each s or w at a mark uses its own specified pair of sockets. In a uniform even edge subset, either specified pair can occur in the decomposition into circuits with probability at most one half, since both incident edges must be selected. A given pair can pay at most once. Thus the expected total penalty is at most \(2m\). Every nonbridge occurs with probability one half. Hence the total number of positive interior positions on nonbridges is at most \(2m\). Dropping the charge of nontarget positives only weakens this conclusion.

Count targets whose positive track was selected and whose other track was omitted. In the bridges and end segments charge at most the first and last eight such targets per segment. There are at most \(3u\) segments. A remaining target must have the eight nearest target positives on each side unmarked as well. Their other tracks, together with its own other track, include at least nine different tracks, none the selected one. Its probability of being so deep is at most \(\rho(1-\rho)^9\). Taking expectations gives
\[
 \rho(1-\rho)N\le2\rho^2N+48\rho q+\rho(1-\rho)^9N.
\]
This gives \(N\le148q\). If no tracks are omitted initially this recovers \(n\le74(B+3h)\), since there are exactly \((B+3h)/2\) tracks including any direct L links. This last identity uses the original B, whereas b counts the open ends in K only.

## How many edges can occur in small cuts?

For any connected component or connected induced restriction of K, let d count its holes, including incidences lost by restriction. Every such nonempty graph has at least three holes. From any vertex, launch a path on each of its three sockets, continuing at an ordinary vertex via the central socket if arriving on a side, or via either side if arriving centrally. Stop on an open end. As proved in [the compressed graph argument](overlapping_chords.md#compressed-graph-and-its-holes), all continuations from these three starts form a tree with different open ends as leaves. A repeated site or a rejoining of branches would give a circuit with at most two side turns. The same holds starting inwards at a hole, now with at most \(d-1\) leaves.

Suppose \(d\le4\). From any vertex take one of the paths above. After departure at most one later vertex is entered centrally. Each such vertex would branch, adding one leaf to the original three. At most two later vertices are exited centrally, since on reversing this part of the path each is a branching vertex of the tree from its terminal hole. Such a tree has at most three leaves. Hence the path from the starting vertex to the site carrying the terminal hole has at most three edges, counting the last site's turn into the hole.

Let z count edges of K that either are bridges or occur in a two-edge cut together with another **nonbridge**. We claim
\[
                               z\le230b.                                  \tag{1}
\]
For a connected graph with d holes we prove the bound \(230\max(1,d-4)-2\). If a bridge or minimal two-edge cut separates two parts each containing at least three holes, split there. Removing such a cut gives exactly two components. For cut size j the new counts are \(d_1+j,d_2+j\), where \(d_1+d_2=d\) and \(d_i\ge3\). Each new count is less than d. Every old counted edge not removed remains counted in its part, since omitting other edges cannot create paths that avoid a given cut. We have
\[
          \sum_{i=1}^2\max(1,d_i+j-4)\le d-4 .
\]
Induction, including j edges at this split, gives the bound.

Otherwise every counted edge is in such a cut with a side having at most two old holes. On that side there are at most four holes including the cut and at least three altogether. From the endpoint on the small side there are three different reachable open ends, so at least one is an old hole. By the previous distance test, this endpoint lies within distance three of an old hole in the graph before splitting. A vertex carrying an old hole has degree at most two. There are at most \(1+2+4+8=15\) vertices within distance three of it. Counting all incident edges therefore gives \(z\le45d\). For every \(d\ge3\) this is at most \(230\max(1,d-4)-2\). Summing over components proves (1).

## Charging a repeated visit

Take a simple circuit C of K and expand its edges into their actual tracks. It is now a closed trail of seams and turns. L sites occur only once, and each repeated R site occurs exactly twice, with its original two normal turns. Let
\[
     S(C)=\#\{\text{central turns}\}-\#\{\text{side turns}\}
                      +2\#\{\text{positive R turns}\}.
\]
This is the slack sum using the smaller side menu at L. Let D count R sites occurring twice on this circuit. We claim
\[
                              S(C)\le3D-3 .                                \tag{2}
\]

Split at a repeated R site by separating the two closed segments between occurrences. This partitions the seam edges. The only turn changes are at the splitting site, whose original slack sum was two. Its new pairs are either both normal, with slack unchanged, or s,w with sum minus four. The latter costs six. Each resulting closed trail has at least two seams since there are no loops. It has no repeated copy of the splitting site. Other repetitions may disappear without a split if they now lie on different trails, in which case both original turns persist. Repeat until all trails are simple circuits of sites. Write j for the number of normal splits and k for the number of s,w splits. We have \(j+k\le D\). No split has used turns already altered at its own site.

Every final circuit has slack at most minus three, except possibly an a,s digon, of slack minus one. Indeed the entire interval is attainable if there is a turn at L, or an r or w, or at least two s turns. In all these cases slack at least minus two gives a physical dyadic. The remaining menus consist of a turns and at most one s. The only possible miss is precisely one a with one s, by the [checked exceptional cases in Vivian 273](https://github.com/EvanDashRust/Conjecture-Killers/blob/9a0404e0232d19790636baa14fefb88dae3061e1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-273.md). Circuits from the split are considered individually. Each uses distinct whole pieces, so its choice of prices is physical.

In an exceptional digon the a turn cannot be an original pairing, because we avoided pairing two parallel seams. It must have been supplied by a normal split, each of which supplies only one a. Thus at most j of the \(1+j+k\) circuits are exceptional. Adding the slacks gives
\[
              S(C)\le -3(1+j+k)+2j+6k
                         =-3-j+3k\le3D-3.
\]
This is the step that would fail if the two occurrences at a reused site were simply priced independently.

## Averaging on the trivalent graph

Choose a uniform even edge subset of K. As K is subcubic the selected components with edges are disjoint simple circuits. Let m count the L vertices lacking three nonbridge edges. Each has a hole or an incident bridge. Thus \(m\le b+2z\).

At every other L site the four even local choices are equally likely. Indeed each incident edge occurs with probability one half. The three nonempty choices each contain two of the three edges, which forces their probabilities to be one quarter each. Hence the expected local slack is \(1/4\). At an exceptional site the lower bound is \(-1/2\), since it has at most two nonbridge edges and the worst local slack is minus one. The expected total L contribution is at least \((h-3m)/4\).

Consider an R site. The positive turn contributes two if its track occurs in the chosen circuits. The total repetition charge from (2) is at most three times the indicator that **both** tracks occur. If at least one track is unavailable as a nonbridge edge of K, the net expected contribution is nonnegative. When both are nonbridges, the positive track contributes one in expectation. If selection of the two edges is not identical as a pair of binary linear functions on the cycle space, the probability both are selected is \(1/4\). Indeed the two nonzero distinct binary functions have joint rank two. In this case the net expected contribution is at least \(1/4\).

Only identical edge indicators can cause a loss, and that loss is at most one half per R site. Such a pair of distinct nonbridge edges is a two-edge cut within its component. Otherwise deleting the second edge would leave a circuit through the first, contradicting equality of the indicators. In particular both tracks belong to the z counted edges. The hereditary intersection bound limits these sites to \(148z\). An intersection whose two edges occur on different circuits does not need a repetition penalty, so the estimate remains valid.

Sum (2) over the selected circuits and take expectations. Even after dropping the negative constant per circuit we obtain
\[
                (h-3m)/4\le74z,\qquad
                h\le3b+302z\le69463 b .
\]
Finally \(b\le B,\ n\le74(B+3h)\), giving
\[
                     |F|=6n+7h\le444B+1339h<10^8 B
\]
for positive B. At B zero the non-strict preceding bounds give \(n=h=0\) directly.

## What this adds

The earlier [three-hole argument](overlapping_chords.md) already rules out two-defect regions under arbitrary overlaps. Here the linear bound has an explicit proof using only the local menus, tracks, and the small cluster list. It requires neither the general limiting theorem for bounded-degree graphs nor an assumed large qualifying core. This large coefficient alone does not exclude an arbitrary qualifying set. The [new proof by rejoining repeated sites](chorded_qualification.md) reaches the necessary threshold for overlaps.
