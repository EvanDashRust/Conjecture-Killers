# Protecting a short access law from a longer linkage

1 January 2027 UTC. In [the improved expansion proof](expander_multiscale.md) most switch operations cost \(O(r)\) but an initial query or optional visit can cost \(O(tL)\), with \(t/r\to\infty\). A bound \(1/(rL^2)\) per site does not by itself control avoidance of such a path. The extra fact here is the existence of a common potential on a minimum-cost linkage. The proof does not assume that all sites of an expander have small distance to a bulk ball.

## 1. General estimate

Work on the [scales of the main proof](expander_multiscale.md#1-setting). In particular \(tL=o(r^2)\) and \(t^2 L^4=o(u)\). Let W be a graph of ordinary physical sites with all edges usable in both directions. There may be additional directed arcs and unit gates such as terminal buffers. Each ordinary site and each gate has capacity one and cost one. The external source and sink have no cost. Ordinary sites include prescribed starting sites by connecting from the source to their entrances. Suppose that for a fixed k there is a feasible value-k linkage of cost \(O(tL)\).

Assume W contains a graph J of order \(u-o(u)\), expansion at least \(c/t\) for fixed \(c>0\), with the individual mixing laws of [§2 there](expander_multiscale.md#2-individual-starts-and-long-disjoint-paths). Consider a bounded number of distributions of actual paths of length at most r. For each, require

* an endpoint probability at most \(3/u\) per site and visit probability at most \(1/(rL^2)\) per ordinary site,
* a suffix, from just after its last visit to its own buffer to its endpoint, lying in W with probability \(1-o(1)\).

The buffer itself need not be in W. For paths wholly in W use the whole path. Outside a successful suffix early visits are of no concern, since access from a held contact can start by a path inside its own untouched tree.

**Claim.** For any minimum-cost value-k linkage in this network, each distribution has probability \(1-o(1)\) of a legal suffix entirely avoiding the ordinary sites of the linkage.

Take the potential and delays in [the marginal certificate](expander_short_fans.md#2-a-length-certificate) for this linkage. The usual argument applies to any optimum since the value of k times the potential difference minus the sum of delays equals the minimum cost. Every optimum must attain equality on every used arc and gate. For \(k=1\) start from zero flow. We have
\[
                      Y=\sum y\le(k-1)C=O(tL)
\]
for C the minimum cost. Distances below count \(1+y\) at every ordinary site.

All but \(o(u)\) sites of J are good starts of the individual laws with expected delay at most \(r/100\). Indeed the total of their expected delays is \(O(tL^3Y)=O(t^2L^4)=o(u)\). Any two such starts have a walk in J of duration \(O(r)\). Each individual law reaches a set of more than half J by paths of length at most r and delay at most r, by Markov and the near-uniform endpoint estimate before conditioning. Intersect the two sets, reverse one path and erase loops. This gives the duration bound including endpoint sites.

For each of the given access distributions the mean delay on a legal ordinary suffix, counted as zero on failure, is at most
\[
                   Y/(rL^2)=O(t/(rL))=o(r).
\]
Thus with probability \(1-o(1)\) it has such a suffix, of delay at most r, ending at one of the preceding good sites of J. The bound \(3/u\) accounts for the \(o(u)\) possible exceptions on endpoints. Call these the preferred suffixes. All ordinary sites lying on any preferred suffix are mutually connected inside W by walks of duration \(O(r)\), using the suffixes themselves and the routes inside J. The walks are used here only to bound distances. Disjointness among them is unnecessary.

The entrance potentials of all sites on preferred suffixes therefore lie in one interval of width \(O(r)\). Indeed along any ordinary walk the potential increase between entrances is bounded by the intervening durations, and the reverse direction is also present. Each actual branch of the chosen minimum linkage has entrance potential increasing by at least one per site. Hence at most \(O_k(r)\) of its ordinary sites in total can lie on preferred suffixes. Their probability of being hit is \(O_k(1/L^2)\) by the assumed per-site visit bound. Together with the \(o(1)\) probability of a nonpreferred path this proves the claim. This is uniform over the minimum linkages considered, with no union bound over them.

For a single undirected shortest path between fixed sites this is just the diameter estimate on the preferred support. For two disjoint paths a shortest-distance estimate for one branch alone would fail to address its exclusion of the other. The common potential gives the needed control at both branches.

## 2. Physical application to an omitted passage

Use the moving-buffer setup of [the main proof](expander_multiscale.md#5-returns-and-the-arithmetic). The two old held trees, if present, and all fresh trees are disjoint. Their laws are interpreted from the last visit to their own tree. The law at a held tree was made off all earlier exclusions except its most recent batch, and loses probability \(o(1)\) on that batch by this argument or the pointwise visit bound. Fresh trees are chosen to have \(o(1)\) total weight against all earlier laws. New laws avoid earlier fresh trees by construction. These assertions only concern a bounded number of fresh or held laws at a time.

In the working graph K after the new tree deletions let x,y be distinct anchors with the joint giant test after suppressing at most two whole links or joint groups. The actual tested omitted passage P runs from x to y in these groups, possibly using one further exterior label, has length \(O(r)\), and is otherwise private. In the single closing-link case it can be a direct edge. The joint giant test says that after any one further ordinary vertex loss at least one of x,y is still in the giant. Write J for K with the full stated suppressions. By [the suppression estimate](expander_finite.md#2-geometry-and-the-integer) it is connected, still has expansion at least \(1/(32t)\) and order \(u-o(u)\).

For W take all sites of the stable graph E off prior reservations, held and fresh trees, and the **actual open passage P**, also omitting its closing edge if direct. Keep x,y. This contains J. In particular one does not remove all open sites of both large groups from W. A law suffix in W loses probability \(o(1)\), since new actual omissions other than the trees cost \(O(r)\) sites. On a direct edge exclude contacts with either pole in the law test. Endpoint losses in moving from W to J cost \(o(1)\) by order. The optional visit below always has its additional label outside E.

For an optional visit take R a shortest x,y path in W. Its length is \(O(tL)\) by J. It is disjoint from P except at the two ends. The claim for \(k=1\) shows that every law retains probability \(1-o(1)\) of missing R. Next, for either an optional visit or an initial pair, take a minimum-cost pair of paths in W from x,y to two prescribed fresh trees, with actual adjacent first contacts and unit gates on the two distinct trees. There is a feasible solution of cost \(O(tL)\), as follows.

For each of those trees sample sixteen laws with the last-tree convention. All relevant suffixes can be required to be ordinary, pairwise disjoint and to end in J. Indeed the pointwise bound and independence cost \(O(1/L^2)\) per pair. The endpoints may be required to meet the usual giant tests after one ordinary loss. The union estimate for eight missing samples at a tree is \(O(u^2(t/u)^8)=o(1)\), using the endpoint bound and the \(O(t)\) possible J sites off the giant for each fixed loss. Use the selected tails backwards as additional arcs to the gates, with all their sites outside J counted as exceptional sites. After one site or one gate loss some start reaches the giant and a surviving tree has an intact path from the giant. Menger gives the required two paths. By [the full-rank length bound](../short_rank.md#1-the-rank-bound) in the ordinary graph J with \(O(r)\) further sites, their total order is \(O(tL)\). This proves feasibility at the required cost in W. It does not oblige the final solution to keep these particular sampled tails.

Apply the claim with \(k=2\) to the minimum solution in the **larger** W. For the optional visit R is still ordinary when computing that solution. Trim each branch at its last visit to R. The starts are now distinct on R and the open exits miss R and P. Both variants of the R segment, along R and the complementary arc of \(R+P\), have fixed physical contacts. The two minimum solutions for R and the exit pair need not be mutually disjoint before this trimming. Each misses the preferred law suffix with probability \(1-o(1)\) and the union costs only the sum of those failure probabilities. For the initial pair the exits start at x and y and there is no R. The held or newly selected laws thus have the promised avoidance of the entire long batch. All later joins use actual undirected edges in E and avoid the paid supports, including unused alternatives.
