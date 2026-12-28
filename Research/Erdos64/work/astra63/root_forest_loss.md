# Linear loss using a forest of admissible paths

Use the [unit-threshold data](bare_terminal_count.md) on a finite simple graph R of order n. Each heavy edge admits an actual integer interval of positive lengths with upper minus twice lower at least one. Other edges are bare of price one. All independent choices around simple circuits lift to simple cycles and avoid dyadics. There is no bound on the prices. Write \(h_v,d_v\) for the heavy and bare degrees respectively.

**Theorem.** Let T contain the vertices of degree below three and every vertex with \(d_v>2h_v\). It may contain additional vertices. Then for an absolute constant C
\[
                             n\le C|T| .                         \tag{1}
\]
This includes bare-only vertices in T. The degrees on and off T may be unbounded. The conclusion uses the fixed-clique balanced subdivision theorem, without evaluation of its constant. The graph need not have a physical minimum-order license.

**Second form.** If the maximum degree is bounded by any fixed \(\Delta\), use just the vertices without heavy incidences and the sites of degree below three for T, with \(C_\Delta\) in place of C. No ratio restriction on bare and heavy degrees is needed in this version. More generally this second exclusion holds for sequences with uniformly integrable total degrees at a uniform vertex. The proof explains the different roles of the two hypotheses.

The main ingredients are [the integer gap and uniqueness](bare_terminal_count.md) and [the seven-interval obstruction](disjoint_rails_loss.md#seven-intervals). Every nonbacktracking walk with no consecutive bare edges is simple. Call these walks admissible. Between two sites there is at most one such path. Write l for the sum of the lower prices, w for the signed cost, one per bare edge and minus the interval excess on each heavy edge. Then \(w\le1\) on every admissible segment, and \(w\ge3\) on every cycle.

## Rooting without losing a vertex

At this stage assume only that every vertex off T has degree at least three and a heavy incidence. Form the directed graph whose states are the directed versions of real edges. A transition \((x,v)\to(v,y)\) requires \(x\ne y\) and at least one heavy edge. This state graph has no directed cycle by nonrepetition. Take an injective topological numbering and orient each original edge in the direction with the **larger** number of its two states.

Two different incoming edges at v must both be bare. Otherwise each incoming state has a transition to the reverse of the other, giving two strict inequalities incompatible with the orientations. At each vertex outside T choose one outgoing edge which can follow any incoming edge. If a heavy edge enters, it is the sole incoming edge, so any other edge suffices. Otherwise choose any heavy edge. Do not choose an outgoing edge at T.

The chosen edges form a spanning forest rooted at T. Every forward path is admissible, so cannot cycle. Each component has exactly one terminal root by the outdegree count. In particular there are \(n-|T|\) chosen edges. Every other edge joins **different** trees. Indeed orient such an edge from u to v. If they had the same root, the edge followed by the chosen route from v would give another admissible route from u to this root, or a closed admissible walk if u itself were the root. Neither is possible.

Any path within a tree has signed cost at most two. Split it into two rootward subpaths meeting at a common ancestor and read one in reverse. This bound does not require the junction to be an admissible turn.

At most two nonforest edges join any fixed pair of trees. Two of them with their tree paths give a simple cycle of signed cost at most **four**. Split each tree path at the common ancestor. Include each oriented nonforest edge in the part from its **head** towards that ancestor. That enlarged part is admissible by construction, even for an empty head portion. Each of the four parts therefore costs at most one. The full cost is either three or four. Hence the lower price of the cycle equals a power of two plus one, an odd integer, by the integer-gap calculation. Three edges would give three such odd cycle prices whose sum is even. Indeed each nonforest edge is counted twice, and in each tree the three paths between the three attachment points use every edge evenly. This also works for repeated attachment points, interpreting a trivial path as empty.

## A contradiction from many well-separated incidences

Suppose \(t=|T|=o(n)\) along a sequence. At least \(3(n-t)/2\) edges exist by the degrees off T, so linearly many are outside the rooted forest. Suppose for a fixed constant K at least \(c n\) such edges, \(c>0\), have both endpoints with at most K incident edge ends in total at all sites within graph distance 40 of the endpoint. Greedy thinning leaves \(\Omega(n)\) links with tips globally distinct and separated on the trees by more than 40 edges. Each choice discards at most \(2K\) candidates, and the two tips of the chosen edge never conflict since they are on different trees. Take one link per tree pair and use at least half in a bipartite subgraph of the resulting simple graph on t vertices.

Its average degree tends to infinity. Take a [balanced subdivision of a four-clique](https://arxiv.org/pdf/2204.12012#page=2) with p links per branch, \(p\ge2\) by bipartiteness. At a degree-two tree in this model connect the two tips by their tree path. At a branch tree use the median of the three tips and the three paths to it. These meet just at the median, allowing a trivial one. All trees are disjoint, so this gives a genuine four-clique subdivision in R.

Each branch has \(w\le p+2(p-1)+4=3p+2\), by charging the two possible end portions separately. Its lower length is at least \(40(p-1)\ge2(3p+2)\). This contradicts [the seven-interval calculation](disjoint_rails_loss.md#seven-intervals).

In a graph of fixed maximum degree the required bound K is immediate, so this proves the second form there. Uniform integrability of degrees also suffices. In that case every \(o(n)\) sites have total degree \(o(n)\), first cutting the degrees at a fixed threshold and then letting it grow. Fixed-radius neighborhoods of these sets still have size and degree sum \(o(n)\), by induction. Take the sites of degree exceeding a slowly growing cutoff. For each fixed tolerance one may instead use a sufficiently large **fixed** cutoff so the degree mass at distance at most 40 from them is below that tolerance times n, by the same induction with successive tolerances or a slow diagonal contradiction. Elsewhere a fixed K works in the asserted incidence bound.

## Unbounded degrees at both kinds of sites

For (1) it remains to establish the local boundedness needed to select the links. We prove the following slightly more local statement. Under the hypotheses of (1), if \(t=o(n)\) then **any** set of \(o(n)\) vertices has only \(o(n)\) incidences with edges that are not wholly inside T, counting an edge at most twice. The statement allows even a very high degree inside T.

For sites outside T the degree sum is at most \(3\sum h_v\le6n\), with the sum taken over those sites. The heavy edges form a forest by the signed test. Take a subsequence on which the frequency per n of each finite outside degree converges. The limiting frequencies have finite first moment. Choose a cutoff growing to infinity so slowly that the degrees below it off T are uniformly integrable on scale n, by convergence of the truncated first moments. Enlarge T to Y by the outside sites above that cutoff. Thus \(|Y|=o(n)\).

Run the symmetric transition masses 1 and 2 from [the degree calculation](bare_terminal_count.md#a-logarithmic-bound-with-degree-excess), starting at Y and stopping on first return, omitting all edges within Y. The hypotheses outside Y give full rows and the state graph is acyclic. Every directed edge carries its prescribed mass. These are simple admissible paths with two distinct ends in Y. Repetition at an end would give a cycle of signed cost at most one.

Suppose at least \(\alpha n\) edges cross from Y to its exterior, for a fixed positive \(\alpha\). The total path mass is then at least \(\alpha n\). Total internal site visits weighted by that mass are at most \(12n\), since the load is \(d_v+2h_v\) per internal vertex. Discard paths with more than \(48/\alpha\) internal sites. By uniform integrability off Y also discard those visiting any internal vertex of degree above a sufficiently large fixed cutoff D, costing at most another \(\alpha n/4\) mass. From the rest take a maximal packing disjoint on internal vertices, allowing endpoint reuse. Each selected path hits mass at most \((48/\alpha)2D\), counting itself, and every path has an internal vertex. Thus linearly many are selected. But these give the [projection on Y](disjoint_rails_loss.md#seven-intervals) of order \(o(n)\) with a linear number of distinct links, a contradiction. We have proved that the crossing edges are \(o(n)\).

Every site in \(Y-T\) has degree at most three times its heavy degree. Heavy edges inside Y number at most \(|Y|\). Thus the degree sum at \(Y-T\) is \(o(n)\). The edges from T to the rest likewise number \(o(n)\). The asserted bound on small sets follows by uniform integrability on the remaining vertices.

Now at least \(3(n-t)/2-(n-t)\) nonforest edges have an endpoint off T, by counting incidences just there. Delete the 40-neighborhood of T from the choice of tips, losing only \(o(n)\) of those edges by the small-set bound, iterated at most 41 times. For a large fixed cutoff the same choice excludes the neighborhoods of large-degree outside sites at arbitrarily small fixed proportional cost, as in the second form. All surviving tips have the required local bound K. This gives the contradiction and proves (1).

## Application and scope

For any fixed degree cap in an opened rigid skeleton, the conclusion of the second form gives a **linear** number of bare-only sites up to the two port exceptions. Without the cap, (1) requires a linear number of sites that either are exceptions or have **more than twice as many bare as heavy incidences**. This analysis is uniform over the positive excesses, including when their ratio to maximum price is small. Unlike [the companion packing proof](disjoint_rails_loss.md) this proof uses no matching polytope. It leaves a possible unbounded tail of vertices with a positive but very small heavy fraction, and the all-bare case remains unrestricted by (1).
