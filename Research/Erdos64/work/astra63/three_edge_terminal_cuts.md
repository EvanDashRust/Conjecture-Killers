# Simultaneous cuts for bounded-arm contacts and all three-edge terminal paths

31 December 2026 UTC. This uses [exclusion of small expanders as minors](all_expansion_minors.md) and the inherited 2-degeneracy. The terminal set can be chosen in an opening of arbitrarily large order. The finite selection argument separates the need for a compact minor from the need to keep **all** short routes disjoint. No graph distance between nonterminal sites is assumed small.

## 1. Simultaneous statement

Suppose \(m\to\infty\), G is a 2-degenerate graph, and every ordinary minor of order \(O(m)\) has treewidth \(o(m)\). Fix any m-site set T. A terminal path has different ends in T and no other T site. Let \(\mathcal P\) consist of all terminal paths of length at most three. Then there are \(o(m)\) vertices Z of G and a partition of \(T-Z\) into parts of maximum size \(o(m)\) such that
\[
           \text{every member of }\mathcal P\text{ avoiding Z
                   has both ends in the same part}.                \tag{1}
\]
The same is true on adding to \(\mathcal P\) arbitrarily many further terminal paths of any fixed bounded length if every nonterminal site belongs to at most a fixed number of the added paths. This includes all paths up to any fixed length in a bounded-degree graph.

In particular the hypotheses hold in the [qualified logical openings](all_expansion_minors.md) at \(m=\Theta(M)\). One may take T to be the sites of any prescribed rim or path of that size. If T is a linear well-linked set in the full graph, this puts a lower bound on the **actual lengths of the returning pieces** needed after any such small deletion. It does not yet preclude many long returns.

## 2. A bounded-degree witness for a putative rank failure

Write \(r(A,B)\) for the maximum cardinality of a vertex-disjoint family of the specified paths between disjoint subsets A,B of T. This counts terminal disjointness too. We show no \(W\subseteq T\), with \(w=|W|\ge c m\), can satisfy
\[
      r(A,W-A)\ge\eta |A|\qquad
                (A\subseteq W,\ 0<|A|\le w/2)                    \tag{2}
\]
along a growing sequence at fixed positive \(c,\eta\). Throughout this rank test use only family members with **both** ends in W. The paths still use their original terminal convention, so the unused T sites cannot be used internally. All path lengths are at most a fixed b.

Choose a large fixed k and a much larger fixed integer D, to be specified in terms of the fixed data. Start with singleton groups of W. As long as possible choose a path with endpoints in two different current groups, at least one of size less than k, such that every site of the path belongs to fewer than D previously selected paths. Keep the whole path and merge the two groups. This selects fewer than w paths. Thus at most \((b+1)w/D\) sites are saturated at D choices, including terminals. In the union P of the selected paths, including the missing W singletons, the maximum degree is at most \(2D\), the order is at most \((b+1)w\), and every group is connected. Intersection between different groups' paths causes no difficulty.

At termination the number of terminals in groups of size less than k is at most \((b+1)w/(D\eta)\) for large w. In fact any union A of these groups of order at most \(w/2\) has all its crossing paths meeting the saturated set, giving this bound by (2). If the total exceeded \(w/2\), a union with size between \(w/3\) and \(w/2\) would exist for large w, impossible for \(D>4(b+1)/\eta\). Thus P has at most
\[
                              w/k+(b+1)w/(D\eta)                 \tag{3}
\]
components. This bounds the number of arbitrary binary terminal divisions that can respect P outside a small cut. It does not insist that one prescribed linkage realize any such division.

## 3. A random compact minor

First consider just paths of length at most three, and construct a minor as follows. Keep all of W and the chosen P, and also keep every nonterminal with at least three W neighbors. There are at most \(2w\) such additional sites: orient to later neighbors in a degeneracy order. Each such nonterminal needs at least one incoming edge from W. Call the kept sites fixed. Add all other nonterminals having one or two W neighbors and include the edges between the resulting sites. At each nonfixed site independently choose a uniform W neighbor and contract that edge. Simplify the result. This is an ordinary minor J on \(O_b(w)\) sites and P survives as a genuine subgraph. The random stars are disjoint at their different W sites and have no edges that must be contracted between W sites.

Fix a candidate cut of \(o(w)\) fixed sites and a split of the remaining fixed vertices into two sides with no P crossing. Require at least \(w/5\) W vertices in each side. By (2) there is a list of at least \(\eta w/5-o(w)\) pairwise disjoint tested paths between these sides avoiding every fixed cut site. Indeed assign the deleted W vertices to the other side of the smaller set, take the promised packing, and discard paths using cut vertices. For each path, each nonfixed interior site is adjacent on the path to one of its end terminals since the length is at most three. Require it to choose that endpoint. With probability at least \(1/4\) these choices give a connection across the split in J avoiding the cut, a contradiction to the split being a separation. The events are independent across the list because the paths were disjoint. No simultaneous independence is required across different tested splits.

Here and below the notation \(o(w)\) for the cut size can be implemented by a common upper bound \(s(w)=o(w)\) on the treewidth plus one of all the permitted minors of the given order cap. Such a bound exists on any denying sequence by selecting a worst minor on each graph. By a weighted centroid in a tree decomposition, J has a cut of size at most \(s(w)\) with at most \(w/2\) W terminals in each remaining component. Thus the required two sides can indeed be formed: take a component with at least \(w/4\) terminals if there is one, or combine small ones to that threshold. Since the cut costs \(o(w)\), the complement has enough terminals.

To count the trials it suffices to specify the cut itself and the split of W respecting the remaining P components, with sides of other fixed sites unspecified. In fact the test paths, when successful, give a connection between opposite W terminals off the cut, regardless of the assigned colors of intermediate sites. There are \(\exp(o(w))\) choices for the cut. After its deletion the number of P components is at most the expression (3) plus \(2D\,s(w)\). A split respecting these components has at most two choices per component. Choose k and then D sufficiently large that the logarithm of this total number of tests is below \(\eta w/100\) eventually. The failure probability for each is at most \(\exp(-\eta w/20+o(w))\). A union bound contradicts the existence of the centroid split, proving the claim.

## 4. Additional bounded-use paths

Suppose the added paths have at most b steps and their interior use bound is B. They have a conflict graph, defined by common internal sites, of maximum degree at most \(bB\) and independently receive uniform priorities in \([0,1]\). Retain a path if its priority is strictly the largest in its closed conflict neighborhood. Such retained paths are internally disjoint. This sampling need not respect P, whose sites are kept fixed.

For clarity the random minor construction is modified as follows. For each retained path, contract every open stretch of nonfixed sites between two consecutive fixed sites onto the earlier of those two sites in an arbitrary orientation. Keep fixed sites distinct, including any fixed sites inside a path. These contractions use disjoint open portions. At every remaining nonfixed site with one or two W neighbors, choose an independent uniform W neighbor as in §3. For the three-edge tests to remain available, toss an extra independent fair bit **per candidate added path**, permitting its retention only if the bit is one. When seeking the contraction for a three-edge path, require the bits of the at most \(2B\) added paths meeting its nonfixed interior to be zero. This costs a fixed factor. An added test path has probability at least \(1/(2(bB+1))\) of itself being kept with all its connections between consecutive fixed sites. The minor has exactly the same order cap as before.

For the packing of a given split in §3, keep a constant fraction for which the sets of independent variables used in these sufficient success events are disjoint. Indeed each event uses a bounded number of variables, each indexed by a path or one of the nonfixed sites on a path. A vertex variable is used once on the disjoint list. A path variable can enter only at its own path, another added path in its bounded conflict neighborhood, or a short path whose open interior hits at least one of its at most b internal sites. Hence a bounded number of events use it. This thinning leaves a fixed positive exponential rate in the probability bound, depending only on \(b,B,\eta\). Choose k and D with the entropy of (3) smaller than that rate. All P edges remain edges since all their ends are fixed. This proves (2) impossible for the enlarged family as well.

## 5. Four edges with bounded contact count at the middle

Here is a different extension, which can be used together with §4. Let R be **any prescribed** set of \(O(m)\) additional sites. Fix B' independently of m. Include any four-edge terminal paths
\[
                              x,u,z,v,y
\]
for which z belongs to R or there are at most B' distinct terminals in T reachable from z by two steps through a nonterminal. Multiplicities of the two-step approaches are unrestricted. The conclusion (1) remains true. In particular R can contain the entire list of sites with exceptionally high overlap if that list is linearly bounded.

Let \(Z_0\) be the fixed sites of §§2–4 with \(R-T\) added. This is the permanent fixed set. Let \(Z_1\) consist of all nonterminals outside \(Z_0\) that see at least three members of \(Z_0\). Again \(|Z_1|\le2|Z_0|\) by the degeneracy orientation. No iteration of this operation is made.

At each \(Z_1\) site toss an independent fair coin. On one outcome keep the site as an extra fixed vertex. On the other it can act as an ordinary nonfixed first neighbor, using direct W choices. In the final counting one may pad unused names from \(Z_1\) by isolated sites, since this does not change treewidth. Thus there is one fixed universe of \(O(m)\) names for testing every candidate cut. Perform the added-path sampling of §4 using the realized fixed set. Assign any remaining nonfixed vertex independently to the direct or second stage with equal probabilities. At the direct stage, if there is a W neighbor, contract to a uniform W neighbor as before. Otherwise make no direct assignment.

At a second-stage site form a list of the **different** labels given by its nonterminal neighbors. Count a neighbor in \(Z_0\) by its own fixed label. Count a direct contraction by the W site to which it contracted. Ignore all other neighbors, including extra fixed members of \(Z_1\) and the nonfixed parts of the bounded-use contractions. For a test with middle \(z\in Z_1\), require it to be kept fixed. For a nonfixed first-layer role at u or v, require the direct outcome and its designated W neighbor. If the site belongs to \(Z_1\), require its first coin to make it nonfixed as well. A site of \(Z_0\) needs no contraction.

Now for a tested z with the bounded-contact hypothesis outside \(Z_0\cup Z_1\) the list of direct W labels and fixed \(Z_0\) neighbors has at most \(B'+2\) entries. Select one uniformly using fresh independent randomness if the list is nonempty and contract to it, via a neighbor giving that label. Require z in the second stage. With both u,v successfully available in their direct roles when nonfixed, the list contains the label reached through u. For a particular test the probability of selecting that label is at least \(1/(B'+2)\). The choices at the second-stage sites are conditionally independent given all direct choices. The index of the label reached through u may depend on the other choices, but the lower probability is uniform. If z is fixed in advance (or by its bit) its incident edges already connect the two required labels.

There is a technical point concerning variable \(Z_1\) labels and the cut. For each candidate cut and terminal division in the same entropy count, reserve every **original site** named by a cut vertex, including a variable name whether or not kept. The number is still \(o(w)\). Select witnesses avoiding all those original sites. If the bounded-use family is included take its priorities and bits after the \(Z_1\) coins, treating kept sites as fixed. At the four-edge tests again require every added path touching any of the nonterminal sites of the test to have its retention bit zero, at bounded cost. For an added-path test ask every one of its nonterminal \(Z_1\) sites to be kept, also a bounded independent demand. This leaves every tested route compatible with the fixed vertex set for the counting proof.

For clarity, in the success probability one may expose the disjoint bounded sets of priority, coin and neighbor-choice variables for the sufficient first-stage events on a fixed positive fraction of the given packing, as in §4. These events have probabilities bounded below by a positive constant. An already successful short or added-path witness cannot be lost at the second stage, which never identifies fixed labels. Each still pending second-stage event has the uniform lower bound above, independently across their different z's conditional on the first stages. Thus the chance that all fail is bounded by \((1-c')^{c''w}\) for fixed positive \(c',c''\) depending only on the path bounds and \(\eta\). The selection of k and D in §2 again makes the entropy smaller. A four-edge test never needs to assign two different labels to a single site. This proves the stated extension.

## 6. Peeling and the residual case

Fix \(0<\delta<1\) and \(\eta>0\). The impossibility of (2) is uniform over all subsets W of size at least \(\delta m\), by taking a sequence of offenders. Start at T and split any current W of size at least \(\delta m\) into the two sets violating (2). Use a maximum disjoint family of crossing paths, adding **all its sites** to Z. Every crossing route in the family under test hits Z by maximality. Continue on both parts, using the original route families and terminal sets in the proof, without subtracting deleted sites until the end. Each time a terminal is in the smaller part, its current part size drops by at least half. Thus
\[
                      |Z|\le (b+1)\eta m(1+\log_2(1/\delta)).
\]
After deleting Z, the parts satisfy (1) and have size below \(\delta m\). Take the small parameters to zero sufficiently slowly, and for §5 one can also let the fixed contact cutoff tend to infinity sufficiently slowly. This proves the simultaneous claim.

In a purported linear well-linked terminal set, grouping the final parts into two sides of order \(\Theta(m)\) forces a linear disjoint linkage even off Z when a fixed proportion of m sites are required to separate those sides. Each linkage path then has a subpath between successive terminal contacts in different parts. Consequently linearly many disjoint terminal returns have at least five edges, or exactly four with a middle outside the prescribed exceptional set and a diverging number of two-step terminal contacts. This does not assert uniform shortness for the paths realizing those contacts in the physical slots. The statement bounds logical rank. It does not charge the total volume of the slots used.

## 7. A stronger consequence for actual ordinary slots

In the opening with the true dyadic and order licenses we may include every four-edge path which, on **at least one** of its two logical halves, has either

* two bare edges, or
* an actual price pair \(d,d+e\), \(e=1\) or 2, at the same tips on those same two slots, with \(d\le J\) for any preassigned fixed J.

The other half can have arbitrary prices. This conclusion keeps the bounded-contact and prescribed-exception options of §5. In particular the permitted switch cutoff J may tend to infinity sufficiently slowly. Every remaining four-edge transition must have **both** halves with unbounded true maxima, and neither can even have a bounded-price switch of this kind.

To prove this, first fix W in the rank test. For a candidate middle z off W count its different W targets reached by an eligible two-edge arm, with intermediate nonterminal u. Put the permanent fixed sites from §§2–5, through \(Z_0\) but before making \(Z_1\), into F. The size of F is \(O(m)\). Regard the u sites in F as already named, so we need a bound only for targets reached via \(u\notin F\). Such a u has at most two W neighbors.

Use an orientation to later sites with at most two outgoing edges. Add to F every u that has an incoming edge from W, at cost at most \(2w\). At every middle ignore the at most two remaining neighbors u reached by an outgoing edge from z. They account for at most four of its W labels. All other relevant u now use both outgoing edges, one to a unique W neighbor and one to z. In particular these interiors are private over all selected arms, except for the possibility that an interior itself serves as a middle somewhere else.

Take the middles z outside F with at least D distinct eligible labels through the surviving incoming arms, D a large fixed number depending on J. Pick one arm per such pair. Separately randomize two colors on the nonterminal sites, keeping the arm if its middle z is red and its interior u blue. A quarter survive on average. The resulting projection on W and the indicated list of middles is simple, with internally private edge supports off its vertices. Each simple projected cycle uses a distinct through occurrence on each visited arm and lifts simply, even though the tips are shared at projected vertices.

Its number of edges is \(O_J(w+\#\text{middles})\). For the two-bare class every edge has price two, so a projected dyadic doubles, and the ordinary order comparison gives linear sparsity. For a fixed pair \((d,d+e)\) one may use the [balanced topological clique theorem](https://arxiv.org/abs/2204.12012) at a fixed clique order \(4J+20\). A sufficiently high average degree in this class would give the subdivision with each clique-edge path having the same number r of projected edges. Let P be the first power of two at least \(d r\max(4,d+1)\). For \(e=1\) choose \(s=\lfloor P/(d r)\rfloor\); for \(e=2\) choose the largest **even** integer at most \(P/(d r)\). In either case \(4\le s<2\max(4,d+1)\), and
\[
                         0\le P-d r s< e d r\le e r s .
\]
The difference is divisible by e. The projected cycle from an s-cycle of the clique permits each of the \(rs\) independent changes e, forcing P. Thus each fixed class is sparse. This argument uses no distinct-tip theorem for the projection, since a simple cycle visits each vertex once.

It follows by averaging the coloring that \(D\cdot\#\text{middles}\le C_J(w+\#\text{middles})\). Choose \(D>2C_J\) and include all those middles in the permanent fixed set. Here one must keep track of intermediates newly made fixed. The site charges are linear, and every unpromoted z still has at most \(D+4\) distinct eligible W labels via the **remaining** nonfixed neighbors. Removal of some possible intermediate vertices cannot increase that count. Now form \(Z_1\) from the final fixed set as in §5.

In the second stage of §5 use one more independent coin to choose between its original list and the eligible list, keeping in the latter only direct W labels obtained by a qualifying arm, together with the fixed-neighbor labels. When u is fixed the witness can use that fixed label whether or not the arm qualification is inspected. For a middle outside \(Z_1\) this second list has at most \(D+6\) entries. In the success test choose the label reached on a qualifying half and keep the other endpoint choice on the unrestricted half. The conditional success bound remains a positive constant. This proves the extension.

The list cutoffs in this argument charge only distinct two-step terminal contacts of one center, so it is unaffected by high logical degrees or by multiple ways to reach one label.

## 8. Forcing a superlinear number of private four-step returns

In §5 one may also include **every** four-edge terminal path with at least one of its two other interior sites in R. Indeed if u is in R then u is a permanent fixed label. In the second-stage list use a further independent outcome choosing just among permanent fixed neighbors, at most two when the middle is neither permanent nor in \(Z_1\). The same holds for v. For a middle in \(Z_1\) ask it to be kept. Thus the uniform lower success probability still holds, even when the middle has arbitrarily many W neighbors through two-step approaches.

Here is a consequence stated as a dichotomy. Let W be any \(\Theta(m)\) terminal set for which **all** splits have disjoint-path rank at least a fixed positive fraction of the smaller side, using only proper terminal paths of at most four steps. The rank hypothesis can also be taken on the full terminal set T, with W chosen by the peeling rule if the bounded-size-part conclusion fails for these paths. Suppose all hypotheses on minors and genuine slots above. Then for every pair of fixed integers d and J, there exist d lists each containing at least \(c m\) mutually vertex-disjoint four-edge paths, for fixed \(c>0\) independent of d and J. The different lists can reuse terminals but their **interiors are all mutually disjoint**. Every path has both halves nonbare, and neither half on its own slots has a unit or two-unit price pair of lower price at most J. Each middle has more than J distinct two-step terminal options.

For the proof put all internal vertices used earlier in R, at most \(3dm\) sites. Use all the preceding tests including (1) with the cutoffs J. Group the terminal parts after deletion into two sides each with at least \(|W|/4\) of W, assigning omitted W sites arbitrarily and discarding crossing paths meeting the deletion. This still leaves a linear number of disjoint paths by the rank assumption. They have all the indicated features, so take the next list. The cut estimates apply uniformly for the fixed d and J even if R was selected adaptively. A slow diagonal choice permits \(d,J\to\infty\). Thus any escape through four steps alone forces superlinearly many actual open supports, with unbounded switch prices, for the same linearly many terminals. The selected paths need not have common ends or have a common price. A superlinear count does not itself contradict the order bound on the original ambient physical graph.

[Local checks](check_three_edge_terminal_cuts.py) and [output](check_three_edge_terminal_cuts.txt) cover the contraction roles, orientation charges and balanced-clique arithmetic. They are finite controls only.

## 9. All four-step returns on the optimal mixed rim

There is a stronger consequence when T is the vertex set of the **optimal mixed-score rim** of [the ladder argument](mixed_score_ladders.md) in the stated qualified ordinary opening, so that \(m=\Theta(M)\). In that case (1) holds for **all terminal paths of at most four logical steps**, irrespective of prices or contact multiplicities.

First, the lists in §8 can use distinct unordered terminal pairs over their entire union. When constructing the next list, put into R all the previous interiors, as before. In addition include all previous paths as a bounded-use family in §4. They have no shared interior points. If the next crossing path has the same unordered ends as one of them, its earlier representative must meet the cut Z. Since the new path avoids Z, this hit occurs in the earlier open interior. There are only \(o(m)\) such representatives by privacy. The new list is a matching, so at most that many paths need to be discarded. The linear count with fixed positive density still holds, independently of any fixed d and J.

Suppose now that some W satisfies the rank assumption of §8. Take \(d,J\to\infty\) sufficiently slowly, and trim all lists to the same size \(\lfloor c m\rfloor\) with fixed \(c>0\). Their projected graph on T is simple with \(d\lfloor c m\rfloor\) edges. All but \(O(m\sqrt d)\) edges have both ends of degree at least \(\sqrt d\). Hence some one list has \(\Omega(m)\) such edges. Keep this list as a matching of candidate ears and fix one end x at each. Each x has at least \(\sqrt d-1\) **different other** targets by paths in the other lists.

Choose a random subset Y of T at probability \(d^{-1/4}\). With probability tending to one a given x is outside Y and has an other-list target in Y. Therefore there is a choice with \(|Y|=o(m)\) retaining \(\Omega(m)\) of the x sites. For example use Markov on the sum of the number of failures and \(|Y|\). At each retained x use one of those other paths as an arm to its chosen target. These arms have four logical edges, are private off Y including their different starts, and have open interiors off T. No other terminal is visited. The candidate matching has one tip **at** each of these starts. Each candidate has a nonbare slot and price above J up to reducing the threshold by two. Indeed an ordinary nonbare slot has a unit change, so on either of its two-edge halves fixing all other choices gives a change at cost at most the sum of the maxima. Take the slowly increasing J below \(M^{.95}\).

Apply [the marked ladder forest](marked_ladder_forest.md#1-statement) with radius four and price cutoff \(J-2\). The count of these matching ears is
\[
                       O(|Y|+M(J-2)^{-1/100})=o(m),
\]
impossible. This rules out (2) for every fixed linear W and fixed rank constant even for the full family of at most four steps. The peeling in §6 proves the claim.

Thus if the optimal rim has no sublinear balancing separator in the ambient logical graph, **after this cut** it requires a linear number of disjoint proper returns having at least five actual logical steps. This last statement follows from vertex Menger on two unions of the small rim parts with orders, say, between \(0.4m\) and \(0.6m\). A small separator between them, together with the earlier cut, would already balance the rim. Trim the surviving paths to successive rim visits in different parts.
