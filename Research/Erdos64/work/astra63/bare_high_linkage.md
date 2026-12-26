# Finding many distinct high-degree sites reachable simultaneously from the packing

Use the full growing embedded setup and previous comparison and computational inputs of [bare localization](bare_localization.md). In particular \(X\subseteq H\), H is 3-connected, X dyadic-free of order at most the one-defect minimum N, A a maximum packing of \(m\to\infty\) sites on at most \(h=o(m)\) paths, C a set of \(o(m)\) sites including all losses from H. Put \(T=A-C\) and let G be the original return core of \(X-C\) on T.

**Theorem.** Pass to a subsequence on which the following ratios have limits at every fixed integer k:
\[
          r_k=\lim \frac{\lambda_G(T,\{v:\deg_G(v)>k\})}{m}.
\]
Here linkage counts vertex-disjoint paths, including all endpoints, allowing trivial paths. Then
\[
                               \lim_{k\to\infty}r_k>0.          \tag{1}
\]
Thus there are \(\Omega(m)\) distinct sites of uniformly diverging degree **in the bare core itself**, with simultaneous private links from distinct packing sites. Paths can be trimmed to their last T sites. This holds for any initial sparse cut C as above. A system of large W's all with high-degree labels on A does not by itself certify these high degrees in the return core.

This is a written implication under the cited inputs. No effective cutoff for an arbitrary finite graph is being claimed.

## A rank cut for two separated serial pieces

Here and below the cut theorems may be applied afresh at any sparse enlargement of the initial cut. Call the resulting core \(G_1\), with packing sites \(T_1\). Use the following two tests in \(G_1-T_1\). They have a common positive integer threshold r. In the tests f is a nondecreasing integer function tending to infinity sufficiently slowly, taken common to the finitely many uses.

* Use [the nested patch test](one_exit_frontier.md#a-sparse-cut-without-the-two-exit-price-restrictions). Namely take a 2-connected patch J with menus of gcd one or two at all pairs, in an envelope of circumference at least \(|J|\). Require three disjoint inner 2-connected patches of circumference at least r, also with the all-pairs property. Require all menu diameters to be at most f of the smallest of these three circumferences, with constant rescalings of the argument reduced if needed.
* Take a finite bare terminal network with **all** its nonterminal \(G_1\) incidences present. It is the union of simple paths between its poles, and it is a series composition of two such networks meeting at one internal vertex. Require the open interior connected, touching both poles. Write s for the smaller of the two segment maxima. Require \(s\ge r\), and in each segment a translated menu of difference gcd one or two of diameter at most \(f(s)\). All sites including the two poles are outside \(T_1\).

For \(r\to\infty\), one can delete \(o(m)\) more sites so that the new return core contains no such tests of the **original \(G_1\)** in their entirety. For the first test use [carrier rank](carrier_rank.md) followed by [the second rank cut](one_exit_frontier.md#a-sparse-cut-without-the-two-exit-price-restrictions). The envelope size and the three disjoint inner patches are exactly the transfer conditions there.

Here is the second test in detail. Take a maximal number of tested pairs of distinct poles jointly linked to \(T_1\), all poles disjoint. The linkage misses every selected open interior. Indeed leaving one would require a pole already occupied by a separate path. No pole of another selection can lie inside either, since it would have to leave by an occupied pole. Thus the open interiors are disjoint: in case of intersection, a path from a shared site to a pole inside its own network would have to hit another pair's pole first, contrary to these observations. More explicitly a shared component cannot reach any of its own poles while avoiding the other pair, but in its own network such a route exists. This reasoning uses the exit condition at **all** nonpoles.

The [two-exit count](two_exits_full.md#statement) works for this selection. Its proof uses maximal slots only for these disjointness properties and to obtain the third contact. Every open interior enlarged by all the hanging components at its sites has an actual contact to the sparse cut by host connectivity. All its bare sites are on a traversal. Any off-packing contact is reachable by a path from a pole tip with diverging maximum and a translated menu: enter through the *opposite* serial segment, traverse that segment completely and follow a fixed portion of a passage through the site in the other segment. At the common joint use just one whole segment. Continue to the label through the contact. All these paths have private supports off their final labels. This supplies exactly [the off-packing test](thin_traversals.md#1-keeping-a-whole-hanging-component). The whole traversal also has a menu and diverging maximum. The interior connection for a third approach uses just the connected open interior and the through paths. The later hanging descent and the nearly neutral comparison keep an actual hanging component at an internal site, so no exterior beyond the two poles and the cut is used. Thus the selection costs \(o(m)\). These arguments apply first at a fixed menu width, then for a single slow f by successive thresholds. The proof of the off-packing test uses the diverging segment maximum even if the passage chosen at the other end is short.

Apply [the simultaneous separator lemma](r2.md#the-return-core-and-a-separator-lemma) with rank increase at most one. Indeed augmentation by both starts of another disjoint pair would contradict maximality. Include all chosen poles in the separator. A surviving tested network would have had both its poles in the new core, whence they are jointly linkable to two distinct surviving packing sites there. This contradicts the separator. Further sparse deletions can only shrink the return core. The union of the two test cuts works even if their proofs chose different linkages.

### Fixing f before choosing the threshold sequence

For clarity, at width L fixed let \(e_L(i,s)\) be the minimum additional deletion **as a fraction of the packing order** removing both test types from the recomputed core at index i. Here use the width bound L on the whole test and lower bound s on its smallest required scale. Test in the original \(G_1\) throughout. For every sequence \(s_i\to\infty\) we have \(e_L(i,s_i)\to0\). In the nested test this is first a carrier deletion at fixed width, then the second cut on that particular sparse enlargement still at fixed width. The serial test has just one selection. No uniform rate for a second cut over all first cuts is being presumed.

Consequently for each L there are thresholds \(c_L,i_L\) such that \(e_L(i,s)\le2^{-L}\) whenever \(i\ge i_L\) and \(s\ge c_L\). Otherwise a contrary subsequence violates the preceding fixed-width assertion. Increase \(c_L\) beyond all graph orders at earlier indices, so this works for every i, and make the thresholds strictly increasing. Set \(f(t)=\max\{L:c_L\le t\}\), using one below the first threshold. For a diverging \(r_i\) group tests by L equal to f of their smallest scale, absorbing any fixed rescaling into the thresholds. For each occupied group use a separate deletion for fixed width L at threshold \(\max(c_L,r_i)\). Their union costs at most \(\sum_{L\ge f(r_i)}2^{-L}=o(1)\) in relative units. Only finitely many groups occur at each index and further deletions cannot restore a lost test. Thus f is fixed for the \(G_1\) sequence before the choice of \(r_i\), including in the two-stage use.

## Uniform supply in bounded degree

In \(G_1\) first make the sparse cut for the [one-ended](bare_one_end.md) and [two-ended](bare_two_ends.md) laws. Write \(U_1\) for the surviving region, with its tests still referring to \(G_1\). Fix a degree bound \(\Delta\), and any sequence \(B_i\to\infty\). Consider **all** subgraphs J of \(U_1-T_1\) with
\[
        |J|\ge B_i,\qquad \Delta(J)\le\Delta,\qquad
        \#\{\text{sites losing any }G_1\text{ incidence}\}
                       \le |J|/B_i .                            \tag{2}
\]
For some \(r_i\to\infty\) as slowly as needed, every such J contains one of the two tests at threshold \(r_i\).

Indeed if this fails even for a fixed threshold r along a subsequence, take one failing J per index. The [bare expansion and fragmentation proof](bare_expansion.md) supplies the uniform-site law with at most two ends. Every fixed-radius ball misses the loss sites with probability tending to one by bounded degree. For a one-ended law or a 2-connected two-ended one, take the nested patches and then their envelope. The menu width is fixed on a positive occurrence event while the inner circumference and the envelope can be as large as needed. Thus the prescribed slow f causes no difficulty even at this fixed r. In the cutvertex case take a sufficiently long finite interval of the cutvertices between two distant cuts on the two-ended graph. Choose two disjoint occurrences of its bounded terminal-menu subchains well apart, and a middle joint between them. Allow both segment maxima to exceed r and to be large enough for f to accept the two fixed menu widths. All other incidences in the interval away from the end cutvertices are present, and any two choices in series can be combined. Every site of its open interior reaches the middle joint without passing a pole by the terminal chain property. In either case a bounded ball witnesses the test with positive probability, by countable exhaustion. The required full stars transfer to \(G_1\). This contradicts the choice of J. Diagonalize over fixed r to get \(r_i\). In particular this choice is made **before** the rank cut for these tests, uniformly for all candidate subgraphs.

## A bounded-degree side and the large separator vertices

Suppose instead of (1) that \(r_k\to0\). By [bare localization](bare_localization.md) there are a fixed \(\alpha>0\) and \(\zeta_i\to\infty\) on a subsequence such that any bare set R satisfying
\[
                       |T-R|+|\partial_G R|\le\alpha m
\]
has order at least \(\zeta_i m\). Fix \(\Delta\ge3\) sufficiently large that a minimum separator S of T from the vertices of G of degree above \(\Delta\) has size at most \(\alpha m/8\) eventually. Let V be the union of components of \(G-S\) meeting \(T-S\). Each site in V has degree at most \(\Delta\) in G, including its edges back to S.

**S itself is jointly linked to T.** Take a maximum family of disjoint paths between the sets separated, using Menger with terminal deletions allowed. Each path hits S, and their number is \(|S|\), so each has exactly one such site and they exhaust S. Truncate there. Thus with \(L_i=\lceil\sqrt{\zeta_i}\rceil\),
\[
      Y=\{s\in S:\deg_G(s)>L_i\},\qquad |Y|=o(m),\qquad
      e_G(S-Y,V)\le L_i |S|=o(\zeta_i m).                       \tag{3}
\]
For the middle assertion bound by the linkage counts for every fixed k once \(L_i\ge k\), then take \(r_k\to0\). This uses the order of the limits in (1). There is no assumed rate on either tail.

Put \(C_1=C\cup Y\) and take \(G_1,T_1\) as above. We have \(G_1\subseteq G-Y\). Use (2) with \(B_i=\zeta_i^{1/4}\). Make the two sparse cuts for the bounded tests and the rank tests, at the already chosen \(r_i\) for (2). Keep their union Q inside \(G_1\). If a rank cut was in a larger graph, its intersection with \(G_1\) suffices for tests on the new return core, since all the new terminal paths are old ones. Put \(C_2=C_1\cup Q\) and write \(G_2,T_2\) for its core and surviving terminals. Then \(G_2\subseteq U_1\), and it contains no complete test above at the chosen threshold.

Consider the graph J induced on
\[
                             (G_2\cap V)-A.
\]
It has maximum degree at most \(\Delta\) and at most \(O_\Delta((1+L_i)m)\) sites losing a \(G_1\) incidence. Here is the boundary accounting.

* Losses directly to A cost \(O_\Delta(m)\) when the other endpoint is in V. Every edge of G from V to outside V reaches S, and a \(G_1\) edge cannot go to Y, so (3) pays for all such losses. Edges to Q inside V cost at most \(\Delta |Q|\).
* A lost edge from J to a remaining \(G_1-Q\) component outside \(G_2\) goes to a part with a unique joint in \(G_2\). The smaller core is also the return core of \(G_1-Q\) since any new return was an old one. Such a part has an edge to Q, or some old return visiting its sites would have to leave twice through the joint. Indeed it contains no surviving old packing site. If it leaves V, charge one edge from V to \(S-Y\), including the initial edge if necessary. Otherwise charge an edge to Q inside V or to \(S-Y\) as before. The parts are disjoint and each accounts for just one joint. This proves the bound even for high-degree joint attachments.

As soon as \(|J|\ge c\zeta_i m\) for any fixed positive c, both inequalities in (2) follow for large i. This contradicts the exclusion of the two rank tests. We finish by proving the needed lower bound.

## Recovering volume after both sparse cuts

In \(G_2\) consider the joints having a component of \((X-C_2)-G_2\) that violates the [arbitrary-access tree conclusion](free_failure_tree.md). These joints have linkage \(o(m)\) to \(T_2\), since otherwise choose one violating component per linked joint. The approaches can be trimmed, stay in \(G_2\), and miss the hanging components. Thus choose \(P\subseteq G_2\) of size \(o(m)\) meeting all those links.

Let R be the union of components of \(G-(S\cup Q\cup P)\) meeting the remaining T. It is contained in V. The sum of its missed T sites and its outside G boundary is at most \(2(|S|+|Q|+|P|)\le\alpha m\). Thus \(|R|\ge\zeta_i m\). This lower bound concerns the **old** graph, before recomputing either core.

Every site of \(R-G_2\) belongs to an actual component hanging from a joint in \(R\cap G_2\) at the cut \(C_2\). Indeed a path from a surviving start of R in R avoids \(C_2\) and P. Up to its last visit to \(G_2\) it stays wholly in \(G_2\), by the one-attachment property. Thus that joint is reachable there from \(T_2\) even avoiding P. Consequently each such component either has a successful fold or has only the initial tree of failed bridges of depth at most ten before its actual successful pieces. Use the whole physical tree, including all its children.

We prove
\[
          |R|\le C_\Delta\big(|G_2\cap V|+e_G(V,S-Y)\big).       \tag{4}
\]
For clarity we need only count sites reachable in R and can ignore a branch as soon as it would need to leave R. An old bare site in a hanging component can be reached from its joint by the suffix of a simple path in R. This suffix uses only bare vertices and follows the actual failed bridges until entering a successful component if necessary. In particular no traversal of a previous private hanging body is needed. Each joint in R thus accounts for at most \(\sum_{j=1}^{10}\Delta^j\) additional bare bridge sites of R. From each such site or original joint there are at most \(\Delta\) successful children entered along a bare edge of R, since their open interiors are disjoint. Include a successful whole component as a child in this count. Across these joints all the open successful children being counted are disjoint.

Let B be one such open successful child, with joint x in R, and take the induced physical graph on \(B\cap V\). It has degree at most \(\Delta\). Its number of sites missing any H incidence is at most
\[
                       \Delta+2+e_G(B\cap V,S-Y).
\]
Here edges back to x cost at most \(\Delta\) sites. A G edge to outside V goes to S. If it goes to Y, it is already among the child's two actual label edges to \(C_2\). Inside V any other G exit from B goes to \(C_2\), also included in those two. Finally an H edge from an old bare site to outside G is either to C or into one of its old private components at the cut C. Indeed the old bare site loses no incidence from H since it is off C. In the latter case that entire old private component belongs to B. It misses Y and Q, both sets of old bare sites, and cannot contain the bare joint x. Its sole bare attachment is already in B. It has an edge to C by host connectivity. Distinct old sites requiring this charge use distinct old components, so the **same two label edges** pay for all these exclusions together, counting at most one loss per site.

By [the bounded-degree linear bound](many_hubs.md) with no hubs, applied to this graph with its lost sites marked, its order is at most \(O_\Delta(1+e_G(B\cap V,S-Y))\). The three-neighbor test for any nonempty set avoiding the marks follows from its complete H stars, with many sites surviving outside the graph since B misses A. One can also apply [linear loss](linear_loss.md) directly. Summing over the disjoint successful children and adding the bounded trees proves (4). In particular nothing here requires a bound on the full size of a successful component.

Equations (3) and (4) imply \(|G_2\cap V|\gtrsim_\Delta\zeta_i m\). Deleting the packing sites costs just m, so \(|J|\gtrsim_\Delta\zeta_i m\). This completes the contradiction, proving (1).

## Interpretation

There can be no sequence satisfying these assumptions in which the linkage tails of the bare degrees tend to zero. The conclusion concerns distinct reachable sites of high **bare degree**, not merely incidence multiplicity at a small number of labels. For example the conclusion excludes every fixed bound on the bare degree even if the host and the attached bodies have unrestricted degrees. The proof still uses an optimal packing in the **whole** X. It gives no implication from a tiny relative gap alone, and does not establish that a finite least dyadic-free graph is absent.
