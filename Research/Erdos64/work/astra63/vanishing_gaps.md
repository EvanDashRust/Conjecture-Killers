# Sublinear gaps between actual terminal prices at arbitrary degree

29 December 2026 UTC. **Written theorem using the physical comparison, interval and detour results cited below.** The result concerns gaps divided by the largest price for the specified terminals. It does not bound gaps uniformly in terms of their lower endpoints. No numerical threshold or proof-assistant certification of this theorem is claimed.

## Theorem

Let N be the [one-defect order minimum](terminal_comparison.md), with infinity allowed. Let G be any connected finite simple dyadic-free graph of order at most N, with two distinct specified terminals. Write
\[
         b_0<b_1<\cdots<b_j=p
\]
for all lengths of **simple paths between these terminals**. Let z count sites of degree below three. For every fixed \(\epsilon>0\), there is a finite absolute \(K_\epsilon\) such that
\[
             \max_{1\le i\le j}(b_i-b_{i-1})
                      \le \epsilon p+K_\epsilon(z+1).           \tag{1}
\]
An empty maximum is zero. If G is 2-connected, (1) still holds on including the extra gap from 0 to \(b_0\).

Thus on a sequence of 2-connected graphs with \(p\to\infty,\ z=o(p)\), **every** number in \([0,p]\) is within \(o(p)\) of an actual price. This holds at arbitrary terminals, even in the presence of unbounded maximum degree or of very large physical interiors at individual contacts. The graph order comparison is essential to the proof.

## Reduction to a positive extremum

Take first the 2-connected class. The initial price is \(o(p)\) by [physical detour divergence](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals). Failure of the inequality for a fixed tolerance, taking successively larger proposed constants, would give \(p\to\infty,\ z=o(p)\) and a positive limiting gap fraction after choosing a subsequence. Let \(\rho>0\) be the supremum of such limiting fractions and choose a sequence attaining it by diagonalization. Write \(a<b\) for its consecutive prices, \(g=b-a\), \(g/p\to\rho\). Take a path P of length b. All statements concern genuine unit-edge prices. In particular the freedom to take a new terminal pair in this supremum is important.

Pass to a subsequence with \(b/g\to B\). The [contact construction](gap_shoulder.md#contacts-and-disjointness) uses only compactness at bounded B to obtain the relation of all limiting shortcuts of price \(o(g)\), in coordinates divided by g. Its tips cover \([0,B]\) by [isolation](gap_isolation.md#3-no-isolated-interval-on-the-original-path). Each span is at least one, because replacing the skipped portion would otherwise save a positive amount less than g. The [crossing and collapse theorem](gap_collapse.md) implies that every contact except a possible pair of global ends is strictly crossed by another one, and all ambient distances on P are uniformly \(o(p)\).

For clarity about the role of extremality, an uncrossed proper contact permits cutting out a connected problem on its interval with \(o(p)\) low sites, a gap at least g and maximum at most \(p-\Omega(p)\). A block carrying the gap would contradict the definition of \(\rho\). For the distance conclusion, [short generators](short_generators.md) imply that the metric quotient traced by P is a tree in its intrinsic metric. The [regular-level argument](gap_tree.md) and the [bilateral variation test](gap_collapse.md#3-a-regular-level-has-only-two-visits) give a level visited exactly twice if the tree is nontrivial. Its single contact is uncrossed. This is the contradiction supplying collapse. It concerns the metric **before** deletion of a high-degree vertex.

## Excluding the extremum

The [finite decomposition](finite_strips.md) partitions the limiting relation into finitely many stars and paired monotone strips with rail lengths below \(1/10\), in normalized units. Star centers are limiting coordinates. They need not correspond to a single repeated vertex in G. For the [end-assignment argument](strip_partition.md) the only further input required is a longitudinal traversal on **isolated closed trims**. Here all contacts on either rail lead to the opposite rail, no interior point has a boundary partner, and contacts strictly inside both rails approach both paired ends. When needed we take the trims with no star incidences at all. They have positive lengths in both coordinates.

We record how the inputs produce this traversal.

1. [An actual crossing](finite_strips.md#the-two-real-templates-on-an-isolated-paired-region) supplies two separate layouts, each omitting one rail. One is a simple cycle, the other a simple terminal path. Collapse supplies a simple short crossing from one paired end to the other. Its switches can hit the same site twice. Merely interchanging the two rails in that crossing would be unsafe.
2. [The ordering argument](corridor_conversion.md#1-ordering-the-switches) turns the short crossing into an ordered list of reference positions, still with actual rungs. Between consecutive switches the increments paid for by the short crossing sum to \(o(p)\). The other increments cover the two rails up to \(o(p)\).
3. [The perturbation theorem](strip_perturbations.md) supplies actual interior rungs in any fixed fractional subband required by the conversion, of prices negligible compared with their respective increments, except for \(o(p)\) total lost length. The full-star isolation there keeps **both** rails when first cutting the exterior. [Sparse access](distant_strip_rank.md) then locates a small cut from sites far from the other rail. This step uses the [guided matching and price tests](guided_activations.md), [same-rail returns](long_same_rail.md), [interior exits](internal_exit_count.md) and [high-price failures at the folds](high_arm_failures.md). The [ambient distance estimate](external_distance.md) closes the argument by summing over disjoint spans with their actual maximal prices. There is no per-arm logarithm of the ambient maximum in the final count.
4. Use [the interference removal and conversion](corridor_conversion.md#3-removing-interference-without-a-scale-ratio-condition) followed by [the end check](strip_perturbations.md#5-conversion-and-orientations). This gives the required simple traversal, even on either prescribed rail, using all but \(o(p)\) of the combined rail length and \(o(p)\) additional edges. The two choices are separate, each at one price. This is sufficient for the local hypothesis of [the partition argument](strip_partition.md).

[Paired parity](paired_strip_parity.md) now gives a nonidentity spanning assignment before its indicated suppressions. [The partition and simultaneous realization](strip_partition.md#simultaneity-and-the-final-price) make it one actual simple terminal path of length strictly between \(b-g\) and b. The finitely many cuts and positive margins are fixed before choosing large instances of the sequence. Small outstanding flat intervals and the other deliberate omissions have total length below g. At least one change saves a fixed positive fraction of g, so \(o(g)\) pricing and arrival errors cannot remove the strict saving. The construction retains disjoint open supports at all joins. This contradicts consecutiveness, ruling out \(\rho>0\).

## Connected graphs and consequences

Apply the 2-connected case on the terminal block chain. Every bivalent in any one block is an original low site or a joint of a hanging part in the full graph relative to that block. Restoring the joint and pruning it if a leaf shows that a hanging part contains an original low site off the joint, by the strict one-defect comparison. Thus at most \(2z+2\) sites need be charged in any one block, allowing its contacts too. Each local maximum is at most p. Traverse the sum of the chain menus by increasing one coordinate at a time through its sorted choices. The largest internal gap in the whole sum cannot exceed the largest block gap. This gives (1) with an enlarged constant, since a bridge has no internal gap. A long compulsory chain can have large minimum, so the extension to the initial gap was stated only for 2-connected G.

For any fixed edge e in a graph of order at most N under the same dyadic and low-site conditions, consider the lengths of cycles **through e**, with largest length c if any. Delete e and use (1) on the component joining its ends. This gives internal gaps \(\le\epsilon c+O_\epsilon(z+1)\). The [short-cycle result](general_signed_distance.md#short-cycles-through-prescribed-edges-even-after-further-deletions) gives the same bound on the gap from zero to the shortest cycle through e, using c itself for the maximum through e. These results are stable under k further edge deletions with \(z+2k\) in place of z, using the surviving maximum through e. No claim of exact hits or of individual parity coverage follows.

For a genuine ordinary body with minimum d and maximum p this proves vanishing normalized mesh, including down to zero, as \(p\to\infty\). In particular no fixed positive proportional gap can be used to isolate two phases on a whole large body. Errors are still on scale p, which can be much larger than d or any one adjacent slot. The proof neither establishes (W) for every ordinary body nor settles a particular finite minimum. It does not prove the unrestricted Erdős–Gyárfás conjecture.

## Status of the checks

The linked proofs are written arguments with earlier analytic and computational dependencies. Separate receipts cover [ordered contacts and layouts](check_finite_strips.txt), [rail conversion](check_corridor_conversion.txt), [guided choices](check_guided_activations.txt), [power failures](check_high_arm_failures.txt), [ambient assemblies](check_external_distance.txt), [perturbation estimates](check_strip_perturbations.txt), [the last-step placement](check_long_same_rail.txt), [ordinary and paired parity options](check_paired_strip_parity.txt), [an alternative aggregation](aggregate_perturbation.md) with [its tests](check_aggregate_perturbation.txt), and [the connecting turns](check_strip_partition.txt). They test finite operations, not all possible graphs or the limit arguments. No new Lean certificate of (1) is asserted.
