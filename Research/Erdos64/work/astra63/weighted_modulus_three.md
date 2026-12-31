# Unbounded actual endpoint prices cannot sustain a three-divisible expander with modulus three or six

31 December 2026 UTC. A written application of [weighted pruning](bare_expander_core.md), the [stable path theorem](stable_expander.md), [actual access with a donor](donor_color_entropy.md#2-the-scale-tests) and [the two-link avoidance test](outside_residues.md#two-slots-and-an-actual-shared-label). The donor is used in a smaller comparison. None of its edges is charged as a path in the original graph.

## 1. Setting

Let a simple logical graph on n sites, of vertex expansion at least \(1/t\) for sets of size at most half, have genuine physical slots as in [the ordinary model](general_pole_geometry.md#physical-bodies-and-decomposition). Its full expansion is simple, dyadic-free, and strictly below the one-defect comparison order N. Each slot has private interior, full physical degrees internally, and is a bare unit or a genuine ordinary block chain with its actual exterior placements. All but at most \(n^{.98}\) logical sites have full physical degree. Require
\[
              (\log_2(2n))^4\le t\le n^{1/1000},\qquad
              \log_2(2+\max_e p_e)\le t^4                         \tag{1}
\]
where \(p_e\) denotes true slot maximum. In particular this permits polynomial prices, and the bound on the logarithm permits more. A bound only on the number of occupied dyadic ranges of the maxima is used in the preliminary pruning. The distinct dyadic **offers** in the last argument need their own bound.

Apply [the bare block theorem](bare_expander_core.md#1-result). Its ordinary constants follow by adding the ordinary linear count and two-unit margin on the genuine raw terms with their actual leads, as in [the preliminary result](weighted_core_cut.md). Retain the logical induced graph J, of order \(n_0\ge n-t^{145}\) and expansion at least \(1/(4t)\). Apply [the stable path theorem](stable_expander.md#statement) to the **unweighted** graph J at \(R=\lceil3\sqrt t\rceil\). Then \(R\gg\log(2n_0)\), \(R^{1000}\le n_0\) eventually. Let E be its cleaned graph, T the central simple 3-connected skeleton there, H the stable modulus and \(\phi\) its anchor potentials. Use K for all logical sites omitted from the initial graph in reaching E, so \(|K|\le t^{165}\) eventually.

Every path in E between anchors is in the large block of J. Indeed the expanded central skeleton with all its through links is 2-connected and has more than \(4t+1\) vertices, and no path between block sites can leave that block. Thus every such path uses **only real unit edges**. In particular the stable theorem supplies genuine paths at all the prescribed lengths. A small branch of E at just one joint need not be bare. By [the cycle consequence](outside_residues.md#fixed-returns-and-the-cycle-spectrum), H has an odd factor greater than one. In fact a sufficiently long cycle in E meets the anchor block, so is bare, whereas at a power-of-two modulus the interval in that result would contain a dyadic. Put
\[
                             d=H/\gcd(2,H).
\]
All through prices on every link are multiples of d and agree modulo H. Write the latter common residue as \(\phi(a)+\phi(b)\) on a link ab. Here \(2\phi=0\), \(3\le d\le H\le40R^2\). We prove
\[
                              d\ge5.                             \tag{2}
\]
We also give the precise obstruction at larger moduli. The conclusion concerns the stable modulus after pruning. It does not assert a numerical upper bound on the physical sizes of the deleted slots.

## 2. Many disjoint links

Use the central link with its two poles, its interior vertices and all branches hanging at such interior vertices in E. This has at most \(20R^2\) sites by the stable theorem. Exclude links whose interiors, including those hanging parts, contain any of the original low sites. All remaining links will be called clean. Distinct links have disjoint open parts. All are nontrivial in the bare block, since d divides each price and \(d\ge3\).

There is a matching of at least \(n^{.97}\) clean links. Otherwise remove the anchors of a maximal such matching and also both ends of all excluded links. This removes \(O(n^{.98})\) sites. No surviving component contains two anchors. If there is a giant, remove also its sole possible anchor. No giant can remain. More explicitly, before that last deletion all nongiant components together have size \(O(R^2 n^{.98})=o(n)\), and after the last deletion the former giant splits into pieces each of size at most \(20R^2\). This contradicts the giant assertion after all those deletions. Thus the matching exists. We only need the small bound on the pieces split off the former giant, not on the other components.

For any collection of more than \(R^{10}\) matching links one can choose two e,f whose entire open parts can be avoided together on a prescribed path between any selected anchor of e and any selected anchor of f, with the stable residue and length interval
\[
                                [R^{40},n_0/R^{14}].              \tag{3}
\]
Indeed [the two-link test](outside_residues.md#two-slots-and-an-actual-shared-label) gives e,f with \(T-e-f\) 2-connected. The avoided set contains at most \(40R^2\le R^{10}\) sites. Surviving anchors stay connected after any further one-site deletion, losing at most an additional edge or vertex in the skeleton. They are too numerous to fit in a small component, so the endpoint test applies.

## 3. A genuine single exiting path

Order the two poles of a clean link as a,b. Its through graph F consists of the logical a,b passages within the link. Each edge of F is bare by Section 1. Each component in the open part off F attaches to a single joint on F by the block chain. In the link convention of [the central skeleton](stable_expander.md#the-physical-graph-and-its-skeleton) the attachments are at **interior** sites. No outside incidence of the link interior is lost except to K.

At a bivalent w of F different from a,b there is a path from w to an actual K label, disjoint from F after w and with no earlier K visit. Indeed w has another direction from its full physical degree. It leads by a slot to K or into an attached component. Such a component must itself see K. Otherwise keep it, its incident slots and the joint, pruning the latter if a leaf. All the interior sites would be full and the order strict, contradicting N. Choose a simple logical path to the first K hit in this way, of at most \(20R^2+1\) steps. Its whole slots are available. Even if this path is inside a much larger attached component we use only the fixed actual slot list. No fold of several K labels is required.

Take \(S=\lceil R^{45}\rceil\). If the exit path is entirely bare use its true cost c directly. Otherwise obtain a genuine price
\[
                    c=Q-\sigma,\qquad S\le\sigma\le v S           \tag{4}
\]
with Q dyadic and v bounded absolutely. Here is the order check. Use the actual nonbare terms on that path as k raw bodies with u units. They have \(u\le k+20R^2+1\). Choose one ordinary donor of bounded order v from [a bare leaf](donor_trim.md#setup). Place fresh copies of the k bodies and S donor copies cyclically with \(\min(k,u)+S\) unit joins and identifications at the rest. All its sites are full, no edge is duplicated and it has strictly smaller order than N. In detail the original path support uses \(\sum_i(v_i-1)+u+1\) sites where \(v_i\) are the raw orders. It omits all but \(O(R^2)\) of the n logical sites. The comparison order \(\sum_i(v_i-1)+\min(k,u)+Sv\) therefore fits. A forced dyadic traverses the ring, giving the original arm price c with discount \(\sum_j(1+l_j)-(u-k)_+\) where \(l_j\) are the donor transits. This proves (4) with the original tips and no rearrangement of the real arm. By (1) there are \(O(t^4)\) possible dyadics Q, even though their magnitudes have no such bound.

## 4. Three residues with one exit

Let w be visited at position i of a bare through path of length p from a. The two approaches to w have price i and \(p-i\). Assume two matching records with the same p, i, potential at a and actual terminal K label. By (3), once we have the two suitable links, we can spend any price in (3) of residue \(2\phi(a)=0\) between the two a sites. The same holds between the two b sites by the common p, and the residue between a on one and b on the other is p. With the two approaches and the two exits added, the possible cycle residues from these three choices are therefore
\[
                       c_1+c_2+\{2i,-2i,0\}\pmod H.             \tag{5}
\]
Here \(2p\equiv0\), and the two exit arms meet only at their one common actual label. All interior spokes and approach arcs avoid the long return by deleting both open parts in (3). Each such cycle is simple.

In the nonbare case keep a common Q and a common \(\sigma\bmod H\), allowing the actual discounts to differ. The target \(2Q\) is attained whenever
\[
                           \sigma\equiv 0,\ i\ \text{or }-i\pmod d.   \tag{6}
\]
Indeed this is exactly (5) for that target, since \(H\mid2x\) means \(d\mid x\). The required long price is \(\sigma_1+\sigma_2\) minus the two actual approach lengths, at least \(2S-O(R^2)\) and at most \(2v S\). It is in (3), regardless of Q. For an entirely bare exit retain a common cost c. If one residue in (5) recurs on a dyadic between \(R^{44}\) and \(R^{46}\), subtracting c twice and both short approaches again leaves a valid price in (3).

Each test can first be imposed on every link admitting **some** such witness, independently choosing that witness. Then thin to the common data. There are \(O(t^{165+4} R^6)\) choices, including p, i, the one of at most two potentials at a, the K label, and either the actual short price or Q and a discount residue. Thus even allowing \(R^{10}\) links per class only \(O(t^{169}R^{16})=o(n^{.97})\) matching links are lost. The separated pair in a larger class is selected **after** fixing these data. In particular the choices of actual endpoints are respected.

## 5. Excluding d equal to three

Here H is 3 or 6. Every clean link has an internal bivalent w of F on a through path at a position i **not divisible by three**. To see this, assume the contrary. No two consecutive through bivalents can be internal on a passage, since successive positions have different residues modulo three. If F is a path, its length is a positive multiple of three and its first interior site suffices. Otherwise consider a deepest nonseries node of the [reduced decomposition](clean_strands.md#decomposition-and-clean-pieces). All its links other than the opening marker are paths of one or two edges, by the no-consecutive condition on every through passage. Congruence modulo H is inherited by substitution. A parallel node would require two lengths equal modulo H, hence equal. Two units duplicate an edge and two two-edge paths give a square. At a rigid node, an internal band edge exists and its weight l satisfies \(H\mid2l\) by the [interior identity](two_differences.md). Thus three divides l, impossible.

Use this w in Section 3. With a nonbare slot, the three alternatives in (6) cover **every** donor discount. With bare cost c, the values \(2c+2i,2c-2i,2c\) contain all the even residues modulo six, hence also all residues modulo three. There is always a dyadic in the required interval. Section 4 excludes all but a negligible part of the matching, a contradiction. This proves (2).

## 6. A quantitative condition at a larger d

For any actual exit path through w, let C be any collection of available prices \(Q-\sigma\) at one dyadic Q with \(S\le\sigma\le vS\). A retained record must avoid **all** the modular hits
\[
             \sigma+\sigma'\equiv 0,\ 2i,\ -2i\pmod H
\]
for discounts in that collection, including repetitions. Indeed fix the two witnesses if present. Thin by their two residues instead of just one. This costs at most an additional H, still negligible. The two options are then used on different copies with the same endpoint data. Thus the set of available discount residues translated by either i or \(-i\), taking the union, is disjoint from its own negative. It has at most \(\lfloor (H-1)/2\rfloor\) members.

This obstruction concerns real prices at one fixed exterior label, not abstract costs at a formal merged vertex. The three-residue test alone leaves \(d\ge5\) open.

The [arithmetic controls](check_weighted_modulus_three.py) and [receipt](check_weighted_modulus_three.txt) test the residue alternatives, set reflection and discount inequalities. They do not verify the physical expansion, projection, degree or shell hypotheses.
