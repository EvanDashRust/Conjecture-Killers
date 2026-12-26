# Excluding several residue classes of openings in a bounded bare block

This combines [the bounded entry test](bounded_entry.md), [the subgroup test](neutral_subgroup.md) and the displacement argument of [the arbitrary tree theorem](free_failure_tree.md). All their embedded, privacy and growing-order comparison hypotheses are retained. The argument is a written deduction. Here B is a 2-connected pattern of fixed bounded order in the surviving bare core off the packing. Assume that **every bivalent of B** carries a selected D, W or F of the original core. This holds in particular if these sites were already bivalent in that core. Higher-degree sites may have such choices too.

One can require the following at the same entry u and stem length s as in [the subgroup refinement](neutral_subgroup.md#bounded-bare-patterns), with the same kind of sparse cut. Consider a D,W power opening. Write y for its actual D label and let E be the set of all prices
\[
              s+\ell+1
\]
where \(\ell\) is any simple u,v length in B to **any** selected D base v with label y. Use length zero only at u. If E has more than one price, let \(d=\gcd(E-E)\) and
\[
           g=\gcd(d,2t)\quad(y\in A),\qquad
           g=\gcd(d,4t)\quad(y\notin A),\qquad t\in E.
\]
Then none of the following values of g is possible.

* \(1,2,4\).
* \(q^a\) or \(2q^a\), for an odd prime q and positive a such that 2 generates all units modulo \(q^a\).

For example the excluded g include \(1,2,3,4,5,6,9,10,11,13,18,22,25,26,27,50,54\). The statement does not exclude a singleton E, and (for example) it does not establish an exclusion at \(g=7\) or 8.

## Using a common physical label

Suppose there is a positive linked selection of disjoint violating patterns. Keep clean stems as in [the footprint argument](stretched_branches.md#controlling-the-decorations-after-a-sparse-cut). Take one violation per pattern at the actual entry and stem length. Apply the bounded-pattern fold when the stem is bounded and the projection test at bounded opening powers. The W-tail case and the case y equals either label of the W are excluded exactly as in the bounded entry proof. All these tests concern actual label sites.

The direct spectrum E can include all the stated D sites. Its prices are \(s+O(K)\) for order bound K and it has a positive difference at most K. Its maximum can use a different site from the one in the chosen opening. Approach that longest path from the W base by a B path to the new site, stopped at first hit. This hit is internal since all B sites are off A and C. Thus both side prices are available separately with sum at least the main maximum, including any reference. The opening power bound is still \(Q+K+1\) with Q the maximum of the W's arms. This verifies the only change in [the bounded entry proof](bounded_entry.md#proof). Use the reference thinning over all scales in [the subgroup test](neutral_subgroup.md#choosing-references-across-all-scales). In particular \(g>2\).

## An odd prime in the subgroup test

Suppose g is \(q^a\) or \(2q^a\) as in the claim. The eventual powers modulo g are precisely the residues prime to q, also required to be even when g is even. A difference \(\Delta\) not divisible by q in the u,v prices of **any** D site would give condition (1) of the subgroup test. Of the two possible corrections \(0,2\Delta\), both preserve parity and at least one brings any baseline to a nonzero residue modulo q. Thus at every D site the u,v prices agree modulo q. At F sites the lengths agree exactly by the entry test.

Take a D site \(t_0\ne u\) of the opening label, possible since E is nonsingleton. The innermost node argument of [the residue block proof](residue_block.md#taking-the-innermost-piece) at \(u,t_0\) gives either parallel strands or a subdivided rigid graph opened at a virtual edge ab. Every a,b traversal has one residue modulo q, by substitution.

In the parallel case use the cycle of any two strands, starting at a along the longer one. For odd total length n the two consecutive positions \((n-1)/2,(n+1)/2\) give arc differences one. They are both internal to the longer strand since unequal lengths differ by at least q. For even n use \(n/2-2,n/2-1\), with arc differences four and two. Here \(n\ge6\) by simplicity and square exclusion, and both positions are again open bivalents. The differences in both cases are nonzero modulo every odd prime.

In the rigid case use the expanded peripheral cycle through a avoiding b, as in [the modulo-three proof](residue_block.md#modulo-three). Its two corresponding positions cannot be original skeleton vertices. Otherwise the same continuation to b through the connected complement would contradict the traversal congruence. Thus again we have two adjacent open bivalents with price differences nonzero modulo q from u. Neither can be D or F, so both are W. This violates the adjacency rule. No assumption on the number of W neighbors of a D site was needed for this odd-prime step.

## The case g equal to four

At g equal to four all direct u,v prices agree modulo four by the additional-arm test, even if the original fixed change is much larger than four. We need two further exclusions before applying [the finite residue block lemma](residue_block.md). These are the following configurations anywhere in B.

1. A selected F.
2. A D between two neighboring W bases.

Here are the details of extending [the displaced-start proof](free_failure_tree.md#when-a-different-direct-label-is-needed). Restrict first to a proposed positive family with one specified configuration type. For an F take a terminal leaf of its reduced failed tree as in [the branching test](stretched_branches.md#controlling-the-decorations-after-a-sparse-cut). It has a direct incidence at an actual label d and one W. Its actual terminal fold fails, giving a power opening at d with this W. Indeed the retained leaf in a reduction preserving the deepest path may be chosen at a true leaf of the failed tree, and on a positive linked family the tree rules hold for the whole chosen tree. For the second configuration write d for the direct label. The two W's have unit leads and one gives a power opening to d by the offset-four comparison, since W,W openings are prohibited in the bounded pattern. The spare distances from d are respectively at most two in the first case and three in the second.

**Choose the scale before the counting.** Include the one or two specified W's together with the W of the original opening when taking the largest arm maximum Q in the reduction. Remove duplicate choices of a W. This is a fixed number of individually successful modules, with disjoint open interiors off B and the attached tree, apart from their designated bases. The original opening power is still bounded by \(Q+K+1\). If y is a label of any specified W with maximum Q, apply the ordinary W-tail count at that label by using this arm. Its and its companion's maxima dominate \(\sqrt Q\), hence a constant times the square root of the opening power. Otherwise the short access to the chosen module attaches to the longest direct path at a first internal hit in B. A tree attachment adds at most ten steps. Both the transition test and the high-price test in the entry proof therefore apply with this Q. It would be insufficient to bound the price of the new opening using only the W of the original opening.

On the residual family use the notation P,L of the subgroup test. We have \(Q>P^2L^j\) eventually for every fixed j, and \(\log Q=O(L^3)\). Every specified W has arm maximum greater than P outside a negligible family. Otherwise use its unit pair from the source at cost \(O(P)\) as the additional arm. Condition (1) holds at \(g=4\). Both of its actual labels can be required on A by the private-arm bound. They are distinct from y, since equality would put y on A and constrain every arm to y by the main span \(3P\), again allowing a unit pair. These arguments work with the bounded additional stem to the leaf. As always, one may fix a witness on a proposed positive family before any necessary coloring.

Each such label can be reached from either main tip with maximum \(\gtrsim\sqrt P\). From the source use the fixed stem and a B path. From the opposite tip use its reference if necessary, the original direct edge to y in reverse and a B path from that site. A single alternative at a time suffices. Thus the [subdivided-ladder bound](small_gate.md#counting-labels-of-the-two-neighboring-children) gives \(O(mL^3/\sqrt P)\) distinct specified labels at P. The new opening at d has logarithm \(O(L^3)\) by the choice of Q. Orient at each power after charging the edges with both ends among the specified labels. This gives \(O(L^3)\) multiplicity per d at P, apart from the summable charge \(O(mL^6/\sqrt P)\) and a constant thinning. Separate the surviving specified W labels from d and y globally, and distinguish \(d=y\) from the separate case.

For \(d\ne y\) on A the direct access from the source has price \(s+O(K+10)\), comparable with P, and a route from the new direct site to the longest main arm stopped at first hit gives the same sum test. This is precisely the location input of the displaced-start proof. In the w bin take every third rank after bracketing. For the extra path from d in that case use the nearby cutoff measured from d itself. For \(d\ne y\) off A the access through d from the source remains internally off A. For \(d=y\) the primary reference works. A cheaper occurrence at d of largest maximum at most P supplies a run of **f** consecutive prices from its growing specified module, with f the original bounded change. The [extra-run test](neutral_extra.md) does not require f to be four. Thus exposed records cost \(o(m)\), by exactly the counts in [the exposure proof](free_failure_tree.md#the-exposure-argument-with-displaced-starts).

Group the remainder in triples at d. Their largest main scale R forces each of their three Q's to exceed R. The same range of possible label scales and the same three-spoke or two-neighbor comparison apply. The comparison uses just the short branches at d and the specified W's, with no use of other B incidences. Projection costs \(O(ml^{10}2^{-c_1l^{1/3}/2})\) at R for \(l=\log_2(2R)\) and some \(c_1>0\), as there. The normalized sum tends to zero. This excludes both configurations.

Now every bivalent off u is D or W. Direct sites have at most one W neighbor, no pair of D sites has a simple path of length two or six, and the W adjacency and three-neighbor rules hold. If u has a decoration omit it for this application. Keep a D site \(t_0\ne u\) of label y. Every u,v spectrum at D is congruent modulo four. The finite residue block lemma gives a contradiction. The bound by ten times the u,\(t_0\) maximum in that lemma causes no restriction here since every simple price in B was included.

## Consequence at small differences

If every opening of type D,W can use a nonsingleton direct spectrum E with some positive difference at most six, the claim excludes all such openings. Indeed any possible g divides this difference. In particular if there are no F's, all the selected D and W pieces then admit a common simple dyadic-free fold on B, by the other two opening prohibitions. This last implication requires the stated bivalent coverage and the same entry for the whole pattern. It supplies no folds for individual F's.
