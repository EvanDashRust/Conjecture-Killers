# Linear loss for chorded hexagons by sampling routes

**Written finite theorem.** In a dyadic-free simple subcubic graph consider any vertex-disjoint collection of six-cycles, each with a chord. Keep their sites, rims, chords and **all** edges between these sites. Put n equal to the number of hexagons and B equal to the number of missing matching incidences on these 6n vertices after the restriction. Then
\[
                              n\le33024 B .
\]
No size comparison, order threshold, ambient connectivity or bound on the number of parallel seams is needed. In a factor with both kinds of sites this means \(R_0\le33024(B_R+e)\) in the notation of [normal routes](normal_tracks.md). The earlier quadratic estimate is still preferable for few exits. In particular, a dyadic-free family cannot have unbounded mean volume behind its exits even if the total number of exits grows.

The essential step is to count **which** intervals can be used in cycles. Taking a single circuit in the intersection graph of the original routes would not ensure disjointness of their physical interiors.

## Input on paths

Each retained site has one distance-two chord by square exclusion and simplicity. Call its sockets 1,4,3,5 with chord 02. A seam is an intersite matching edge. The other four possible incidences per site are thus seams or holes, including incidences deliberately omitted when restricting the graph.

Use [the R pairing and intersection proof](normal_tracks.md#pairing-all-r-sockets). For this all-chorded input it uses only the normal-return rule and the two-path comparison. It partitions the paired passages into \(p=B/2\) tracks, with seams on different tracks disjoint. Each track visits distinct sites, and two different tracks share at most two sites. Each site belongs to exactly two tracks, with one occurrence on each. A track consisting of a single paired turn between two holes is allowed. There are \(2n\) positions in total.

At each site the two turns use one socket from \(\{1,4\}\) and one from \(\{3,5\}\). A turn using 4 is called positive. Its menu including a seam is \(\{2,5,6\}\), of slack two, where slack is maximum minus twice minimum. The other turn has menu \(\{3,4,5,6\}\) and slack zero. Thus exactly n positions are positive, one at each site. At an arbitrary change of direction from one socket to another the worst slack is minus three (the pair 14 has menu \(\{4,5\}\)). All choices on a simple circuit of sites can be made simultaneously since each uses a different site. Two different seams forming a circuit on two sites are allowed.

## An exact price inequality

If a simple circuit uses \(k\ge2\) marked sites with arbitrary turns and otherwise uses paired turns, let a count its positive turns at **unmarked** sites. Then
\[
                               a\le4k .                                  \tag{1}
\]
Indeed the total slack is at least \(2a-3k\). If \(a>4k\) this exceeds ten and \(a\ge3\). Three positive turns alone give the entire integer interval from six above their total minimum through their maximum, by adding increments \(0,3,4\) three times. The width of that interval is six. Adding any other menu, whose adjacent gaps are at most four, extends the interval with the same six-unit lower-end loss. Writing L,U for the total minimum and maximum, we therefore obtain \([L+6,U]\) with \(U\ge2(L+6)-2\). The next power at or above \(L+6\) is at most \(2(L+6)-2\), so there is a simple dyadic cycle. This proves (1).

## Retaining all intersections of a sample

Take any q of the p tracks. Mark every site whose **two** tracks were taken. Let m be the number marked. Build a multigraph J on the marked sites by joining every pair of consecutive marks on each chosen track. Label each edge e by the number \(a_e\) of positive turns strictly between those two marks. This multigraph has no loops since tracks are simple. It has at most \(2m\) edges since each marked site is on two selected tracks.

Every simple circuit in J, including a parallel pair, gives a simple circuit of sites. Within a track the selected intervals have disjoint open interiors. An interior site shared with any other selected track would itself be marked. Distinct edges at a mark use different seams, also at an end of a track since only intervals between marks are used. No unmarked site can coincide with a circuit vertex. Thus every such circuit C satisfies \(\sum_{e\in C}a_e\le4|C|\).

It follows that
\[
                    \sum_{e\ {\rm not\ a\ bridge}}a_e\le8m.               \tag{2}
\]
Choose uniformly an edge subset of J with even degree everywhere. Each nonbridge occurs with probability one half, by toggling a circuit containing it. Bridges never occur. The subset splits into edge-disjoint simple circuits by following unused edges and splitting on repetitions. Apply (1), sum and take expectations. It is immaterial that circuits from different summands might use the same marked site.

**Bridge count.** There are at most q bridges. Contract each component left by deleting the bridges to a node, retaining even the singleton components. This gives a forest on r nodes with b bridge edges. Each chosen track meeting at least one mark projects to a walk in this forest without a repeated edge, since no bridge is used twice. After omitting internal steps this is a simple path, possibly a single node. Put one token on each end of that path, two tokens for the single-node case. There are at most \(2q\) tokens. Every forest node contains a marked site and is therefore visited by at least two different tracks. Each visiting track contributes two to the sum of the node's bridge degree and token count. Consequently \(4r\le2b+2q\). Since \(b\le r\), we get \(b\le q\), including an empty forest.

## Making many long intervals survive

Set \(K=64,\ L_0=1024,\ \rho=1/2048\). Call a positive position eligible when in **each** direction on its own track there are K further positive positions within the next \(L_0\) positions. At a track end at most K positives per direction can lack K successors. For the remaining positions, sum the distances to the K-th next positive in the given direction. Each gap between consecutive positives occurs at most K times, and the track lengths sum to \(2n\). Over both directions at most \(4Kn/L_0\) more positive positions fail the length test. Thus there are at least
\[
                      n-2Kp-4Kn/L_0=3n/4-128p
\]
eligible positives.

Fix one eligible position at site v. Denote its positive track by P and its other track by Q. Besides v the pair shares at most one site. Choose one direction on P whose next K positive turns, including all intervening positions, avoid Q. This direction is fixed before the sample. Select tracks independently with probability \(\rho\). Count v in X if P and Q are both selected and the other track of **each** position from just after v through the K-th positive in the chosen direction is unselected. These other tracks are distinct from P,Q. They need not be distinct from one another. A union bound conditional on P,Q gives probability at least
\[
                         \rho^2(1-L_0\rho)=\rho^2/2 .
\]

Each counted v is a mark. In its chosen direction the next mark, if present, is beyond K positive interior positions. If absent, charge the end of that track. At most \(2q\) such end charges occur because only the outermost mark facing each end can use it. Otherwise v charges an edge of J with \(a_e\ge K\). There are at most two charges per edge, even when both ends charge toward each other. By the bridge count and (2),
\[
                        X\le2q+2q+16m/K=4q+m/4 .
\]
Here \(\mathbb E q=\rho p\), and \(\mathbb E m=\rho^2 n\) since every site belongs to exactly two distinct tracks. Therefore
\[
            \rho^2(3n/8-64p)\le 4\rho p+\rho^2 n/4,\qquad
            n\le (32/\rho+512)p=66048p.
\]
This is the claimed bound.

## Reproduction

[LinearTracks.lean](LinearTracks.lean) checks the seven arithmetic implications including the final expectation bound and the [partial-site count](hexagon_loss.md#even-partial-sites-cannot-hide-two-defects). Lean 4.34.1, 4.33.1 and 4.36.0 all passed, with a [4.34.1 receipt](linear_tracks_lean.txt). The [Python control](check_linear_tracks.py) checks exact price lists, bridge counts and the privacy of interiors on [abstract track diagrams](check_linear_tracks.txt). These are checks of the count, with the graph arguments above remaining written.

~~~sh
lean LinearTracks.lean
python -B check_linear_tracks.py
~~~

## Scope of the sampling step

The count needs no acyclicity of the full multigraph of tracks. It uses simplicity of each track, two **different** tracks at each site, the pairwise intersection bound, one positive position per site, and a charge inequality (1) on circuits with private interiors. The savings from retaining every intersection would be lost if a second traversal at an unmarked site were silently allowed. The result does not supply these tracks in general cubic graphs or in an arbitrary family of plain hexagons.
