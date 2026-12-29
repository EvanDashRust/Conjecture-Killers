# A computable certificate for a patch in the bare return core

This makes the [bare return-core lemma](bare_return_patch.md) effective, using the joint-histogram method of [the boundary certificate](boundary_certificate.md) and the previously proved terminating algorithm for [embedded loss](effective_embedded_loss.md). The certificate search here has not been run. The purpose is a computable order parameter for the patch step of [the long-ear estimate](all_long_ears.md), with no numerical claim about its practical scale.

## Result

Keep all the actual graph and return-core hypotheses in the bare lemma, including a label set H of h sites containing both marker ends. Let r be the order of the bare induced return core, and let d be the number of its sites of degree below two in that core. Write \(L=\lceil\log_2(2M)\rceil,\ \ell=1000L\). There is a terminating algorithm for integers K,C such that
\[
      r>C(1+d+h\ell^2)
       \quad\Longrightarrow\quad
      \text{a bare all-pairs patch of order at most K occurs}.        \tag{1}
\]
A patch is 2-connected with at least three vertices and has difference gcd one or two between every distinct pair of its sites, computed on its actual edges. Only the occurrence of a subgraph is required. As in the bare lemma the physical comparisons are below the actual one-defect minimum N, with (W) on all strictly smaller ordinary comparisons. The bound on powers used in a projection is \(\ell\), since every simple physical path in the ordinary root has length at most \(4(2^{139} M^{76})^2\). This follows from [absolute prices](absolute_prices.md) and the [path argument](common_label_chambers.md#private-chambers-and-complete-physical-folds).

Use \(A_*\ge1\) returned by the [embedded loss search](effective_embedded_loss.md). A valid certificate of that upper bound also suffices. No coefficient from a limiting marked graph is required.

## Quantitative marks and flags

Write X for the bare core, with \(2|E(X)|\le4r\) by the physical subgraph comparison. Assume \(r>0\). Put \(\xi=(1+d+h\ell^2)/r\). For any cutoff \(D\ge3\), remove the set Y of \(y\) sites with X degree above D, and use \(F=X-Y,\ \theta=y/r\).

We may require \(r\ge4\), the other cases being covered by taking \(C\ge4\). Designate arms and mark exceptions as in [the bare lemma](bare_return_patch.md#arms-and-a-second-deletion). An arm ending in H is a unit or a weak interval \([a,2a+1]\), potentially varying its final label as a function of the price. An arm to Y is a unit. A terminal has exactly one designated arm.

For quantitative bookkeeping the [mixed bound](bare_return_patch.md#a-mixed-projection-estimate) at integer \(B\ge2\) is at most
\[
                           12B(h\ell^2+y).
\]
Indeed low arms cost at most \(8B(h+y)\) using a power at most \(4B\). At most \(2h\ell\) sites of Y have four or more high arms. Their arms together cost at most \(2\ell(h+2h\ell)\), and the rest cost at most \(3y\).

* Give an exception flag E to the original low sites, the failed single-joint arms, sites losing two or more neighbors to Y, and sites with both an H arm and an incidence to Y. Their number is at most
\[
              d+2h\ell+2y+24(h\ell^2+y)\le30r(\xi+\theta).
\]
At every other site with an outside incidence designate the arm, and leave every exceptional site without a terminal designation. All nonexceptional sites have degree at least two in F, and the bivalents among them are terminals. Every site with neither flag E nor a terminal designation has its original full stars.
* For each positive integer k consider simple paths of length at most k in F between different terminals, offering a dyadic of length at least four after appending their arms. A disjoint family has size at most
\[
                 2h\ell+2(k+2)y+12(k+2)(h\ell^2+y).
\]
The three terms count H,H, Y,Y and mixed endings. Repeated endings giving a genuine dyadic are impossible. Flag all sites of a maximal disjoint family by \(Q_k\). The number of sites flagged is at most \(50(k+2)^2 r(\xi+\theta)\). Thus **every** such path contains a \(Q_k\) flag. There is no requirement to use the same family at different k.

By the bare embedded bound on F,
\[
        1-\theta\le A_*\left(\xi+
                 \frac{\#E+\#\text{terminals}}r\right).           \tag{2}
\]
Indeed F is below N and all sites outside the indicated damage retain all incident edges of the actual 3-connected completion. The label set is not restored as a set of dummy vertices in this test.

## A finite rational program

For an integer \(s\ge4\) use common variables \(\xi\in[0,1]\) and nonnegative \(c_0,\ldots,c_s\), subject to
\[
       \sum_{j=0}^s j c_j\le4,\qquad
       0\le\theta_D=1-\sum_{j=0}^D c_j\le4/(D+1)
                               \qquad(3\le D\le s).
\]
Here \(c_j\) counts original X degree j with mass divided by r. For every such D use nonnegative masses on all rooted induced s-balls of simple graphs of maximum degree D, up to marked isomorphism. They are finite in number, using the usual tree bound on a ball. At every site of a type record

* its original degree j in \([0,D]\),
* flags \(E,Q_1,\ldots,Q_s\), and
* a terminal type of none, unit, or weak with low \(a\in[1,s]\) or \(a>s\).

Do not allow terminal status at E sites. For each D impose the following conditions.

1. At each original degree \(j\le D\) the root mass is the same \(c_j\). Thus the mass of the table is \(m_D=1-\theta_D\). Let \(e_D,t_D,q_{D,k}\) be root mass with E, with a terminal, and with \(Q_k\), respectively. Require
\[
        e_D\le30(\xi+\theta_D),\qquad
        q_{D,k}\le50(k+2)^2(\xi+\theta_D),\qquad
        m_D\le A_*(\xi+e_D+t_D).
\]
2. Every site at depth less than s has degree at most its recorded j. Unless flagged E its degree is at least two and every bivalent is a terminal. Each ball avoids dyadics and all patches of order at most s. The latter is a finite computation by testing all subgraphs and all simple through paths.

3. For \(1\le k\le s\), a simple path of length at most k between different terminals must meet \(Q_k\) if both arm menus are specified finitely and their sum with that path contains a dyadic of size at least four. Regardless of the price truncation require the same for every two-edge path between terminals and every single edge between terminals with at least one arm weak.
4. For \(4k\le s\) check every four distinct weak terminals with all four lows at least \(4k\), including the symbol \(a>s\). Use all choices of bare simple paths \(12,34,13,24\) inside the ball, of lengths at most k. If for some integer b the first two lengths are at most b and the last two exceed \(10b\), require that at least one of the four paths meets \(Q_k\).
5. Require the mass-transport equalities for all ordered doubly rooted marked ball types centered at the first site of radius \(a\le\lfloor s/3\rfloor\), allowing every second site within that radius. More explicitly, count occurrences rooted first at the table root, summing over all second sites, and require equality of weighted totals with the counts having the table root as the second site. In the latter direction the first site's whole a-ball is included. This is finite, and includes the coarser transports obtained by forgetting flags or lowering a price truncation.

Rule 3 uses the elementary two-step and single-edge tests in [the bare lemma](bare_return_patch.md#passing-the-finite-tests-to-one-rooted-law). Rule 4 uses [its four-position calculation](bare_return_patch.md#removing-infinite-prices). In the finite graph one of the four paths offers a genuine power even when the endpoint prices were not kept in the table. Thus that path has a flag. Rule 5 is valid by finite double counting. At \(\xi=(1+d+h\ell^2)/r\le1\), all tables are therefore feasible whenever X has no patch of order at most s. Each cutoff is applied directly in X, so there is no accumulating boundary charge.

## Why the zero parameter eventually fails

Suppose there are feasible solutions with \(\xi=0\) for unbounded s. Use the two-limit argument of [the earlier boundary program](boundary_certificate.md#termination-via-two-different-limits), with the following details on prices and masses.

After subselection the \(c_j\) have limits with \(\sum c_j=1\), \(\sum j c_j\le4\). Hold any sufficiently large D fixed and normalize by \(m_D\). At fixed ball radius, fixed price truncation and finite initial flag list, the possible types are finite. Pass to a diagonal subsequence of these marginals for all D. The limiting compatible balls give a random connected marked rooted graph \(F_D\). The weak-arm low may be infinity, meaning the low is above every truncation. Rule 5 gives unimodularity first on ordered cylinder functions and then by distance truncation and monotone classes.

Now let D grow through this family of laws. The expected tail of the degree above b is bounded by \(2\sum_{j>b} j c_j\) once \(m_D\ge1/2\). In particular the degrees are uniformly integrable. An event of small root probability has small probability of occurring at a neighbor, bounded by the expected degree times the event indicator by mass transport. Iterate at each fixed radius. Applying this observation also to the degree tails gives tight ball orders. Another diagonal limit is locally finite, with finite expected degree, and unimodular. For the last assertion restrict the ordered transport at fixed radius first to pairs at which both relevant balls have bounded order, then let that bound grow, as in the cited proof.

Every fixed flag has zero probability in each fixed ball by rule 1, yet the root terminal probability is at least \(1/A_*\) by the same rule. The graph avoids all dyadics and every finite patch. Its minimum degree is at least two and all bivalents are terminals. Rules 3 and 4 persist on every finite test, since a violation uses only a finite truncation.

This is the prohibited rooted law in [the bare return-core argument](bare_return_patch.md#passing-the-finite-tests-to-one-rooted-law). In detail, the two-step and adjacent tests of rule 3 also imply that any adjacent pair of terminals has unit arms. A six-step connection between such paired sites is excluded by the finite unit test. Thus the one-exception block argument excludes finite components and finite sides even before establishing finite arm prices. Every site is on a double ray. Rule 4 excludes infinite-low terminals by the same nearest-target transport, since two pairs at bounded internal distances and arbitrarily large mutual separation occur if any infinite marks occur. Each witness has finite k and violates rule 4.

All surviving arm prices are consequently finite. Conditional on the invariant event of a component with terminals, of positive probability, [the marked apex law](weak_apex_law.md#data-and-conclusions) and [the collar proof](patch_menus.md#a-fixed-list-from-one-ended-graphs) give a finite patch. This contradiction is about the limiting law itself. It does not require extending the laws \(F_D\) into actual larger graph comparisons.

## Returning an integer

Run the programs in increasing s until infeasible at \(\xi=0\). This terminates by the preceding proof. If the program at that s is also infeasible with \(\xi\) free, set \(\delta=1\). Otherwise minimize \(\xi\) in the latter compact rational polytope and use its positive rational minimum \(\delta\). Exact finite enumeration suffices. Return
\[
                           K=s,\qquad C=\max(4,\lceil1/\delta\rceil).
\]
Indeed an actual core violating (1) with no such patch would have \(r\ge4,\ \xi<\delta\le1\), contrary to feasibility at that parameter. Verification of any returned upper certificate requires only the weighted rows and a valid embedded-loss input. The limiting proof establishes termination.

At fixed K in [the long-ear proof](all_long_ears.md#the-second-cut-removing-all-bounded-patches-at-once), use the factor \(C\ell^2\) in (1) with the explicit \(O_K(kD/L^4)\) cut estimate. The residual low-site charge is at most \(2k+2h\). This contradicts (1) for sufficiently large L and removes that step's appeal to an unspecified order of a patch. Other scale constants and upstream dependencies still need their own effective bounds. No search through a putative final circumference cutoff is claimed here.

The [finite control](check_effective_return_patch.py), run with `python -B check_effective_return_patch.py`, exercises the shared histogram, ordered transport counts, hidden weak-price tests and projection budgets. Its [receipt](check_effective_return_patch.txt) is a bookkeeping check and includes no feasibility search.
