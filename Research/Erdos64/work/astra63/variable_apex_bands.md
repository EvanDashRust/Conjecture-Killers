# An aperture reduction for every fixed lower cycle length

31 December 2026 UTC. Written proposal. This removes the three-neighbor assumption of [the local comparison](three_neighbor_apex_bands.md) on 2-connected hosts, at the expense of allowing a free comparison graph. It uses [the circumference-localized margin](circumference_margin.md) and the [analytic arm calculation](dyadic_shell_pressure.md). The marked-limit and directed passages are those of [the full-apex argument](full_apex_vertex_band.md). The new issues are blocks with two bivalents at the passage ends and **no** private arm, and a nearest mark which can cost a positive fraction of a long arm.

## 1. Statement

Fix \(L\ge4\). A full aperture example at L is a finite nonempty simple dyadic-free graph of minimum degree three having a vertex z whose deletion leaves circumference less than L. Assume there is **no full aperture example at L**. Then there are finite \(C_L,K_L\) such that every 2-connected finite simple dyadic-free G and every vertex set Z containing its sites of degree below three and hitting all cycles in \([L,K_L]\) satisfy
\[
                           |G|\le C_L |Z| .                     \tag{1}
\]
There is no order threshold on the host G. The hypothesis also excludes every one-defect example with **whole** circumference below L, by identification of its bivalent in two copies. When the only bivalent of a comparison is the apex itself, identification there is legitimate with the upper bound only off that vertex.

The conclusion is about each fixed threshold separately. It is not uniform as L grows. The argument is global: the donor test below uses copies of an ordinary piece, so it gives no bound of one omitted vertex for embedding all the comparisons back into G. No claim that a single large graph violates (1) follows by choosing L after G.

## 2. Preliminary inputs and the marked setting

Use \(P=L^2\). Every 2-connected graph of circumference below L has all simple path lengths at most P by the [vine bound](vine_triples.md). The only margin input we need is the following implication under the hypothesis of Section 1:

> In a 2-connected dyadic-free block of circumference below L with all sites full except at two specified contacts, the true through prices have a unit change and maximum at least twice minimum plus two.

This is [the localized terminal lemma](circumference_margin.md). If used as a separate input, it is a test at bounded orders only: depth-first pruning to the two contacts, preserving three incidences at full sites and two at the contacts, costs at most \((3P+20)^{P+3}\) sites by [the pruning argument](apex_one_defect_band.md#3-all-l-with-a-bounded-order-license). Any gain or margin in the resulting connected graph also holds in the old block. It therefore suffices in that version to test connected terminal graphs to this explicit bound, or to require no one-defect comparison up to that bound.

For a denial sequence with the upper endpoints tending to infinity and \(1+|Z|=o(n)\), use [the rooted limit construction](apex_one_defect_band.md#4-what-comparisons-the-marked-limit-actually-uses), on the induced graph left after adding a slow high-degree cutoff to Z to form Y. Write F for the rooted component in the limit. Every cycle has length less than L, and every nonbridge block is finite. Every bivalent has a direct mark, all other vertices have degree at least three, and adding the common z at the marks preserves dyadic avoidance. Finite components are impossible by including z when there are at least two marks, duplicating at z if bivalent. With at most one mark use the component directly, duplicating at its bivalent if needed.

The following changes to [the finite-side analysis](no_apex_branching.md#2-local-consequences) use only the hypothesis of Section 1.

* Every nonbridge block has at least two bivalents since a block with fewer would itself give the prohibited example after the possible duplication.
* Any finite nontrivial side at a single base x has at least one interior mark. With none restore x, pruning it if a leaf, and use the old whole circumference bound with possible duplication. There are at most two edges from x into that side. With at least three such edges and only one interior mark we could again keep the base side itself, with at most one bivalent. With at least two marks adjoin z and duplicate if z is bivalent.
* Every such side gives a true power arm to z by the direct tests and fusion at x. With just one edge at x and one apex incidence, the merged site is bivalent; this is precisely the permitted duplication case. The [unused parallel alternative](no_apex_branching.md#3-power-arms-with-multiplicity) has the same three-way fusion as before.

Thus on the marked event [the exclusion of two or more ends](no_apex_branching.md#5-elimination-of-two-or-more-ends) applies. It uses at least two live contacts and the indicated power comparisons, no longer the three-bivalent screen. We shall show a one-ended marked F impossible too.

## 3. A serial payment

Along a path through complete blocks of F consider a consecutive section with all internal stars full in the section, away from at most a fixed number of designated exceptional blocks or joints. Use the following concrete form. A good nonbridge block traversed between two contacts has all sites other than the contacts full in that block. There are a good blocks, e other nonbridge blocks, and at most f joints between successive bridges. The number of bridges b satisfies
\[
                        b\le a+e+f+1.
\]
For each bad block fix any one passage. The sections are on a block-tree path, so all transits are independent. Put
\[
                  E(A)=\max_{[l,u]\subseteq A}(u-2l)
\]
over nonempty integer intervals of the price menu, allowing a singleton. Then the section has
\[
             E(A)\ge 2a-b-O_L(e+1)
                    \ \ge a-O_L(e+f+1).                       \tag{2}
\]
Indeed reserve P good blocks with a unit pair in each if possible, obtaining a full interval of width P at minimum cost at most \(P^2\). The others then add their whole hulls and each contributes two units of excess. If \(a<P\), the minimum singleton already suffices by adjusting the constant. In particular if \(e+f=O(1)\), the right side is at least a positive constant times the physical length of any fixed traversal, minus a constant. Throughout, excesses of independent menus add as lower bounds, and a fixed cost subtracts its value.

## 4. A high minimum in a rooted arm forces positive excess

Take the actual finite sides rooted at x and include their mark edges, omitting any direct mark at x. A single **state** \((x,B)\) chooses one forward block and all its descendants, as in [the first-mark argument](arm_pressure.md#6-the-first-mark-is-much-closer-than-the-maximum). The argument allows a group of forward states at the initial x. Its price maximum p bounds the maximum in every descendant state reached since an entrance prefix can be fixed. We claim that uniformly over such arms, for each fixed \(\gamma>0\),
\[
              p\to\infty,\quad d=\min A\ge\gamma p
                    \quad\Longrightarrow\quad E(A)\gtrsim_{L,\gamma} p .
                                                                    \tag{3}
\]
Hence also \(E(A)\ge-o(p)\) on all growing arms by using the minimum singleton when \(d=o(p)\).

If there is no ordinary block as in Section 2, all nonbridge blocks have at least three bivalents. The [first-mark proof](arm_pressure.md#6-the-first-mark-is-much-closer-than-the-maximum) gives \(d=o(p)\) in this case, with the same value P as here. Otherwise fix one such block B* as an ordinary donor, with its two terminals.

### A physical adjustable trajectory

Choose a sufficiently small \(\epsilon>0\) in terms of \(\gamma,L\). Start in one of the forward states at x. As long as the current state's minimum is at least \(\epsilon p\), choose a forward turn and continuation as follows. At a nonbridge block prescribe the entrance and use as possible targets all the other bivalents of this block. They are nonempty and have further directions since there are no marks within P steps. The [fixed-entrance theorem](fixed_mixed.md) gives an actual passage menu of difference gcd one or two to one of these targets. Choose such an exit. At a bridge use it. At a reached physical site with more than one possible continuation, head toward a nearest nonbridge state until either a stop or a nonbridge state is reached. A selected child may be the stopping state at which we finish with a shortest continuation of price less than \(\epsilon p\). The finite tree ensures termination.

The bare runs so obtained have bounded length depending on \(\epsilon,L\). Otherwise, seen from some state of minimum at least \(\epsilon p\), there is an arbitrarily deep all-bridge downward tree with no marks. In the first slowly growing number of levels all forward power prices are at least \(\epsilon p/2\) and at most p, since the prefixes have negligible length and the shorter calculation can start at the chosen state. Each reached unmarked site has at least two forward choices in this all-bridge tree. The [unit-edge midpoint argument](arm_pressure.md#6-the-first-mark-is-much-closer-than-the-maximum) with bounded palette contradicts the depth, since each witness continues throughout the tested levels. The same reasoning applies to a last run ending at the stopping state: if the run were long, even the chosen nearest nonbridge could not have been reached earlier.

Call the part before the stop the trajectory. Each choice made along it extends to a simple terminal path using the last fixed continuation. Its length in any such choice is at least \((\gamma-\epsilon)p\), and each step has length at most P.

### Few unused forward directions

Count a branching passage when there is a site in its block different from both contacts with a forward block direction. Count a branching joint when its entered and chosen outgoing blocks leave a further forward direction. Use only the internal trajectory and omit at most the first and last steps and their immediate joints. We show that the total of these counts is \(o(p)\) at each fixed \(\epsilon\). Each incidence of a counted type provides a private arm of minimum at least \(\epsilon p-O(P)\) and maximum at most p. For a branching passage, fix a traversal visiting the specified interior site w by 2-connectivity, and take one unused forward state there. Its minimum has the stated lower bound since a passage to w in this block costs at most P, and that state's route would otherwise shorten the **entered state's minimum**. For a branching joint use the same argument from the preceding state. The maxima follow by fixing the actual prefix. Arms in different blocks or at different joints selected this way use disjoint forward directions and meet the selected trajectory only at their bases and one another only at z.


Suppose the count is linear on a subsequence. Keep one type and thin by a sufficiently large fixed separation in trajectory steps. Retain the indicated passages at those stations. In every gap one can fix a baseline so that all increments of two in both directions through a radius at least a fixed positive fraction of the gap length are possible. Indeed every bounded number of steps contains a nonbridge turn of difference gcd one or two. Take a positive linear number in the gap, in packets of \(16P\); every packet offers a step-two progression of diameter at least \(4P-2\) by [the elementary packet lemma](marked_aperture_diameter.md#2-an-elementary-additive-estimate). Center those progressions, freezing all other choices, including the endpoint pieces. Use large enough separation that packet remainders are harmless. Between any two selected stations the baseline difference D, measured in physical edges, thus gives every passage of its parity within \(D/U\), for a constant U. The choices for different gaps are independent.

At every such station, for each integer \(t\ge3\), its actual arm to z offers
\[
              Q-r,\qquad Q\text{ dyadic},\qquad
                            t\le r\le (P+2)t .                  \tag{4}
\]
Here is the comparison. If either end is a leaf remove it and transfer the end to its neighbor. The two new ends are distinct and have degree at least two since the original minimum grows and all nonends were full. Let \(0\le j\le2\) count these leads. Form a simple ring of the retained graph and t copies of B*, joining consecutive poles by one edge each. The physical rings of the original graph are not being enlarged. This is a fresh comparison of minimum degree three. It meets the hypothesis of Section 1 if dyadic-free: delete the retained end corresponding to z, breaking the outside ring. Inside the retained arm this leaves only physical cycles in F, since the old z was either deleted here or had already been removed as a leaf. Each other surviving cycle is within an individual donor. Thus the comparison forces a dyadic. There is none within a single piece, so the forced price Q uses all terms on the ring. Restoring the actual leads gives \(r=t+1-j+\sum l_i\), \(1\le l_i\le P\). This proves (4) for the **same actual end** z.

To see the contradiction use [the clock calculation](clock_entropy.md#3-colors-at-increasing-scales) with these raw data. Explicitly, choose a fixed integer \(W>8(P+3)\) and a fixed power \(J>64UW\). Use \(t=3J^i\le p\) for positive i. Each choice in (4) has a color consisting of Q and the parity of the chosen arm price plus its baseline coordinate. There are \(O_{\epsilon,L}(1)\) colors since \(\epsilon p/2\le Q\le(P+3)p\). At scale t a station belongs to the old set of a color if it has an offer with that color and discount between 0 and \(t/(16U)\). These old sets increase. An assigned color not already old becomes old by the next scale, so each station pays this alternative only boundedly many times.

In an aligned cell of length Wt containing a station of assigned color choose the direction toward the longer part of that cell and the point at displacement r from (4). The whole child cell of length \(Wt/J\) containing that point misses the old set for this color. Otherwise a station there with old discount \(r'\) has distance within \(t/(16U)\) of r. The required passage \(r+r'\) has the right parity and lies in the adjustable range; the physical cycle has price \(2Q\). This is impossible. The sparse entropy sum over old sets and colors, using \(s\log_2(ea/s)\) on a cell of size a with s occupied positions, can increase by only \(O_{\epsilon,L}(p)\) in total. It is monotone under enlarging sets and merging cells, and the witnessed empty child gives gain at least \(s\log_2(J/(J-1))\) on that parent. This charges all old assignments by \(O_{\epsilon,L}(p)\). The supposed linear number of stations at each of the diverging number of scales gives the contradiction.

### End of the high-minimum argument

On the remaining trajectory only \(o(p)\) nonbridge blocks can fail the good-block condition in Section 3. Indeed at an interior site of an entered block there is no mark while its state's minimum is at least \(\epsilon p\), and any further direction would be a counted event. For the same reason consecutive bridges can meet at only \(o(p)\) joints. The good count a therefore satisfies
\[
            (P+1)a\ge(\gamma-\epsilon)p-o(p).
\]
Use (2) and the last shortest continuation to obtain
\[
                         E(A)\ge a-o(p)-\epsilon p .
\]
Taking \(\epsilon<\gamma/(4(P+1))\) proves (3). This proof has not asserted that every entrance in a marked tree must have a cheap minimum. A long series of unmarked ordinary pieces can cost a positive fraction of its maximum even at the minimum.

## 5. A long marked diameter and its stations

Suppose now an infinite one-ended F has a mark. It has infinitely many marks almost surely by mass transport. Take larger finite sides toward its one end, each including all the finite directions below the cut vertex s and excluding only the forward side toward infinity. In each take a longest simple path between **two distinct marks other than s**. Its length m tends to infinity: the sides eventually contain every fixed pair, and the locally finite component has marks arbitrarily far apart. Use its sequence of blocks between these two sites as the spine.

At most one position, either a block or a cut site, receives s by nearest projection in the block incidence tree. Treat this position as exceptional, paying at most P for traversal of its block if necessary. This is only to avoid relying on the incomplete star at s. Include the two chosen mark ends as stations of price one. At every other internal spine position except the exception declare a station if either of these is possible:

* At a joint there is a direct mark or a nonempty off-spine component. The latter has a mark and gives a rooted arm.
* Within a nonbridge block some vertex other than its two spine contacts has such a mark or finite group. Choose this site as a station, with a passage through it. The passage may cost differently from the original but both use at most P.

Each station at an internal position can choose any such site and arm separately. There is one position for a whole block. In comparisons involving two different positions each used section can be chosen independently. The maximum cost of a chosen arm is at most \(m+1\): go from one of the original end marks to its site on the spine and follow the new arm to its own marked site before the last edge to z. These are distinct marks and the concatenation is simple. A terminal end station uses the direct mark only.

Between neighboring stations the block-chain payment (2) applies with bounded exceptional counts. A nonstation block has intact interior stars, except at the one omitted position. Two consecutive bridges would require a direct mark or a further direction at their junction. Include the bounded portions of the two station blocks used to reach their sites by fixing the corresponding approaches. Thus on a gap of physical length l along the spine, even counting the bounded partial blocks, the passage menu between the stations has
\[
                                 E\ge c_L l-O_L(1).
\]
The whole interval obtained by adjoining their two arms is a true simple cycle interval. This holds even if one end is a chosen original mark. By (3) and the minimum singleton, every arm has excess at least \(-o(m)\) uniformly, including arms of bounded price. Consequently **every gap is \(o(m)\)** and every chosen arm at a station has **excess at most \(o(m)\)**. The latter statement follows by using either neighboring gap. It holds for all possible individual choices by the same argument.

## 6. Finding a restricted sequence

The diameter spine has a positive fraction of variable blocks. Otherwise the [analytic shell proof](dyadic_shell_pressure.md#2-the-path-quotas) applies with the fixed P here. We spell out what is unchanged. For a private group behind a site of the spine the finite-side power test in Section 2 applies, including the one-mark case. An unused exact alternative has its power from the three-way fusion. Two identical placements in different cells close at the common z exactly as before. On reading from the first end, each price at i is at most \(i+1\) by maximality, using the other marked end as the start of the replacement. Discard the initial and terminal blocks and the one exceptional position for the count; consecutive bridge junctions outside the exception still have their own mark or their private arm. These bounded losses do not affect the contradiction.

Suppose first a linear number of variable blocks are not stations. They are good and have unit changes. Thin to one full menu of difference gcd one. Use minimum passages on these selected blocks and fixed passages elsewhere. This gives linearly many distinct integer coordinates for the selected entrances over a range \(O(m)\). The stations still have gaps \(o(m)\) at this price since the coordinates change by bounded positive factors. Every station arm has minimum \(o(m)\) by (3) and its already proved upper bound on excess.

Apply [the spacing argument of arm pressure §7](arm_pressure.md#7-variable-blocks-must-branch-into-further-large-arms) with modulus one. In the two small endpoint intervals there take actual stations instead of selected block entrances, within \(o(m)\) in the price axis of the chosen points. This is possible by the gap bound; the intervals are separated by a positive multiple of m. The number of selected blocks lost at each end is \(o(m)\) by spacing. The selected interior blocks are independent between these stations, and their increments above minimum cover all integers from a constant up to a positive fraction of their count. The two endpoints now differ from the old price calculation by \(o(m)\), including their true arm costs. The same dyadic is attained, impossible.

Thus a positive fraction of variable blocks are stations. For difference gcd one or two, use the same two contacts as in the original placement proof, taking any available internal station with its cheap arm. Thin the **endpoints** to the same baseline position modulo the difference gcd after fixing common data. This is the ordinary endpoint-phase condition; intermediate choices retain their original indices. This excludes a positive density of these blocks. With larger gcd use [the power-arm argument](arm_pressure.md#7-variable-blocks-must-branch-into-further-large-arms), since there are at least three internal bivalents by [the fixed pair lemma](fixed_two_spare_step.md) and the bounded power comparisons at these bivalents are licensed. It supplies linearly many private large arms of maximum comparable with m. Each such arm is at an internal site of one of these blocks. Even when the start of the power activation is at a contact, the long group must be entered at an internal site; the remaining prefix costs at most P.

We can therefore select a sequence of rooted arms with
\[
                         p\to\infty,\qquad E(A)\le o(p)
\]
whose cheap residues are restricted, in exactly the sense of [the full-apex argument §2](full_apex_vertex_band.md#2-directed-arms-and-absolute-growth). For completeness, after thinning the activation blocks to a common type the arm prices in a common position test are translated by a bounded fixed charge u. If pairs of individually cheap arm prices on every large group supplied a recurrent sum after this shift, use the first on one block and the second on another with the same data, thinning also to the same baseline phase. The positive-density spacing test again closes. Thus on a sequence some fixed cutoff relative to m misses such pairs, which gives the claimed restriction. The excess condition follows from the neighboring-stations bound above.


## 7. Continuing through the directed limit

Minimize the cardinality r of the cheap residue set among restricted sequences of rooted arms with \(E(A)\le o(p)\). Unlike a statement for arbitrary rooted arms, the set is now nonempty by (3). This limitation of the comparison class must be kept when using [the residue-gap proof](full_apex_vertex_band.md#3-minimal-residue-count-forces-a-gap-in-the-sizes-of-descendants).

If a sequence has exactly r **full** residues forming a restricted set, its interval excess is bounded above by the fixed modulus, since a longer interval would contain every residue. The full residues of *every* forward side, with its own entrance, are also restricted by translation along the approach, whether short or long. Thus all descendant sides pass this excess test too. Their minima are \(o(p)\) uniformly in the original scale, by (3) when their own maximum is comparable, and trivially otherwise.

Use a longest root-to-mark path in such an arm instead of a marked diameter. Its station gaps are \(o(p)\): if an interval of blocks has no internal station, start at its first entrance in the specified forward direction. Any path to a mark must traverse that sequence of blocks up to a possible last block, since no interior mark or side branch is available. A macroscopic gap would give a forward state of linear minimum. No mark is needed at the root. In the spacing proof only actual stations away from the ends are used. All other requirements of Section 6 are now satisfied by the full-residue test on every descendant. Thus the same pressure argument supplies a positive density of variable blocks with large power offers. At each such activation the group's full residue count is at most r, and by minimality its cheap count is at least r. Therefore the indicated power can be replaced by a cheap price **in its own residue**. The placement contradiction in [the full-apex argument §3](full_apex_vertex_band.md#3-minimal-residue-count-forces-a-gap-in-the-sizes-of-descendants) follows.

For the original minimizing sequence a descendant reached in \(o(p)\) steps inherits excess at most \(o(p)\) on the original scale, by adding its fixed approach. If its maximum is comparable this is the required qualification in its own scale. If its maximum tends to infinity but is \(o(p)\), all its full prices translate into the cheap set of the parent and hence are restricted. Its excess is bounded by the modulus, so it qualifies too, contradicting the preceding full-count argument. This proves the same live-versus-bounded dichotomy as before. Moreover at every state reached by such an approach the shortest continuation is \(o(p)\) in the original scale, by (3) in the comparable case.

[The bounded first-mark argument](full_apex_vertex_band.md#4-a-uniform-bound-on-distance-to-the-marks-at-the-top) now applies: it only needs at least two bivalents on a nonbridge, the stated cheap continuations, and the power comparisons. In particular its grid excludes a deep unmarked all-bridge cone before accumulating the prescribed unit or two-step variation. That argument does **not** require a third bivalent in an unarmed block. The earlier proof involving a third outgoing site to compare high minima was replaced here by Section 4.

Proceed with [Sections 5–7 of the full-apex proof](full_apex_vertex_band.md#5-a-locally-finite-directed-limit-with-no-lost-directions), using the finite P here and the modification in [the post-pruning checks](three_neighbor_apex_bands.md#4-after-degree-pruning). A finite side in the pruned graph must have at least one mark; a side without one would give the one-defect exclusion at the whole circumference, after pruning its contact if a leaf. A single mark is sufficient for the power comparison using duplication at a bivalent merger. Every finite comparison in a limiting configuration still meets the global test in Section 1 on deleting its indicated site. The variable and exact cases of the directed stationary walk then give the contradiction. This excludes the marked event.

## 8. Last unmarked step

With the marked event absent, there are \(o(n)\) marked residual vertices in the finite approximants. The total incidences at Y are \(o(n)\) by the absolute linear edge bound applied to the union of Y with these sites. The [absolute chorded quota](absolute_chord_quota.md) gives a positive fraction on short cycles. Every short nonbridge class has at least two bivalents by the whole-circumference comparison, and nonport bivalents must see Y. Use the incidence and branching arguments in [bounded interval packing §§2,4–6](bounded_interval_packing.md#2-an-actual-decomposition-at-two-separated-lengths), which now have all their inputs independently of host order.

In the remaining unbranched case use [the compression in §3 there](bounded_interval_packing.md#3-the-case-of-double-rays), including its need for 2-connectivity of G. The sole modification from the margin three there is to use (2). On a circuit with a compressed good blocks and b unit edges it gives
\[
                                 2a\le b+O_L(1).
\]
For circuits off Y one has \((3/2)a\le b\) for all sufficiently large upper band cutoffs: otherwise a and b are bounded, impossible for a mixed lift off Y. Circuits with \(a=0\) need no test. In any edge-disjoint collection just \(o(n)\) members meet Y. Thus the expectation on the binary cycle space gives at least \(3/2\) times as many unit edges as good edges, up to \(o(n)\). This contradicts the unit count at most the good count plus \(o(n)\) and linearity of the latter. We have proved (1) with an additive one. Enlarge the upper band endpoint past the earlier order constant: with \(Z=\varnothing\) the whole graph would then already be a full example, impossible. Absorb the one in the remaining cases.

This is a deduction from the stated margin and earlier inputs. It does not justify substituting an order bound for a circumference bound in any other comparison class.


[Finite controls](check_aperture_transfer.py) and their [receipt](check_aperture_transfer.txt) exercise the weighted shell inequalities, the three-site parity choice, one-site duplication, fresh-donor budget and the extra-arm charge at a forward branch. No global comparison or limiting argument is certified by these tests.
