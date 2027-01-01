# Pass 741 — a common physical cycle through a nested donor chain

1 January 2027 UTC. **Erdős #64 remains OPEN.** Pass 740 produced a long path with actual independent arc choices in the nested-donor branch. This pass proves a stronger simultaneous **cycle** assembly: in a two-connected cubic block, a nested chain of actual donor cycles can be crossed by two disjoint tracks and closed into a single genuine cycle through the entire chain. Every alternating four-contact panel on that cycle admits an independent linkage change.

We also give an exact sufficient condition under which length changes of one or two distributed along the two tracks force a power-of-two cycle. The condition identifies the remaining bottleneck: the nested chain does not yet force enough *alternating, unequal* panels with adequately bounded connector prices. There is no claim that every panel is adjustable, nor that an arbitrary common cycle already has an attainable dyadic length.

## 1. Two vertex-disjoint actual tracks through the chain

Work in the actual two-connected block B of Pass 740, in the cubic ambient branch (the donor cycle vertices each have at most one edge off their induced cycle). The nested donor closures are obtained exactly as in Passes 739–740. Write them outermost to innermost as
$$
        R_{C_1}\supsetneq R_{C_2}\supsetneq\cdots\supsetneq R_{C_l},
 \qquad R_C=C\cup P_C.
$$
The cycles C_i are vertex-disjoint. The inner closure lies entirely in the pocket of its outer donor, and the outer donor lies in the giant component of the smaller donor's deletion.

Apply the two-path form of Menger's theorem to the disjoint connected sets V(C_l) and V(C_1) in B. No single vertex can separate these two sets, since B is two-connected and each set has at least three sites. So there are two vertex-disjoint paths with distinct initial sites on C_l, distinct final sites on C_1, and, after trimming to their last start contact and first end contact, interiors avoiding both endpoint cycles.

These paths stay in the outer pocket P_{C_1} until reaching C_1, since that pocket has no exterior edges in B except to C_1. In particular the entire construction is contained in the actual outer closure R_{C_1}. For every intermediate C_i both paths have to cross C_i, entering from its pocket side and ultimately reaching its giant side. The first and last contact of either path with C_i cannot coincide: if that were its only contact, the entering and leaving edges at this vertex would both be off C_i, impossible in a cubic induced cycle. Thus the two paths supply four distinct contacts at each intermediate donor: two inward (the respective first contacts) and two outward (the last contacts).

We do not assume that these four contacts initially lie in one convenient cyclic order, nor that either path meets an intermediate donor only once.

## 2. Actual cycle-arc splicing at every intermediate body

Process the intermediate bodies from outermost to innermost. At each C_i take the two path prefixes terminating at their first contacts on C_i, and the two suffixes starting at their last contacts on C_i. These prefixes and suffixes are pairwise disjoint across the two tracks, and none visits a vertex of C_i except at its designated end. Replace the portions between first and last contacts by a pair of mutually vertex-disjoint C_i arcs that connect the two inward contacts to the two outward contacts.

Such arcs always exist. For four distinct points on a circle with two points of either kind:
* If the inward contacts and outward contacts alternate cyclically, there are two possible nonintersecting pairings, using one or the other pair of alternate consecutive contact arcs.
* If the cyclic order is inward-inward-outward-outward, up to rotation or reversal, there is one such pairing, using the two consecutive arcs that have unlike types at their endpoints.

The actual pairings may exchange the identities of the two outer suffixes. That causes no problem: the two new tracks still go from C_l to C_1, remain disjoint, and meet the two endpoint cycles at their same distinct sites.

Here the nesting is essential for preserving all earlier and later contacts. Every deeper donor is crossed by both prefixes before their first contact with the current outer C_i, since it separates C_l from C_i. The suffixes are eventually in the giant of B-C_i, and, after the last contact, cannot enter its pocket at all without revisiting C_i. Thus the portions already fixed at more exterior bodies lie outside the new interior arcs and are preserved by exchanging suffixes. The deeper crossings are retained in the first-contact prefixes. Replacing the middle sections maintains the actual two-track property for the next inner body.

By induction we get two actual disjoint tracks through the whole nested chain, each crossing every intermediate donor in exactly one contiguous arc. At C_l connect the two distinct initial sites by either actual cycle arc there; similarly connect the final sites at C_1. This gives **one real simple cycle** through the entire donor chain, including two disjoint arcs at each intermediate body.

This is stronger than the single adjustable path of Pass 740. No separate unverified exterior return is required for this nested branch. It uses two paths guaranteed by two-connectivity of the actual block, not virtual links in a quotient.

## 3. The exact independent linkage menus

At an alternating intermediate panel, enumerate the cyclic lengths of the four consecutive contact arcs as a,b,c,d. A physical two-track traversal can choose either of the following equal-end-set linkages:
$$
                 \{a,c\},\qquad \{b,d\}.
$$
Their respective total prices are
$$
                         a+c,\qquad b+d.
$$
The gain in switching from the shorter total to the longer is
$$
                         \Delta=|a+c-b-d|.                    \tag{1}
$$
Their sum is the order of that donor cycle. Thus on an odd alternating panel the gain is nonzero and odd. On an even alternating panel it is even and may vanish.

For a nonalternating panel we retain the sole disjoint pairing as a fixed route. At alternating panels the two choices can independently exchange the identities of the two outer tracks. After all choices, the track system still consists of two disjoint paths between the two inner and the two outer labels, possibly with global pairing swapped. Closing the inner pair and outer pair by the corresponding caps therefore always produces **one cycle**, never a disconnected union of two circuits. Independence concerns the actual private cycle bodies, including when the combinatorial pairing changes.

In particular a length-five alternating panel has positive gain exactly one, and a length-six alternating panel with nonzero gain has gain exactly two (the four contact arcs have positive integer lengths). For larger panels gains can be larger, and no gcd or parity claim beyond (1) is made.

Thus the nested branch supplies a real common cycle with an exact menu of the form
$$
           \text{base}+\sum_{i\in I}\Delta_i
$$
over its alternating panels, regardless of rail exchanges. The whole cycle lies inside R_{C_1}, of size at most g(1+1/β) under the preceding core estimates. This bounds the total real price of the assembled chain, but does not individually bound every connector by a small constant.

## 4. Subchain cycles, caps and a parity identity

We can also form a common cycle using only a consecutive subchain of the intermediate panels. Number these panels from the inside out along the two assembled tracks. For each panel i choose its shorter linkage total u_i as baseline when there are two choices (otherwise its only chosen total). Let w_i be the sum of the lengths of the two actual connector paths from panel i to panel i+1, not using those panels' edges. Each connector between distinct cycle bodies uses at least one edge, so w_i≥2. All these connectors remain disjoint when the pairing inside a panel changes.

Let l_i be a cap on panel i joining its two inward contacts, and r_i a cap joining its two outward contacts. Each cap is a simple arc of that actual cycle, of length at most the uniform panel order bound g. The two caps are used for **separate cycle closures** at an endpoint panel, not simultaneously with its through routes.

Caps can be chosen to satisfy
$$
                         l_i+r_i\equiv u_i\pmod 2.             \tag{2}
$$
For an even donor cycle, parity of every arc between two fixed sites is determined by their two colors on the even cycle. Both sides of (2) sum the colors of the four contact sites. For an odd donor cycle, its two possible cap arcs between fixed ends have opposite parity, so adjust either cap choice to obtain the equation. This argument does not assert the caps have disjoint interiors when both chosen: they need not, and their intended uses never require that.

For i<j, the actual baseline cycle closed by the outward cap of panel i and inward cap of panel j has length
$$
 L_{ij}=r_i+\sum_{t=i}^{j-1}w_t+
               \sum_{i<t<j}u_t+l_j.                           \tag{3}
$$
All intermediate alternating panels are independently adjustable on it. The endpoint panels contribute only their respective caps. Physical simplicity follows from the same two-track argument, regardless of rail permutations on interior bodies.

For i<j<k we have the exact price identity
$$
             L_{ik}=L_{ij}+L_{jk}+u_j-l_j-r_j.                \tag{4}
$$
By (2), the sum of these three actual baseline cycle lengths is even. At least one of the three cycles therefore has even baseline length. This is a useful way to resolve parity without requiring that every connector or every independently adjustable panel itself have even length.

The parity identity applies to the two adjacent short blocks and their combined longer block. It does not involve three unrelated approximate cycles, or combine incompatible choices.

## 5. An exact two-block sufficient condition for dyadic capture

Here is a concrete sufficient condition on the real chain. Suppose there is a consecutive run of four-contact panels for which:
* every intervening through panel is alternating and has actual independent gain one or two;
* every two-track connector total w_i in that run is at most H.

Set
$$
             W=H+g+2,\qquad P=2^{\lceil\log_2(128W^2)\rceil}.
$$
Thus 128W²≤P<256W². Assume the run contains at least 2P+1 four-contact panels. We show that these hypotheses are impossible in a dyadic-free host.

### Choosing two consecutive subchains

From a starting index i, increase the end index j until the bare span first meets P-10W, where
$$
                 S_{ij}=\sum_{t=i}^{j-1}w_t+
                             \sum_{i<t<j}u_t .
$$
The initial span is at most H; each further increment is positive and at most H+g<W. Hence at the first crossing,
$$
                           P-10W\le S_{ij}<P-9W .
$$
At most P index increments suffice, since the connector totals are at least two. Starting at j, repeat the procedure to obtain k with the same bounds for S_{jk}. The stipulated run is long enough for both stops.

Appending the actual endpoint caps of Section 4 gives
$$
 \begin{split}
       P-10W&\le L_{ij}<P-9W+2g<P-7W,\\
       P-10W&\le L_{jk}<P-9W+2g<P-7W.
 \end{split}
$$
By (4), using 0<u_j≤g and 0<l_j,r_j≤g,
$$
                    2P-22W\le L_{ik}<2P-13W.
$$
So each short block lies just below P, and the longer combined block lies just below 2P. All three target values are powers of two.

### Independent even repair

At least one of the three baseline cycle lengths is even by (2)–(4). If a short block is even, its defect from its target P is a nonnegative even integer at most 10W. If the combined block is even, its defect from 2P is a nonnegative even integer at most 22W.

Every short block contains at least P/W-11 intermediate donors: its span is at least P-10W, while each advancing step costs at most W, allowing an initial connector and the endpoint panels. Consequently it has at least floor((P/W-11)/2) independent increases of two. To realize such an increase use either one gain-two panel, or pair two gain-one panels in advance. These changes are independent by the actual physical linkage argument of Section 3. Since P≥128W², the number of available increases is more than 11W.

For an even short block choose exactly half its missing length of these increases. For the even combined block we may use the bank of either constituent short block (its interior panels are still available on the combined cycle), and again choose exactly half its missing length of increases. This repairs to exactly P or 2P. All choices remain on a single real simple cycle.

Thus:

$$
 \boxed{\text{A run of }2P+1\text{ four-contact panels under the
 unit/two-gain and bounded-connector premises is impossible.}} \tag{5}
$$

This quadratic connector-price threshold is an explicit sufficient condition. We are not claiming that its order or numerical constant is optimal.

More generally the exact same conclusion holds for *any* adjacent pair of subblocks whose actual cap-corrected baseline lengths and combined baseline lie just below two powers P,2P with the stated parity identity and sufficient independent increases of two. The entire intervening run need not be active; inactive panels can be left unchanged when the realized subblocks still provide the required even adjustment bank.

## 6. Why common-cycle assembly is useful, and what it still lacks

Pass 740 provided a long nested branch and one actual path with nonzero single-track arc changes. This pass upgrades that branch to a common **physical two-track cycle** and allows independent linkage-pair changes on its alternating donors, with an exact parity-corrected criterion for dyadic capture. The construction uses only the actual two-connected block and real cycle separators; it does not assume external protected buffers for this branch.

There are still two genuine obstacles before invoking (5) unconditionally.

First, a nonalternating set of four actual track contacts can admit only one disjoint linkage on its cycle. Even an alternating panel can have equal total prices or a gain larger than two. The existence of a single-track gain on a donor from Pass 740 does not by itself imply a unit/two-gain *two-track* panel.

Second, the nested-depth estimate bounds the entire closure, not the maximum price of each real connector at a scale small relative to the supply of gains. One must either extract sufficiently many suitably priced adjacent active subblocks, or exploit the structure of the costly connectors and convert a larger price menu to even unit adjustments.

These are now precise physical and arithmetic obstructions inside an already assembled simple cycle, rather than the earlier missing global cycle assembly. The accessible-leaf branch and the high-surplus branch of Passes 738–740 also remain open. We have not proved an unrestricted radius floor improvement, absolute vertex ceiling or complete conjecture.

[Deterministic checker](check_pass_741.js) and [receipt](check_pass_741.txt): 2,964 cyclic four-contact layouts (988 alternating and 1,976 nonalternating), 1,232 explicit physical pairing combinations verified as one simple cycle, and 30 bounded-price ordered-subchain parity/target instances. These are finite local geometry and arithmetic controls of the written arguments, not a graph census or Lean end-to-end proof.
