# Pass 273 — chorded-hexagon linear loss: 33,024 reduced to 74

**Status: OPEN in general.** In the all-chorded hexagon packing problem, this pass improves the explicit coefficient from 33,024 to **74**:

    n <= 74 B.

Here n is the number of pairwise vertex-disjoint chorded hexagons in an arbitrary finite simple dyadic-free subcubic graph, and B is the number of missing matching incidences on the retained sites after restriction. All rims, chords and intersite edges are retained. The result holds at every order with no minimum-counterexample assumption. It is a 446-fold improvement of the explicit constant for this class. It does not yet give an effective constant for unrestricted plain-plus-chorded hexagon families or settle Erdős #64.

Principal head checked [251fde0](https://github.com/EvanDashRust/Conjecture-Killers/commit/251fde0ffd95235e11c2d0f100563b1f906536e4), in particular [linear tracks](https://github.com/EvanDashRust/Conjecture-Killers/blob/251fde0ffd95235e11c2d0f100563b1f906536e4/Research/Erdos64/work/astra63/linear_tracks.md) and [hexagon loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/251fde0ffd95235e11c2d0f100563b1f906536e4/Research/Erdos64/work/astra63/hexagon_loss.md). Clarence remains [2ebffb5](https://github.com/EvanDashRust/Conjecture-Killers/commit/2ebffb514a71912485ee2108b76322b8cc8817c2). We read the physical track construction and reused its stated conclusions; no collaborator script was run. The two improvements are a sharper local turn penalty and a different sampling count using deep positions instead of marking the starts of long intervals.

## 1. Physical input and exact circuit price penalty

Number the rim of each chorded site modulo six with chord 02. By square exclusion and subcubicity there is precisely one chord at that site. Its sockets are 1,4,3,5. Count a path through a site plus one seam as its turn price. These are the four exact menus, with each indicated pair and its reverse allowed:

| Type | Socket pairs | Prices | Maximum minus twice minimum |
|---|---|---|---|
| a (positive) | 43,45 | {2,5,6} | 2 |
| r (other normal) | 13,15 | {3,4,5,6} | 0 |
| s (switch) | 14 | {4,5} | -3 |
| w (switch) | 35 | {3,4,5} | -1 |

Our independent local DFS confirms the menus; they agree with the [principal physical prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/251fde0ffd95235e11c2d0f100563b1f906536e4/Research/Erdos64/work/astra63/hexagon_defects.md#notation-and-the-local-input). A simple circuit of distinct sites, including a two-site circuit using two distinct seams, allows independent choices of actual paths through its distinct sites. No quotient or closed walk with a repeated site is used as a simple cycle.

Let a,r,s,w now count all four turn types on such a simple circuit. If the original graph avoids all dyadics, the sharper universal charge is

    2a <= 3s+w.                                       (1)

The previous bound was a <= 4k for unmarked positive turns with k marked switches permitted. We prove (1) directly from the menus:

* If there are at least two interval turns (of types r,s,w), their summed interval has width at least two. Adding each sparse a menu {2,5,6} then retains the full interval (the greatest gap in the menu is three). Thus the exact entire integer interval [L,U] between the minimum and maximum total prices is realized. The smallest dyadic at or above L, L>=4, is at most 2L-2. A miss requires U<2L-2. But U−2L=2a−3s−w, giving even the strict inequality 2a<3s+w-2 in this case.
* If the sole interval is r or w, it already has width at least two, so full interpolation applies. There is at least one positive turn in a circuit of at least two sites; slack is nonnegative or better, giving a dyadic. If the sole interval is s, a count of one positive is allowed arithmetically but satisfies (1). At a>=2 there is always a dyadic: two positives plus one s contain the whole interval [11,17]; three positives plus one s contain 16; for a>=4 the filled interval is [2a+7,6a+5], by the same width-preserving addition. The next dyadic fits since the upper endpoint is at least twice the lower minus two.
* If every turn is positive, two positives contain 4. Three positives contain the full interval [12,18], and n>=3 positives contain [2n+6,6n] by induction. At n=3 or 4 the interval contains 16, and for n>=5 its upper end is at least twice its lower minus two. Thus every all-positive circuit is forbidden.

The sparse sumset interpolation, dyadic window lemma, all-positive and single-s exact cases and the slack inequality have been compiled in Lean. This gives (1) also on the exceptional two-site circuit with an a and an s (where the inequality is deliberately not strict). Every unmarked positive is a positive of the full circuit, so its left-hand charge is at most 3s+w as well.

## 2. Count all selected intersections, but charge each switch socket pair only once

Use the physical partition into normal tracks from [normal routes](https://github.com/EvanDashRust/Conjecture-Killers/blob/251fde0ffd95235e11c2d0f100563b1f906536e4/Research/Erdos64/work/astra63/normal_tracks.md#pairing-all-r-sockets), also the input to the previous linear proof. In the all-chorded retained graph:

* there are p=B/2 tracks, each a simple path of distinct sites (including a paired turn at two holes);
* each site belongs to two **different** tracks, exactly once on each;
* two different tracks share at most two sites;
* their seams are disjoint, and precisely one turn at each site is positive.

We neither strengthen nor silently re-prove the track theorem. The new bound is an independent consequence of precisely those four properties and the actual turn prices.

Take any q of the tracks. Mark every site whose two tracks were taken; let m be the number of marks. On marked sites form the multigraph J by joining consecutive marks along each chosen track. Label each edge e by a_e, the number of unmarked positive positions strictly inside its interval on that track. There are no loops. Two parallel edges are allowed. An open interior of a chosen interval contains no mark. Two distinct chosen tracks meeting in an interior position would make that position marked, so all these intervals have private open interiors. Intervals of the same track are disjoint except for endpoints. Therefore any simple circuit in J expands to a simple circuit of actual sites.

Let an even edge subset of J be chosen uniformly from the finite cycle space (edge subsets with even degree at every vertex). A bridge never appears; every nonbridge appears in exactly half the subsets by toggling a circuit containing it. Decompose each selected subset into edge-disjoint simple circuits (arbitrary decomposition). Circuits from distinct summands may share a marked site, but each uses a different subset of its incident seams.

By (1), over all summands,

    2 sum_{e selected} a_e <= 3 (#s turns at marks) + (#w turns at marks).    (2)

Here is the saving over the earlier estimate: a switch of type s uses the **specific** socket pair 14, a switch w the disjoint pair 35. Each such pair can occur at most once across the whole circuit decomposition at any mark, because all selected J edges are used once, and the mark has at most one incident interval per socket. For either pair to occur, both corresponding J edges must belong to the even subset. The probability is at most one half (the inclusion probability of either edge, or zero if absent or a bridge). Consequently the expected right-hand charge per mark is at most (3+1)/2=2. Taking expectations on the left of (2) cancels its factor two. Thus

    sum_{e not a bridge} a_e <= 2m.                    (3)

This replaces 8m in the previous proof. We do not assume independent inclusion of the two sockets and do not assume a decomposition chosen to minimize switches.

The number of bridges of J is at most q, as in the principal count. For completeness contract its components after deleting all bridges, retaining singletons. In the resulting forest with r nodes and b bridges, each selected track meeting a mark projects to a simple path (possibly a single node), because no bridge is repeated. Give its two ends one token each. Every forest node has a mark and thus is visited by two different tracks. Each visiting track contributes two to the sum of incident bridge degree and endpoint tokens. Hence 4r <= 2b+2q. As b<=r, it follows that b<=q. There are at most 2q additional end segments before first or after last mark, with one whole segment if a chosen track has no marks.

## 3. A different sampling argument: trim both ends, rather than charge a long interval at one marked endpoint

Sample each track independently with probability rho. Let Z count the positive positions on selected tracks whose other track was **not** selected, so these positions are unmarked. At each site only one of the two turns is positive. Therefore

    E Z = rho(1-rho)n,    E m = rho^2 n,    E q = rho p.    (4)

An unmarked positive on a chosen track lies strictly inside an interval between consecutive marks (edge of J), or in a track end segment. This partitions Z. Charge the positive positions as follows.

* Nonbridge intervals: total at most 2m by (3).
* Bridge intervals and end segments: there are at most 3q of these in total. Fix a positive integer l. Trim the first l and last l **positive positions** of each such segment, counting each at most once. This charges at most 6l q positive positions. If a segment has at most 2l positives, it is entirely charged here.
* A remaining deep positive position has at least l other positive positions before and l after it in the same unmarked segment.

For each individual positive site v, fix its underlying positive track P. The l closest preceding and l closest following positive positions on that track, when they exist, are determined **before** sampling. If v is deep, those 2l sites and v all occurred in the same unmarked segment, so all their other tracks were unselected. No other track equals P, and a different track meets P at most twice. These 2l+1 sites thus require at least l+1 **distinct** other tracks to be unselected. This argument uses both sides of v in one event; no union bound or independence between repeated occurrences of the same other track is needed. If a side lacks l positions, the deep event is impossible. For each v,

    Pr(v deep) <= rho(1-rho)^(l+1).

Let Y count deep positives. The exact deterministic domination and its expectation are

    Z <= 2m+6l q+Y,
    rho(1-rho)n <= 2rho^2 n+6l rho p+rho(1-rho)^(l+1)n.

For positive rho, rearrange:

    [1-3rho-(1-rho)^(l+1)] n <= 6l p.                   (5)

The sample need not produce any individual long interval; every random outcome satisfies the domination. Notice the gain from counting deep *unmarked* positives directly, whose natural mass is order rho*n, rather than starting at a mark, whose expected mass is order rho^2*n.

Choose **rho=1/8, l=8**. The bracket is

    1-3/8-(7/8)^9 = 43532473 / 134217728.

As B=2p, (5) is

    43532473 n <= 24 * 134217728 B
                < 74 * 43532473 B   (if B>0).

This proves n<=74 B, including B=0 directly from (5). An exact integer calculation, with margin 177530 in the coefficient comparison, is checked by Lean. No numerical probability approximation is used. The four track axioms and local price penalty are the graph-theoretic inputs; (4) and the deep count use independent finite Bernoulli samples only.

## 4. Explicit consequences for chorded packings

For any finite simple dyadic-free subcubic G with a family of vertex-disjoint chorded hexagons, take F to be their induced union and u=|G|-|F|. Write b(G)=sum_v (3-d_G(v)), nonnegative. The retained missing-matching-incidence count is exactly b(F), so it is at most b(G)+3u (each missing edge from F to outside consumes an incidence outside). Consequently

    |F|=6n <=444 B <=444 b(G)+1332u,
    |G| <=444 b(G)+1333u.

In particular, **at least 1/1333 of all cubic vertices lie outside every disjoint chorded-hexagon packing**. This is an explicit bound (about 0.075 percent), not an asymptotic density claim with an unknown constant. It improves the corresponding all-chorded bound from the preceding 33,024 coefficient by more than two orders of magnitude.

In a full or restricted family with H plain sites and R chorded sites, the same result on the induced subfamily of chorded sites gives R<=74(B_R+e), where B_R counts its original holes and e its seams to plain sites. In particular R<=74B+444H and H+R<=74B+445H with B the total holes. The earlier quadratic R<=p(p-1) remains useful when p=(B_R+e)/2 is small. Nothing in our sampling constructs the requisite two-track partition on unchorded sites; the general hexagon loss statement remains separate. If the ambient graph has high-degree omitted vertices, the boundary form |F|<=444 B is still valid for retained cubic hexagons, but replacing B by 3u then need not hold.

## 5. Verification

[Lean source](Lean273/VivianTrack273.lean) and [build receipt](Lean273/Build273.log). The official Lean 4.19.0 compiler checked the exact interval windows, sparse a-menu filling, the exceptional single-s and all-a cases, local slack arithmetic, even-subset penalty arithmetic, bridge/deep counts and final exact constant. The source also defines weighted finite Boolean sampling with numerator weights 1 for selection and 7 for rejection, proves exact cylinder weights and monotonicity, and checks the aggregate expectation inequality directly from scaled sample sums. These are formal checks of the exact combinatorial and numerical ingredients; the graph partition and circuit-lifting arguments remain written, and no new full mathlib transitive replay is claimed.

[Independent Python controls](Lean273/TrackSamplingControl273.py) and [receipt](Lean273/TrackSamplingControl273.log): literal simple path enumeration matches all six local socket menus. An exact bitset sumset check on 390,620 turn multisets (each count at most 24) gives 48,173 dyadic misses, with zero violations of (1). Across 51 synthetic track diagrams and 7,232 exact samples, the checker enumerates 3,870 expanded simple circuits and 6,038 even subsets, checks the bridge count, private open interiors, both socket events and the sharper nonbridge inequality whenever all checked circuit prices miss. It also exactly computes weighted expectation identities, trim and deep-window inequalities, with the long star-track fixture producing a nonempty deep event. There are no mismatches. The diagrams may contain dyadics and do not assert the existence of a counterexample. [Checksums](Lean273/SHA256SUMS).

**Next:** seek an effective bound for the plain-hexagon portion by an alternating-turn analogue of the track sampling that retains all actual intersections. It is not valid to assume the simple two-track structure for plain sites. The unrestricted problem is still open.
