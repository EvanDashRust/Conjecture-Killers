# Near-total short exits at a low price with no long interval

2 January 2027 UTC. This is a signed version of [the punctured geodesic argument](radial_apex_modulus.md). The reference path need not be geodesic in any deletion, or maximal. We work at an **attained** price having room above it for additions. After a small exceptional deletion, interlacing chords admit a three-color argument and every local open component must see a remote label quickly. The estimates apply even at the expensive private arms in [the single-deletion problem](radial_apex_arms.md).

## 1. Statement

Take a growing simple dyadic-free 2-connected graph X of order \(n\le2N\), with strict numerical comparison below N and \(\tau_s(X)=0\) at \(s=n^{o(1)},\ s\ge3\). Work on a connected nonempty full open set U with two different exterior neighbors and \(|U|+2<N\), with a true exterior bypass. Use the inputs of [the adjustable wave](shared_anchor_wave.md#2-a-short-witness-with-one-unblocked-tip), including [the finite private network](finite_private.md#1-local-lemma), [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) and the [ordinary unit theorem](../../astra63/spare_unit.md). Take X at bounded original low count.

Let P be a genuine proper path on U between the exterior neighbors, of price \(m\ge n^a\) for fixed \(a>0\). Suppose for an integer \(k=n^{o(1)}\) that **no** consecutive interval of width k occurs among the proper prices through \(2m\). This is a restriction only at low prices. For any fixed \(0<\rho<1/2\) put \(B=\lfloor m^\rho\rfloor\). Fix any large integer \(g_0\), above an absolute threshold chosen in §4. There exist

* an interval I of P with \(\Omega_{g_0}(m)\) sites missing both terminal sites,
* a set Y of sites of X, possibly meeting P, with
\[
                       |Y|=O_{g_0}\big(B(B+k)\ln(2B)+R\big),
       \qquad R=\lceil C_{g_0}s\ln(2n)\rceil,\qquad
                           |Y|=o(m),
\]
* an integer \(g>g_0\),
* the further guarantee that the B-collars of all sites in \(Y\cap P\) on P together cost \(o(m)\) positions,

with the following properties.

1. Take any subinterval of I missing Y, of at most B edges. Every simple replacement between its ends of cost at most B, missing Y and having no P contacts outside that interval, agrees in price modulo g with that interval.
2. In \(X-(V(P)\cup Y)\) take **any** component W adjacent to a position x of I farther than B in P coordinates from its ends and all sites of \(Y\cap V(P)\). For each such incidence of a component W, there is a true path from x of price at most R with nonempty open part in W, ending either in Y or at a P position of displacement greater than \(\lfloor B/2\rfloor\). There is no prescribed first edge at x.
3. All but \(O(|I|/g_0)+o(m)\) positions of I have such a short exit, now also allowing a single chord or an edge to Y. The coefficient of \(|I|/g_0\) is absolute. Distinct starts need not have disjoint supports or distinct destinations.

The second property concerns every incident **component**, with any number of contacts. A component called large on the basis of its unrestricted prices cannot evade it by having very expensive routes to another point of P.

## 2. One reserve and a flank of P

There is a real exterior bypass of cost at most s. In fact parity of the true incidences into U at one pole is nonzero on the cycle space by using the given bypass. A short generator witnessing this parity must traverse U between the two poles, and its other arc gives the required exterior. The bypass is only used to justify the working wave.

Use [the one-witness selection](shared_anchor_wave.md#2-a-short-witness-with-one-unblocked-tip) at the fixed correction count \(g_0\). This step uses §§2–3 of that proof, **before** any assumption about a forbidden band of fixed width there. Block a sufficiently small fixed positive fraction of positions at either end of P. The rank loss is zero here and \(1+z+s\ln(2n)=o(m)\) at original low count z. We obtain a simple P ear from a central site to a different site of P. It gives an integer interval of width \(g_0\) at costs at most R and on a union of supports of order at most R, after increasing the fixed coefficient. Its open part stays in U off P, with all these choices. Substitution on P leaves a whole flank of length \(\Omega_{g_0}(m)\) unchanged, using the flank before the central site if the other site is later and the one after it otherwise.

Fix I strictly inside this unchanged flank, of comparable length. Place every site of the reserve support including its two P ends into \(Y_0\). All choices on the reserve avoid I. The terminal price including the highest reserve option is at most \(m+R\). Other changes will use only the indicated I interval and real paths missing \(Y_0\).

## 3. Greedy groups of changes, allowing both signs

Consider all replacements as in property 1, for now with \(Y_0\) in place of Y. For nonzero price difference use its absolute value d, an integer in \([1,B]\). Its support consists of the original closed interval and the entire alternative, with at most \(2B+2\) sites. A disjoint family of these supports is independently usable with the reserve. Each replacement stays inside U, since it has no P contacts outside the indicated interval and leaving U would require a terminal. Use the cheaper of the two choices on each changed interval as baseline. This gives optional increments d, including when the **original** portion is the more expensive option.

Take
\[
       J=g_0(50B+4k+10),\qquad l=1+\lfloor\log_2 B\rfloor .
\]
Attempt J successive groups, always taking each new support disjoint from all earlier ones, including earlier members of the current group. In a group start with any available nonzero difference. Until its running gcd is at most \(g_0\), choose a further difference not divisible by that gcd. Each step after the first reduces the positive gcd by a factor of at least two. Thus a group takes at most l supports. Stop the whole construction immediately if any required choice cannot be made.

Suppose all J groups finish. At least \(50B+4k+10\) have a common final gcd h, with \(1\le h\le g_0\). For each of those groups use the normalized menu
\[
                         \{0\}\cup\{d/h:d\text{ in that group}\}.
\]
These represent using at most one optional increase per group. Each has gcd one, width at most B, and at least two entries. Write W for the sum of their widths and K for the sum of their cardinalities less one per group. Then \(W\ge K\ge50B+4k+10\). By [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) in the normalized units, all integers in
\[
                        [12BW/K,\ W-12BW/K]
\]
occur. Its integer width exceeds k since \(12B/K\le 12/50\). In actual units this is an h-step progression. The reserve of width \(g_0\) covers the intermediate residues, giving an interval of width at least k. The common cheaper baseline is important when the original changes have mixed signs. All prices are at most \(m+R+JlB<2m\) for large m. This is impossible.

Thus the procedure stops. If no nonzero difference remains take \(g=g_0+1\). Otherwise the unfinished group has running gcd \(g>g_0\) dividing every remaining eligible difference. Put all selected supports in Y along with \(Y_0\), including the unfinished group. This proves property 1. Besides the total size bound \((2B+2)Jl+R\), observe that every selected support meets P in **one interval of at most B edges**. Even after taking B-collars on P this costs at most \((3B+1)Jl+2(2B+1)=o(m)\) positions, since \(Y_0\) contains only the two reserve ends on P. A charge of B times the entire order of Y would give an unnecessary loss.

## 4. Every incident component gives an exit

Fix x as in property 2, with a component W incident to it. Write C for the P interval of radius \(\lfloor B/2\rfloor\) centered at x. Use \(V(P)\cup Y\) as labels. No label in C lies in Y. Every proper path between two different C sites with open part in W and price at most B must agree modulo g with their P displacement.

Suppose there is no exit of property 2 at x through W. Grow the [local open wave](radial_apex_fresh.md#3-grow-the-open-part-ending-each-passage-at-its-own-labels) on W from x. Here are the needed details for these labels.

* A short X generator of odd parity on the incidences from x to W exists by 2-connectivity, since x also has a P edge. Its portion from x through W to its next label is a proper path to a different label costing at most s. Start with that path.
* At any ordinary site of the current test with a missing X edge, a short generator gives a mixed turn, by the same parity argument. When there are two or more labels on this generator add the portion between successive labels containing the turn. Otherwise add the whole generator. Use one such addition per missing star, starting from the same test in a round.

* After j rounds every ordinary site and each used label other than x can be reached from x through W at cost at most \((j+1)s\), since each new portion attaches at a previous ordinary site and can be followed up to its labels. The open part stays connected. Every tested edge lies on a proper path between two **different** labels of cost at most \((j+1)s\). For a whole new cycle with at most one label, splice the desired edge into an old witness at consecutive hits and split at the possible new interior label, retaining that edge. Other additions are already proper paths. These are the [two wave invariants](radial_apex_fresh.md#3-grow-the-open-part-ending-each-passage-at-its-own-labels).

Until this bound exceeds \(R/2\), all used labels must be in C by the assumed failure at x. There is a useful tripod bound even though P need not be shortest. In a test with v ordinary vertices choose an incident foot for each used label. An ordinary ball of radius \(2l\) in this test contains feet of at most two distinct labels if \(8l+4<g_0\) and \(8l+4<B\). Otherwise append the three label incidences as leaves of a shortest-path tree in the ball and prune to a tripod. Write a,b,c for the contacts in their P order. The three tree prices between leaves are at most \(4l+2\), so by property 1
\[
                  d(a,b)+d(b,c)-d(a,c)\equiv0\pmod g .
\]
The left hand side is twice the positive middle leg. It is less than g, since that leg is at most \(4l+2\) by the bound on each complete tree price. This is impossible. Thus the number of labels is at most \(2+2v/l\), by a maximal \(2l\)-separated family of feet and its disjoint l-balls, each of size at least l when there is more than one center.

Mark all labels and all ordinary sites missing a star. Choose l sufficiently large for [the bounded private network](finite_private.md#1-local-lemma) at one unit, then \(v_0\) sufficiently large to absorb the additive constants. Choose \(g_0>10(v_0+l+1)\). For \(v\ge v_0\), unless that lemma applies, a fixed positive fraction of ordinary sites must have missing stars, since the label count is small. Every open star in W is full in the original graph, as W lies wholly inside U. The test has \(O(v)\) edges by the strict comparison at order below N. Every new edge is counted at most twice in the mixed turns, so we get a fixed factor of edge growth. At smaller v the number of edges is bounded and at least one is added until saturation. Thus within \(O(\ln(2n))\) rounds, either we have the bounded private network or a saturated test with \(v<v_0\). The coefficient in R can cover these rounds, the initial path and all the extra constant costs.

For a bounded private network, choose a tested edge at an open site of the network. Its proper witness must traverse the network between its two contacts since all labels are marked. Replacing the traversal gives two prices through B differing by one with fixed different C ends and no other label contact. This contradicts property 1. At small saturation the entire W and all its incidences are present. It has at least two contacts by the initial witness, and cannot have three by the same tripod argument on its whole tree, of bounded size \(v<v_0\). With just two labels it is a genuine full two-contact piece of strict order. The [ordinary chain and unit argument](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece) again gives a unit change, now at cost at most \(v_0+1\). This proves property 2.

## 5. The number of short chords

Let J be any interval as in property 1 with b edges. A chord from a to c in J, in coordinate order, satisfies \(c-a\equiv1\pmod g\), hence \(c-a\ge g+1\). For two interlacing chords from a to c and from b' to d with \(a<b'<c<d\), replace the section from a to d by the first chord, the reversed P portion from c to b', and the second chord. Its price is \(2+c-b'\le d-a\le B\). The two chord congruences and property 1 give
\[
           2(c-b')\equiv0\pmod g,\qquad
                   b'-a\equiv1\pmod {g/\gcd(g,2)} .
\]
Color each chord by a proper three-coloring of the cycle of its left-tip residues modulo \(g/\gcd(g,2)\). Chords of one color cannot interlace.

In one color order the chord intervals by inclusion, taking intervals of P edges. This is a laminar forest, with common tip sites allowed. Each leaf costs at least g edges. A unary interval costs at least g edges outside its unique child, since their lengths are distinct and congruent. All the edges so charged are disjoint. Branching intervals are fewer than leaves. Thus at most \(2b/g\) chords occur in this color, or at most \(6b/g\) in total.

Partition I into groups of \(\lfloor B/2\rfloor\) successive sites, allowing a smaller last group. Each chord of displacement at most \(\lfloor B/2\rfloor\) lies in a union of two consecutive groups when both tips belong to I. Sum the bound on those unions missing Y. Their total edge length is at most \(2|I|\). The excluded unions and the B-collars of all deleted P sites and the two interval ends cost \(o(m)\) positions by the B-collar count in §3. Thus at most \(24|I|/g+o(m)\) positions are affected by a short chord or these errors.

Every remaining site has a third incidence by fullness. A chord there already has the required displacement. An edge into Y is allowed directly. Any other incidence goes to an ordinary component considered in §4. This proves property 3. In particular these estimates distinguish a direct edge to a deleted label from a proper component route. They do not assert a power price or a simultaneous assignment at the resulting destinations.

## 6. Actual scales

In [the private-arm alternative](radial_apex_arms.md#5-no-early-long-interval-on-any-of-the-same-pieces) take a price m in a fixed small constant range comparable to the turn, with twice the price still in the denied band. It exists by [the low-price crossing in the rigid reduction](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece). The width cutoff there is subpower at bounded original damage and polynomial turn. The conclusion here applies directly on each chosen proper path in that range. It also applies to the low paths exposing [a rigid occurrence](radial_affordable_rigid.md#5-transferring-the-rank-and-the-short-route-charge) when tested in that occurrence. Its full interior is a connected open part, or use the connected component carrying the path. Every proper passage extends at cost \(o(D)\) outside the occurrence and its chosen m is \(o(D)\), so all the \(2m\) tests are licensed by the original width denial.

## Finite controls

[The signed and geometric checks](radial_signed_geometry_check.py) and their [receipt](radial_signed_geometry_check.txt) cover label-cycle chains, repeated physical walk vertices, the allocation of private gaps to individual simple cycles, common signed baselines and chord colors. The generated fixtures check those operations without assuming that the sample graphs are dyadic-free.

[The four-price regression](radial_four_check.py) and [receipt](radial_four_check.txt) test grouped normalized interpolation, isolated signed deviations, tripod identities, chord reversals and laminar representatives. They check finite steps only.
