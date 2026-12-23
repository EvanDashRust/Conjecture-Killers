# Trimming around a parity maximum

## Setup

Take finite simple dyadic-free graphs G of maximum degree Δ≥3 inside 3-connected hosts H. A lost site is a vertex missing some H incidence. Let P have m edges, m→∞, and be longest among paths between its ends of its own parity. Write A=V(P), z for the number of lost sites and n for the order of the component containing P. Discard other components. Throughout, keeping a subgraph containing P preserves both parity maximality and dyadic exclusion. Fix the degree bound, and use the finite separator lemma in `patch_fans.md` and the light-pair bound in `adjustable_projection.md`.

There are two arguments. With `fan_scales.md`, a **single trim** works for arbitrary z=o(m), or one can conclude the escape condition directly. The proposed iteration also works, using only the simpler two-scale argument for heavy pairs, for z≤m^(1−δ) with any fixed δ>0. I give both since their multiscale counting inputs differ.

## Uniform bounded patches

There are fixed numbers ε>0, n₀ and K≥3 depending only on Δ such that in **each** connected dyadic-free J of maximum degree at most Δ inside a 3-connected host, of order N≥n₀ and with at most εN lost sites, at least half the vertices belong to an induced 2-connected region W of order 3 through K with the following property. For every pair of different boundary sites in J there are simple paths in W of lengths a and a+2. If desired the parities can be required to be the sums of a consistent pair of binary endpoint colors.

Indeed, otherwise use ε=1/j, n₀=j, K=j and take a contrary sequence. The uniform-root argument in `two_rail_runs.md`, as detailed in `patch_fans.md`, applies directly, with all deficient sites marked. It gives a subsequential unimodular one-ended 3-connected limit. This uses the splitting proof with initial damage and the two-ended exclusion, with no need for a line theorem. In that limit `universal_turns.md` gives such a finite W **containing the root** almost surely. In the nonbipartite case take four consecutive lengths and keep two even lengths. For each fixed order bound the event is local, since W is connected and one extra radius tests its boundary. For some fixed bound the event therefore has probability greater than 3/4 in the limit. This contradicts the contrary sequence by local convergence. The same proof gives any fixed proportion strictly below one and any fixed number of steps. No change of K during trimming is required.

## One finite operation

Take an integer distance s≥1. In the current G use as candidates all patches as above with the boundary in G, avoiding losses and at G-distance at least s from A. Choose a maximal disjoint subfamily of q patches admitting three starts each, all 3q starts jointly linkable to distinct A sites. Links are allowed to meet other patches at this stage. For X the starts, use the sets of the finite separator lemma

    R₂ = union of U disjoint from A with |N[U] ∪ X| − |U| ≤ |X|+2.

That proof gives |∂R₂|=O_Δ(z+q), and every unselected candidate disjoint from the selected patches meets N[R₂]. Keep J equal to the component of G−R₂ containing P. Write n',z' for its order and loss count. Then

    z' ≤ z+|∂R₂| ≤ C(z+q),                    (1)
    n' ≤ C (m Δ^s + z + q + 1).               (2)

For (2), if J is too small or has too many lost sites, use n'≤n₀+z'/ε. Otherwise use the preceding half-coverage property. A witnessing W in J avoiding old losses and ∂R₂ has exactly the same boundary in G. Unless it meets a selected patch or the G-neighborhood of radius s of A it would be a new candidate disjoint from N[R₂]. Hence every covered root in J lies within distance K of the union of old losses, ∂R₂, selected patches and that neighborhood of A. The sizes are at most z, C(z+q), Kq and O_Δ(m Δ^s), respectively. This gives (2) with an absolute constant for fixed Δ. In particular there is no requirement to estimate the number of lost sites relative to m in advance when invoking the uniform lemma.

Each original ear lost by this deletion meets the outside boundary ∂R₂. If trimming is repeated, every ear lost at some step meets that step's boundary. For the final subgraph one may instead count only the sites of the final graph missing an original G incidence. Any original P-ear no longer present runs from A to a deleted vertex, so its first deleted incidence has such a surviving endpoint. Disjoint ears give distinct endpoints. For fixed R≥1 this yields

    p_R ≤ z_final + n_final/(2R−1),             (3)

where distances defining p_R are in the original G. The interior of each surviving ear counted by p_R has at least 2R−1 vertices. It suffices for (E) of `escape_paths.md` to obtain z_final≤τm and n_final≤C_τ m for every fixed small τ>0 and all sufficiently large m.

## The estimates on a packing

As in `patch_fans.md`, trim each link at the first A visit and the last visit of its own patch before that point. Remove link conflicts with other patches by retaining an independent subfamily of size at least q/(2K−5). All remaining paths, including tips, are disjoint, and the three link lengths at a patch are individually at least s. For each pair choose its two internal W paths of lengths a and a+2, where a≤K. Adding the links gives two P-ears of prices p and p+2. Their smaller prices satisfy

    p_ij = l_i + l_j + a_ij ≥ 2s,
    p_ij ≤ p_ih + p_hj + K     for distinct i,j,h.

Here l_i are the three link lengths. The three pairs of a single patch are used separately. The patch and its links together are disjoint from the corresponding resources of every other retained patch. In particular all hypotheses on private switches in the two counting arguments hold without a bound on link lengths or any triangle inequality for the individual a_ij.

### Direct argument with the interval overlay

By `fan_scales.md`, uniformly for all large s,

    q ≤ C (1 + m s^(−2/9) log^(14/3)(2s)).     (4)

The constants depend only on Δ via K. For z=o(m) take s a sufficiently large constant depending on τ and then apply (1)–(3). This proves (E). Equivalently a failure of (E) gives ρm disjoint ears reaching r→∞ along a subsequence. Taking s→∞ slowly with Δ^s=o(r), the simultaneous packing theorem of `patch_fans.md` contradicts (4) directly.

**Uniform rate.** In fact, for all sufficiently large R and arbitrary z the argument yields

    p_R ≤ C_Δ [z + m (log R)^(−2/9) (log log R)^(14/3)].       (4a)

Use the colored patches and take s=floor((log R)/(2 log Δ)), so Δ^s≤√R. When q>0, even a single retained tripod gives 2s≤m. Indeed color each link by its length plus its patch endpoint color and P-tip index, modulo two. Two links have the same color, and their shorter ear price therefore has the parity of its P-span. By parity maximality it is at most that span and at least 2s. Consequently the additive 1 in (4) can be absorbed by the other term whenever q>0, and q=0 requires no estimate. Apply (1)–(3), using z/R≤z and m/√R dominated by the displayed rate. No initial loss estimate or minimum-order comparison is used for (4a).

I checked the interval-overlay step of `fan_scales.md` independently. Its important features are these.

* Light records are counted globally at each separate short or long scale, with one choice per member and the middle price controlling the largest up to a fixed factor. Capping the middle scale is valid since any two same-side feet have price at most their span, and there are only a bounded number of cap bins. The parity cut is a single site for all members because any two excessive passages in one triple share a tip and those in different triples cannot have disjoint intervals.
* At fixed fine scale S, orienting the fine heavy graph and fixing the outgoing slot makes Y a function of X. Fixing all three bits before reassigning a long label is essential. The long ears may be reassigned downward with both prices still at least the new scale. In a label (D,U,J), the y fine bin misses J, regardless of whether both short feet are in U. At most one event per X follows by comparing all three pairs separately, since every pair of distinct events uses disjoint resources.
* In comparing labels in increasing D, a later source inside the old trimmed interval forces U_old⊆U_new. If J_old⊆J_new then comparisons to the extremal old sources force the new target between their targets. **The later price alone** exceeds the sum of the two within-bin gaps. Both ends now fit the old label, contradicting minimal reassignment. Equal scales with both containments would give identical labels.
* If the two target bins are disjoint, both miss U_old. Two later sources in the old trimmed interval alternate with either the first or the last two old sources and the two target groups. Each group has opposite tip orders and pays for both its own gaps. One uses the actual four groups of endpoints, so J_old inside U_new is harmless. The four-ear order 1,6,7,4,5,2,3,8 holds in the linear order too, since the four groups are individually separated in intervals and cyclic alternation is preserved on starting with the first linear group.
* For overlay, each surviving old cell lies within a previously processed trimmed interval. It contributes at most one later source. Each step changes at most two partially overlapped cells and introduces only constantly many cells. Fully deleted cells therefore sum to O(number of labels). Previously uncovered source indices are used once. This gives O(m/S) for all heavy events at fixed S, including the discarded extremal events. Hence (4) needs no factor for the number of long scales.

### Alternative estimate without the overlay

Here are details of the iteration input if one prefers to avoid that argument. Put T=min(m,n/m), x=log log T and s=ceil(x⁴) for T above a large threshold. Logs in this section are natural. Then

    q/m ≤ C(s^(−1/8) + (log log T)/s + 1/T)
        ≤ C' x^(−1/2).                        (5)

If T=n/m<m, discard retained patches having some smaller price above T². At most O(n/T²)=O(m/T) can do so, by the disjoint supports of one such ear per patch. If T=m no such volume argument is needed. Use the common cut and discard at most one triple touching it, as in the direct proof.

Use a sequence of powers of two D beginning with the largest power ≤s and going from D to the least power of two at least D^(11/10). Cap at the largest power of two ≤m, inserting that power as the last scale if needed. Each price is assigned to the largest scale not exceeding it. Below the cap a price at scale D is less than 2D^(11/10). At the cap prices may be arbitrarily large. At scale D use aligned bins of D/128 sites on each side of the cut, shortening the final bins as needed. The partitions are nested. Only O(log log T) scales can occur since uncapped prices are at most T² when T<m and all assigned scales are at most m when T=m.

Name the two smallest prices' scales S≤B, and write x₁,y₁ for the cheapest pair's feet, z₁ for the other foot. Record the short pair at S and both long pairs at B. These are between distinct bins. At any noncap B both long prices are O_K(B^(11/10)), using the sum bound above. At least two feet are on the same side of the cut, so the cheapest price is at most m.

Declare heavy pairs **before** partitioning into joint (S,B) groups. Count globally by short scale alone and separately by long scale alone, counting each member once per bin pair. Five distinct members suffice for heaviness because tips are disjoint. Heavy graphs are noncrossing by the two- and four-ear tests of `detour_bins.md`. For a member with any light pair choose just one, keeping one representative per such bin pair with loss factor at most four. At any noncap scale D, the simple-graph estimate in `adjustable_projection.md` bounds their count, for each role, by

    O_K((m/D) D^(77/90) log^(14/3)(2D)) = O_K(m D^(−1/8)).

Indeed 1−77/90=13/90>1/8. The bound on the bin length also holds at the stated upper price bound. At the cap only O(1) light pairs exist. The total below the cap is O_K(m s^(−1/8)) by geometric summation. Counting light short pairs separately for each B would lose a factor log log T that this choice of s cannot absorb.

For the all-heavy count now fix S,B. Apply only the counting part of `scaled_triples.md`. Collapsing the fine heavy graph to B-bins preserves noncrossing after removing loops and duplicates. Together with the heavy long graph it has O(m/B) triangles by bounded degeneracy. Including the coincident collapsed short bins costs O(m/B) further possibilities. For each ordered coarse source pair U,V, the short heavy graph induced on the O(B/S) fine bins in U,V has O(B/S) edges. For each resulting fine pair and coarse third bin there are at most eight members by the reversal comparison on three pairs after fixing their bits. This gives O(m/S) members per joint group. Summing in B then S costs O(m log log T/s). This proves (5). The proof uses the two-scale combinatorics only, with no full-component or loss bound on the adjustable ears.

## Explicit iteration using (5)

Let G_i be the component retained at step i and use corresponding n_i,z_i,T_i,x_i. Put u_i=z_i/m. While x_i≥H for a large constant H and u_i≤1, (1), (2) and (5) yield, with fixed constants A,B,C,

    u_(i+1) ≤ A u_i + B x_i^(−1/2),
    n_(i+1)/m ≤ C exp(C x_i⁴).

If the next step is active then x_(i+1)≤5 log x_i for H large. For the comparisons below it suffices to call a step active just when T_i≥exp(exp H). This avoids taking a double logarithm of a number near one. Choose H so large that 5 log x≤x/2 and A sqrt(5 log x / x)≤1/2 for x≥H, and 2B H^(−1/2)≤min(τ,1).

If z_0≤m^(1−δ) and x_0≥H, then A u_0≤B x_0^(−1/2) eventually, since x_0≤log log m. Inductively, for every executed step,

    u_(i+1) ≤ 2B x_i^(−1/2) ≤ τ.

Indeed at a later active step the previous bound gives A u_i≤B x_i^(−1/2) by the chosen ratio inequality. This also verifies u_i≤1 at every use of the order estimate. Active x_i at least halve, so termination is finite. For m>exp(exp H), stopping means n_final/m<exp(exp H), also when the initial graph was already below the cutoff. Now (3) proves (E). This induction works more generally with u_0=O((log log m)^(−a)) for any fixed a>0, decreasing the exponent 1/2 in the induction to min(a,1/2) and increasing B as necessary.

## Exact-power implication

In both arguments, (E) means lim as R→∞ of limsup p_R/m equals zero. It does not assert o(m) for every fixed small R. The exact-power conclusion additionally uses the two fixed-order local comparison hypotheses of `escape_paths.md` on the original sequence. With these assumptions that theorem supplies the stated interpolation and hence a path of length D−r for any positive r=o(m) with m+r even. A private r-edge return then closes a physical dyadic. Neither the separator calculation nor the counting argument implies those local comparisons.

**Integration note.** The final paragraph describes what follows from the earlier version in `escape_paths.md`. The separate [marked detour argument](minor_escape.md) now removes both local comparisons. This review concerns the escape condition itself.
