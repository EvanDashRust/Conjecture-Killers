# Two adjacent supply ports at a retained pentagon

30 December 2026 UTC. Strict descent for physical triangles and pentagons. This uses the two distinct roles of a pair of vertices of a pentagon. One visit to that pair alone allows a long arc. Two visits to the pentagon can instead use two disjoint edges, with their charges canceling. Both facts are necessary in the proof.

## 1. A local certificate

Start with a nonempty family of disjoint triangles T and pentagons P, with one external unit seam per vertex, to a different piece. In particular this includes a spanning triangle–pentagon factor in a finite cubic graph without a square. Extra host edges can be ignored. Choose some P–P seams to omit, at most two per P. Form a graph J by replacing each T by one vertex and each P as follows. Retain all other seams at their indicated replacement vertices. P contacts will have either sign \(+\) or \(-\).

* **No omission.** Choose any contact 0 and read the other sockets \(1,2,3,4\) in cyclic order after it. Use a path on three vertices with its center carrying 0 and its ends carrying the pairs 12 and 34. Give 0 sign \(-\), all others \(+\).
* **One omission.** Number the omitted contact 0. Use two vertices joined by an edge, with groups 12 and 34. Give both members of one pair sign \(-\), both of the other sign \(+\).
* **Two omissions.** Use a triangle with one remaining contact at each vertex. Give them all \(+\).

Suppose the following conditions hold.

1. Every retained P–P seam has a negative end.
2. Every T receives at most one positive seam from P.
3. Every simple circuit of J using an external seam visits at least two T vertices.

Then a physical square or octagon occurs, or J is a strictly smaller simple cubic comparison in which each dyadic circuit gives an actual physical cycle of **twice** its length. In particular this is a contradiction if the host is dyadic-free and has order at most \(N_3\). Here \(N_3\) denotes the least order of a dyadic-free graph with minimum degree three, without an upper degree restriction.

To check this, assume there is no square or octagon. Parallel seams on two P's would give a square or an octagon by independent choices of the two arcs. Two adjacent pairs supply \(1+1+2=4\), a mixed pair \(4+2+2=8\), and two diagonal pairs \(3+3+2=8\). The only grouping of two contacts at one surrogate vertex uses adjacent contacts, both for P and T. Therefore parallel edges in J would already give a physical square. The graph J is simple, cubic, nonempty and smaller.

Take a dyadic simple circuit of J. It cannot be internal to a piece. Count one outgoing seam with each visit. For the total of all visits to one piece let q be the number of used logical vertices, let p be the physical price including the assigned seams, and let
\[
                 w=\#\{\text{used positive contacts}\}
                      -\#\{\text{used negative contacts}\}
\]
at P. The menu of deviations \(p-2q\) at every P has minimum at most zero, maximum at least \(-w\), and gaps at most three. Use all simple passages for a single visit. Adjacent sockets have augmented prices 2 and 5, diagonals 3 and 4.

* At the path with center 0 a lone visit at an end has \(q=1,w=2\). From center to end one has \(q=2,w=0\), and across the path \(q=3,w=2\). All obey the bounds. The two-visit case can use the two disjoint edges at the ends. If instead the center is visited as well, use the one edge at the end visited alone, and the residual three-vertex path for the indicated center-to-end turn. Then \(q=3,w=2\), with price four or five.
* For the two-vertex replacement a single visit at the negative end has \(q=1,w=-2\). The long arc allows deviation **three**. At the positive end one has \(q=1,w=2\), while crossing has \(q=2,w=0\). If both ends are used separately take the disjoint edges giving \(q=2,w=0,p=4\). There is no simultaneous use of a long arc in that case.
* The triangle replacement has just one visit with \(q=2\) or 3 and \(w=2\).

If t T sites occur, their physical deviations fill \([0,t]\). Every used P–P seam contributes at most zero to the sum of w. By condition 2 the sum is therefore at most t. Since \(t\ge2\), adding each of the P menus to the initial integer interval still gives an interval. Its endpoints straddle zero, as claimed. Each local route preserves the prescribed pairing and can be realized simultaneously with the other pieces.

## 2. An explicit family without a preassigned certificate

Write F for the graph on the pentagons with all direct P–P seams. Call a pentagon high if it has at least three such seams. Suppose

* each T has at most one seam to a P,
* no two high pentagons are adjacent in F.

Then these hypotheses alone exclude a dyadic-free graph through \(N_3\). Both the size and cyclic arrangement of the components on T are arbitrary. The high P's may all have five direct neighbors. Many such high P's may meet a common network of long or short intervening chains.

We give two comparisons, both strictly smaller than the physical assembly. Suppose no physical dyadic occurs. As above F is simple. Any simple dyadic cycle of F would lift to a physical dyadic. In detail, for k sites and d diagonal turns, the price range is
\[
                         [2k+d,5k-d].
\]
For \(d=0\) take \(2k\). For \(d\ge2\) the whole range is attained and contains \(4k\). For \(d=1\) start at \(2k+1\) and use a change by one and any number of changes by three on the other turns. Since \(2k\not\equiv0\bmod3\), \(4k\) occurs here too.

Join two distinct high sites by one auxiliary edge for every common neighbor in F. The neighbor is nonhigh, so its two direct contacts are used up and it belongs to just this one auxiliary edge. Parallel edges would give a four-cycle of F. A dyadic cycle in the auxiliary graph expands to a simple cycle of F of twice its length, impossible. Thus this graph is 2-degenerate by the initial order comparison. Take an order of the high sites in which each has at most two earlier neighbors in the auxiliary graph.

Process the high sites in that order. At each high P omit exactly one of its direct seams. If there are two earlier auxiliary neighbors, omit the seam toward the intermediate site of one of them. Otherwise omit any direct seam. Of the other four contacts choose the signs by the one-omission rule so the remaining seam toward any earlier auxiliary neighbor is negative. There is at most one such requirement. The high sites are independent in F, so these omissions never assign incompatible decisions to the same direct seam.

Now omit **every** seam of F between two nonhigh sites. The nonhigh sites have at most two omissions apiece. There are no further omissions. For a nonhigh site with two omissions no direct seams remain. With one omission at most one direct seam remains, which can be given a negative end. With no omission there are at most two direct seams, all toward high sites. At most one needs a negative sign at this nonhigh site. Indeed if two are present, the later high neighbor already gave its corresponding contact a negative sign. Thus the center can always be chosen to meet condition 1.

The retained direct graph is a forest. Any cycle would alternate high and nonhigh sites, and its last high site in the chosen order would have kept both links toward earlier auxiliary neighbors. This contradicts the omission rule. A circuit of J visiting only P's and using a seam would project to a nonempty closed trail of distinct edges in this forest, impossible even with repeated pieces. A circuit with exactly one T and any P needs two seams from that T to P. Therefore conditions 2 and 3 hold as well. Section 1 completes the proof.

This is a finite decrease in the unrestricted minimum-degree-three comparison. It gives no assumption that an arbitrary minimum has such a factor. Interactions between consecutive high sites and multiple P contacts at a T need additional arguments.
