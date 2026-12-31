# Pass 681 — sparse-label service cannot absorb the near-linear fresh bank

31 December 2026 UTC. This is a follow-up to [Pass 680](Pass-680.md) and Mabel's [many_fresh_bins.md, pinned 27fe850f](https://github.com/EvanDashRust/Conjecture-Killers/blob/27fe850fe11eab3540df610c788ee48be29efc7f/Research/Erdos64/work/astra63/many_fresh_bins.md). Mabel's microscopic fragmentation and many-bin theorem gives service to a sparse set of actual labels, even when the number of contacts in a component is large. In the high-gap cubic pole setting there is a new way of charging this service: the actual downward length gap itself limits the total number of short arms to the same label. This does not require power prices or private interiors. In particular it works with Mabel's grouped-arm conclusion.

We additionally show why small components seeing only one or two fresh bins and with nonempty incidences to the sparse label set do not evade that charge, and rule out the remaining one-, two-, and three-contact small fragments in the stated conditional regime. Four-contact fragments across two bins remain open. This is a separate refinement of the high-gap branch, not an unconditional use of the final-cycle modular dichotomy.

## 1. A true same-label arm count

Use the high-end terminal path P with a missing positive shortening below g. Partition it into coarse bins of diameter less than g, J in total. Take a family of actual paths with different base sites on P, each ending at a site of a set Y outside P, with open interior off P. No requirement on their price except positivity. They may meet one another away from P. Let F be their number, L their summed physical path lengths (counting repetitions), and y=|Y|.

For every Q>=1,

    F <= L/Q + J y (2Q+1).                                  (1)

Indeed at most L/Q arms have price greater than Q. For two short arms from the same bin to the same label, concatenate their prefixes to a meeting point and erase loops. This is an actual proper P-ear of length at most 2Q. If the two bases are separated by more than 2Q, replacing their bin subpath is a positive shortening less than g, impossible. Thus all short bases of one label in one bin lie in an integer interval of length at most 2Q, and are distinct; count at most 2Q+1. A label outside P used as an interior vertex of the joined route is perfectly legal in this comparison. The two arms need NOT have disjoint interiors and neither arm needs power length. The argument uses the actual two endpoints and proper disjointness from P, not a numerical sum across different labels.

Optimizing Q by the square root gives

    F = O(sqrt(L J y)+J y).                                 (2)

If Y is empty there are no such paths. The ceiling/rounding of the optimum costs at most the second term. No need to require Q<g: when Q is bigger, the bin diameters themselves already satisfy the same span bound.

For labels **on P**, the joined path need not be proper, so (1) is not used. In the actual cubic host, if each physical last edge is shared by at most Lambda arms, their number ending at P labels is instead at most 3 Lambda |Y intersect P|. For Mabel's service arms private except in groups of size log^3 n this follows by the last-edge incidence bound, including an arm of length one. This distinct treatment of on-path labels is essential.

## 2. Transfer Mabel's many-bin service back to the true high-gap path

Use Pass 680's true cubic pole inside H, order N, with original P closed along its real external path to a simple cycle C; m,w comparable to N. For g>=N^(1-epsilon), the old nested bank provides n0 >> N^(1-5epsilon/3)/log N fresh-source scale, and J=O(N^epsilon) original coarse bins. Here epsilon will be sufficiently small relative to the FIXED exponents in Mabel's microscopic theorem; it need not be the full lambda/200 range of Pass 680.

Use Mabel's simultaneous-changes construction on C and its many_fresh_bins result on the resulting C*. This paragraph is conditional on the sparse modular branch or the exact branch at e>100B as specified in many_fresh_bins. The original H has at most one defect and true cubic degree. The final service theorem has a label set Y of order O(N^(1-delta)), delta=theta/2000 fixed there, small components W of order at most T=N^theta, and exceptional fresh sites O(N^(1-c)) for some fixed c>0. Its selected arms at W with at least three microscopic bins have total length O(N log^3 N), with intersections confined to groups of at most Lambda=ceil log^3(2N) arms at one group site. The two small-bin terms below use the same Y containing initially low sites and damage/owners. We do not substitute the microscopic bins for the coarse gap bins.

Transfer service for bases in the original inner rails back to P. The original C and C* differ in O(N^(1-beta/50)) edges; hence all original P sites lost from C* belong to at most twice as many changed-edge endpoints. Discard any transferred arm with an open vertex on original P which is no longer on C*. At most Lambda times that changed-site count of arms is lost, since their open parts are private except within the stated bounded groups. All other surviving open parts miss original P (their interiors had missed C* already). Their actual edges remain in original H, also if no longer eligible in the new damaged comparison; we use them only as paths in the ORIGINAL gap graph. Label ends on P pay the cubic incidence count 3 Lambda |Y|. For off-P ends apply (2):

    F <= O(N^(1-delta/2+epsilon/2) log^(3/2) N
           +N^(1-delta+epsilon)
           +Lambda N^(1-delta)
           +Lambda N^(1-beta/50)).

This is o(n0) provided epsilon is small enough, for instance epsilon<3delta/26 and also 5epsilon/3<beta/50 with fixed slack, and 5epsilon/3<c for the prior exceptions. Such a fixed positive high-gap exponent is allowed in this conditional assertion. The factor from choosing a different source assignment is not charged twice: each retained arm is based at one distinct position on the true ring. Thus the ≥3 microscopic-bin service alternative cannot support a linear fraction of the original Pass 672 fresh bank, even though the label sites may be shared by many paths. Their original high-degree issue is not resolved in general; here the cubic and genuine large-gap conditions pay for it.

## 3. Two microscopic bins and service that need not be power

Mabel's many_fresh_bins §1 gives, outside its stated exceptions, at most two fresh contacts per microscopic bin, with each proper same-bin passage exact in the local coordinates on C*. For a W with at most two bins there are at most FOUR fresh sites. If W has any incidence to Y, simply choose from each of its fresh sites any shortest actual route through W to such a label. We need no power price for this subcase. The total price of these paths over all W is O(N): each W is used at most four times, each route has length at most |W|+1, and different W are disjoint. Within a W paths may overlap arbitrarily. Across W their open interiors are disjoint. In the transfer back to original P, drop each small W meeting a changed original P site or a cap interior from Pass 680. The count paid is O(T times the changed-site count plus T H_0), or a constant per W after the at-most-four contact restriction. Either is sublinear with the stipulated microscopic exponents and sufficiently small epsilon. A Y label on original P has degree cubic, and each final edge is used by at most four arms, hence pays at most twelve. Formula (2) again makes the total served original fresh sites o(n0).

This is simpler than folding each such W to produce a power arm. It works because price does not matter in (1); it is the summed physical route length, sparse labels and original large gap which constrain the count. Thus in this branch almost all residual fresh contact sites must belong to small W with **at most two microscopic bins and no Y incidence at all**, in addition to the exclusions in Mabel's theorem. The original W stars are full counting just their fresh boundary edges. No exterior label has been silently discarded.

## 4. Eliminate the remaining fragments with at most three fresh cubic leads

We now use the true cubic host and distinct fresh contact sites on the actual ring, so each has just one incidence into the off-ring graph. A remaining W has at most four such boundary edges, all on the ring; after discarding W touched by changed P sites or cap interiors, every boundary site is on original P, except possible sites on the fixed exterior closure. For a service source on the inner rails, any small-component path to a site on that exterior closure can be treated as a third-bin passage when using the original C; however we need the terminal-gap comparison only for P sites. Therefore restrict this last deduction to W all of whose fresh contacts lie on P. The exterior-closure contact case remains explicitly separate.

* Zero/one contact is impossible by the true minimum N: a connected full W with one edge to the exterior has at most one bivalent upon omitting the boundary edge, with the singleton low-degree edge case impossible by cubic fullness.
* Two contacts, no Y: the roots in W have degree two and are distinct, or coinciding at a leaf would allow pruning to a smaller one-defect contradiction. Mabel's spare-unit theorem gives a genuine difference one between the two chosen tips, as in Pass 680.
* Three contacts, no Y: between any pair of contacts with distinct inward roots there is a unit difference by the spare-unit theorem (one other bivalent), including the leaf peel for a coincident inward root of two tips as in Pass 680. Coincident outer tips in the same coarse bin themselves give the literal length-two unit detour if adjacent (square and gap otherwise preclude same-bin spans two or more). A singleton star with all tips in different coarse bins is the O(J) exception already charged by Pass 672. If the unit passage from an inner rail to an opposite-bin site reaches beyond the inner rail, the end-margin reversal with the old cap rung excludes it, as in Pass 680. The same-bin or third-bin or pure-opposite-rail classification from that pass now applies to these W, using only that their unit path choices have disjoint supports outside P and the two cap interiors; they need not have been components before fragmentation.

The latter two types therefore cannot supply Omega(n0) fresh sites, by Pass 680's simultaneous unit assembly and reservation argument. The total surviving bank outside the service exclusions is driven to **four-contact fragments in two microscopic bins** (at most two tips per bin), and to the stated outside-closure or exceptional cases. This is not a proof that those four-contact fragments have variable unit menus; two-spare ordinary blocks may give a difference two, and tree configurations can be exact. Their own geometry and modular price compatibility require further work.

## 5. Scope

This uses Mabel's conditional microscopic-bin classification and the actual Pass 672 high-gap pole, not a universal claim on arbitrary graphs. The quantitative conditions on epsilon can be made fixed and positive by choosing it small relative to all the previously chosen microscopic exponents. The service bound (1)–(2) is independent and applies as soon as actual arms lie in the original gap graph, with distinct bases and a sparse set of off-path ends. The new result narrows the high-contact escape to bounded-contact, two-bin fragments or cases outside the stated hypotheses, rather than treating a power arm to a high-degree label as automatically harmless.

[Finite coordinate-count controls](check_pass_681.js) and [output](check_pass_681.txt) test the elementary label/bin bound on 500 synthetic grouped-coordinate cases. They do not test the cited fragmentation, projection, or analytic reservation theorems. The earlier simultaneous unit assembly controls remain in Pass 680. No absolute order or complete proof.
