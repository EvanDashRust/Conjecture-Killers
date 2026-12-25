# A complete obstruction on six bins for long ears

Let P be a path longest between its ends. It can be the formal concatenation of an optimal packing, where lengths used to compare orders include the formal edges. Take disjoint consecutive bins of diameter at most B on P. Join two different bins by an ear of length **strictly greater** than B, internally off P. All selected ears are mutually vertex-disjoint, **including their tips**. Then the simple bin graph contains no \(K_6\). There is no assumption on how much longer the individual ears can be, and no cycle-exclusion or degree hypothesis.

The following is an exhaustive finite argument. It is sharp **for the indicated selection rule**. There are orders of the tips of a \(K_5\) for which no nonempty selection passes the test. The control concerns a switch retaining all exterior gaps, not maximality against other moves.

## The physical test

Choose any nonempty set of ear edges having even degree in each bin. List the selected tips in P order. Remove the open segments and their path edges between tips 1,2 then 3,4 and so on, keeping the tips. Each removed segment is in one bin and there are as many removals as selected ears. Add the ears. Close the original ends by one bookkeeping edge. On the selected tips we now have two perfect matchings: the ear pairs and the surviving exterior turns \(2,3;\ 4,5;\ldots;\ 2k,1\) where k is the number of selected ears. The turns stand for internally disjoint retained P sections. The last turn includes the bookkeeping edge. This includes singleton end portions when an end itself is a tip.

If the two matchings form a single circuit, opening at the bookkeeping edge gives one simple path with the original ends. Every added ear pays more than a removed gap. The contradiction uses no cycle of artificial length, only a strictly larger path. In the formal case cutting at all used formal joins leaves at most the allowed number of physical paths. An extra circuit would invalidate this move.

## Exhaustion

Use the order of bins as vertex names. A state lists the other names in tip order in each bin of a complete graph, one private ear per pair. Restriction to any subset of names preserves failure of **every** switch. Test all even edge selections by first choosing the edges off vertex 0 arbitrarily, then taking exactly those edges to 0 needed to correct odd degrees. The number needed is even. This lists all possibilities once.

[The checker](bin_tour_probe.py) builds the orders a row at a time, pruning a prefix once a set using those rows succeeds. A tour is detected by alternating the two matchings from the first tip. It returns after k pairs exactly when connected. There are 4, 43 and 60 full failing orders at 3, 4 and 5 bins, respectively. For six bins insert the new last name in every possible position at every old row of each five-bin survivor and try all last rows, checking all five-bin deletions (first prune by the required retained row prefixes). Only three candidates survive. Each of these has three successful selections. All full failing states through five and all three six-bin candidates have also been checked on every even set by direct component enumeration retaining the actual ordered bin paths, including unselected tips that remain on them. See [the output](bin_tour_probe.txt).

Replay here with `python -B bin_tour_probe.py`. The four successful local orders on three bins are listed using a bit for reversing the cyclic successor/predecessor list at each site.

The absence of a clique does not bound the average degree in large sparse graphs. In particular the argument alone does not settle widely separated price scales or repeated physical endpoints. It is an order test, not a statement that a projected circuit closes to one physical cycle. No Lean verification.
