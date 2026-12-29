# Pass 426 addendum — Superlogarithmic clean blocks and the simultaneous private layout budget

29 December 2026 UTC. Strengthens the density scale of the all-length contact exclusion and pays the sum of confined longitudinal maxima on the laminar family. This supplies the input for a possible private-strip version of Mabel's local ladder theorem. That final transfer remains unproved here.

## 1. More than fixed inverse-logarithmic sparsity

The proof of Pass 426 has enough slack for the following explicit stronger scale. Write

    R0 = ceil(2^((log2 L)^50)).

Then the same conclusion holds with o(M/R0) distant source positions, rather than only o(M/L^b) for every fixed b.

Here are the parameter substitutions and their costs, not an extrapolation from the fixed-b assertion. If a bank of at least c M/R0 distant contacts survived, retain a constant fraction of spaced sources. In the full resource folds and the same-side maximum charge replace P by P=ceil(R0^10). The O(M/P+L²+h L+p) discards are o(M/R0), by the actual aggregate route trim and the separator |Z|=O(M L^(3/2)/B^5). Thus at most P feet and same-side maximum <=P hold on all retained resources.

Choose the long-menu threshold K=ceil(2^((log2 L)^70)). For large menus, a dyadic class still has Omega(M/(R0 L)) records at scale D>K/2. The one-apex theorem's uniform signed loss F0=ceil(2^((log2 L)^3)) is unchanged. Each orientation obeys max in [D/2,4 P D], gcd 1/2, signed set cardinality >=D/(4 F0): D>>P F0, exactly as in the original proof. Use the widened packet size

    n0 = ceil(F0 P^10 L^10).

This exceeds the requirement O(F0 P² log²(2U)+H/D+1), H<=4D+1, U=4PD, true polynomial price bound. Its log is O((log L)^50), negligible compared with log K. Losing O((p+h+L²)n0) records at breaks and O(M n0/D) at excessive rail bills costs o(M/(R0 L)). The number of remaining packets Omega(M/(R0 L n0)) is much larger than h L, since the separator denominator B^5 has logarithm of order (log L)^1000. This excludes the long-menu bank.

For the cheap arms of signed cost <=2K+1 use the shared-contact block arithmetic with

    P_s = ceil((2K+R0+1)^100),
    U_s = ceil(2^((log2 L)^200)).

The price bill O(M/P_s) and the incomplete-piece loss O((p+h+L²) U_s) are o(M/R0). Within each such block the rail bill is at most U_s P_s, the arm signed cost at most P_s², and the four-position loss O(U_s/P_s+P_s²)=o(U_s). The grouping into five-record switches and O(log P_s) first-collision groups proceeds unchanged. In the parity coordinate criterion the lower-density reciprocal and cheap endpoint prices are fixed powers of P_s times O(log P_s); log U_s dominates (log P_s)^2 since 200>140. Thus its refinement count dominates the required logarithmic density cost. There are Omega(M/(R0 U_s)) disjoint blocks, more than h L because 200<1000. A full-price opening in each successful block would exceed the projection count. These are the precise scaled inequalities of the shared-ladder proof, with the true upper-price cap still global. Thus the cheap bank is impossible too.

No threshold for existing local windows has been changed by hand: this is the same full-fold, long-packet and short-block contradiction with larger, strictly separated parameters.

## 2. A simultaneous budget for private two-track layouts

Use the split-type noncrossing windows obtained after the maximal cap reassembly of Pass 424. Their laminar hulls have first rail visit, then an inner cap arc on the current circuit, then the second rail visit in the reverse longitudinal direction. Subwindows obtained by restricting to consecutive rungs preserve this structure. For each of any selected such windows suppose there are two genuine vertex-disjoint longitudinal paths between the two extreme pairs (one end on each side per path), in *either* pairing. Require the complete replacement supports of different windows disjoint, and that they miss the original rim outside their own two rail intervals. They need not traverse the designated rungs or use the straight pairing.

Then **all these longitudinal layouts can be used on one real simple cycle**. Prove it bottom-up on the laminar hull forest. The unchanged inner cap arc of a leaf hull joins its two inner rail ports. The two substituted tracks, regardless of their pairing, attach the two outer ports to these inner ports bijectively. With that inner cap they give one simple path between the hull's outer ports. For a larger hull first make the identical substitutions on its disjoint child hulls along its inner cap arc. This remains one simple inner cap path; append the larger hull's two longitudinal tracks. Private supports and the disjoint hull portions prevent repeats. Finally the disjoint root hull substitutions preserve the single original cycle. This avoids an erroneous assertion about arbitrary pairing switches in an interlaced family.

Consequently, if N_i is two plus the largest sum of lengths of the two longitudinal paths in **specified pairwise private support graphs** for these selected windows, then

    sum_i (N_i-2) <= M.

Choose both maxima independently and realize them simultaneously by the preceding nesting proof. A global maximum that is allowed to leave its own prescribed support is not charged by this inequality.

## 3. Many genuinely clean blocks at the private scale

Take H=ceil(2^((log2 L)^45)), between the local ladder theorem's minimum scale 2^((log2 L)^40) and R0. Cut the Pass 424 enlarged windows (T approximately B^5 sqrt L rungs) into H-rung blocks, omitting incomplete portions. Initially there are Omega(M/(H L^c)) such blocks for a fixed c, since the total heavy rungs are Omega(M/L^c) and p'H=o(M/L^c). A bad integer position is one admitting a distant access from any rail site at that position. The stronger exclusion in Section 1 shows there are o(M/R0) bad positions. Throw out their whole H blocks and a bounded number of adjacent blocks. Lost rungs O(H o(M/R0)) are o(M/L^c). Thus almost all of this bank remains in blocks with no distant contact at any retained interior position. Omit the blocks hit by actual marker sites or by a component containing a marker. If such a component touches a clean position, all its rim contacts lie within five coordinates there; thus only boundedly many of these H blocks are affected. We retain Omega(M/(H L^c)) blocks.

For each block reserve its two rail portions between the extreme rung tips, all actual off-rim components whose entire rim contact set lies in these portions and which touch their rail sites, and actual extra edges between retained rail sites. These private support graphs are mutually disjoint. At any rail site strictly more than five rung-coordinate units from the block ends, all its original off-rim components and extra edges have their contacts in this same block: otherwise there was an actual distant return. Hence its full original star is retained (away from markers); every included off-rim component retains its full internal stars. Sites near the ends may lose incidences, and must be treated as explicit **end guard** damage. Do not infer a bound on the count of logical sites in a guard just from its coordinate width; their aggregate rail-site count over the disjoint blocks is at most M.

Let N_i be two plus the largest total logical length of the two longitudinal tracks using only this block's reserved graph. The plain rails are one available pair, so N_i>=2H. By Section 2 the sum N_i is at most M+2 times the number of blocks, hence O(M). Accordingly a positive fraction have

    2H <= N_i <= O(H L^c),    r_i=H >= N_i/L^(c+O(1)).

Their end guard total rail-site counts can also be bounded by O(H L^c) by the same averaging, but a polylogarithmic bound for each particular end pair is not asserted.

This provides an actual **private** ladder scale above Mabel's local-ladder threshold with inverse-log density, inside a locally complete support with only end guard losses. The remaining formal step is to extend local_ladder.md to use the maximum over these prescribed private supports, rather than all longitudinal paths of the original graph, while accounting for the end guard incidence losses in its full-star and terminal-fold tests. Its stated global N_i cannot simply be substituted in the sum budget. Until that transfer is justified the contradictory global heavy matching has not been excluded. In particular this is not an absolute ceiling.
