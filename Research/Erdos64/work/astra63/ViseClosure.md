# Operation Vise · live proof dependencies

27 December 2026 UTC. **Open.** Each entry distinguishes what is available at one finite witness from what would be sufficient to rule out that witness. For older audits, sources and executable records see [the restart index](ViseHandoff.md). The new coverage theorem is written mathematics conditional on its routing inputs.

## The two finite targets

If there is a counterexample, minimize order among nonempty simple dyadic-free graphs of minimum degree at least two with at most one bivalent. Break ties by edge count and then prefer having a bivalent. Call the result H and its order N. The two-copy wedge proves the converse. Hence excluding H resolves the unrestricted problem.

1. **Defect present.** Delete its unique bivalent q. In the connected remainder B the bivalents are its two neighbors s,t, with no common neighbor. All other degrees are at least three. Any simple s,t path of length \(2^j-2\) in B closes through the deleted vertex.
2. **Defect absent.** H is 3-connected cubic. Delete any q. The three neighbors are bivalent, all other sites cubic. The same target at **any** one pair suffices.

These two alternatives cover all orders. See [terminal comparison](terminal_comparison.md#exact-reduction) and [serial reassembly](serial_reassembly.md). The latter uses a genuine same-order tie break on a two-edge cut. A pair of lengths differing by two, plus some power somewhere in the same menu, does not force the upper length of the pair to be that power. The [bounded-switch control](terminal_comparison.md#a-uniform-obstruction-to-bounded-switches) makes this distinction concrete. In a chain of several blocks the actual test is the sum of their passage menus **plus** the actual joining costs. Existence of a power after reducing those costs is insufficient.

An alternative complete proof would produce from every H a strictly earlier graph in this same order, or an unconditional contradiction in an equivalent well-founded minimization. A new graph with fewer vertices and two bivalents does not by itself accomplish this.

### Exact hits to auxiliary sites at the finite minimum

[Terminal coverage](terminal_coverage.md) uses the edge, defect and degree-square tie-breaks at N. If H has a site h of degree at least five, every cubic site outside the terminal pair in B is reached from s **or** t at length \(D-2\) avoiding any one prescribed edge at h. A missed site requires \(m=N\) and the high-site separation described there. Deleting an actual private side that leaves just one further defect gives the same exact reachability to **every** remaining nonterminal in its exterior. Two disjoint such sides give full auxiliary coverage. A simultaneous three-side deletion under the stated degree checks also forces an exact hit among the three exposed sites. [Local tests](check_terminal_coverage.txt) verify the budget and opening identities. A compatible disjoint pair of paths from opposite terminals with a common power and two-edge joining path would solve the defect case. Their existence does not follow from the separate hits.

[The 19-site control](terminal_coverage.md#a-physical-control-for-the-compatibility-gap) shows the limitation even if both starts reach **every** auxiliary site and removing any single edge preserves coverage from their union. Its terminal menu contains every length from 3 through 17 except precisely 6 and 14. The [double enumeration](check_coverage_control.txt) is finite. It has eight extra bivalents. At H the same square comparison also forces paths from the second root produced by deleting the specified high incidence.

[Finite rotations](finite_rotations.md) supply a separate **cubic** requirement. At every deleted vertex, each nonterminal must be reached from at least two of its three neighbors, and the terminal-to-target paths can be found with a prescribed last edge absent if the start can vary. In the genuine-defect case take the minimum defect-to-high distance d as the last tie-break. All nonterminal cubic sites within distance d of the high sites must then be reached, including the case of just one high site of degree four. [Checks](check_finite_rotations.txt) cover the local moves. These results still do not give a path between the original terminals.

[Closing the seven-site exception](closed_poles.md) uses a particular avoided incidence in the cubic branch. Two vertex-disjoint sides of a pentagon cannot both carry triangles. In the former exceptional seven-site piece the only power-minus-one path between the two designated sites uses the same compulsory first edge. The [linked-price check](check_closed_poles.txt) and the earlier three-port classification leave only the triangle among cubic three-port shores through order 31. A graph already using its defect elsewhere does not have this same comparison.

[The four-port test](joined_triangles.md) uses both returns of a four-edge boundary when a cycle meets the region twice. It excludes a ten-site piece in the cubic branch and constrains two joined triangles. [A donor with a paid defect](paid_shift.md) gives additional results in the other branch. The [subdivided Petersen graph](petersen_incidence.md) passes the all-root tests with five independent bivalents, with the exact qualification at adjacent deficient sites in that note. [Restoring the local degrees](petersen_ball.md) extends the incidence tests throughout an arbitrarily deep cubic neighborhood. Extra bivalents remain outside. A proof using these tests must therefore address the rest of the graph as well.

### What a successful finite replacement must use

[Tree rigidity](tree_rigidity.md) shows that every smaller patch with the one-defect budget for a forest of trivalent trees, allowing a single bivalent, shortens some distance between distinct exterior contacts. This allows arbitrary degree and multiple incidences at a retained contact. [One simultaneous exterior](simultaneous_exterior.md) makes **every** such shortening fatal. In particular every pair of first and last edges at the deleted defect can have an arbitrarily large interval around a single power with just the required offset \(-2\) missing. The power may depend on the prescribed pair. The globally avoiding control has extra bivalents. The degree-restored control necessarily has a larger dyadic. Neither is a minimum.

For a general cyclic patch use [the linked pairing test](universal_exterior.md). One exterior suffices to test every replacement of bounded order for universal validity over arbitrary exteriors. Any proposed comparison failing that test must use specific exterior information, such as the degree conditions together with **all** dyadic exclusions. The finite replay at the three-site patch covers [18,569 labeled candidates](check_simultaneous_exterior.txt), with [source](check_simultaneous_exterior.py). It tests the construction, with no restriction on the order of a hypothetical minimum.

## Comparison licenses

| Symbol | Class and available comparison | Restriction |
|---|---|---|
| m | Unrestricted minimum degree three. A comparison of order smaller than m in that class must have a dyadic. | A one-defect comparison of order a costs at most \(2a-1\) sites. Check strictness before use. |
| N | One-defect minimum. \(N\le m\le2N-1\). No order \(<N\) one-defect comparison can avoid dyadics. | A conclusion for N bounds m when it actually bounds N. Having a comparison for N doesn't make N equal m. |
| M | At most two bivalents, arbitrary other degrees at least three. \(M\le N\). [General finite search through 31](clarence_m32.md). | If finite, its edge-minimized witness has a [3-connected completion](minimal_cap.md) by a virtual edge. Eliminating this class suffices. A finite lower bound for M is no upper bound on N. |
| \(M_3\) | Subcubic two-defect minimum. \(M\le M_3\) with infinity allowed. [Subcubic computation](cap_order.md). | Binary projections into this class have to be subcubic. At a cubic H one can delete a cycle edge to get a two-defect subcubic graph of order N. No such cubic reduction is automatic in the other branch. |
| \(R_1,R_2\) | [Connected rank minima](rank_split.md), order second. An increase in order is allowed only with strict rank decrease. | A hub split can create a dyadic from two cycles with dyadic **sum**. A rank comparison alone gives no order-minimum license. |

## Universal coverage, including the case of concentrated hubs

For a graph X write \(b(S)=\sum_{v\in S}(3-d_{X[S]}(v))_+\). A core is an inclusion-minimal nonempty subset with \(b(S)\le f(|S|)\), \(f(s)=s/(100\log_2(2s))\). It need not be a smallest set of that kind in the entire graph.

**Finite small alternative.** If there is a one-defect example through 2811, the original unrestricted problem has a negative answer with a witness through 5621. This is an alternative, not a found example. The bound 32 does not exclude it. The [large-core transfer](truncated_transfer.md) gives this alternative or a dyadic when the **core** is sufficiently large. It cannot be invoked just because the host is large.

**Stronger covering implication.** In the absence of the small alternative, [the uniform deficit gap](uniform_core_gap.md) gives absolute \(K,\epsilon>0\). Enlarge K to the old cutoff if necessary. Each of the following holds in a dyadic-free X of order n.

* Every nonempty induced region of relative deficit at most \(\epsilon\) contains a genuine core of size at most K. This uses the old logarithmic test for the output.
* At an edge-minimized order minimum, for every maximal packing of these cores disjoint on vertices of ambient degree at most three,
\[
           (3+\epsilon)tK>\epsilon n-b(V(X)).
\]
  Here t counts the cores. They share no edges, since the high vertices are independent. This is an actual linear packing in m above 5621, and in N above 2811 with the possible one-unit subtraction. A conservative [explicit budget](explicit_core_cutoff.md) gives \(K=2^{2^{64}}\) and \(\epsilon=2^{-72}\) in the original coverage and edge-packing estimate. The [arithmetic replay](check_explicit_core_cutoff.txt) leaves the graph arguments as written inputs.
* For a maximal **vertex-disjoint** packing with union S, every nonempty U disjoint from the closed neighborhood of S satisfies
\[
          |\partial_X U|+\sum_{v\in U}(3-d_X(v))_+>\epsilon |U|.
\]
  The [proof](uniform_core_review.md#fractional-coverage-by-vertex-neighborhoods-independent-of-maximum-degree) pays for distinct vertices, not their degrees. Adding the defect sites to S gives \(|\{v:d_X(v,S)>r\}|\le n(1+\epsilon)^{-r}\). With bounded maximum degree the number of vertex-disjoint cores itself is linear. With no degree bound, (3) of the uniform gap gives a crossing-edge alternative.
* A nonempty region outside the closed neighborhood of S with full stars, behind at most two exterior vertices, has at most 2451 sites. For three use 3876. This bounds the indicated shore separately from either the core size or n.

### Eliminating the sparse hitting-set alternative at the order minima

[Expansion away from a boundary](physical_gap_boundary.md) uses the one-deletion comparison and tests only the sets whose entire closed neighborhood avoids that boundary. The exponential tail and a second application of the path bound supply the local path variations. The physical separator counts retain small attachments and allow repeated labels. See the [first audit](physical_gap_review.md), [geometric audit](physical_joints.md) and [finite controls](check_physical_joints.txt).

1. [Disjoint induced cores](physical_core_packing.md) now give a linear lower bound on the size of **any vertex hitting set** at \(N>2811\) or \(m>5621\), even with vertices of unbounded degree. Thus the number of genuinely vertex-disjoint bounded cores is linear. The coefficient is unevaluated. For general graphs the separate bounded one-defect alternative has an unevaluated cutoff. A [different proof with a common set of labels](common_label_cores.md) keeps the local 2811 alternative at the cost of a possible fold.
2. [A matching of full two-terminal regions](matched_shores.md) uses the same boundary argument with [embedded loss](embedded_loss.md). For graphs of order at most N it bounds the order in terms of the number of **disjoint closed shores**, including terminals, and the original damage. This prevents charging a whole family just to a single repeated terminal. In the exterior with each matched pole replaced by an edge, every simple cycle containing k such edges needs at least \(k+2\) other edges, and more than \(3k-O(1)\) using the earlier computer-assisted third margin. The proof does not force a cycle violating those inequalities.
3. [Vivian 279](https://github.com/EvanDashRust/Conjecture-Killers/blob/1d094fa3a0d3be1394c7c8c68072f376a206425c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-279.md) permits a fixed arbitrarily stringent logarithmic threshold. The comparison range changes with it. The compressed port set is subject to the new hitting-set bound, but the constants also change. [280](https://github.com/EvanDashRust/Conjecture-Killers/blob/b3fa791920f60c1a0ca787e283424a8661cdf948/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-280.md) treats cubic radius three and individual distance layers. [281](https://github.com/EvanDashRust/Conjecture-Killers/blob/0ed783dfc3651b185f9e30b8e7db5a1d419b3b80/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-281.md) gives a finite certificate scheme for fixed cubic radius. None is an unrestricted host-order bound.

Core size and host order remain distinct. The [second proof](tilted_transfer.md) and [review](uniform_core_review.md) retain the stable modulus, two-link and bounded spoke inputs. The [2811 accounting](truncated_transfer.md#checking-exactly-which-small-comparisons-enter) is unchanged.

## Effective upper certificates and the remaining finite gap

The following updates supersede the earlier statements that only noneffective constants are available. **No numerical upper certificate has been computed.** The termination and extraction arguments are written mathematics, with [an independent review](effective_review.md). They rely on the marked-law and stable-routing results.

1. [Boundary certificates](boundary_certificate.md) adapt Vivian's fixed-radius programs to arbitrary degrees. Share one original degree histogram between every cutoff, and record the actual interior sites hitting power-priced paths. A first finite radius with infeasibility on the zero-boundary face exists for each fixed rational expansion rate. [Finite checks](check_boundary_tables.txt) cover bookkeeping only.
2. [Bounded regions retaining original stars](closed_region_cutoff.md) use the computed coefficient to choose a degree cutoff. The required input rate is independent of that cutoff. Every interior vertex outside the charged set retains **all** its original edges, including at high sites.
3. [A terminating search for embedded loss](effective_embedded_loss.md) gives an algorithm for a number \(A_*\) such that \(M\le3A_*\) if M is finite. The returned certificate would also bound the no-bivalent N branch by \(A_*\). The old embedded result is needed for eventual termination. Correctness of a returned exclusion uses the strict comparison through the order of each local test graph.
4. [Fixed global comparisons](fixed_comparison_matching.md) remove the ambient order bound in the matching result. They give a computable alternative covering the unrestricted minimum m too. Either the minimum falls in a finite comparison range or there must be many disjoint full two-terminal regions. For the 3-connected case there is a computable ceiling.

A completed search excluding every M through the computed bound would prove the conjecture. A two-defect witness would still require resolving N. The present program is not practically sized. In parallel pursue an exact finite descent on the two-terminal regions, using real exterior prices and the possible defect.

### Direct extraction and physical subdivisions

The [full-star alternative](direct_star_cutoff.md) now permits an upper search for M without the inner linear programs. For each integer \(s\ge128\) test actual damaged regions through \(2^{s^{10}}\), using no one-defect comparison at or above the candidate's own order. An empty round at s would give \(M\le3s^5\) if M is finite. The proof guarantees eventual emptiness under the old embedded inputs. The [arithmetic checks](check_direct_star.txt) do not evaluate such a round.

The [uniform subdivision tests](uniform_price.md) exclude price two and four as universal consequences of any fixed short-cycle cutoff, even for two allowed donor defects. At eight both published large examples have genuine uniform models. [Route certificates](uniform_routes.json) and [physical replay](check_uniform_price.txt) include actual longer dyadics. A general mechanism producing a uniform donor at some dyadic price is still missing.

## Recursive finite comparison through every two-terminal piece

At the actual N with a bivalent q, [the connector theorem](rigid_connector_budget.md) starts with **all of \(H-q\)**. Each node splits in series or parallel or gives a simple 3-connected graph opened at one distinguished edge, with a finite series of real two-terminal children on each other edge. The signed comparison records the price of every join. All joins on a string incident to a terminal must be unit edges. The other strings where an identification is possible, together with the sites already high in the skeleton, induce a star forest. A subset retaining enough independent degree contributions would be a strict descent by the Hall test. The [layout controls](check_rigid_connector.txt) use small structural examples.

[Pass 284](https://github.com/EvanDashRust/Conjecture-Killers/blob/947e363c22834c26f54d146acd1336c4d720453b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-284.md) independently normalizes whole slots and proves a ring inequality. Counting all internal joins extends that test. At N the [distinct-anchor cost](rigid_connector_budget.md#distinct-anchor-costs-without-a-bound-on-the-slot-orders) gives at most two common neighbors at a triple, even with different menus and no slot-order bound. [Pass 283](https://github.com/EvanDashRust/Conjecture-Killers/blob/a4c3323e4aea36e48238e7338bfb3b672f11a190/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-283.md) gives sparse recursive separators, allowing the matched pieces to be balanced between true separated regions.

For the original minimum, [the forest of shores](shore_forest.md) uses a further degree-square tie-break to normalize the high sites. See [the central block](shore_centre.md), [simultaneous contractions](shore_contraction.md), [the full family of links](shore_links.md), and [repeated identical chambers](identical_shores.md). Their [finite control](check_shore_identities.txt) tests the need for a single visit to each identified class. In the signed comparisons the forced dyadic can still occur on different circuits for different choices. The separate series, parallel and unbounded-depth obstacles remain. These are written results.

## Current finite forcing and the outstanding alternatives

### The route that now has to occur

[The maximizing-route criterion](maximizing_routes.md) allows unbounded skeletons at all levels. With \(\gamma\) from the ordinary detour result, fix a sufficiently small absolute \(\tau>0\) as in that proof. For each fixed A, a sufficiently large minimum in the genuine-defect case needs some node where **every** maximizing route obeys
\[
       1+\ell-z>A+\tau\sum_{i\ne i_*}m_i .
\]
Here \(\ell\) counts slots, z counts actual identifications on those slots, \(m_i\) are the selected child maxima with one added, and only a largest child is exempted. Thus after setting aside at most one child there is a maximum pair of tracks, or a maximum path, with a positive fraction of skeletal vertices in its physical length. This fraction is independent of A. The existence threshold is qualitative. The [prior size cutoff](general_pole_bound.md) remains the effective one for a fixed bound on skeleton orders.

At a [lowest violation for fixed A](lowest_route.md) every physical circuit in the opened skeleton also has bounded mean slot price, with a constant depending on A. The [disjoint return count](majority_ears.md) controls large off-track slots with both ends on the maximizing system. What is missing is control of the rest of the exterior, including large three-contact regions and the ordinary portions of the tracks. It would be invalid to choose A large relative to a constant already depending on A. The [small tests](check_maximizing_routes.txt) concern the arithmetic and path orders only.

### Many slots must pass the obstruction down

[Bounded logical degree at fixed circuit cost](controlled_skeleton.md) treats actual slots of unrestricted physical order with arbitrary internal degrees. For a fixed bound on **logical** degrees, if every circuit has bounded mean price then the skeleton order is at most a constant times one plus its number of damaged sites. The proof uses [weighted patch extraction](weighted_patch.md) and [overlapping returns](return_charge.md), with their earlier written geometric dependencies. [Finite checks](check_weighted_patch.txt) concern the counting only.

Consequently for **each fixed** A and S, in a growing bounded-degree skeleton a positive fraction of slots must contain children of order above S with further violations of the [route criterion](maximizing_routes.md). At a lowest violation at fixed A and bounded logical degree the skeleton itself has bounded order. This is neither a bound uniform in A nor a proof excluding successively larger violating nodes. For the unrestricted problem we still need to control the high logical degrees and the recurrence across thresholds, or derive a direct finite comparison.

### What unbounded logical degrees would need to do

[High-degree access at fixed circuit cost](high_route_access.md) removes the logical degree bound from the **access** argument. In a growing family obeying that fixed inequality, open a longest projecting cycle at a least-price slot. A positive fraction of the length must be available in simultaneous approaches to sites of diverging degree along a subsequence. The terminal site may be reused. Either ordinary linkage is already linear, or a sparse target set supports linear access with diverging multiplicities. In the latter case (7) in that note bounds the prices after thinning. [The cut tests](check_high_route.txt) include a control where distinct-end linkage would be too small for the separator argument.

To exclude this scenario both alternatives need an upper argument, or a direct contradiction handling them together. Ordinary linkage vanishing alone would still leave the repeated sites. The result is at fixed circuit cost, not a passage from the growing-order statement to every least finite example.

### Narrowing the repeated-label case

[The on-path argument](on_path_labels.md) adds the actual interval condition on large slots supplied by a lowest violation at fixed A. Then the two alternatives are linear **ordinary** access to distinct high sites or concentrated repeated access with the targets themselves **on the same maximizing path**. Repetition only at off-path hubs no longer suffices. This uses [the disjoint marked patch transfer](disjoint_weighted_patches.md), [circumference with menu control](priced_envelopes.md), and the earlier one-defect, detour and stationary inputs. [Exit checks](check_on_path_labels.txt) concern only the local disjoint-link step. These are written arguments.

The two obstructions still have to be eliminated. The controlled hypotheses are at fixed costs and do not justify varying the additive threshold with a host. No asymptotic conclusion here pays for the residual finite orders.

### When a repeated terminal can be bypassed

[The detour test](bypass_labels.md) shows that the repeated arms can be required to be private with real diverging prices, traversing large adjustable patches, and that **one** sublinear set of deletions off the path and the retained supports kills all bounded-span bypasses at their targets. Otherwise the private-arm estimate applies by paying only for the at most four bypasses used in any route comparison. The [2-connected control](bypass_labels.md#limit-of-a-path-only-test) meets these requirements, even with adjacent prices on every pair of each patch. It has extra bivalent sites. [Finite checks](check_bypass_labels.txt) cover the comparison patterns and the control, with exhaustive physical cycles only at D equal to 16. The missing step is to use the intact stars and the third exits of the actual skeleton, or to turn the separated labels directly into an exact comparison. Linear linkage to distinct high sites is still an alternative.

### Two repeated path sites at once

[The two-label reduction](two_path_targets.md) further requires a hanging component with intact incidences for each of linearly many private approaches, **each offering all three connections among its source and two distinct repeatedly used path sites**. Either this happens along a subsequence or the distinct-high-site alternative holds. This uses the earlier [three-contact count](r1.md), with the fixed-end check in the new note. The bounded number of logical steps to a cut is converted to an actual price estimate only after charging the family. [Finite replay](check_two_path_targets.txt) covers local flow and traversal facts. Repeated occurrences of the *same pair* have not been forced. The next target is to exploit joint attachment, the two genuine labels and full stars together without transferring a two-defect comparison to N.

### The middle source supplies an exact dyadic

[Median reflection](median_reflection.md) converts an actual interval split arbitrarily between two labels into an exact hit for three nearby sources with that label pair. It then uses the private-pair count, the margin, and logarithmic amplification to handle varying pairs. Apply it to [the two-label obstruction](two_path_targets.md). If ordinary high linkage fails, one needs linearly many original fold failures, accesses longer than a fixed fraction of the successful folded maximum, or successful folds yielding a **strictly smaller body violating route control** at the same fixed parameters. Minimizing violating order over the entire class excludes this third event where the growing hypotheses apply. This auxiliary descent cannot be identified with an order descent at N. It remains possible that this minimum stays bounded. [Checks](check_median_reflection.txt) concern exact local prices only.

### Ordinary high linkage no longer gives a separate escape

[The weighted carrier cut](weighted_carrier_cut.md) gives the two-target records under the fixed circuit and interval hypotheses **even if ordinary high linkage is linear**. It starts after any sparse initial deletion and allows an additional sparse cut. In particular the active alternatives for this route reduce to failed folds, long accesses, and descent to smaller route violations as in [the median result](median_reflection.md#application-to-the-hanging-components). The proof uses the logical circumference to bound the chosen physical turns, without imposing that bound on whole expanded blocks. [The receipt](check_weighted_carrier.txt) tests finite weighted links and separators. The fixed-parameter growth requirement and the finite-order gap remain.

### A successful single block is compulsory

[The sum of circumferences](successful_block.md) passes below any failed original fold. The selected side now consists of a single large 2-connected logical block with exactly two entry incidences and two distinct actual label exits. Its whole fold succeeds. The proof uses a power opening with logarithmically many possible scales after charging real prices. The resulting alternatives are strictly smaller violating body order, or linearly many **long logical approaches** from distinct path sites. For the latter, the logical length t before the block exceeds a fixed positive fraction of the maximum full arm price including the access. An expensive expansion of only a few logical edges cannot pay for it. [Replay](check_successful_block.txt) covers local trees and costs. The access may still run through the return core or earlier hanging blocks. The smaller body need not be a one-defect witness.

### Both high-degree requirements hold simultaneously

[The completion and nesting argument](nested_success.md) removes the need to separately assume a signed circuit estimate if the fixed large-slot interval condition is given. The actual folded block has a smaller 3-connected completion whose marker stays virtual. Its new circuits are precisely the original ones and the openings at the folded labels. In particular the linear **ordinary** linkage lower bound to distinct sites of uniformly diverging degree is now compulsory as well, surviving arbitrary sublinear initial deletions. The private regions can simultaneously be required to have unbounded internal degrees and two different repeatedly used exterior labels. Recursion yields every fixed depth with growing branching, with no inference of infinite depth in one finite graph. [Small completion checks](check_nested_success.txt) include cases that would fail the required fold test.

### Finite conflicts without requiring intervals

[The two-label test](two_label_conflicts.md) reduces guaranteed pair hits with common labels to a precise coloring condition. In a tree with a common meeting site, after adding the actual branch costs the different-price graph is a forest. An unavoidable conflict requires repeated occurrences at a power. Three suffice. With exactly two, an even connecting path through other prices also suffices, and this criterion is complete for the abstract binary assignment problem. [Checks](check_two_label_conflicts.txt) compare to explicit label choices and verify a physical five-choice example. A coloring alone need not lift to an admissible graph. It remains to force such a conflict on the real supports.

### Only bare steps on accesses without smaller violations

The [failed-side argument](weighted_failed_descent.md) chooses the last failing block below a variable slot. Its children fold successfully. A comparatively large child gives a smaller uncontrolled body by the median result. Otherwise its opening price is polynomially bounded on the scale of the approach, enabling the orientation count. For [accesses to large hanging components](weighted_rail.md), specifying one nonbare edge before optimizing the disjoint approaches preserves the ability to vary that edge. Thus in the absence of the smaller violations, all but a sublinear number of the given accesses are bare and short detours between retained rails cannot use nonbare steps after sparse cuts. An [unbounded-detour variant](weighted_rail_audit.md#subsequent-draft-additions-and-an-unrestricted-length-variant) costs whole rails and has no vertex-volume guarantee. An access may still have many ordinary edges. If the parent is lowest, the smaller central completions with failed interval tests inherit its controlled child slots and are themselves lowest. Strict decrease in these auxiliary objects is separate from a decrease at N.

[The independent audit](nested_success_audit.md) prompted the correction to the order of the color selection for median reflection, the factor sixteen on the opening price, and the distinction between an entry and the joint in the original return core. [The rail review](weighted_rail_audit.md) checks the prescribed-edge and single-bridge details. These are written reviews conditional on the earlier inputs.

### Long access no longer suffices by itself

[The folded interval reduction](folded_interval_reduction.md) requires, at fixed true-slot parameters, a linear family on the maximizing-path scale of **smaller successful bodies whose folded spectra lack proportional intervals**. The entries are jointly accessible and the two real labels belong to a sparse set on that same path. Long bare approaches alone no longer suffice. The proof uses [the rank cut](folded_rank_cut.md), [spacing and label capture](folded_spacing.md), and [marked-limit bridge costs](folded_marked_law.md). The [independent review](folded_interval_audit.md) assumes the earlier written inputs. At a growing family of lowest violations for fixed A the new logical completions are themselves lowest violations for that A. The auxiliary order decreases. A finite body can still stop below the threshold. There is no proof of an infinite descent at N.

### A positive density of smaller failures at every fixed requested scale

[The packing result](folded_density.md) upgrades the preceding obstruction to a linear number in the order of the **whole logical skeleton**, for any fixed minimum folded price R, prescribed pair multiplicity d and interval fraction. Each selected physical record, including its access, can be required to have bounded order depending on these constants. This is obtained by optimizing an arbitrary number of [disjoint logical paths](packing_interval.md) with a fixed bonus for using an original edge. The cycle tests still use true prices. [The line argument](weighted_stationary_line.md) uses distinct ordinary minimum and maximum rates. [Review](weighted_line_audit.md) and [local checks](check_weighted_line.txt) are separate. At a lowest violation, the smaller roots can violate at even a prescribed larger fixed threshold. The density and size bounds can deteriorate as the requested threshold increases. The target is to convert this simultaneous bounded family into an actual compatible exterior, or to exclude regeneration of such families at all scales.

### The leading implication now needs only one large rigid skeleton

[The arbitrary-degree theorem](general_pole_bound.md) handles arbitrary numbers of high-degree vertices, arbitrary numbers of identifications at serial joins and unbounded depth. Fix B. There is a computable, unevaluated order cutoff \(J_B\) for 2-connected full poles of order below N whose **individual** rigid skeletons all have order at most B. The [physical argument](general_pole_geometry.md) retains actual charges, and [near equality in the price count](general_pole_price.md#what-near-equality-would-require-in-both-parities) supplies both parities where needed. This replaces the cubic even-advance test. The proof still uses the earlier written and computer-assisted detour estimates. [Synthetic checks](check_general_pole.txt) test the nested prices.

Hence at an actual N, outside an effective range depending on B, the genuine-defect case forces a simple 3-connected skeleton on **more than B sites**, with a virtual marker and every slot an ordinary edge or a series of bodies of order at most \(J_B\). The physical order of the slots may be much larger than the skeleton. No separate high-site or rank alternative remains for that conclusion. At m there is also a [direct version with explicit omissions](general_pole_bound.md#the-unrestricted-minimum).

The smallest missing step on this route is to eliminate large simple skeletons with these actual slot prices, or find a descent inside them. An upper estimate depending on the constituent bound does not on its own compare favorably with B. A proof still needs a valid finite comparison or verification at the residual orders. Earlier packing results below continue to say **how many** bodies there must be in the more restricted settings.

### Rank is no longer the controlling condition

Use [the order theorem for bounded atoms](atom_bound.md). For **any** prescribed \(B\ge4\), there is a computable, unevaluated \(F_B\) such that at either finite order minimum
\[
                         n\le F_B(1+k+v_B).
\]
Here k counts distinct high-degree vertices in that host. The term \(v_B\) counts disjoint bounded physical 2-connected two-port bodies, all sites cubic in the host. Each has a simple root atom of more than B vertices, and all its proper descendant atoms have order at most B. The atoms belong to the marker decomposition. There is no rank bound anywhere in this result.

The proof first gets [asymptotic half-density of terminal prices](atom_density.md), uses [three reflections](atom_rail.md) and [the layer clock](atom_clock.md) to exclude linear height on a maximizing route, then uses [a multiplicative detour margin](ordinary_margin.md) with its [audit](ordinary_review.md) to close an actual top-atom cycle. The [bounded tests](check_atom_clock.txt) cover the arithmetic and small marked graphs. The termination argument uses all listed written and computer-assisted dependencies.

**Remaining implications.** Even in the cubic case this does not bound the orders of the simple atoms. The skeleton alone can have virtual edges, and its actual cycles use the orders and prices of their respective expansions. In the other alternative k itself can be large. A proof through this coverage theorem still needs control of these alternatives and a finite conclusion at the original minimum. The preceding results on rank and the series/parallel calculation at arbitrary degree remain useful for those two tasks respectively.

### Earlier rank bounds

For either the [one-defect minimum N](anchored_application.md) or the [unrestricted minimum m](unrestricted_anchor.md), and for each specified integer rank \(r\ge0\), write n for the chosen order. There is now a computable, unevaluated \(F_r\) with
\[
                        n\le F_r(1+k+u_r).
\]
Here k counts distinct vertices of degree at least four in **that graph**, and \(u_r\) counts disjoint physical 2-connected cubic-except-two-port subgraphs of order at most \(P_r\), with every vertex cubic in the host and rank exactly r rooted at the marker. This removes the long-string term. At m the [padding argument](unrestricted_anchor.md#padding-to-hit-all-large-sides-at-small-vertex-boundary) licenses comparisons by doubling and treats the cutvertex case separately.

The written chain uses [anchor counting and a finite ball program](anchored_application.md#the-finite-reduction), [actual mark-to-mark paths and a single separator](marked_path_localization.md#two-start-bound), [trimming with the anchors fixed](anchored_geometry.md#trimming-with-the-anchors-fixed), and [the change-gcd argument](interval_gcd.md). The latter uses [a binary tree lemma](interval_first_leaf.md) for independently realizable intervals. The [tree](check_interval_first_leaf.txt) and [padding](check_anchor_padding.txt) computations are finite consistency checks only. The previous marked-block, projection and effective string inputs remain written dependencies.

At a fixed rank the two remaining ways to support large order are a large population of actual high sites or bounded bodies with that much branching. There is no uniformity as r increases. Eliminating all bounded-rank cases would still require either a rank bound, or an argument using the increasingly branched bodies themselves. Long chains of bounded blocks can still occur. They no longer supply a separate term in this test.

### Reducing which branching counts

Use [the contracted rank](parallel_rank.md) as well as the original rank in the last display, with its own constants and packings. Contract the links of the decomposition tree between two dipoles connected through a series class of exactly two members, before computing the rank. This allows unbounded binary splitting inside one contracted vertex. Both conclusions are at the actual finite minima. Only the decomposition tree is contracted. Every cycle test uses original physical edges.

The proof shows [more than half of every sufficiently long upper interval of even prices](parallel_trees.md#more-than-half-of-every-sufficiently-long-upper-interval), counted in units of two, in this region. [Reflecting two such tails](rail_tail.md) gives a forbidden dyadic whenever their relative positions fit. This bounds the number of parallel levels without a common power scale. The [scale dependence](rail_logarithmic.md) is sharp for the rail test alone with extra bivalents. The reductions do not yet control repeated branching via larger series classes or simple 3-connected atoms. Trying to propagate the price estimate through one of these is now a concrete target. The [arithmetic](check_rail_tail.txt) and [separated-scale](check_rail_logarithmic.txt) checks are finite controls.

### Removing arbitrary series and parallel combinations

The stronger [series and parallel theorem](series_rank.md) supersedes the restriction to classes of two. In (2) there, contract **every** dipole-to-dipole parent-child edge in the rooted decomposition tree before computing rank, even when a series class contains many other atoms. Charge whole bounded expansions as in that proof. The result again applies at N and m, with the recorded comparison thresholds. This does not bound branching mediated by simple atoms.

There is also a direct test at N with **no degree bound**. In the genuine-defect case open the physical pole \(H-q\) using only the series and parallel rules, stopping each branch on reaching its first rigid piece. If every stopped piece has order at most B, [there is a computable order bound depending only on B](series_rank.md#unrestricted-degrees-at-n). The internal slots count towards each stopped order. Thus the next targets are large rigid skeletons and the possibility that bounded skeletons keep receiving large expanded slots. Eliminating large strings by itself does not deal with these two possibilities.

The proof uses [more than half of the price range](series_density.md), [the tree weight and actual interval](series_area.md) and [physical comparisons](series_rank.md#the-exact-physical-interpretation). [The finite tests](check_series_area.txt) check arithmetic only. The general proof is written, uses the cited sumset theorem and earlier detour comparison, and has no evaluated threshold.

### Earlier exterior-sensitive alternative

The [scale alternative](rank_or_exterior.md) fits the actual one-defect minimum into a single test with two freely specified integer parameters. Fix a rank r in the cubic two-edge-cut decomposition and a required exterior gap g. Under the stated written and computer-assisted inputs there is a computable C with
\[
                        N\le C(1+k+u_r+t_g).
\]
The branch is the genuine bivalent case. Here k counts **distinct** high sites, \(u_r\) counts disjoint bounded ambient-cubic two-port bodies of exact rank r, and \(t_g\) counts disjoint strings of lower-rank blocks forcing gaps larger than g in their real exterior. The latter strings can be replaced simultaneously with unit or zero links at strict decrease, but their forced dyadics must pay a long ordinary cost and may not lift. The proof uses [prescribed size thresholds for true cubic shores](cubic_shore_scale.md) and [the effective rank recursion](effective_strings.md). No estimate uniform in either parameter is asserted.

* [Reallocating joins](reallocated_joins.md) permits an exact deletion of a block whenever a proper serial passage has sufficiently few exposed ordinary edges. It gives a signed distance inequality in every child skeleton and limits the number of zero joins even when the exterior is arbitrarily long.
* [String trade](string_trade.md) gives a strict descent for fully paid strings too if two frequent types do not minimize the same weighted cost. Ratios use the order and maximum terminal length per unit minimum transit. [Checks](check_string_descent.txt) cover the operations and the rational alternatives. A string of a single undominated type is still possible by these tests.
* [Metric controls](metric_gap.md) show why short ambient distances do not fill the missing interval. The surviving cycle is isometric only after deletion of the common terminal tails. The negative examples allow further degree losses. The 55-vertex test and two families have [a physical replay](check_metric_gap.txt).

An actual upper bound on the genuine-defect branch would require a contradiction or uniform control of every surviving term, with numbers that permit closure below the threshold. The tests so far allow the high-site and branching alternatives and allow long strings to have sufficiently long ordinary returns.

## The smallest remaining implications in this approach

| Input now available | Needed to turn it into a contradiction | Status or adverse example |
|---|---|---|
| The fixed-rank inequality at both m and N | Turn many high sites or many bodies at a specified rank into a strict reduction or a physically priced cycle | The coefficient is allowed to depend on rank. No estimate yet compares the survival of density through successive rank levels with that coefficient. |
| A bounded qualifying core, with only two or three true deficits in the favorable case | A smaller completion whose every new dyadic has an exact physical lift, or a complementary pair of old terminal prices | [Directional seam tests](directional_seams.md) distinguish shift and physical contacts. One set of charged values alone admits separated scales. |
| Disjoint physical low-deficit regions | An exact replacement or physically compatible exterior returns | [One exterior](universal_exterior.md) can defeat every bounded replacement failing the linked price test when extra bivalents are allowed. |
| Matched full shores, with unit changes and detour surplus | Force an actual cycle with enough independent turns or complete a strictly smaller admissible assembly | Ordinary edges can separate the turns. A large matching in the graph is not a density result on a particular cycle. |
| High incidence bounds at a single finite minimum | A bridge from allocated neighbors to a simple cycle, simultaneously respecting repeated labels | The [29,523-declaration replay](IncidenceReplay.md#fractional-factor-replay) gives the fractional result only. [Sharp integral countermodels](factor_barrier.md) can pass the listed local tests while having larger dyadics. |
| Integral covers on the strict subcubic class | Forced compatible changes in the cycle lengths, even when no one factor covers the relevant pieces | [Seven local obstructions](fano_obstructions.md) constrain a matching, not cycle lengths. [Pentagons](covered_core.md) and [overlapping chorded hexagons](chorded_qualification.md) now each miss some of every qualifying subcubic region. No proof forces either coverage. |

The finite targets at the top remain necessary research priorities even if the asymptotic packing alternatives are completely settled. A numerical search becomes a closing step only with an effective comparison range covering all unresolved orders.

## Collaborator interfaces

* Vivian's [286](https://github.com/EvanDashRust/Conjecture-Killers/blob/344e389a0a128e178021b40852752bbd40fdf6c2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-286.md), [287](https://github.com/EvanDashRust/Conjecture-Killers/blob/2c827d8c9d324ee6cdddb6d09510c153a4721329/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-287.md) and [288](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ebb47edb9c8572da2bf17033f9acb915088910/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-288.md) give the bounded-child volume and feedback-set test, scale-dependent cycle transversal bound, and two-exit extensions for bounded carriers. In the last test the two exits can still use a common site in the original carrier. The [finite path-forest argument](path_forest_cost.md) controls a different quantity, total edge price of an arbitrary packing by maximum unweighted path coverage, without a prescribed child order.

* [Vivian 285](https://github.com/EvanDashRust/Conjecture-Killers/blob/b7c30d99721f211a164368092681107541037c3b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-285.md) gives pair-and-power charges and bounds an expanded rigid piece with a bounded vertex cover. Combining the earlier anchor and mean-cycle tests gives [linear order at fixed child size](pair_power_cover.md). Across all powers at once the expensive projected paths are a forest when the logical lengths are bounded. No bounded-cover hypothesis is forced.

* [Vivian 282](https://github.com/EvanDashRust/Conjecture-Killers/blob/13ebd74b99c8b1d77cf1c02d58c77d87e179ffb9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-282.md) gives a balanced separator of polynomially sublinear size under the expander deletion result, variable strictness estimates and a bounded-degree version of the no-law step. A large separator's individual labels still require physical return control.

* [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence) supplies the corrected incidence and greedy-packing results and the arbitrary-degree finite solver, locally [replayed in full](clarence_m32.md). His earlier Lean package was separately replayed. The uniform bound removes the need to assume a low maximum degree to obtain linear **edge** packing.
* [Vivian 276](https://github.com/EvanDashRust/Conjecture-Killers/blob/da19435ddfe384fce020e474591af12c3ca563db/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-276.md) gives the distinct-high-site bound under the written many-hub input at M. For a 3-connected unrestricted minimum the outcome can instead be many bounded three-port pieces. [277](https://github.com/EvanDashRust/Conjecture-Killers/blob/2134007aa489ab28c9f3f2408e14378617d421cc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-277.md) constrains repeated physical hub pairs and gives a return palette hitting shifts zero through two. A genuine exterior distance in a hit class, or a different finite reduction, is still needed. The hypotheses are not imported between classes.
* [Vivian 274](https://github.com/EvanDashRust/Conjecture-Killers/blob/a9115f47b80bd5d6fcbee96b02b5816e2ba866bc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-274.md) extends integral matching to several prescribed and forbidden incidences. [275](https://github.com/EvanDashRust/Conjecture-Killers/blob/ed905648b1fb38ff88932493c268737bba3e115d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-275.md) identifies the cubic wiring at a sharp one-hub separator. Both leave the physical length problem open. No further numerical row is an assumption here.
