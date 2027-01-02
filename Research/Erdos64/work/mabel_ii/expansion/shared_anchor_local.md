# Expansion toward adjustable ear ends on the price path itself

2 January 2027 UTC. The [first-hit wave](shared_anchor_wave.md) gives a relative expansion inequality for *any* subset of path positions without adjustable ears. We only require a physical marker in that earlier proof to pay for a whole-path initial condition. Here the private test itself can touch the original path, and that outcome is already enough. In particular the estimates below also apply to an ordinary prescribed pair with no known short closing.

## 1. Path and price data

Use X simple 2-connected dyadic-free on \(n\le 2N\) vertices with z below degree three, \(s\ge3\), and binary codimension \(\tau_s=\tau_s(X)\). Use the strict numerical comparison and [the finite private-network input](finite_private.md#1-local-lemma) at fixed k. Let P be a genuine m-edge simple path. We allow the ordinary prescribed-pair test, the test avoiding a specified closing edge between the ends, or a proper path between the two exterior sites of a two-contact open set U, in which all edges meeting U are retained. In each case every internal P site is ordinary. Every ordinary site, including those outside P in the working region, has all its X incidences in the working graph with the two terminals restored. In the ordinary case the working graph is X itself. Keep the two endpoints as unusable starts.

Use the notion of an adjustable ear from [the wave statement](shared_anchor_wave.md#1-statement), with the same freedom to move the network. Call P immediately adjustable if some private network of that bounded order, with its open part avoiding the two terminals, is visited on an open site by P and provides the k choices. Such a network is traversed exactly once between its two contacts. Its prescribed choices change the original price by \(O_k(1)\), even if the originally used price is different from all the prescribed ones.

Choose
\[
                     R=\lceil C_k s\ln(2n)\rceil
\]
for sufficiently large fixed \(C_k\). Form a simple undirected graph J on the actual P positions, adding to the P edges every pair joined by a P ear of length at most R, in the working graph, with no internal P site. Exclude any forbidden edge or direct label-to-label shortcut when necessary. Let M be the two ends together with all positions incident to an adjustable ear at these prices. Require all the k choices to retain these tips and to cost at most R.

Unless P is immediately adjustable, for every \(I\subseteq V(P)-M\),
\[
             \boxed{|I|\le A_k(1+z+\tau_s+|\partial_J I|).}    \tag{1}
\]
This is an inequality for true **positions**. A single target hit by many edges counts just once in the boundary. In particular it imposes no bounded-degree condition.

## 2. The localized wave

More generally let \(I\) be any set of internal sites and Z any blocked ordinary sites off P. Let B be a list to be avoided only by the open adjustable network. Use as terminals all P sites and Z. A selected arm starts in I, ends at a different terminal, misses the terminal set internally and carries the k choices, also open off the terminal set, avoiding B on the network's open sites. Write \(J\) as in §1 with Z absent from the definition of J. We prove that, unless P is immediately adjustable,
\[
      |I|> A_k(1+z+\tau_s+|\partial_J I|+|Z|+|B|)
                       \quad\Longrightarrow\quad
                  \text{a selected arm costs at most R}.       \tag{2}
\]
This includes all the indicated options, with R also bounding their whole support order after a fixed increase in its coefficient. The case \(Z=B=\varnothing\) proves (1).

Start the current graph F with just the P edges incident to I and their ends. The component count is at most \(1+|\partial_J I|\) by counting runs. Maintain a path witness for every added edge. It starts in I, ends at another terminal and has no terminal internally. It costs at most \(js\) after j rounds. Every P site used outside I belongs to \(\partial_J I\) as long as \(js\le R\), by the starting edges or by one of these witnesses. When an edge is added it is included in its entirety, with no shortcut metric used on F.

At every F site v other than Z and the P sites outside I, if a short simple X cycle of length at most s uses one old and one new incidence, extend by the [first-hit operation](shared_anchor_wave.md#2-a-short-witness-with-one-unblocked-tip). At an initial P edge use the site v in I and follow the new incidence until another terminal is hit. At an added edge take its old witness W and stop at the first other W site or new terminal. A W hit replaces that part of W. A new terminal uses the old initial approach to v followed by the added segment, or starts directly at v if it is in I. If v is the other end of W it is eligible only when it too belongs to I. The other end of the old incidence guarantees a stopping hit before the cycle returns to v. No added portion uses an exterior edge after hitting an endpoint. Add just the selected new portions simultaneously. All old edges are kept. New pieces never create a separate component.

Put \(w=|V(F)|\) and b equal to the number of F sites missing a true incidence. As in [the rank count](expander_front_rank.md#1-lower-bound-for-any-edge-wave), the short mixed turns are present at at least \(b/2-c(F)-\tau_s\) sites. Removing the ineligible vertices costs at most \(|Z|+|\partial_J I|\), and every added edge is charged at most twice at its ends. Thus the edge gain is at least
\[
                    b/4-O(1+\tau_s+|Z|+|\partial_J I|).
\]

When \(b\le\lambda_k w\), mark just the missing sites, original lows, Z, B and the P sites outside I in F. In particular we do **not** mark all of I. Both original ends are marked if present. Choose \(\lambda_k\) small and \(A_k\) sufficiently large so the private test applies, using \(w\ge |I|\). A private network obtained there which contains any P site in its open part gives immediate adjustability, since its only two contacts are traversed and the ends of P are outside that open part. Otherwise its open part misses every P site. Take a test edge at that open part. This cannot be an initial edge. Its witness therefore exists, has both ends outside the private open set, and crosses the network entirely. Use the indicated k changes there. The resulting arm has all properties in (2).

If this never happens, the gain in a round is at least a fixed positive multiple of w. The hereditary edge bound \(O(w)\) gives multiplicative growth, impossible for more than \(O_k(\ln(2n))\) rounds. Make \(C_k\) large enough for these rounds and the final bounded network. This proves (2).

## 3. Many separate starts in the position graph

By taking \(I=V(P)-M\) one gets \(|M|=\Omega_k(m)\) at \(1+z+\tau_s=o(m)\). More generally for **any** set S of positions, the maximum number of vertex-disjoint paths in J from S to M, counting endpoints and allowing trivial paths, is at least
\[
                         \frac{|S|-A_k(1+z+\tau_s)}{1+A_k}.    \tag{3}
\]
Indeed a vertex cut Q meeting all such paths leaves \(S-Q\) in a union I of components of \(J-Q\) avoiding M. Its exterior is contained in Q, so (1) applies. Use the vertex version of Menger's theorem. If S has positive density and the error is sublinear, then a positive proportion of m such paths have bounded length in **number of J steps**, since they use disjoint positions. Their simple underlying P-coordinate paths do not assert physical disjointness of the off-P ear witnesses.

The stronger private lists of [the original wave §4](shared_anchor_wave.md#4-preserve-privacy-and-stop-at-previously-used-sites) now apply without the marker or the guarded disjoint-path input. Indeed take I to consist of all internal P positions except previously blocked tips. Its exterior is then contained in those tips and the two ends. The hypotheses of (2) hold whenever the earlier blocked lists are a sufficiently small fixed fraction of m and \(1+z+\tau_s=o(m)\). A near-band denial at fixed \(\eta\) excludes immediate adjustability for large m. Hence it gives both the linearly many distinct starts with disjoint open adjustable networks and the \(\Omega_{k,\eta}(m/R)\) ears with full supports private off P when \(R=o(m)\). This applies to the ordinary pair with no separately provided closing path.

## 4. The continuum covering consequence

Suppose \(m\to\infty,\ 1+z+\tau_s=o(m)\) and P is not immediately adjustable. Normalize P coordinates by m. Take simultaneous compact subsequential limits \(\mathcal R\) of the ordered pairs of J edges in both directions with all identity pairs included, and \(\mathcal M\) of M. Use length measure on \([0,1]\). Write \(\mathcal R(K)\) for the set of positions paired to some point of K. For compact K disjoint from \(\mathcal M\),
\[
                 |\mathcal R(K)|\ge (1+1/A_k)|K|.              \tag{4}
\]
Indeed take I to be the discrete positions within a slowly vanishing distance of K, with this distance at least \(2/m\). These avoid M eventually. They have at least \(m|K|-O(1)\) members by rounding each point to a nearest position. All of \(I\cup\partial_J I\) is within a vanishing neighborhood of the compact \(\mathcal R(K)\), by taking a limit of any allegedly distant sequence. The normalized count is at most \(|\mathcal R(K)|+o(1)\), by putting disjoint intervals of length \(1/m\) at the positions, up to the two ends, and using continuity from above. Apply (1).

The sets \(\mathcal R^j(\mathcal M)\) are compact and increasing. For \(j\ge1\) put \(V_j=[0,1]\setminus\mathcal R^j(\mathcal M)\), and write \(V_0=[0,1]\setminus\mathcal M\). Every compact subset K of \(V_j\) has \(\mathcal R(K)\subseteq V_{j-1}\) by symmetry. Exhausting \(V_j\) by compact subsets now gives
\[
                              |V_j|\le (1+1/A_k)^{-j}.
\]
Thus almost every limiting position has some finite chain to the adjustable list, and the unserved measure decreases geometrically. A positive-measure region closed under all those contacts cannot avoid the adjustable list. The relation includes ordinary passive shortcuts. In particular these chains alone may share open supports and do not constitute a simultaneous shortening with one retained adjustment.

The earlier [finite splice checks](shared_anchor_check.py) include both directions of first hit. [Cut checks](shared_anchor_cut_check.py) and [receipt](shared_anchor_cut_check.txt) test (3), the finite layer bound and the distinction between a new endpoint and a previously visited point.
