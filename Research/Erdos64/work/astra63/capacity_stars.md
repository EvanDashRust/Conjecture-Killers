# A high-degree obstruction at weighted capacity

**Finite result.** Use a finite simple dyadic-free graph with m vertices and assume there is no smaller dyadic-free graph of minimum degree at least three. This is the unrestricted order comparison in [linear pocket](linear_pocket.md), with no assumption that the one-defect minimum equals m.

Take any disjoint family A of branches and B of middles and a relation of chosen physical incidences between them. Write \(a=|A|\ge1\). Omit zero-contact middles. With \(m_j\) counting degree-j middles, put
\[
                  \delta=2a-2-m_2-2m_{\ge3}\ge0 .
\]
The nonnegativity is the weighted capacity bound. The degrees in this note are in the chosen relation, unless stated otherwise.

Let \(\Gamma\) be any set of r middles with at least \(2^{\delta+2}+1\) contacts each, such that **all their incident branches have degree at most three**. Trim every other middle to at most three contacts, leaving those of degree at most three unchanged. Let h be the number of branches still of degree at least four after this trimming. Then
\[
                       r>0\quad\Longrightarrow\quad r<h.       \tag{1}
\]
In fact when \(h=0\), no such nonempty \(\Gamma\) is possible. For example at exact capacity a single degree-five middle requires at least two high branches. Simultaneously, r middles of degree at least five require at least \(r+1\) high branches after **any** trimming of all other high middles. This is an aggregate statement with no bound on the number of high sites. No enumeration of labels is used.

In a minimum of least edge count second, high sites of the host are independent by deleting one high-high edge. Thus for that host the incident-branch hypothesis holds for every choice of \(\Gamma\) as above, including on noninduced subgraphs.

## Physical license for a free branch

For every trimming to at most three contacts per middle there is no nonzero selection hitting each middle evenly and giving at most one used branch degree below three. The selection would give a physical two-edge projection on the used branches, simple by square exclusion and dyadic-free by lifting each cycle at twice its length. A possible leaf at the free branch is pruned, leaving at most one bivalent and a nonempty graph. If it has q vertices and c middles were available, then \(q\le a\) and \(3q-1\le2c\) after pruning. Therefore \(2q\le a+c\le m\). Indeed for \(a\le c\) use \(q\le a\), and otherwise \(2q\le (4c+2)/3\le a+c\). With no bivalent the projection itself is smaller. Otherwise identify that bivalent in two disjoint copies. A cycle stays in one copy and all degrees are now at least three. Its order is \(2q-1<m\).

This checks the order even when a is above half the host order. It also works recursively in a dyadic-free physical projection occupying a subset of the original sites. Every cycle produced there lifts by another exact doubling.

## Two linear consequences of the polynomial

For a final trimming, write \(d_v\) for the degree of branch v and \(\xi=\sum_{v\in A}(2-d_v)_+\). Whenever some branch has degree at least two,
\[
                              \xi\le\delta .                  \tag{2}
\]
Indeed discard all branches of degree zero or one. The weighted middle count drops by at most the sum of their degrees. Apply the original bound on the remaining nonempty branch set.

Suppose there are h high branches. Choose a free branch p among the high ones when \(h>0\), otherwise any branch of degree two or three. Set the incidences of all nonfree branches of degree one or two to zero. At every nonfree cubic branch use one binary variable on all three incidences. Give every incidence at a high branch or at the free branch an independent binary variable. Let \(\mathcal R\) be the space of linear dependences among the c middle parity equations on these variables. Then
\[
                          \dim\mathcal R\le\delta-\xi.          \tag{3}
\]
To see this, write e for the number of retained incidences. There are
\[
             e-2(a-h)+\xi+2\mathbf 1_{h=0}
\]
variables. The common kernel of the middle equations has dimension
\[
            2\max(h-1,0)-\delta+\xi+\dim\mathcal R
\]
by \(e-c=2a-2-\delta\). On it impose the same quadratic as in linear pocket at each nonfree high branch, excluding weights one and two. The degree sum is at most \(2\max(h-1,0)\). If (3) failed, summing the product of the zero indicators over the binary kernel would give zero modulo two, since every monomial misses a variable. The zero selection would have a nonzero companion, contradicting the physical license.

Equivalently a vector of \(\mathcal R\) assigns bits to middles such that every nonfree cubic branch sees even total and all neighbors of the free and high branches get zero. At the other low branches there is no equation on the bits. This change of viewpoint is important for choosing many row trims at once.

## Simultaneous selection of triples

Suppose \(r>0\) and \(h\le r\). Keep the fixed trimming outside \(\Gamma\). For the moment delete \(\Gamma\) entirely, with \(d_v^0\) the remaining branch degrees. Put
\[
       \xi_0=\sum_v(2-d_v^0)_+,\qquad u=\#\{v:d_v^0=3\},
       \qquad D=\sum_{d_v^0\ge4} d_v^0 .
\]
The high branches are unaffected since no member of \(\Gamma\) reaches them.

We have \(\xi_0\le\delta\). Otherwise select at most \(\delta+1\) low branches charging more than \(\delta\) units. At every member of \(\Gamma\) omit those branches and choose three other neighbors, possible since \(2^{\delta+2}+1\ge\delta+4\). Each of the three retained neighbors may itself become low, but the original chosen charges remain. If no branch has degree at least two, first note that \(e\le a\) and \(e-c=2a-2-\delta\) force \(a\le\delta+2\), impossible as \(a\ge 2^{\delta+2}+1\). Thus (2) gives a contradiction.

Call a neighbor v of a deleted middle usable if \(d_v^0=2\). Such a branch has exactly one original incidence to \(\Gamma\), by the degree-three hypothesis, so usable neighbor sets for different deleted middles are disjoint. At most \(\xi_0\) branches can have \(d_v^0<2\). Set \(s=\delta-\xi_0\). Each deleted middle has at least
\[
                   2^{\delta+2}+1-\xi_0\ \ge\ 2^{s+2}+1
\]
usable neighbors. In the case \(h=0\) fix one usable branch p as the free branch.

Assign bits to the \(c-r\) retained middles. Impose an even sum at each of the u cubic branches and zero at every middle incident with a high branch. When \(h=0\) also require both old neighbors of p to get zero. This solution space has dimension at least
\[
 c-r-u-D-2\mathbf1_{h=0}
            =2(r-h+1)+s-2\mathbf1_{h=0}\ge s+2.                \tag{4}
\]
For the equality count the retained incidences before restoring \(\Gamma\) as \(D+u+2(a-h)-\xi_0\). Their number minus \(c-r\) is \(2a-2-\delta-2r\).

Take \(s+1\) independent such assignments. Color every usable neighbor by the vector of sums of its two incident bits on these assignments, a color in \(\mathbb F_2^{s+1}\). At every deleted middle select three neighbors of one color by the displayed bound. Restore exactly those incidences. Extend the assignments to that middle by the selected color. Every newly cubic branch sees even total. The special p if present still has all its neighbors zero, because if selected its color was zero. All originally high branches and old cubic branches retain their requirements. The new assignments are independent by restriction, and the actual charge after restoration is still \(\xi=\xi_0\).

We have obtained a final trimming with \(\dim\mathcal R\ge s+1>\delta-\xi\), contrary to (3). This proves (1). The proof constructs a finite descending alternative whenever the forbidden degree pattern is supplied. The middle trimming is completed *before* producing a nonzero selection.

## Application to four units of deficit

Let K be a nonempty bipartite physical subgraph with minimum degree at least two and total truncated deficit at most four. Use both orientations of the capacity inequality, writing the sizes as a,b and the bivalent counts as \(z_A,z_B\). The inequalities
\[
             2b-z_B\le2a-2,\qquad 2a-z_A\le2b-2
\]
force \(z_A+z_B=4\) and equality in both. More generally the two inequalities exclude any bipartite graph with an edge and total deficit below four, even with leaves, by bounding the truncated degree sums. Existence of isolated vertices does not affect this exclusion.

Assume high sites in K are independent. Each neighbor of a high site is cubic and has no other high neighbor. Indeed the offending edges at a bivalent or two high neighbors of a cubic site could be omitted simultaneously by trimming to three. This would give a degree below two at exact capacity, impossible by (2). The case of all branch degrees at most one cannot occur at \(\delta=0\) with a high middle. Let \(h_A,h_B\) count high sites and \(g_A,g_B\) count sites of degree at least five in the respective parts. The [subcubic equality exclusion](capacity_rainbow.md) gives \(h_A,h_B\ge1\). Now (1) gives
\[
                  g_A\le h_B-1,\qquad g_B\le h_A-1 .          \tag{5}
\]
In particular the two sides together contain **at least two degree-four sites**, and a side with at least as many high sites as the other has at least one degree-four site. The result uses neither a common bound on the high degrees nor a limit assumption.

This applies to a full bipartite four-edge shore when it has four distinct bivalent ports and the high-site independence condition. It also applies after deleting edges from a small core or shore whenever the resulting bipartite relation retains total deficit at most four. It does not require equal part sizes, any prescribed exterior path between the ports, or the order bound \(a<N\) relative to the one-defect minimum. It does not force such a bipartite subgraph in a general counterexample.

For two or three high columns on equal sides the [earlier two-column](high_opposite.md) and [three-column](three_high.md) results can be stronger. Formula (5) applies simultaneously with arbitrarily many high vertices on both sides, using only the incidence relation. The separate [rank refinement](capacity_patterns.md) gives additional exclusions when some of the degree-four rows are forced to carry slack.
