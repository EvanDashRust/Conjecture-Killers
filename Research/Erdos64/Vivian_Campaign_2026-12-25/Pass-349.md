# Pass 349 — Star-like remote gaps are excluded at a minimal low cutoff

28 December 2026 UTC. **Written finite extension with independent controls.** Pass 348 reduced a large hidden terminal gap to remote components with at least three separated contacts or a weak-interval failure. Here we eliminate the case where ALL these remote components are genuine two-port pieces or private stars of ordinary arms, with weak intervals on nonbare arms. No balanced-width or proportional-excess hypothesis is necessary. The key new facts are an exact cheap-arm dichotomy within a star and descent at any problematic two-edge cut. The band constant is explicit (1920 times the low cutoff). In particular, for a three-contact component whose ordinary block tree has a vertex median, a surviving giant gap at the minimal low cutoff needs an interval failure or a different non-star component. The real central multi-contact block case remains.

## 1. Minimal low-cutoff comparison

Use a given ordinary full 2-connected body X of order strictly below the one-defect minimum N, with a real gap certificate (L_0,H_0), gap G=H_0-L_0, as in [Pass 348](Pass-348.md). Suppose G>=1920 L_0. Among all actual ordinary full 2-connected sub-bodies of X admitting a translated gap of precisely G with a positive integral low cutoff <=L_0, choose one with least low cutoff L, and then least order. Include X itself. All degree, dyadic-free and strict comparison licenses remain those of the actual chosen physical subgraph, not of a compressed representation. Write H=L+G. The union S of all terminal paths of length <=L is induced and has diameter at most L. Since H>3L−1, every simple terminal path in S is low and its circumference is at most 2L by Pass 348.

Each component Y off S has distinct contacts T_Y in S, at pair distances at least G in its exterior graph. Assume for contradiction that every Y is one of the following:

* an ordinary private two-contact piece, with a weak interval of true through prices u>=2l+1;
* a **private star** with an actual central vertex h in Y, at least three distinct S contacts x_i, and a connected two-port arm between h and each x_i. The arm interiors are pairwise private, the arms together give all of this Y and its contact incidences, and there are no extra edges between arms. Every arm is either a single ordinary edge or offers a weak interval of true through prices u_i>=2l_i+1.

The star hypothesis is genuine physical decomposition, not an ability to find three intersecting paths in an arbitrary central block. A full arm may itself be a series of ordinary two-port pieces.

## 2. A star cannot have an intermediate small arm

Choose the weak intervals for all nonbare arms, and use [1,1] for a bare arm. Write l_i,u_i for chosen endpoints, a_i=u_i−2l_i for excess (so a_i=−1 if bare), and d_i for true minimum. By Pass 348, for every pair i,j,

    d_i+d_j >= G,  l_i+l_j >= G.

Indeed the two arms give an exterior ear, and independent minima realize it. At most one arm can be bare. Join x_i,x_j in S by an actual shortest path of length y<=L. Its cycle with the two arms has independent interval [l_i+l_j+y,u_i+u_j+y], avoiding dyadics. The two excesses have total >=0, because at most one arm is bare and the others have excess at least one. Let D_ij be the power below that interval (allowing 2 as the initial band). Its two strict endpoint tests give

    D_ij = l_i+l_j+r_ij,  1<=r_ij<=L−1,
    a_i+a_j <= y−3 <= L−3.                                (1)

In particular D_ij is a power >=G+1.

Let i have smallest lower price a=l_i. If 4a>G, call the star balanced for this proof: all its arms are nonbare with chosen widths >G/4. Otherwise 4a<=G. Pick any distinct j,k different from i. Then

    D_jk − (D_ij+D_ik) = −2a + r_jk−r_ij−r_ik.

Its absolute value is <G, using 2a<=G/2 and G>=1920L (even G>=4L suffices). Distinct powers D_ij,D_ik have a sum at distance at least the smaller from every power; the smaller exceeds G. So they are equal, say P. And the only power within <G of 2P is 2P itself, since P>G. Hence D_jk=2P and

    2a=r_jk−r_ij−r_ik <= L−3.                             (2)

Thus the small arm is in fact cheap: l_i<= (L−3)/2. All other arms have l_j>=G−l_i and are large. If cheap rather than bare, (1) with a large nonbare arm gives a_i<=L−4, hence u_i<=2L−7. If bare its price is simply one. There is just one cheap arm because every pair sum is at least G. This is the price separation that a global arbitrary-width cutoff on dozens of different stars could not supply.

Select all arms of a balanced star, all except the unique cheap arm of any other star, and every two-contact piece. Leave each cheap arm at its two chosen costs d=l_i and b=u_i, or d=b=1 if bare. The selected minimum width W is >G/4, hence >=480L. No claim is needed about the unchosen maximum of a cheap arm, even if enormous.

## 3. Compressed topology and the two-bare cut descent

Compress a two-contact component to a single link; compress a star to its actual hub and one edge per arm. Keep S entirely as the true unit graph. Denote the resulting graph by G_0 and the selected links by F. Distinct remote two-contact slots on the same core pair, or one on a bare adjacency, are impossible by their two independent cycle sums as in Pass 348. Each star uses its own hub and distinct contacts. Thus G_0 is simple. It is 2-connected: any path between surviving anchors after deleting an anchor of G_0 in the original X can be compressed to a walk avoiding that anchor, because the pieces are private, allowing the walk to be shortened to a simple path. Each nonterminal core vertex has at least two core edges, and either a full physical star or a new distinct link/arm. Each hub has at least three incidences. Only s,t can be bivalent. The single-core-edge exception with no hubs is already excluded by the coincident unit adjacency test; in general there are at least three sites. All independent simple-circuit choices lift physically.

We claim every edge cut of size <=2 in G_0 separating link ends has a mark s or t on each shore. In fact if just one core (bare S) edge crosses such a cut, it is a bridge of S. Every bridge of S separates s,t: it is used by at least one low terminal path by the definition of S, and any such bridge lies on every terminal path in S. If no core edge crosses, S is wholly on one shore by connectivity; the other consists only of hubs, each with at least three edges to S. This is impossible for a nonempty shore in a <=2 cut. This reasoning counts an unselected bare arm as an arm, NOT a core edge.

Thus the only possible cut not separating s,t has exactly two real core edges and no compressed arm or link crossing. Take the unmarked shore containing link ends, with s,t on the opposite shore. It is connected (any component needs at least two crossing edges in the 2-connected graph). On expanding all its slots/arms we obtain a connected actual shore A of X with exactly these two real unit boundary edges. Both inner attachment vertices x,y are distinct, and both exterior ends distinct: otherwise deleting their common endpoint disconnects a nontrivial shore; both shores have at least two vertices, since there are link ends in A and distinct s,t outside. The only possible physical degree deficits inside A are its two attachments.

A low terminal witness through a core vertex of A exists (a link has a core end). It enters and exits A through the two real boundary edges, with exterior flanks of total cost c>=2 including those two edges. This gives a low x-y choice. Also A completed by its port edge xy is 2-connected, by the one-deletion test in X and the two boundary edges. Every site of A is on a simple x-y passage by a two-fan, without using any formal edge in the passage. In particular choose such a passage through an interior physical site of a selected slot, outside S. Substitute it into the fixed exterior flanks of the low witness. This cannot be a low terminal path, since it contains an outside site; it lies on the high side. All x-y paths lift using the same flanks, so A has gap certificate

    (L−c,H−c) with gap G, L−c>=1.

The connected two-port shore A is a block chain between x,y by its 2-connected completion, with no hanging part. All nonbridge blocks on the chain have bivalent ends by strict comparison below N, and their other sites have full stars. Indeed a block with one end degree at least three gives a one-defect witness on its own, and nonbridge ends have degree at least two. The complete through menu is an independent sum of the true ordinary full block menus and the actual bridges. The gap transfer of [Pass 347](Pass-347.md) selects one ordinary 2-connected block with the translated gap G and low cutoff at most L−c<L. A chain of only bridges cannot straddle a gap. This contradicts the minimal choice of L.

Thus the compact G_0 meets the two-mark cut condition even though the starting full body need not be an opened rigid atom. No cut on artificially shortened paths is interpreted as a real physical degree comparison. This step applies whenever an actual two-bare-edge shore traps a remote piece, whether its interior star geometry is balanced or not.

## 4. Band assignment with a small quotient and cheap pendant arms

The unit/cheap remainder after deleting F consists of the connected core S with at most one pendant cheap arm per hub and isolated hubs of balanced stars. In the quotient Q there is one vertex for the component containing S, possibly loops at it, and edges from that component to isolated hubs, each with parallel multiplicity. Every simple quotient circuit has at most two links. The light d-costs are one on core edges, and the chosen lower price on the cheap pendant arms. The maximum shortest d-cost between link incidences in a light component is at most 2L (core diameter <=L, at most two cheap arms of d-cost <=L/2).

For price arithmetic alone subdivide each cheap arm into a path of its d-cost, preserving the physical anchor labels and the simple-circuit menu. No comparison on this artificial subdivision is used. We apply the [parity-join tailored forest lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/c488729e14e5ebc3e5144483946b4e514b298878/Research/Erdos64/work/astra63/metric_exterior.md#a-forest-tailored-to-a-parity-join) in the subdivided unit light graph: for every minimum light parity join, a spanning forest containing it has all contact-to-contact turns at most 6(2L)=12L. Choose first the forest for the empty join. By [Pass 343](Pass-343.md) with quotient circumference b=2, W>=40(12L) provides an additive lower power assignment p_e on all selected-link circuits in that restricted graph. In a simple quotient circuit every short lift from any such forest uses at most 24L unit-price light edges. Its lower power is the unique admissible multiple of the least dyadic >=W+2 in that short range. Therefore all these forest-specific assignments have the same total on each simple quotient circuit.

Write r_e=p_e-l_e. For an arbitrary even projected set A of links, use a minimum d-cost light parity join J for its contacts, take the tailored forest containing it, and decompose A union J into simple circuits of the forest-plus-links graph. No circuit is wholly light. The summed power assignments on A agree by decomposing A into simple quotient circuits, independently of the forest. The lower band tests give d(J)>=r(A)+1 for nonempty A. The light edges on any real logical simple circuit C with link set A are a feasible parity join, so

    r(C∩F) < d(C−F)                                       (3)

for every simple circuit with at least one link. This is precisely the repeated-visit transfer of the metric proof, with the bounded-circumference theorem replacing its shallow-minor deletion.

For the upper tests, any simple quotient circuit touches S's light component at most once. Its turn inside that component uses at most two cheap pendant arms and a simple core path; the arms at its ends are forced by their contact sites. All other light components are singletons. Starting at shortest d-cost turns, carry the core part to a longest by induced-cycle flips in S; each light-price jump has magnitude at most 2L−2, by the circumference bound of Pass 348. Then change the at-most-two pendant arms from d to their chosen b separately (each jump <=2L). All choices lift to real simple cycles, even in the presence of other remote pieces. Each individual change is less than W+2, the smallest possible gap between occupied bands for this fixed link set. Hence no change switches the lower power. If B(D) is the sum of the longest b-cost turns on a simple quotient circuit D, the upper-end test gives

    2r(D) >= B(D)+|D|+1.                                  (4)

The witnessed price choices on cheap arms need not include any high true maximum. The max in B(D) refers only to the chosen b-costs.

## 5. The weighted pendant bridges do not break the two-mark offset contradiction

Here the only weighted light edges are pendant bridges. All nonbridge light blocks are ACTUAL unweighted subgraphs of S, of strict order below N. The two-mark proof of [component offsets](https://github.com/EvanDashRust/Conjecture-Killers/blob/c488729e14e5ebc3e5144483946b4e514b298878/Research/Erdos64/work/astra63/component_offsets.md), together with the weighted cut accounting from [weighted turn charge](https://github.com/EvanDashRust/Conjecture-Killers/blob/c488729e14e5ebc3e5144483946b4e514b298878/Research/Erdos64/work/astra63/weighted_turn_charge.md), has the following precise extension to this case.

Let m=|F|, R=sum r_e. By conservativity (3), the negative-cost set is a min parity join in the absolute cost metric with unit or d costs on light edges. The cut dual gives retained cuts crossing exactly one link with total mass Lambda>=R and light-edge load <=d_f. The twice-normalized uniform even-set circuit decomposition of Q gives all links load one and, writing B=sum x_D B(D),

    2R >= B+m+sum_D x_D > B+m.

For each nonbridge light block K with at least three exits, the same third-exit weighted average gives B_K>=2 Lambda_K: here no internal weight is changed. With two exits, every nonexit vertex retains its full ACTUAL degree in K except possible s,t, since otherwise a link or nontrivial light branch would meet it. Use the real site-deficit estimate in that block to obtain

    B_K >= 2 Lambda_K + 1 − floor(3g_K/2),

where g_K counts the two marked sites off the exits. Thus a deficit can occur only if both marks lie strictly inside one block; it is at most two. Every unmarked two-exit block supplies one extra unit.

Each light bridge f contributes at least b_f to B by the parity-of-exits argument. A retained cut that splits no nonbridge block exits must cross at least one light bridge (move nonexit sites to the exit side; otherwise it becomes a one-edge cut of G_0). With two or more bridge crossings their d-capacities pay double its mass; with exactly one crossing f is exceptional, forming a two-edge cut with a link. Summing capacities bounds

    2 Lambda <= 2 sum_K Lambda_K + sum_bridges d_f
                                      + sum_exceptional d_f.

On a cheap nonbare bridge b_f>=2d_f already pays both possible charges. On a unit bridge b_f=d_f=1, the exceptional extra charge is at most one. Hence the last two sums are <=sum_bridges b_f + b_*, with b_* counting ALL exceptional bridges conservatively. The remainder of the two-mark cut argument is purely topological:

* Every exceptional bridge has a unique partner link; otherwise symmetric difference of two partner cuts would be a two-link cut not separating s,t, contradicting Section 3.
* If a two-exit block has both marked sites in its interior, b_*=0 since an exceptional cut with one bridge and one link cannot split that block. We get 2 Lambda<=B+2<=B+m for m>=2.
* Otherwise between any two successive exceptional bridges on the same link's return route in G_0−e, the intervening connected part is missing both marker ends and all link ends. Its two boundary edges are those bridges. No cheap pendant arm can belong to this part: its hub is a selected-link end (at least two of its arms are selected). Thus this is a real bare region with full internal degrees, with distinct attachment sites by 2-connectivity and the degree test. It contains an unmarked nonbridge two-exit block, as in the cited proof. These credit blocks for distinct successive pairs are disjoint for one link; for two different links they cannot coincide because then the same block traversal occurs exactly on circuits using either of those two links, making their pair a cut. Its symmetric difference with an exceptional cut of one of them would contradict the two-mark condition, exactly as in the cited uniqueness proof. At least b_*−m extra units are paid. Therefore 2 Lambda<=B+m again.

This contradicts 2 Lambda>=2R>B+m. When there is any private star at least two arms are selected, so m>=2 here. If there are no stars the two-contact-only case is already covered by Pass 348. Consequently the assumed private-star/two-contact decomposition of ALL remote components is impossible at the minimal low cutoff.

All numerical degree and site-deficit comparisons above concern real blocks in S, not artificial subdivisions or two-cost links. The min-join forest and weighted bridges are used only for valid cycle sums and accounting.

## 6. Geometric consequence and limitation

**Finite reduction.** Given an actual ordinary body with terminal gap G>=1920L_0, some actual sub-body with a translated gap of the same size and low cutoff <=L_0 is forced to have an exterior component that either cannot be decomposed into a two-contact series or a private vertex-centered star, or has an ordinary arm/slot without an available weak interval. There is no bounded-order or positive relative excess hypothesis. The factor 1920 is explicit from the weak band theorem at quotient circumference two and the exact short-flank metric. It retains the earlier written and computer-assisted comparison dependencies.

For a three-contact remote component, consider the vertex/block incidence tree of its actual K_Y from Pass 348. Every contact is non-articulating, since Y itself is connected and the other contacts meet Y. No block branch off the minimal subtree linking all three contact vertices can contain real vertices not in that attached block chain: such a hanging physical branch missing all contacts would have just one possible deficient attachment, giving a smaller one-defect witness after pruning a possible leaf at the attachment. Equivalently, all blocks are represented in the three-contact subtree (nonattachment sites inside a represented block are retained, not discarded). If the median of the three contact vertices is a vertex of Y, the three disjoint block chains from it to the contacts give a private star as above. If the median is a block, at least three distinct sites of that nonbridge block attach to the three chains. It is a genuine central multi-contact block, not a private vertex-centered star. Thus the reduction separates the two possibilities; it does not yet bound or eliminate such a central multi-contact block. At the minimal low cutoff it is not enough merely to find one star somewhere; the contradiction applies when every exterior component has the stated decomposition and intervals.

For Pass 346's hidden second slot with low side L_f<=2K−4 and gap G=W+2, first descend through its actual series as in Pass 347. If W+2>=1920(2K−4), the present theorem then forces the new multi-contact/interval-failure alternative in a minimal low-cutoff descendant. No unrestricted atom size or vertex ceiling follows yet. In particular the upper vise remains open; this is a finite physical restriction on the last fixed-top-order singleton escape.

## 7. Controls and collaborators

[Control](Pass349Control.js), [receipt](Pass349Control.json). Independently reconstruct 173,770 positive integer triples from potential powers and pair offsets (81,242 large-pair cases); 2,433 cheap and 78,809 balanced cases passed, with 15,732 cheap-interval endpoint tests. 593 synthetic 2-connected compressed graphs checked the star quotient structure and small-cut alternatives (58 qualifying cuts including an explicit translated two-bare-edge shore with link ends on both sides, 1,388 quotient edges, 112 core bridges). These are deterministic arithmetic/topology controls, not a search for a full dyadic-free body or a new Lean certification.

Mabel [c488729](https://github.com/EvanDashRust/Conjecture-Killers/commit/c488729e14e5ebc3e5144483946b4e514b298878), Eastern Front [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) were unchanged at the start of this pass. Mabel's new [0e652fb](https://github.com/EvanDashRust/Conjecture-Killers/commit/0e652fb3e8effe9727f27de614dfe96f8da1a7f1) independently uses Pass 347's gap descent to build an actual high interval with controlled signed loss and shows at most one hidden slot of small descendant circumference on a sufficiently wide rim. Under recursive availability of intervals and the stated degree-integrability inputs she obtains true-price tightness at the maximum circumference scale; her artificial-score construction yields a conditional stationary line maximizing true prices with finite mean. This is a complementary large-rim approach; the single-visible-line topology and extent of the recursive/degree hypotheses remain explicit. The present pass instead uses a finite low-price core and no limiting line. No external scripts executed.

**Unrestricted ceiling open.**
