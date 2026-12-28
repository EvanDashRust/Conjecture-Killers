# Pass 357 — Single-pair deficit obstruction and forced odd socket cycles

28 December 2026 UTC. **Written structural reductions under the smaller-singleton and earlier site-deficit inputs; finite interface checks completed.** A sole three-contact exterior need not provide all three proper pair intervals. A single weak interval on a proper pair is already impossible. This also eliminates a real two-deficient-socket class for arbitrarily large cores. On the surviving small interfaces of [Pass 356](Pass-356.md), it excludes 128 more of the 216 records under those explicit hypotheses, leaving 88. Most remaining three-deficient records force an odd physical cycle at a specified bivalent socket. These statements do not close arbitrary central blocks or establish a universal vertex ceiling.

## 1. A single selected pair and the full core deficit

Use the ordinary full body X below the one-defect minimum N, low-path core S, terminals s,t and gap G>=2L, G>=4 from [Pass 348](Pass-348.md) and [Pass 356](Pass-356.md). The core is induced and connected, every vertex and edge belongs to a low terminal path, diameter at most L and circumference at most 2L. All proper paths between distinct contacts of a component through its exterior have length at least G.

For two contacts i,j suppose a proper exterior pair supplies a genuine interval [l,2l+a], a>=1, l>=G. Put d,b for the shortest and longest actual i,j returns in S. Write

    k = (2-deg_S(i))_+ + (2-deg_S(j))_+
          + sum_{v != i,j} (3-deg_S(v))_+ .

The [site-deficit comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/7143ff477ca2239335ee2a6a80c4d7d5451d1d11/Research/Erdos64/work/astra63/site_deficit.md), including its earlier computer-assisted detour inputs, gives

    b >= 2d+1-floor(3k/2).                                      (1)

For every return of length y, all integers in [l+y,2l+a+y] are physical simple cycle lengths. Their band immediately above a power D is the same for all returns. To verify this, transform one simple i,j path into another by repeatedly extending its common prefix with the target. Follow the target from a divergence to its first subsequent meeting with the current path, then replace the intervening arc. The two arcs make a simple cycle of length at most 2L; each has positive length, so the change in length is at most 2L-2. Each translated integer interval has width l+a>=2L+1, hence successive intervals overlap. Since all avoid the dyadics, they lie in the same open band (D,2D). This reasoning also holds for returns in an induced subgraph of S, whenever i,j are still connected there.

From its two endpoint tests, with r=D-l,

    r <= d-1,   b <= 2r-a-1 <= 2d-a-3.

Together with (1) this proves the necessary inequality

    a <= floor(3k/2)-4.                                        (2)

In particular a>=1 is impossible at k<=3. This is a **single-pair** comparison. It requires no resources on other pairs, no fractional contact program, and no simultaneity of several paths.

For a sole exterior component with t contacts, k<=t. Indeed unchosen original terminals s,t have baseline deficit at most one if they are not contacts, since their full degree in X is two. Even a selected terminal has deficit at most one (it can have core degree one). A nonterminal has core degree at least two, and if it is not a contact its degree is at least three. Each unselected contact can therefore contribute at most one additional deficit beyond the two original terminal units, including an unselected original terminal of core degree one. There are t-2 unselected contacts. Thus (2) shows that no one proper pair can supply excess a>=floor(3t/2)-3. For t=3, even excess one is impossible. This is stronger than the equality case left by the two-unit missing-star charge for a single resource.

More generally, (2) applies directly with the measured k, not just the contact-count estimate, to any number of exterior components.

## 2. Ordinary two-deficient exterior after stripping

Reuse the three-socket construction of Pass 356. In the real component with its three contacts, strip each contact of degree one into the component; its inward neighbor is v_i and z_i=1. Otherwise v_i is the contact itself and z_i=0. Let K be the retained graph and D the set of its degree-two sockets. The sockets are distinct and nonadjacent, all other sites have degree at least three, and |D|>=2 by the order comparison.

Suppose |D|=2, at sockets i,j. The connected K is strictly smaller than X: if the core contains more than three vertices, an unlisted site is omitted; otherwise original terminals among the three core contacts must be stripped. It is either a single nonbridge block or a chain of blocks between its two bivalent sites. Indeed every leaf block of its block tree must contain a bivalent away from the attachment. A bridge leaf is impossible by minimum degree two, and a nonbridge leaf otherwise gives a smaller one-defect graph. Hence if there are multiple blocks there are exactly two leaf blocks, each containing one of the two bivalents. There is no unaccounted branch. Every nonbridge block on the chain has both chain ends bivalent by the order test, with all other sites full. All such ordinary blocks are strictly smaller than X. No consecutive bridges are possible between them because their intermediate site would be an additional bivalent. The chain begins and ends with nonbridge blocks, so with h>=1 such blocks there are at most h-1 bridges.

Here assume the **smaller-singleton hypothesis on every strictly smaller ordinary block used**, namely that its actual through menu plus two real leads contains [q,2q+1]. Subtracting the two leads gives a raw through interval of excess at least three; successive blocks can be chosen independently. Adding the true bridges subtracts at most h-1 units of excess. Extending by the stripped leads of i,j subtracts z_i+z_j units. Consequently the actual extended i,j menu through K contains an interval of excess at least

    3h-(h-1)-z_i-z_j >= 3-z_i-z_j = a0 >=1.                    (3)

We truncate it to exact a0 if needed. Every length of this interval is at least G. When the third contact is stripped, the path is proper automatically: the original third contact is absent from K. When it is unstripped, a path could contain that third contact, but splitting at it gives two proper passages each of length at least G. In the latter case a return in S avoiding that third contact always closes an actual simple cycle.

For a sole three-contact exterior with the third contact stripped, (2)-(3) prove **impossibility, for any L**. In the unstripped case let P be the actual i,j return lengths in S with the third contact deleted. If P is nonempty and

    max P > 2 min P - a0 - 3,                                  (4)

the same band test from Section 1 rules the configuration out. No detour deficit formula on the damaged core is required for (4); the path flips stay inside that subgraph and the circumferential bound is inherited. If no such return survives, this comparison cannot be used. The original third contact in that case separates the two selected contacts in S. Its deletion does not separate the two selected ports in K (the original component off S was connected); so it is not a separating junction of the K block chain.

There is a related general exclusion for a sole three-contact exterior before stripping, even if all three retained sockets are bivalent. In the original contact subtree, suppose the unique branch node is a nonbridge central block P with exactly two bivalent route sites, and the contact in its third direction is outside P. Every other site of P is full, so P itself is an ordinary two-terminal block at the two bivalent route sites. It is strictly smaller than X, missing that outside contact. The two independent chain arms in these directions consist of ordinary nonbridge blocks and real bridges, with at most h+1 bridges across h>=1 nonbridge blocks including P. No consecutive bridge junction at a noncontact can have full degree, because these two arms have no branching. On the smaller-singleton hypothesis for all these ordinary blocks, the concatenation has excess at least 3h-(h+1)>=1 and avoids the third contact, regardless of whether the local route uses its attachment to P. It is a proper pair, impossible by (2). A central block with a genuinely third deficient route site, or with a third contact actually inside the block, is not covered by this argument.

## 3. Three bivalent sockets: safe suppression or forced odd cycle

Now suppose D contains all three sockets. Choose a socket v_k and call the other two i,j. If the two neighbors of v_k are adjacent, this socket lies on a triangle. Otherwise suppress v_k, replacing its two edges by the one edge joining its distinct nonadjacent neighbors. The connected new graph K' is simple, has exactly the two deficient sockets i,j and every other site has full degree, and is strictly smaller than X. If K' contains a dyadic cycle, it must use the new edge, since K is a subgraph of the avoiding X. Restoring the original two edges makes a real simple cycle of length 2^m+1 (m>=2) through v_k. Thus either there is already a triangle or such an odd cycle, or K' is dyadic-free.

In the last case Section 2's ordinary chain argument applies to K'. On the smaller-singleton hypothesis, after adding the stripped leads at i,j we get a true interval [l,2l+a0] of base prices, a0=3-z_i-z_j; each integer p in it lifts to an actual path in X of length either p or p+1 depending on use of the suppressed edge. Every lifted path has length at least G by the same proper-passage or split-at-third-contact argument. Hence l>=G-1. No assertion of a contiguous physical menu after restoring the edge is needed.

Let P be the return lengths in S, avoiding x_k if it is unstripped, without restriction if stripped. Define the finite set

    A = { y in P : y-1 in P }.

For any p in the base interval and y in A, p+y cannot be dyadic. If the actual lift has length p, use the return y. If it has length p+1, use y-1. Either choice makes a real simple cycle of the *same* sum p+y. The argument does not require the same lifting choice at different p.

Suppose A is nonempty and satisfies

    max A-min A <= 2L+a0,
    max A > 2 min A-a0-3.                                     (5)

The translated forbidden intervals [l+y,2l+a0+y] for y in A form a contiguous integer union (the entire shift range is at most l+a0+1 since l>=G-1>=2L-1). They must lie in one open dyadic band. Its two endpoint tests give max A<=2 min A-a0-3, contrary to (5).

We have proved: under (5) the chosen bivalent socket **must lie on a triangle or a real simple cycle of length 2^m+1**. These cycles are in K before suppression. In particular the profile is impossible for a bipartite K, or if that socket lies on no odd cycle. This is a structural constraint, not a contradiction for a general odd-cycle-bearing central region. Different forced sockets need not have disjoint odd cycles.

## 4. Exhaustive replay of the previous interface survivors

The [control](Pass357Control.js) reads the finite receipt of Pass 356, computes all simple return lengths directly for each of the 216 unresolved refined profiles, and tests (4) or (5). It does not run collaborator scripts. The small catalogued interfaces assume a sole three-contact exterior and attained cutoff L in 2,...,4. The new exclusions have the smaller-singleton hypothesis and site-deficit dependencies described above, unlike the earlier 440 direct connector exclusions.

| L | Prior survivors | Two deficient | Newly excluded | Three deficient | Three-deficient profiles constrained by (5) |
|---|---:|---:|---:|---:|---:|
| 2 | 6 | 4 | 3 | 2 | 0 |
| 3 | 20 | 12 | 10 | 8 | 8 |
| 4 | 190 | 124 | 115 | 66 | 65 |
| Total | 216 | 140 | 128 | 76 | 73 |

Of the 128 new two-deficient exclusions, 89 strip the third contact and 39 retain it but have usable returns satisfying (4). All twelve remaining two-deficient records have no return avoiding the unstripped third contact. The 73 constrained three-deficient records impose 114 specified socket odd-cycle obligations, including profiles with more than one such socket; three records have no new obligation. These numbers count labelled generation records, not isomorphism classes or physical full bodies. Conditional on the stronger smaller-singleton inputs, 568 of the original 656 profiles are excluded; 88 remain. In the bipartite-K subcase 73 further records are impossible, but we explicitly do not assume bipartiteness for Erdős #64.

As independent checks, the script performed 989,708 integer dyadic-band tests through base length 4096 for the accepted finite criteria. It also generated all labelled square-free graphs on 3 through 7 vertices with the two designated original terminal degrees capped at two, kept only cores covered by simple terminal paths and full away from a possible sole triple, and checked the actual deficit inequality on 45,894 selected-pair cases. No failure occurred. The [receipt](Pass357Control.json) records the twelve residual two-deficient cases, all 76 three-deficient cases with their exact forced-socket data, and the census counts. The finite checks are not a proof of site-deficit at arbitrary order.

## 5. Integration with the new larger-scale central-block theorem

Mabel's [commit db188e6](https://github.com/EvanDashRust/Conjecture-Killers/commit/db188e664c5920b2b0b8dd0e4f70310b1e6bdf27) introduces the [single central physical diameter bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/db188e664c5920b2b0b8dd0e4f70310b1e6bdf27/Research/Erdos64/work/astra63/central_diameter.md): G<=A max(L,D), where D is the maximum diameter of one central block and A is an explicit enormous constant, under the smaller noncentral chain tests and priced-light-bridge comparison. It also charges many contact directions to large central blocks. This is a much stronger localization than a long chain of unrelated small components; it does not itself bound D. The arguments here use the earlier site-deficit test and smaller ordinary through intervals rather than that new diameter bound. In particular the stronger singleton hypothesis here covers some ordinary bodies at the central block as well.

The remaining upper-ceiling challenge is to turn genuine large central blocks, especially three-deficient or higher-contact regions, into useful individual proper intervals or a valid smaller comparison without assuming the required interval supply there. The large gap still needs to be forced from an arbitrary first singleton failure. No new Lean formalization or unrestricted finite ceiling is claimed.
