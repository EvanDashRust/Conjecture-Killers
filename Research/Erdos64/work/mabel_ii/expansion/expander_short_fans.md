# Three short disjoint exits after a small deletion

1 January 2027 UTC. These are the rank and cut arguments for [the larger exponent](expander_multiscale.md). The two parts of the argument are separate. The first is an abstract packing statement. The second turns it into a bound on actual physical path lengths. The output paths are allowed to use the graph **before** the comparison deletion.

## 1. Packing entire source triples

Use a finite directed network with a target sink and a list of source vertices without incoming arcs. Only unit gate arcs have finite capacity. Each gate corresponds to one site and all paths using that gate count against the same unit. In particular, to model actual distinct terminals give the terminals unit gates. The arcs of unlimited capacity can equivalently be given capacity more than three times the number of sources plus three.

Choose an inclusion-maximal set S of sources that can **simultaneously** each send three units to the sink. Write \(s=|S|\). There is a set of at most \(30s\) gates whose deletion leaves each source outside S unable even individually to send three units. Sources in S can simply be omitted. No symmetry or expansion is required for this assertion.

For a vertex set W missing the sink put
\[
       c(W)=\operatorname{cap}(\delta^+W),\qquad
       p(W)=c(W)-3|W\cap S|.
\]
Then p is nonnegative and submodular, by feasibility and the directed cut inequality. For every source outside S there is a W containing it with \(p(W)\le2\), by the failed augmentation cut for demands three at every source in S and also at that source. The test uses an auxiliary supersource with capacity three to each demanded source. It is removed when computing p.

Let \(U_0\) be the union of all zero sets of p. It satisfies \(p(U_0)=0\). Every inclusion-maximal set with \(p\le1\) contains \(U_0\), by submodularity. Two different such maximal sets intersect only in \(U_0\), since their union has \(p\ge2\). Call one active if it contains a member of \(S-U_0\) or a head of an arc leaving \(U_0\). There are at most \(s+3s=4s\) active sets. Adjoin them all to \(U_0\), producing a set with \(p\le4s\) and cut cost at most \(7s\).

Write \(U_1\) for that union, including \(U_0\). No other maximal set D with \(p\le1\) contains a head of a leaving arc of \(U_1\). Indeed D is passive, so its part off \(U_0\) has at most one arc to the exterior of D. It contains no member of S, absorbs no arc leaving \(U_0\), and \(c(D)-c(U_0)\le1\). If D received an arc from an active maximal set A, the union \(A\cup D\) would consume that arc and add at most one, keeping \(p\le1\), contrary to maximality of A. We have
\[
    c(U_1)\le7s.
\]
No member of \(S-U_1\) and no head of an arc leaving \(U_1\) belongs to any set with \(p\le1\).

Two different maximal sets with \(p\le2\) have intersection with \(p\le1\), by the same submodularity argument. Thus at most \(8s\) of them contain a member of \(S-U_1\) or a head of an arc leaving \(U_1\). Adjoin all these sets to \(U_1\) to obtain \(U_2\). Each raises p by at most two. Hence
\[
    c(U_2)\le c(U_1)+3s+16s\le26s.
\]
For the slightly better advertised constant, the initial active union has \(p(U_1)\le4s\), giving \(c(U_2)\le4s+16s+3s=23s\).

Delete the arcs leaving \(U_1\) or \(U_2\), at total cost at most \(30s\). They are unit gates, since each leaves some constituent set with \(p\le2\). A source outside S in \(U_2\) has lost all reach to the sink. Otherwise it is in a maximal D with \(p(D)\le2\) which absorbed no head of \(\delta^+ U_1\) and contains no member of \(S-U_1\). By submodularity
\[
       c(U_1\cup D)-c(U_1)=p(U_1\cup D)-p(U_1)\le2.
\]
All the old outgoing arcs are still outgoing in this union, so after deletion the union leaves at most two units to the sink. This proves the assertion also when \(s=0\).

## 2. A length certificate

For vertex-disjoint paths split each ordinary site into its entrance and exit with a unit capacity arc of cost one. A terminal gate is charged in the same way. Other arcs cost zero and have unlimited capacity. Use one uncharged source and one uncharged sink. If three paths are feasible and C is their minimum total cost, choose nonnegative delays y on the unit gates with sum Y and a duration h such that
\[
      h\le C,\qquad 3h-Y=C,
\]
and every source-to-sink path has duration at least h when each gate takes time \(1+y\). In addition, on **each** chosen path there is a common potential increasing by exactly \(1+y\) at each gate and by zero at the intervening arcs.

Here are details ensuring the first inequality. From any optimal integral two-flow take a shortest augmenting path in the residual network. There is no negative cycle. Shortest distances from the source define feasible potentials on the reachable nodes. Extend to unreachable nodes by taking feasible potentials there from an added zero-distance origin and raising all of them by a sufficiently large common amount. No arc runs from a reachable to an unreachable node. Augmenting on tight arcs leaves the potentials feasible. Thus the augmented integral three-flow is optimal by absence of negative residual cycles. Its cost increase h is the source-to-sink potential difference and is at most C. The same proof works from a one-flow to two or any smaller positive target. A used zero-cost arc has both directions residual and a used gate has potential increase at least one. Take \(y\) to be the positive part of the potential increase minus one on gates, zero on unused gates. Summing along disjoint paths gives the identity. This is the [short-rank certificate](../short_rank.md#an-integer-distance-certificate) with the marginal price chosen for h.

If three paths are infeasible, give delay D to the at most two gates of a separating cut and take \(h=D\). Every path then has duration at least h and \(3h-Y\ge D\). This also covers the absence of any source-to-sink path.

## 3. Bad starts and the cost of avoiding short connections

Take [the hypotheses and scales of the main proof](expander_multiscale.md#1-setting). We use in particular \(0<\rho<\delta,\ r=\lceil t^{1-\rho}\rceil\), \(L=\lceil\log_2(2u)\rceil\) and \(0<\eta<\delta-\rho\). Let K be a working graph of order \(u-o(u)\) and expansion at least \(1/(4t)\). The ambient ordinary graph W contains K, and there are three new disjoint buffer trees outside W. Use all ordinary edges in both directions and give each buffer a unit terminal gate accessible from any site of W adjacent to that tree. A route to the gate denotes a physical edge to an actual first tree contact. Assume each tree has the [buffer law](expander_multiscale.md#3-the-trees) of length at most r, per-site visit probability at most \(1/(rL^2)\), and terminal probability at most \(3/u\) per site. With probability \(1-o(1)\) its endpoint is in K and after its last tree visit the remaining path lies in W. This is exactly the case for the three fresh buffers at an ordinary switch. The gate itself is excluded from the per-site visit bound.

For every \(x\in K\) use a formal source \(x'\) with arcs into the entrances of the K neighbors of x. Call x bad if three paths in this network from \(x'\) to three different gates are infeasible, or their minimum total cost exceeds \(1000r\). In the feasible case of §2 put \(B=3h-Y=C\), in the infeasible case use \(D=1000r,\ B=3h-Y\). In both cases for a bad x,
\[
                B\ge1000r,\qquad Y\le2B.
\]
Let \(Y_s\) be the total delay on the three terminal gates.

Use the [individual mixing laws](expander_multiscale.md#2-individual-starts-and-long-disjoint-paths) in K. All but \(o(u)\) starts are good for these laws. For each bad x there is a set \(Z_x\) of at most \(O(tL^3)\) such good starts whose expected total delay under their individual law exceeds \(B/1000\). Indeed sum over the starts and use the total visit bound at each site, times \(Y\le2B\).

Each good start off \(Z_x\) reaches a terminal gate of least delay at duration cost at most
\[
                      2r+1+B/25+Y_s/3 .                       \tag{1}
\]
To see this, first use the chosen buffer's law. Its expected ordinary delay is at most \(Y/(rL^2)\). Thus with probability \(1-o(1)\) a suffix in W ends in K and has delay at most \(B/50\). These endpoints cover at least \(u/4\) sites by the terminal probability bound. The individual law at the specified start has probability at least \(1/6\) to end in this set. Its probability of delay above \(B/50\) is at most \(1/20\). Concatenate at a common endpoint, reversing the buffer suffix. Any repetitions may be erased. The terminal gate costs one plus its delay. No simultaneous routing of these continuations is needed.

Every three disjoint paths from \(x'\) **in K** to good starts outside \(Z_x\) therefore have total ordinary order at least \(B/2\), counting the K sites only. Indeed append (1) separately to each. The three prefixes have duration at least \(3h-6r-3-3B/25-Y_s\) in sum. They spend delay at most \(Y-Y_s\) by disjointness. The stated bound follows from \(B=3h-Y\). This is a lower bound for *any* such triple, including triples within simultaneous flows from many formal sources.

## 4. A sparse terminal sample robust under all subsequent cuts

Take \(L\) samples \(T_j\), independent of each other, each uniform without replacement among good starts of K, each of size
\[
             m=\lceil u/t^{1+\eta/2}\rceil.
\]
There is a choice with the following simultaneous properties.

1. For each bad x at least one \(T_j\) misses \(Z_x\).
2. After **every** deletion of at most \(q_0=\lceil u/t^{1+3\eta/4}\rceil\) K sites every \(T_j\) has at least \(m/2\) sites in the giant component.

Indeed the chance of hitting \(Z_x\) with any one sample is \(O(t^{-\eta/2}L^3)=o(1)\). Take the Lth power and sum over x. A fixed deletion leaves only \(O(tq_0)=o(u)\) K sites outside the giant, counting deleted sites. This follows by expansion, grouping small components if necessary. The chance of missing at least half a sample is at most \(2^m o(1)^{m/2}\) by first prescribing the positions in the sample outside the giant. The number of deletion sets is at most \(\exp(O(q_0 L))=\exp(o(m))\). A union bound proves the claim. In particular \(m\gg t\) on the stated scales.

For each j use a separate directed network on K with formal sources \(x'\) just for those bad x whose \(Z_x\) miss \(T_j\). The sink is accessible at the exits of sites in \(T_j\), with no unit gates except K sites. Find S as in §1. Its \(3s\le m\) disjoint paths, dropping the formal sources, are ordinary vertex-disjoint simple paths of K with total order at least \(500rs\) by §3. The original path estimate gives
\[
                  s=O(u t^{-\delta}/r)
                    =O(u/t^{1+\delta-\rho}).
\]
Delete the physical sites of the at most \(30s\) gates in §1 and also the s physical sites corresponding to S. Do this on a single common list over j. It costs \(O(Lu/t^{1+\delta-\rho})=o(u/t^{1+\eta})\) explicit deletions. In K after this deletion every surviving bad x has rank below three from \(x'\) toward some sample.

Prune cumulatively as in [the trial rule](expander_multiscale.md#4-the-stable-trial). The new working graph \(K_1\) still contains at least \(m/2\) sites of every \(T_j\). To verify this, let D be the explicit losses since K and take also the neighbors in \(K_1\) of the subsequent pruning losses. This total deletion from K is at most \(O(fL)\le q_0\) by the cumulative exterior bound, \(f=\lceil u/t^{1+\eta}\rceil\). The giant of K after this deletion is wholly in \(K_1\). All the remaining discarded sites together have order \(o(u)\) and now have no edges into \(K_1\). Apply property 2. This justification uses the **small surviving boundary of the pruning loss**, without claiming that the pruning loss itself fits in \(q_0\).

Every central anchor x of \(K_1\) has rank three from its formal source to each \(T_j\) in \(K_1\). After at most two ordinary site losses all surviving anchors lie in the giant, by three-connectivity of the skeleton, private open links, and the \(O(t)\) off-giant bound. A mixture of lost anchors and links still leaves the skeleton connected, since after deletion of one anchor the remaining graph is 2-connected. There are surviving sample sites in the giant since \(m\gg t\). If x survives, take a path from it to a different surviving sample site there, replacing its first step by the formal source's arc. If x itself was lost, at least one of its three distinct outgoing links still reaches a surviving anchor, and the initial step can again be taken directly from \(x'\). Thus Menger gives the asserted rank. It follows that **no such anchor is bad**.

## 5. Using the short exits on one simple cycle

Each anchor of \(K_1\) has a physical three-fan of total length \(O(r)\) to the three buffers in the **original W**. Restore its initial edges and trim each branch to the last visit to the same anchor. The formal source is now gone and the only common vertex of the three branches is the anchor. The terminal gates correspond to different buffers.

On any one simple cycle with at least three distinct such anchors, take the union of the three fans from any three of these anchors. There are three vertex-disjoint paths from distinct anchors to distinct gates inside this union. A loss of two sites, which may include sources or gates, leaves some source and at least one of its three branches. Apply Menger with unit capacities at the starts too. Total length is \(O(r)\) since the whole union has that order. On each of these three disjoint paths trim to its last cycle visit. The three starts are still different and the open exits now miss the whole cycle. They may start on internal link sites, an eventuality covered by the provisional closure test in [the main proof](expander_multiscale.md). Neither the union of the fans nor a walk composed of all their branches is taken for a cycle.
