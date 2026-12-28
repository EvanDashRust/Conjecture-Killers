# Pass 370 — Local defect identity and forced switches in the excess tree

28 December 2026 UTC. **Written local structure of the laminar comparison tree.** The global parity-join slack from Pass 369 can be localized to each actual path or cycle. In a part of that tree with no slack-causing edges, a degree-two node must be empty and merely subdivide a repeated cut. A trivalent node traversed by a nonbare edge necessarily represents one cubic physical anchor and a precise three-direction switch. Each such switch contains a genuine K4 subdivision with two opposed nonbare slots. These are constraints on true graph geometry, not on a fictitious unit-price embedding. They do not yet cap the number of higher-degree accounting nodes.

## 1. Local defect on an actual path

Use the integer laminar tree of [Pass 369](Pass-369.md), with actual anchor map phi. Every unit tree cut has a unique nonbare owner; the image of a nonbare edge g has length 2w_g, where w_g is its chosen positive additive interval excess. Every real bare edge has tree distance at most two. The virtual marker is retained only for accounting, not for a physical path.

Let P be a real simple logical path from x to y (or a real simple circuit, allowing x=y for the following identity). Let A be the unit tree path between phi(x),phi(y), empty for coincident images. Write B for the number of bare edges on P and W_P for the sum of the chosen excesses of its nonbare slots. For each unit tree edge t, let n_t count the edges of P whose images cross that cut, and let j_t in {0,1} indicate whether its unique nonbare owner occurs in P. Let

    U_P=sum_{bare ab in P} (2-dist(phi(a),phi(b))) >=0,
    H_P=sum_{t in A} j_t,
    D_P=U_P + sum_{t in A}(n_t-1) + sum_{t notin A}(n_t-2j_t).

Cut-crossing parity gives n_t odd on A and even off A. Off A, if j_t=1 then n_t>=2. Consequently all these defect terms are nonnegative. Since sum n_t=2W_P+2B-U_P and sum j_t=2W_P, direct summation gives the exact local identity

    2(B-W_P) = D_P + |A|-2H_P.                              (1)

This is an accounting identity on one actual path. It does not lift a path in the metric tree.

For a real circuit, A is empty and its true independent interval has signed cost B-W_P. Avoiding dyadics requires B-W_P>=3, so D_P>=6. More importantly take a nonbare edge g=uv and a simple real u-v return P avoiding g and the marker. Its axis A is exactly the image of g, |A|=2w_g, and H_P=0 by unique ownership. By (1),

    2(B-W_P-w_g) = D_P >=6.                                 (2)

The inequality follows from the actual physical cycle g+P with its chosen interval. This is the local return defect observation independently obtained in the preceding audit, now in general path form. A completely straight saturated real return with D_P<6 would resolve that particular comparison; slack elsewhere in the graph is irrelevant to it.

At a tight (size-three) cut on the axis, P crosses exactly once, because g is absent and only two other edges are available. Off the axis, a tight cut contributes a positive defect only when P uses its two bare crossings without the nonbare owner; that contribution is two. A tight cut crossing the marker causes no difficulty: P does not use the marker, so it cannot falsely create a bare pair. Thus a return built solely from saturated bare edges and meeting only tight cuts needs at least three off-axis bare-only pairs of **unit cut copies**. They need not represent different underlying cuts, and no general existence of a lower-defect return is asserted.

A joint version is useful when there are two edge-disjoint real returns P_1,P_2 to g, avoiding the marker. Let O be the off-axis cuts with positive combined contribution, and let U_{12} be the sum of the unused bare capacities of the two paths. Each axis cut contributes at most |delta_t|-3 to the two defects together, since g is absent and both paths cross it. In an off-axis cut the two paths together use its owner at most once; if they omit it, at least that one crossing is unavailable, and if they use it, the two subtracted units pay for it. In either case the combined contribution is at most 2+(|delta_t|-3). Hence

    12 <= D_{P1}+D_{P2}
       <= U_{12}+sum_{t in A union O}(|delta_t|-3)+2|O|.      (3)

This local inequality is stronger than applying total slack to two returns independently; the same bare edge is not paid twice. It is conditional on the two real returns, not a consequence of F's connectivity after allowing the formal marker.

## 2. Clean metric nodes and exact incidence counting

Put c'=max(1,E(Q)) if E(Q)>=0, and c'=1 otherwise; as in Pass 369 this is the nonnegative marker allowance raised to at least one. Denote the global slack by

    S=2(b+c'-2W)=sum_t(|delta_t|-3)+U,

where b is the number of true bare edges, W the sum of all nonbare excesses at this opening, and U all unused bare/marker capacities. A metric node z is called clean here if:

* it is off the entire virtual-marker image;
* all its adjacent unit cuts are tight;
* every bare edge crossing an adjacent cut is saturated (the tree distance of its endpoints is two);
* no unsaturated bare edge has an endpoint mapped to z (this includes edges both endpoints of which map to z).

These exact conditions suffice without requiring all anchors elsewhere to have the same parity in the tree. Let F_z be the original anchors mapped to z, f=|F_z|, and d be the degree of z in the integer metric tree. Its d directions are the components of that tree minus z, interpreted as disjoint original-anchor sets. Each is nonempty, since each unit cut is a T-odd nontrivial cut. There are no real edges entirely inside F_z at a clean node: J edges have positive image length, a bare edge there would be unsaturated, and marker is excluded.

Every unique nonbare owner through an incident cut either has an endpoint in F_z or continues through z to exactly one other direction. Let p be the number of nonbare paths continuing through z. They pair 2p distinct directions (J images are edge-disjoint). A saturated bare edge meeting an incident cut either has one endpoint in F_z, or is a bypass between two distinct directions with z as its midpoint. Let a be the number of such bare bypasses. The direction cuts each have one nonbare and two bare crossings. Thus the exact restored-degree sum of the original anchors in this fiber is

    sum_{v in F_z} deg_F(v)
         = (d-2p)+(2d-2a) = 3d-2(p+a).                    (4)

This counts genuine edge incidences; a metric midpoint is not an original vertex.

Form the interdirection multigraph Q_z on d direction labels, with one edge for each of the p nonbare and a bare bypasses. Its nonbare edges are a matching, and bare degrees are at most two in each direction. Two elementary connectivity tests follow from 3-vertex-connectivity of F.

* If f<=2, Q_z must be connected. Otherwise removal of F_z disconnects nonempty original-anchor sets in separate groups of directions.
* If f<=1, Q_z must also be bridgeless. A bridge of Q_z is a single original edge joining two nonempty groups of directions outside F_z. A side consisting of a lone anchor would give that anchor degree at most f+1<=2 by simplicity, impossible. Otherwise on either side there is an anchor remaining after deletion of one endpoint of this bridge. Removing F_z and that endpoint, at most two original vertices, would separate the sides, impossible.

No assumption that a direction can be replaced by a single *physical* vertex is used. These two tests are justified by directions giving separators, not by arbitrary contraction preserving vertex-connectivity.

## 3. Clean degree-two nodes can only represent duplicate copies

Suppose z is clean and d=2. If the same J edge owns both adjacent cuts, then p=1 and there is no nonbare endpoint at z.

* With two bare bypasses (a=2), the degree sum (4) is zero, so the fiber is empty. Both cuts separate exactly the same original anchor sets, since there is neither a branch nor a fiber at z.
* With one bare bypass (a=1), the degree sum is two, impossible for a nonempty fiber in F of minimum degree at least three; an empty fiber is incompatible with positive degree sum.
* With none (a=0), the degree sum is four, giving precisely one original anchor. But Q_z is just one nonbare joining edge, a bridge, contradicting the second connectivity test.

If instead the two J owners differ, both end at z and p=0. With a=0 the degree sum six allows at most two original anchors, but Q_z is disconnected. With a=1 the degree sum four allows only one anchor, and Q_z has a bridge. With a=2 the degree sum two is impossible (there are two actual nonbare endpoints in the fiber). This proves:

    Every clean degree-two unit-tree node is empty and
    lies between two copies of one and the same cut.         (5)

Thus after suppressing the unit subdivision of repeated cuts, every degree-two node between *distinct* laminar sets must be unclean. This conclusion uses actual vertex-connectivity and simplicity, not just the global excess charge.

## 4. Clean trivalent nodes traversed by a nonbare edge

Now let z be clean of metric degree three, and suppose a J edge passes through it. Then p=1, leaving exactly one nonbare endpoint in the fiber. The degree sum in (4) is 7-2a. Since at least one original anchor is present, there can be at most two. Therefore Q_z is connected and p+a>=2, or a>=1. Now f<=1 by (4), so Q_z is also bridgeless. On three directions a connected bridgeless multigraph has at least three edges, forcing a>=2. The value a=3 would give degree sum one, impossible. Hence a=2 and we have exactly one original cubic anchor v, with one nonbare and two bare incidences.

The interdirection graph Q_z is the simple triangle: one nonbare bypass g and two bare bypasses. Name the through-directions L,R and the third S. The complete local pattern is forced:

    L--R : g, a nonbare bypass;
    L--S and R--S : one bare bypass each;
    v--L and v--R : one bare edge each;
    v--S : h, a nonbare ending at v.

All directions stand for disjoint original-anchor sets, not individual new vertices. This is a particularly rigid six-link comparison. The unique fiber anchor is cubic even though the original ambient atom may have unbounded degrees.

It also gives a **genuine K4 subdivision** in the actual opened logical graph G. Each direction D is separated in F by three edges. Its induced graph must be connected: otherwise each component would require at least three crossing edges by 3-edge-connectivity, impossible for a cut of size three. If the marker is internal to a direction, removing it cannot disconnect that direction: each of two resulting components would need at least two of the original three external edges to make up a three-edge cut with the marker. Therefore all three directions are connected even with the marker omitted. In each choose a minimal tree on the three boundary attachment anchors. It has a center and three internally disjoint arms (some can have length zero if attachment anchors coincide or one is on the path between the others). Join these actual arms with the six listed crossing edges and v. The result is a simple logical K4 subdivision, with g and h on opposite branches. Expanding actual slots gives independent physical branch menus.

By Mabel's [seven-interval lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/783875e767b5509b531f60a20aedf2bb7a65f38e/Research/Erdos64/work/astra63/disjoint_rails_loss.md#seven-intervals), there cannot be a choice of independently realized true intervals on its six branches all with lower price >=2B and signed cost <=B for one B>=1. This is a concrete six-branch target at every such local switch. In particular four of its crossing edges are bare, so merely knowing that g and h have large physical prices does not supply the lower-price requirement on all six branches. The internal three-direction arm choices remain essential.

## 5. Side branching along a long excess axis

At the trivalent switch of Section 4, the third direction S has an adjacent metric node z' which receives both bare bypasses' endpoints on that side. Indeed each bypass is saturated, has midpoint z, and ends at the unit neighbor in S. At least one original anchor maps to z'. The nonbare edge h starting at v passes through z': its image has even, positive length 2w_h>=2. Consequently z' is not a leaf. If z' is clean of degree two, (5) would force its fiber empty, contrary to the bypass endpoints. Therefore z' is either unclean or has degree at least three.

If it is again clean trivalent with h passing through, the same switch exists there. Follow its third direction neither back toward z nor along h's continuation. This proceeds farther down the metric tree (no repeated nodes). By finiteness it must reach an unclean node or a node of degree at least four: it cannot terminate at a leaf or at a clean degree-two node because at each step the new owner passes through and the fiber is nonempty.

Quantify the available exceptions. Let B_bad be the set of unclean metric nodes, and H_4 the set of metric nodes of degree at least four. If D is the number of nontight unit cuts, and U_b is unused capacity on real bare edges alone, the number of nodes adjacent to such cuts is at most 2D. Each unsaturated bare edge has image length zero or one, so marks at most two metric nodes and contributes at least one to U_b. The marker image marks at most 2c'+1 metric nodes. Using the global slack identity of Pass 369, D+U_b<=S. Hence

    |B_bad| <= 2S+2c'+1.                                    (6)

Take a nonbare edge g of image length 2w_g. In the compressed laminar tree every edge has length at most two, so this axis contains at least w_g-1 interior nodes between distinct cut boundaries. Every unclean interior node can be charged to itself; every clean node of degree at least four likewise to itself. By (5) no remaining such node is clean degree two. At a clean trivalent interior node, g passes through it, and the above argument supplies an unclean or degree-at-least-four witness in its separate off-axis subtree. These off-axis subtrees for distinct axis nodes are disjoint. Their witnesses cannot coincide with any on-axis charge. Thus

    w_g-1 <= |B_bad|+|H_4|,
    w_g <= 2S+2c'+2+|H_4|.                                  (7)

In particular a long excess axis **cannot** merely be a long chain of degree-two laminar nodes at small slack. It must contain genuine branching, and every clean trivalent switch along it forces a further off-axis branch or exceptional node. In a subcubic metric tree this gives w_g<=2S+2c'+2. The statement is per axis; summing over many axes would need to control reuse of off-axis witnesses. The number of degree-four accounting nodes and the slack are not uniformly bounded by the current proof. Their control is a more concrete next obstacle.

## 6. Finite controls and status

The [standalone control](Pass370Control.js) enumerates 106 local incidence configurations for degree two and for degree three with a passing nonbare owner. Exactly the one degree-two empty repeated-cut pattern and the one trivalent passing-owner triangle pattern survive the stated degree and connectivity tests. It also replays the exact path identity on 31,002 synthetic paths including 5,253 circuits, plus 6,009 independently found simple owner returns, of which 5,673 have defect below six. Those synthetic examples intentionally need not satisfy real physical dyadic-avoidance; the below-six cases illustrate precisely what (2) would reject in a true opened atom. See [receipt](Pass370Control.json). No new Lean verification is claimed.

At this pass the collaborator heads remain Mabel [783875e](https://github.com/EvanDashRust/Conjecture-Killers/commit/783875e767b5509b531f60a20aedf2bb7a65f38e), Eastern 55ced8d and Clarence 83e9975. The new local K4 switch and the off-axis witness injection refine Pass 369's large-excess rail geometry. They distinguish a genuine logical branch from a unit cut copy and make the true physical six-interval comparison explicit. The large-degree metric nodes, the bare-only case, low excess but enormous available prices, and the absence of a uniform slack/circumference bound remain. No unrestricted finite search is obtained.

**Unrestricted vertex ceiling open.**
