# A dyadic from a dense bin graph with one private switch per edge

This is a conditional obstruction for the model in [the minor argument](minor_tripods.md). It needs no expansion hypothesis on the host, no order bound, no maximum degree beyond what is stated, and no assumption that the path is longest. It does require private adjustable passages. The inputs of [the minor argument](minor_tripods.md) alone do not provide these.

**Claim.** Let X be a simple graph on vertex-disjoint physical path intervals, called bins. Each edge has two simple physical ear options with the same tips, each internally disjoint from the bins, of lengths p and p+2. The two options for an individual edge may overlap. All supports for different edges must be disjoint, including distinct tips. Let B≥2 bound each bin's length and the **shorter** price of every edge. Then if the union is dyadic-free, its logical average degree d satisfies

    d = O(B^(7/9) log^(14/3)(2B)).                                (1)

The same bound holds allowing each difference to be either 1 or 2. Keep the more frequent difference. For difference 1 the proof uses center 2p+1 after doubling every cost in the proof (the actual two choices become 2p and 2p+2). A sufficiently large dyadic in the doubled units still gives a dyadic in physical units.

In particular, if the output density is Ω(R) on bins of length ≤R, a fixed positive fraction of the edges cannot have independent one- or two-unit changes of price ≤R^(9/7−δ) for any fixed δ>0. This result needs just one unit or two units on each flexible ear, not a menu occupying a positive fraction of its length. It also needs no lower price bound.

The only external proof dependency below is [the physical projection lemma](projection_cycles.md), with distinct tips. The small-order case uses its Ω(d^(9/7)) physical ear count. The large-order case uses elementary expansion and a dyadic difference count. Logarithms in estimates below have base two.

## Cleaning the logical graph

Write d for the initial average degree in the two-unit case, assumed large. Split each bin in physical order into subintervals having at most ceil(d) tips each. The new vertex count is at most twice the old, since the sum of degrees is d times the old order. The graph remains simple and all options remain private. It now has maximum degree ≤2d.

Give each bin a local integer coordinate enumerating its sites in order. Keep an edge with tips at x,y just when p+x+y modulo two equals the sum of two independently assigned bin bits. Some assignment keeps at least half the edges. Every physical cycle using whole ears and turns along the bins is now even, even if there are repeated visits to one bin. The turns have total parity equal to the sum of the used tip coordinates and every bin has even incidence count. Substituting either ear choice retains simplicity and parity. On a cycle with h ears define its center by charging p+1 per ear and its actual length per turn. The attainable lengths include every even integer at distance at most h from the center.

Extract a connected subgraph Z on n bins of average degree Ω(d) with the following profile for an absolute a>0. Each nonempty subset of s≤n/2 vertices has at least

    a d s / log²(2s)                                             (2)

edges to its complement. Indeed split repeatedly at any violating cut, throwing away the crossing edges. Charge a d/log²(2s) to each vertex on its smaller side. At any one vertex the successive charged sizes at least halve, so its aggregate charge is bounded by an absolute constant times a d. Choose a small enough and keep a final dense part. In particular the minimum degree is ≥a d. With L=log(2n), the diameter is at most D=C L³ by growth from each of two sites to more than half the graph. The maximum degree is ≤2d, so a ball of size at most n/2 grows by a factor ≥1+a/(2L²).

## When L is at most K log²(2B)

Here K is a large absolute constant chosen below. We first reserve a small connected set Y of bins of diameter O(D) **within Y**, without using any of its bins in the main construction.

Select seed bins independently at a small fixed probability θ. Add every undominated bin to the seeds. The expected number added is at most n(1−θ)^(ad). List the tips of the Z edges at each bin in physical order. Require at a candidate work tip that among the previous t tips there is a link to a seed bin, and among the next t there is another such link. For the initial random seeds the expected number of failing incidences is at most 2tn+4nd(1−θ)^t by simplicity. Choose θ small in terms of a and then t a sufficiently large fixed integer. By Markov's inequality and a union bound we may have at most 5θn seeds and fewer than a nd/16 failing incidences, for all sufficiently large d. Adding seeds only improves the tip test.

Assign each nonseed to an adjacent seed. Contract the resulting stars. The quotient has diameter ≤D. Take a breadth-first tree in the quotient and restore the two actual endpoints of one witnessing edge for each tree edge. Together with all seeds these give Y, of order at most three times the number of seeds, and diameter ≤6D+2 inside Y. Each witness endpoint can reach its assigned seed by its star edge. Delete from work all edges incident with Y, at cost ≤30θnd, and all edges failing the tip test. There remain Ω(nd) work edges. Thin greedily so any two work tips in one bin have ranks differing by more than 2t in the original Z list, at a factor loss of at most 8t+1. Hence the work graph still has average degree Ω(d). Keep the reserve links for later use.

Apply [the physical projection lemma](projection_cycles.md) to the work graph with shortest ear choices. It gives a simple physical cycle using q≥c d^(9/7) whole work ears. Its bin turns are disjoint intervals even when bins repeat. In either direction along each such turn there is a tip leading into Y within the first t rank steps from the starting work tip, strictly inside the turn. The same holds at the other end of the turn, with disjoint short stubs. Here and below short refers to the bound B on the whole bin length.

Read the cycle cyclically as ears followed by their outgoing turns. Give each step its center price including its outgoing turn, and write T for their total. Start at a cyclic shift for which every partial sum of j steps is ≤jT/q. Such a shift starts just after a maximum partial sum of the centered sequence obtained by subtracting T/q from each term. Let U be the greatest power of two ≤T/2, so U>T/4. Take the first j for which the step sum reaches U. Then j≥q/4 and the overshoot is at most 2B+1. Also j<q as soon as q≫B since the last step costs at most 2B+1.

Use the arc consisting of the first j ears and the intervening turns, dropping the last outgoing turn. At its two ends follow stubs into the two omitted turns to reserved tips. Use the two actual reserve links into Y and a shortest route in Y, lifted by bin turns. If the two reserve bins coincide, use just the turn there. This closes a simple physical cycle. Indeed the omitted turns are distinct and disjoint, the entire work cycle misses Y, the two reserved links are distinct, and the connecting route uses each reserve bin at most once. The work arc may visit one bin several times without interfering with the two stubs. The resulting center differs from U by O(BD), accounting for the overshoot, the dropped turn and all new links and turns. Its number of independent switches is at least q/4. Thus U is attained if

    d^(9/7) ≥ C' B log^6(2B)

with a sufficiently large absolute constant depending on K. This is the asserted bound in the small-order case.

## When L exceeds K log²(2B)

A depth-first search gives a simple logical path Q of q=floor(sqrt(n)) edges. At the moment floor(n/3) sites are finished, every edge from the finished set to its complement goes to the active stack, a path. By (2) and the maximum degree the stack has Ω(n/L²) vertices. Take a subpath of the required size.

There are at least c q/L² sites A on Q such that any two different ones admit a joining path of length O(L³) internally outside Q. Here is the robustness argument. Remove Q, then remove any nonempty set S of at most half the currently remaining vertices having fewer than a d |S|/(4L²) edges to its current complement, repeating until no such set exists. Let M be the cumulative removed set including Q. At any stage its edge boundary is at most

    2d(q+1) + a d |M|/(4L²).

As long as |M|≤n/2, (2) implies |M|≤4(q+1)L²/a. At a first violation of |M|≤n/2, the newly removed set had at most half the remaining size. Thus |M|≤n/2+o(n), and applying (2) to the complement contradicts the same boundary estimate. This proves the bound throughout. The remaining Y has diameter O(L³) inside Y.

Let A consist of the Q sites that reach Y in at most C₁L³ steps with no further Q site, for a large enough absolute C₁. If |A|<a q/(16L²), start a ball at the entire set Q minus A and grow in Z−A. Until it reaches Y it has size between q/2 and |M|. Its edge boundary in Z−A is at least a d times its size divided by 2L², by (2) and the maximum degree bound on A. Thus in at most C₁L³ steps it must reach Y. Trimming to the last Q site contradicts the definition of A. Finally, for two sites of A use their two approaches, connect in Y, and erase loops. The resulting short return has no internal Q site. It need not be simultaneously available with any other return.

Lift Q once with its actual ear tips and turns. For its i-th bin write x_i for the prefix center just before departure on the next ear, and use the actual arrival point for the last bin. These are strictly increasing integers, with gaps at most 2B+1. For i<j in A the arc between those bins, completed by the short return, has center differing from x_j−x_i by at most H=C₂ B L³. This includes the possible discarded final turn. For j−i≥2 the closure is a simple cycle by its simple logical skeleton. It has ≥j−i switches. Hence for every power U≥64 B H we must have

    |x_j−x_i−U| > U/(64 B).

Indeed failing this gives j−i≥U/(4B) by the gap bound, and center error at most U/(32B), so the indicated dyadic is attained.

To count A, put all its coordinates in a half-open dyadic interval starting at zero of length between 4Bq and 8Bq. At each level split a parent of length 2U into P equal children, P the least power of two at least 128 B. As long as U≥64 B H, children paired by translation by U cannot both meet A. Thus at most half of all children survive. Stop on first reaching a level where the test no longer applies. The last child length is at least one. Integer counting on the final occupied cells gives

    |A| ≤ 16 B q · 2^(−h)

after h subdivisions. For L≥K log²(2B) one has h≥c₁ L/log(2B) for an absolute c₁>0, since log q is asymptotic to L/2 and log(BH)=O(log B+log L). On taking K large, this contradicts |A|≥c q/L² uniformly. Explicitly the needed inequality is c₁ L/log(2B) > log(16B/c)+2 log L, which holds already at the threshold for sufficiently large K and only improves as L grows. This completes (1).

## Scope and next obstacle

No dyadic follows for general weighted subdivision data from density alone. For example, choose a clique on r bins with tips at distinct multiples of three on each bin, and use private ears all of length a multiple of three at least the bin width. Every simple cycle in this union has length a multiple of three, even if it revisits bins. The same holds if all bins are linked in order by path gaps that are multiples of three. This example concerns only the weighted data. It does **not** supply a parity-longest backbone or the host incidences in [the minor argument](minor_tripods.md).

The quantitative implication is that after extracting the simple dense graph of that note, at any fixed δ>0, the maximum size of a family of independent single-step changes with shorter option at most R^(9/7−δ) is o(m) along the positive-density obstruction sequence. More precisely each such family has at most O((1+m/R) R^(1−7δ/9) log^(14/3)(2R)) edges for 0<δ<2/7. A bounded-color conflict decomposition costs only that factor, and overlapping alternative options at bounded radius around one selected position per ear could be handled by this if the options miss the bins and all other parts used on their own edge. Long stems with no price bound, lack of switches, or incompatible contacts with the bins are genuine remaining obstructions.
