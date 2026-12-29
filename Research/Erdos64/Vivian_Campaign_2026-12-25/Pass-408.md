# Pass 408 — arbitrary-price hub access to cycle banks and the residual forest rank

29 December 2026 UTC. This connects [Pass 407](Pass-407.md)'s phase-minimal maximum low-cycle packing to actual paths in its complementary low forest. The new incidence theorem handles private paths from high labels to large-phase low cycles, not just direct bare spokes, and has no upper bound on their physical prices. Its short-circuit obstruction, together with a four-cycle basis argument, gives a finite incidence count. In the residual forest a forbidden-triangle matching permits a genuine disjoint path pairing that does not spend the exterior rank on bare triangles. Combining the two counts localizes any large residual forest to exceptional cycle exits or genuine near-cycle rank on the exterior **disjoint from every packed low cycle**. A separate residue-only count bounds the same forest by actual marks on the packed cycles, not by the entire low cycle rank. These are written structural upper-vise restrictions, not an unrestricted finite ceiling.

## 1. A finite graph lemma when short circuits other than squares are absent

Let B be a finite simple bipartite graph on n sites. Suppose it has no simple cycle of length 6 through 2K (even lengths), where K>=4 and

    (5/4)^K > n.

Then B is 4-degenerate. Here is an elementary proof which does not assert that B has no squares.

First consider a connected bipartite graph F whose binary cycle space is spanned by four-cycles and which has no six-cycle. We show |E(F)|<=2(|V(F)|-1). Take the family of spanning four-cycles and join two in the same family component if they share an edge, taking transitive closure. The edge union of each family component is a complete bipartite K_{2,r}, r>=2. To verify this, start with a four-cycle. Two different four-cycles sharing exactly one edge and no other edge would have only that edge's vertices in common (a third shared vertex in a bipartite four-cycle would give a second shared edge), and their complementary three-edge paths form a six-cycle. Thus four-cycles sharing an edge must share a full two-edge path unless identical.

Inductively let the current union be K_{2,r}, with two hubs u,u' and r leaves. Add a four-cycle Q touching edge uv for a leaf v. If Q contains u', it simply uses those two hubs and two leaves, possibly one new. If Q does not contain u', then for each existing leaf w different from v, its intersection with the old cycle u,v,u',w must contain a second edge; it must therefore include uw. If r>=3 this requires Q to have at least three leaves on the same bipartite side, impossible. For r=2 the only other possibility extends the old four-cycle using v,w as the two hubs, again K_{2,3}. This proves the induction. Different family components have disjoint edge sets; their cycle spaces embed independently into that of F. Conversely the given spanning four-cycles are all in these spaces, so the rank mu of F is exactly their rank sum. In K_{2,r} the rank is r-1 and edge count 2r. Hence mu<=|E(F)|/2, and the connected rank formula proves the stated bound. If the spanning family is empty, the graph is a tree and the same bound holds.

Now suppose B has a subgraph of minimum degree at least five; take a connected component of that subgraph and root a breadth-first tree. Its induced balls F_i of radius i<=K are connected. Every non-tree edge of F_i makes a fundamental cycle of length at most 2i+1, and in a bipartite graph the length is even and at most 2i. All such cycles are four-cycles by hypothesis, and they span the cycle space of F_i. There is no six-cycle, so the just-proved bound applies to F_i. Every vertex in F_{i-1} has all its at least five neighbors in F_i. Therefore

    5 |F_{i-1}| <= 2 |E(F_i)| <=4 |F_i|.

Iteration gives |F_K| >= (5/4)^K>n, impossible. Every subgraph thus has a vertex of degree <=4. The proof allows arbitrarily many squares, including K_{2,r} blocks; it does not incorrectly apply a high-girth minimum-degree-three test to a graph with four-cycles.

## 2. High-to-cycle path incidences with arbitrary physical prices

Use the low-cycle bank geometry of Pass 407: q vertex-disjoint low cycles, fixed chosen intervals on real slots, each cycle C has at most X marks with X>=1, chosen lower A_C=D_C+j_C, and 1<=j_C<=floor((3X-1)/2). A single arc has chosen absolute sign <=3X+1. Cycles have large preceding phases as specified below, not necessarily the same phase. Let H be a set of h high labels, outside the low cycles.

Take a bank of actual paths joining H to the cycles. Their open interiors miss H and all the cycles, are mutually disjoint, and the full paths are edge-disjoint. Their contacts on each cycle are distinct (this also follows from the cubic low degree and one surplus incidence per cycle vertex). Several paths may have the same high endpoint. For each path use an actual chosen integer interval with lower w>=1 and signed cost <=P, P>=1. There is no upper bound on w, full menu maxima, or relative gaps. In particular a path of at most P logical slots with the fixed weak or bare choices satisfies the sign condition automatically. Set

    Z=3X+1+2P,     J=floor((Z-1)/2),

and choose K>=4 with (5/4)^K>h+q. Assume every retained cycle satisfies

    D_C >16 K Z.                                           (1)

Partition each cycle's cumulative lower coordinate into its at most five sectors of length D_C/4, as in Pass 407. Take one representative path per (label,cycle) pair, and independently select a sector number from the five at each cycle. Each representative survives with probability 1/5.

In the retained simple bipartite graph, a circuit of length 2k, 3<=k<=K, alternates distinct high labels and distinct cycles. Every label on this circuit joins two of its chosen paths, giving a real connector whose signed cost is at most 2P. These connector interiors are private off the cycles, including their distinct high labels. At each cycle the two contacts lie in the chosen sector. The mixed-phase sector theorem of Pass 407 therefore forbids this circuit. Four-cycles may remain and are deliberately allowed. Section 1 shows the retained graph is 4-degenerate. The edge bound 4(h+q) and expectation yield

    #distinct (label,cycle) pairs <=20(h+q).                (2)

The same bound holds for arbitrary subfamilies of labels and cycles, using the original K or a smaller appropriate one. No selected graph represents a circuit using one high label twice; the alternating incidence lift meets each high endpoint only as the one actual connecting site.

## 3. Repeated path incidences: finite multiplicity without a price cap

Fix a label and one cycle, and group all their paths by the contact sector on that cycle. Take two contacts in one sector; the short chosen coordinate arc between them has lower a<=D/4. Joining their paths through the common label gives a genuine external ear of chosen lower W=w_i+w_j and sign <=2P. Its actual long- and short-arc cycle choices have lowers

    L_l=W+D+j-a,     L_s=W+a.

Both signs are <=Z; their difference D+j-2a>=D/2>J. If both avoid dyadics, they belong to different bands, and the larger one's preceding power E satisfies E<=2D (their difference is at least E/2+1-J and at most D+j). It also satisfies E>=D, since L_l>=3D/4 and a band above D/2 cannot reach that far. Hence E is D or 2D. If E=D, we obtain

    |a-(w_i+w_j)| <= Z.

If E=2D, L_s belongs to a band at most D; writing L_l=2D+e, 1<=e<=J, shows 2a<=J+j-e, so a<=Z. This argument does not use the low-only phase-minimal replacement rule; a path via a high label is not a low cycle.

In one sector greedily select contacts in increasing coordinate order, with successive selected positions separated by more than 4Z. Each selection accounts for at most 4Z+1 original distinct integer contacts. Any pair of selected contacts has a>4Z, so falls in the first case above, with the one-dimensional contact distance differing from the sum of its two path lows by at most Z. For any three selected contacts in order, the distances are additive. The three inequalities force twice the middle path low <=3Z. If there were four selected contacts, the middle two lows would sum to at most 3Z, while their distance exceeds 4Z, impossible. Thus a sector has at most 3(4Z+1) paths. Over the five sectors a label/cycle pair has multiplicity at most 15(4Z+1). Combining with (2),

    #actual high-to-cycle paths <=300(4Z+1)(h+q).           (3)

This bound concerns genuine short-logical-length access even at arbitrarily high physical prices. It is linear in population, with coefficient depending on mark and signed-cost caps only; the phase threshold depends logarithmically on h+q. For distinct pairs alone, (2) on every subgraph gives degeneracy at most 40 by averaging. Orient by peeling with outdegree at most 40. Labels incident to at least 40(k+1) distinct cycles then admit k distinct private cycle assignments per label, all chosen cycles distinct across the bank, by Hall: at least 40k charges go to cycles per label and each cycle receives at most 40. Use the chosen actual representative path at every assigned pair. The path-to-cycle assignment does not yet give a disjoint return through each private cycle.

## 4. A nontriangle forest pairing in a maximum low-cycle packing

Return to the original opened atom and use the entire phase-minimal maximum-cardinality packing of low cycles of Pass 407 (with globally fixed interval choices). Let F denote the induced low graph after removing **all** packed cycle vertices. This is a forest, with f sites and c components. All nonmarker low anchors have original logical degree three, while the two original marker endpoints have degree at most two. Their total deficit from degree three within F is denoted d<=6.

Every edge from F to a high label or a packed cycle becomes a token at its F endpoint, recording the actual outside end. For the pairing only, attach a separate leaf to the F endpoint for each token, so the resulting trees have degree at most three. The number m of tokens is exact:

    m=3f-d-2(f-c)=f+2c-d.                                (4)

A pair of tokens gives a real path through the tree between their outside ends. The edges from F to outside are true original logical slots. If both outside ends are the same high label, a pair arising from adjacent token sites in F would give a logical triangle. We exclude this bad pair. The set of forbidden pairs of tokens is a matching: a token from u to label h cannot have two different neighboring F sites v,w each with a token to h, since h-v-u-w-h would be an actual logical square. Logical squares are impossible in this weak-slot model (an all-bare square is dyadic and an active slot gives sufficient interval). Distinct tokens to the same high label at one site are also impossible by logical simplicity.

For a tree component containing m_T tokens, subdivide any edge of its token-leaf tree and root at the subdivision. All nonroot vertices have at most two children and the root has at most two. If the tree has fewer than three tokens, no group need be selected. Otherwise select a deepest rooted subtree containing at least three remaining token leaves. Its two child subtrees each contain at most two, so it has either three or four tokens. Among them there are two whose pair is not forbidden, because every token forbids at most one partner. Join those two along the actual tree path, then set aside the entire selected subtree and repeat on the remainder. The used paths have disjoint F vertices and distinct token incidences. The artificial root only subdivides one real edge and is never interpreted as an extra logical or physical edge. At most two token leaves are left at the end, so the number of good pair paths is at least (m_T-2)/4. This inequality also holds trivially for the small-token and isolated-marker cases.

Summing and using (4) gives a private collection of at least

    (f-d)/4 >= (f-6)/4                                      (5)

pair paths, **none of which is a same-high-label triangle**. A distinct-high path has at least two logical edges; a same-high closed path has at least four, as required by the earlier near-rank connector argument. Equal cycle nodes are handled using real return ears, not by declaring the projected loop itself a physical cycle. Different paths may meet at a high label, but their interiors in F are disjoint. On a packed low cycle all contacts are distinct (one spare incidence), so path supports meet that cycle only at their own endpoints. All token paths avoid the packed cycles in their interiors and are therefore legitimate for the phase-minimal return exclusion, when they return to their own low cycle. A path with more than P logical edges uses at least P distinct F sites in its interior, so at most f/P selected paths have this length. This pairing does not treat a shared forest vertex as multiple private branches.

## 5. The exterior-only near-cycle rank inequality

Select q of the packed low cycles as good large-phase cycles, with marks <=X, D_i>16KZ for the Z below. Let b denote the total number of logical sites on all the other packed cycles (exclusions for phase or marks, including bare triangles if applicable). A token path touching an excluded cycle costs at least one of its token contacts. Each such cycle site has at most one external surplus incidence; consequently at most b of the selected paths meet excluded cycles. The remaining paths have ends among H and the good cycles.

Fix integer P>=8. Let

    Z=3X+1+2P,
    K>=2 max(2,ceil(log_2(q+1))),
    (5/4)^K>h+q

with integer K>=4. This common K and Z suffice for both the present high-to-cycle bound and the Pass 407 mixed-cycle bank bound; the larger sign cap at a high label is already included. Retain paths of at most P logical edges from Section 4, with fixed slot intervals. Their number is at least (f-6)/4-f/P. Classify these short true paths as follows.

* Paths meeting any excluded cycle number at most b.
* Low paths between good cycles, including returns to the same cycle, number at most
      A(q,Z)=625 max(0,2q-3)(4Z+5)+q(114Z+50),
  by Pass 407 (4), (8) and its phase-minimal return argument. This is exactly the required geometry: open interiors in the complementary forest miss the **entire** packing, and chosen prices are fixed along the path. The larger sign cap Z used here is conservative for these low paths.
* Paths from a high label to a good cycle number at most
      B(h,q,Z)=300(4Z+1)(h+q)
  by (3). For two paths from one label, the actual connector via that label has sign at most 2P; no physical lower price cap occurs.
* The remaining paths are high-to-high, with possible closed loops at a high label but no three-edge triangle. All these paths lie in the actual subgraph on H union F, excluding every packed low-cycle vertex. Apply [Pass 378, Section 1](Pass-378.md#1-actual-short-connectors-provide-a-near-cycle-rank-test). Define L_h=2 ceil(log_2(h+1))+1 and J_h=max(1,floor((P L_h-1)/2)). Write R_ext for the binary rank of logical vectors of genuine near-cycles of offset at most J_h in the **actual exterior H union F**, using full private real slots. The number of high-to-high paths is at most 2h+R_ext.

Combining these four actual support counts with (5) proves

    (1/4-1/P) f
       <= b+A(q,Z)+B(h,q,Z)+2h+R_ext+3/2.                 (6)

In particular at P=8 the coefficient is 1/8. This localizes the remaining rank to the exterior, not the entire graph or internal cycles of private bodies. If b+(X+P)(h+q)=o(f) in a growing family at the indicated phase thresholds, (6) forces R_ext=Omega(f). The assumption of the small coefficient terms is not proved for arbitrary minima. If q=0, the good-cycle path terms can simply be set to zero.

There is also a concrete support form of the same obstruction. Let m_H be the number of selected actual high-to-high short connectors. In their projected multigraph on H greedily remove entire projected circuits of length <=L_h until there is no such circuit. The residual simple graph is 2-degenerate by the Pass 378 breadth-first bound and has at most 2h edges. At least (m_H-2h)/L_h circuits are removed. Each lifts to a genuine near-cycle of offset at most J_h, because all input paths are actual with sign <=P, loops have logical length >=4, and each projected edge has its own support. The lifted near-cycles are edge-disjoint and vertex-disjoint off H. All lie outside the **entire low packing**, not just outside one fixed cycle or phase. This is stronger geometric information than a global rank statement, although the circuits can still share high labels.

For the complete opened atom, when the good cycles also satisfy the hypotheses of Pass 407's all-bare-spoke incidence count, their total logical order is <=Xq+10(4X+8)(h+q). (The present stronger large-phase threshold covers that earlier label-side threshold if K is also taken >=2t with 2^(2t)>=h+1.) Thus

    n <= h+b+Xq+10(4X+8)(h+q)+f.

Together with (6) this is an explicit conditional size bound independent of the physical connector prices. It still depends on the population of actual high labels, the low-cycle packing, excluded cycle sites and exterior rank. It does not assert those parameters have been capped.

## 6. Independent direct forest order bound by the marks on the packed cycles

The terminal-run incidence peeling of [Pass 405 and its residue-only addendum](Pass-405-Addendum.md) also gives a different order bound for F, without any rank term or large-phase prerequisite. Retain notation h for the full high set, f for F, c_F for its component count, and let m be the number of actual **low-low** edges from F to the packed cycles. This is different from the total external token count (4). Write S_F for the shared low sites with two high neighbors, U_F for unlabeled low sites with no high neighbor, and B_F=U_F+S_F+#marker-sites-in-F for nonterminal low sites in F. The original low degree of the other low sites is two, that of S_F is one and U_F three. Therefore the exact degree identity is

    U_F-S_F+sum_markers(deg_low(v)-2) = -2c_F+m.

The original marker low-degree deficit from two is at most four in total. Hence B_F<=2S_F+m+6-2c_F, and S_F<=3h-4 by Pass 364. The latter bound is not applied to arbitrary chosen label sets as if all other sites were cubic.

The exclusive-terminal subgraph of F consists of paths or singletons, since F is a forest. Each such path uses two original low boundary incidences into a nonterminal of F or a packed cycle; their count is at most (3B_F+m)/2. Omit their at most 3B_F+m terminal ends, and the P404 charged exception set within F, of size E_F<47h. Remaining clean runs are pieces of the original P404 alternating rails with bare spokes. The original omitted path ends, if retained in F, are already ends of these residual terminal paths; no hidden exception term is needed. There are at most (3B_F+m)/2+E_F such runs. Apply the P405 residue-only peeling to the full high set, p the least dyadic >=4t with t least positive 2^(2t)>=h+1. Each label and run receives at most 2p contact charges, so

    f <= (3p+4) B_F + (p+1)m +(2p+1) E_F +2p h.

Inserting the bounds above and conservatively dropping the negative component term gives

    f <= (114p+71)h +(4p+5)m +18p+24.                      (7)

Every unmarked low vertex of a packed cycle is an exclusive terminal whose two low neighbors are already used by that cycle. Thus every low-low edge out to F must use one of the marked packed cycle vertices; each has at most one surplus incidence. If M_C is the total number of marked sites **on the packed cycles**, then m<=M_C. Formula (7) bounds the residual forest by actual high anchors and packed marks rather than by the entire original low cycle rank or arbitrary physical slot prices. It holds for any maximum disjoint low-cycle packing (no large-phase or phase-minimal tie-break needed here). The exterior rank bound (6) and the direct mark bound (7) are separate valid estimates; use whichever is stronger. In particular neither uses the entire size of private children as a count of logical vertices.

## 7. Open target and controls

The new arbitrary-price access bound (3) extends the all-spoke count of Pass 407 to independent connecting paths through the complementary forest, which need not start immediately at their label. The nontriangle pairing ensures that the rank in (6) represents genuine dyadic-near cycles, not a bare triangle population. Equations (6)–(7) separate the low-rank escape into packed marks, small/excluded phases, high-label population, and genuinely independent exterior return paths. The remaining task is to show that these simultaneous terms cannot grow in an actual first failure, or use the exterior cycles with separate supports to force a strict smaller ordinary body; no such general transfer follows just from a local link count. Mabel's dense independent band and complementary contraction arguments remain separate available inputs. This pass does not imply a numerical unrestricted logical circumference or physical vertex ceiling.

[Pass408Control.js](Pass408Control.js) and [receipt](Pass408Control.json) independently check small bipartite balls with four-cycle fundamental bases and no six-cycles, K2,r block fixtures, high-label pair metric arithmetic with large prices, monotone contact inequalities, forest pairing with forbidden triangle matchings, support disjointness and the external-incidence ledger. These finite checks exercise the written constructions, not an avoiding-graph census or a new Lean formalization. Branch heads unchanged at start: Mabel 109dba464184e0fd5e8f71c8ccc4e1301ee9707e, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf. **Unrestricted problem remains open.**
