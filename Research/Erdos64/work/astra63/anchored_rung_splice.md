# Inserting a long rung path while preserving a prescribed exterior

31 December 2026 UTC. Written finite deduction from [shortest external traversal](short_external_traversal.md), [rung promotion](almost_linear_rungs.md) and [connector packing by cuts](rung_cut_profile.md). This allows many prescribed passages and no hypothesis on their current ordering. The short traversal uses a movable list of internal locations to ensure that there really are two access paths from a **single** external passage.

## 1. Local model and result

Take two families \(\mathcal P,\mathcal Q\) of disjoint paths on the same n names, each family covering each name once. There are \(k_P,k_Q\) paths respectively, counting isolated sites too. Use separate physical copies of the names in the two families with one rung between the copies of each name. Write X for this graph before adding any external edges. Write Z for the multigraph on names obtained from the edges of both systems of paths; this counts multiplicity.

There are \(k_P\) prescribed external edges F between ends of P paths, providing two ends for a singleton. They put the P paths into **one circuit**. An external edge may represent an arbitrary outside path, provided its open interior is private from the whole model and the other external paths. The external connections can include a formal edge for an original open traversal. In using this model contract these paths to edges, retaining individual identities. Afterward expand them again, and expand all the suppressed private rungs. The ordering of the P portions in the resulting circuit is allowed to change. No Q end is prescribed.

Let \(k=k_P+k_Q,\ 0\le \beta<1/3,\ c>0\). Suppose that each nontrivial cut of Z with smaller side of size s has at least \(c s^{1-\beta}\) edges. For sufficiently large n and
\[
                     k^2 n^{3\beta} \log_2^2(2n)=o(n),         \tag{1}
\]
there is a simple circuit including **all F** and at least \(\delta n\) rungs, for \(\delta>0\) depending only on \(c,\beta\). This is a uniform sequence assertion. In particular any fixed power of \(\log n\) paths is allowed when the cut bound holds, for instance at \(\beta=1/8\). The argument can use each pair of consecutive contacts as a physical rail segment, regardless of its actual positive length.

The same assertion holds uniformly at the following more general cut bound. Use a nonincreasing positive function \(a(s)\le1\) with \(a(s)\ge c s^{-\beta}\) and require at least \(s a(s)\) cut edges. One can then replace (1) by \(k^2 a(n)^{-3}\log_2^2(2n)=o(n)\), provided \(s a(s)\) is nondecreasing. We give the proof with this notation; for the first version decrease c to at most one and use \(a(s)=c s^{-\beta}\).

In both versions the count k in the rate condition can in fact be replaced by **\(k_P\) alone**, provided \(k_Q\le\epsilon n\) for a sufficiently small positive constant depending on \(c,\beta\). See §5. This allows unprescribed Q breaks at a small fixed positive fraction of all names.

## 2. Reserving positions on a short circuit

Two cut consequences will be useful. For a cut in X of smaller size \(s\le n\), if it splits at least \(s/2\) names it has as many crossing rungs. Otherwise at least \(s/4\) whole names are on the smaller side. Their cut size in Z is at most five times the cut size in X, since each name split across the cut costs a crossing rung and can affect at most four further edges. Thus the cut in X has size at least \(s a(s)/20\) and the vertex expansion of X is at least \(a(n)/60\). More specifically, whenever a cut of X has at least H whole names on either side, it has at least \(H a(H)/5\) edges by using the set of full names on one side directly and monotonicity. For noninteger H use the next integer for the latter argument or interpolate monotonically.

Select \(4k_P\) pairwise vertex-disjoint intervals \(W_i\) on the P paths each of \(\lfloor n/(10 k_P)\rfloor\) sites. They exist by taking complete chunks in each path and losing fewer than \(k_P\) chunks to the remainders. In each take one actual P edge \(e_i\). It is important that the long intervals themselves need not be preserved.

Minimize the number of edges of a simple circuit C through all of F and every \(e_i\). The original P traversal is available. The [shortest external traversal lemma](short_external_traversal.md) with \(5k_P\) specified edges gives
\[
              |C|=O(k^2 a(n)^{-2}\log(2n))
                         =o(n a(n)/\log(2n)).                  \tag{2}
\]
In particular it does not matter how many portions of Q that circuit uses.

Discard from X the two sites of every name touching C. Denote the remaining induced graph by Y. It is still a pair of path systems with corresponding names; each name kept has both copies present. At most \(2|C|\) sites were removed. The number of nonempty residual paths on both sides together is at most \(k+2|C|\).

## 3. A large circuit in Y

We claim that either the theorem already holds by direct P replacements or Y contains a simple circuit using at least \(c_1 n\) rungs, with \(c_1>0\) depending only on the fixed parameters.

Use [the initial random argument](almost_linear_rungs.md#2-starting-at-one-large-fixed-size) at an arbitrarily large **fixed** integral starting threshold h to be specified below. Count a pair as close only if the two names are on a common surviving P path and a common surviving Q path, within the indicated rank distances on each of those paths. An inclusion-maximal disjoint collection of these pairs gives a simultaneous family of two-rung detours on the **original** P path system, preserving every external edge. Thus if at least \(n/(100h)\) names are crowded the claimed theorem holds directly, with the constant at that h.

Otherwise use retention \(p=(10^6 h)^{-2h}\) and \(D=100h/p\) as there. Require an even number of chosen names on each residual P and Q path. This costs at most \(k+2|C|=o(n)\) selections, since the sampled incidence vectors of names in the path-index space have a basis among them. Delete a sublist of the basis summing to their total parity vector. Pair consecutive survivors within each path. In the count of possible short circuits the last name must still lie within D of each of its two prescribed predecessors on the required single paths, and so is unique among the uncrowded names. The chance all the required names survive is still at most their original sampling probability. The same counts work with total linear-rail lengths at most \(2n\). Thus the initial family has at least \(N\ge (p/3)n\) marked rungs for some sample.

Use the [promotion with arbitrary links](rung_cut_profile.md#3-promotion-with-these-links) directly in Y. To be explicit set \(H_j=h(3/2)^j,\ \epsilon_j=1/[100(j+1)^2]\). Count only marks from the initial family and retire them permanently after any loss. There is no formal edge in Y. All unmarked links and circuits are understood as physical in Y. At a halt with at least two active circuits, the sum of the optimal isolating cut sizes **in Y** over the small circuits is at most \(8000N/(\epsilon_j^2 H_j)\) by the edge-disjoint path argument. The same proof works in a disconnected graph, allowing zero isolations.

Choose disjoint smallest optimal isolating shores as in [the cut bound §5](rung_cut_profile.md#5-a-necessary-family-of-sparse-cuts). Each such shore contains at least \(H_j\) full names and excludes at least \(H_j\) full names because of the other active circuit. In X it therefore needs boundary at least \(H_j a(H_j)/5\). The sum of all new incidences to deleted sites costs at most \(6|C|\) by disjointness. Writing \(L_j\) for the total small mark count, it follows that
\[
   L_j \ \le\
   \frac{60000N}{\epsilon_j^2 H_j a(H_j)}
             +\frac{45|C|}{a(H_j)}.                            \tag{3}
\]
Indeed each small circuit has fewer than \(3H_j/2\) marks. The first terms sum to less than \(N/10\) by choosing h sufficiently large in terms of c and \(\beta\), by geometric convergence using \(H_j a(H_j)\ge c H_j^{1-\beta}\). The second terms sum to \(O(|C|\log(2n)/a(n))=o(n)=o(N)\) over stages with \(H_j\le N\). The bin losses are less than \(N/20\). Thus at least \(N/2\) marks survive to one circuit, proving the claim.

## 4. Two disjoint approaches from one passage

Take the 2-connected block B of Y containing the large circuit D just found. Almost all \(2n\) sites of X belong to B. To check this, every component of \(Y-B\) has at most one neighbor in B, so at most three edges there. Each component contains an end of a residual rail path: follow a rail through any one of its sites, and a departure in both directions would first hit two distinct sites of B. This includes isolated sites and components wholly separate from B. Consequently the number of components is at most \(2(k+2|C|)\). The sum of all their cut sizes in X is \(O(k+|C|)\), again adding incidences to the deleted sites. Since B has order at least a fixed positive multiple of n, the smaller side of each cut has order at least a fixed fraction of the component order. The expansion bound in §2 gives total outside order \(O_{c,\beta}((k+|C|)/a(n))=o(n)\), including deleted sites.

At most \(o(k_P)\) of the reserved \(W_i\) can miss B, since they are disjoint and have order at least \(n/(20k_P)\). Each other \(W_i\) meets C at its specified edge and also meets B. Choose a subpath joining a C site to a B site, internally missing both sets, by stopping at consecutive hits of opposite type on this interval. All these approaches are mutually disjoint and their endpoints on each of C and B are distinct.

Only F is to remain mandatory from now on. On deleting its \(k_P\) edges from C we have \(k_P\) passages, including a singleton when appropriate. Two of the approaches meet the same passage. Their B endpoints x,y admit a path in B containing at least half the rungs of D. If both are on D choose the richer arc. If only one is on D, reach a different D site avoiding it by 2-connectivity and stop at first hit. Otherwise Menger supplies two disjoint first-hit paths to distinct D sites. In each case the corresponding longer-by-rungs D arc gives the conclusion.

Replace the section of the chosen passage between the two C contacts by the two approaches and this x,y path. The resulting circuit is simple: B misses all of C and the open approaches miss both and each other. No edge of F is removed. It has at least \(c_1 n/2\) rungs, as required.

The marked internal edges were only used in obtaining the short starting traversal. Without them one cannot presume that two contacts to a large remaining block are on the same passage. Neither the diameter nor the cut estimate in this proof imposes any condition on the length or ordering of the actual exterior paths.


[Finite controls](check_anchored_rungs.py) and their [receipt](check_anchored_rungs.txt) exercise the separator on chord systems and 1,080 physical splices retaining all exterior links in constructed examples. They do not verify the asymptotic bound or produce a value of the threshold.


## 5. Many unprescribed Q breaks

Use \(k_P\) alone throughout §2, since only P edges are prescribed. For §3, after h and p have been fixed in the order there, one can take \(\epsilon=p/20\). The initial parity correction costs at most \(\epsilon n+o(n)\) instead of \(o(n)\), still leaving \(N\ge(p/3)n\) by the explicit losses in [the initial calculation](almost_linear_rungs.md#2-starting-at-one-large-fixed-size). No later estimate in §3 uses a path count.

In §4 count only components of \(Y-B\) that contain a P site. Each such component contains an end of a surviving P piece by the same argument following that rail until a first contact with B. There are at most \(2(k_P+|C|)\) of these components, regardless of how many Q intervals there are. Their total order is \(O_{c,\beta}((k_P+|C|)/a(n))=o(n)\) exactly as before. Components containing no P site do not affect a single \(W_i\). This restores all the needed approaches.
