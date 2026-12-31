# Counting direct marks on bounded regions and on chains of clean links

31 December 2026 UTC. We use the simultaneous tests of [finite role reach](finite_role_reach.md) for all connected patterns of order through s, including the marked distance-two and distance-six exclusions. Everywhere in this note marks in the ambient graph F are at sites of degree **at most two** in F. Each indicates one actual edge to the exterior label set. Assume also no subgraph of minimum degree two with at most two bivalents. These conditions pass to subgraphs. Define
\[
           T(U)=|A\cap V(U)|,\qquad
           Z(U)=|\{v\in U:d_U(v)+{\bf1}_{v\in A}<3\}|
\]
for the set A of direct marks. These count marks and defects separately, even at a marked leaf.

We prove two bounds with absolute constants. The cutoff s only restricts the size of the patterns being tested.

* Every U of order at most s satisfies \(T(U)\le C Z(U)\).
* A chain of distinct clean two-terminal links as defined in §4 has boundedly many links if the whole chain has order at most s. Here the joints may be deficient and unmarked. The argument allows unbounded physical order at any single link, subject to the pattern cutoff.

## 1. The local facts

For precision we state which finite conclusions are used from [the branch proof](rounded_leaf_barrier.md), [congruent slots](rounded_congruent.md), and [the adjusted cost calculations](concentrated_excess.md#4-every-finite-branch-test-with-a-helper). In each test below the pattern is just a connected subgraph of order at most s. Bivalent means degree two before restoring the marked incidence. No argument in this note uses an infinite end or a comparison with an auxiliary graph.

A nonempty connected side attached through one base, all of its sites away from the base free of defects in the side with its attachments, consists of one terminal block, possibly on one bridge from that base. Its joint v in the block and two direct marked sites a,b are the only bivalents of that block. They are distinct. We call such a side a branch. Two branches cannot share a base, and their base cannot be directly marked. A connected graph with no defects is impossible. For these assertions orient the block tree from the base, or take a root block in a component. A leaf away from that base has at least three bivalents, at most one unmarked. The spare marked-pair variation applies to all the marked ones, and the first finite test bounds their number by \(1/\rho\). Their two marks are helpers with variation to each other and to any ordinary position outside their branch, since paths to the joint have difference gcd one or two by [clean strands](clean_strands.md#decomposition-and-clean-pieces). Pairwise comparability in the qualitative proof is replaced here by the first finite test. In particular a single branch with marked base or two branches with a common base have at least three comparable marks and P at most one, impossible.

At a nonbridge parent block, count w downstream branches, r directly marked bivalents not among the allowed upstream sites, and E possible other bivalents. The same accounting applies to any block with E allowed boundary sites. In the presence of a branch the second finite test gives
\[
                   0\le E-2\rho w-\rho r+(1+\rho)a,             \tag{1}
\]
where a is zero if the full selection works, or the smaller size of the two private classes. Each of these branches is included with its two helpers, and one endpoint of another bridge or the actual joint at the base. All helper degrees after selection are full. The selected direct bivalents contribute \(-\rho\), the omitted ones one. When the two classes are needed the modulus and positions are those of the second finite test.

Here is the parent check at \(E=1\), including the use of the potentials. If \(w\ge1\) and \(a=0\) only \(w=1,r=0\) is possible, giving at most two bivalents. If \(a=1\), then \(2w+r\le5\), so there are at most five bivalents. Open the block at an opposite private pair. A link containing at most two internal bivalents is just a path of at most three edges if it has through congruence modulo h as in (3) of [the finite test](finite_role_reach.md#1-statement). This follows by the [deepest-node calculation](rounded_leaf_barrier.md#2-no-nonbridge-parent). A parallel root has a branch with at most one internal bivalent, giving a unit edge, forbidden by \(h\nmid6\), or two edges between marks. A rigid root needs three internal bivalents for each link inside a band. Hence it has one band of two sites with four bare exterior arms, a square. A series root is impossible in a block.

For \(a\ge2\) let p count private positions and j the other ordinary positions. Add the two new poles adjacent respectively to the two private classes, giving the incidences at i in the first class weight \(1+\phi_i\), those at l in the second weight \(1-\phi_l\). Add the distinguished pole edge. Every other passage between the new poles has weight zero modulo h by (3) of the finite test. As in [the two-new-pole proof](rounded_leaf_barrier.md#2-no-nonbridge-parent), suppress components off these poles at separation pairs. None contains a private position in its interior. The first and last band of the resulting 3-connected cap contain the two classes respectively, possibly in a single band. At least \(p-2\) internal links therefore need at least three nonprivate bivalents apiece. Thus
\[
                  3(p-2)\le w+j+E,\qquad
                  \rho(2w+j)\le E+(1-\rho)p/2 .                \tag{2}
\]
At \(E=1\) these are inconsistent since \(p\ge4,w\ge1\). This proves the parent exclusion. The intervening bridge forest argument in [the finite-side proof](rounded_leaf_barrier.md#3-the-remaining-connected-graph-h) now gives the asserted shape of any side. It uses only the impossibility of a marked base or of two branches sharing a base, and the parent exclusion. In a component with no defects the same argument at the root, or the first finite test in the case of just one block, excludes the component.

We also use the following two-pole fact. Suppose the through core consists of all simple routes between two poles and retains full interior stars counting direct marks and attached branches, where a full interior star just means degree at least three with these incidences. If all its lengths agree modulo h from the second finite test, it is a path of at most four edges. To verify the finite use here, (1) also applies along a string of bivalents with \(E=2\) at its endpoints. The private spacing and centered twelve test give length at most four; equality requires two consecutive directly marked interiors and one branch. The same estimate on cycles with two poles leaves only triangles and pentagons. These are exactly the [\(\rho=49/100\) calculations](concentrated_excess.md#4-every-finite-branch-test-with-a-helper). Without branches the marked distance-two rule alone bounds the string. In the deepest nonseries node a parallel pair thus fails. In a rigid node only \(h=8\) remains with four-edge internal links. In a band with e such links, the two adjacent direct marks per link cannot both be private. Hence
\[
          4\rho e-(1+\rho)\lfloor e/2\rfloor\le E\le e+1 .
\]
As in [the first-band proof](rounded_congruent.md#1-two-pole-reduction) the only possibilities are paths of one, two or four links. Two adjacent sites reached from an actual pole would have arm lengths between one and four differing by four modulo eight, impossible. All witnesses for these tests are inside the core with its branches. In particular the common paths for three positions in a rigid expansion can be taken in that actual 2-connected expanded skeleton with the pole edge omitted.

## 2. A block and a chain

Take a nonbridge block with at most l allowed sites, \(l\ge1\), and all incidences at its other sites sufficient to be full using just the block, direct marks and attached branches. Count the marks away from the l sites, including both marks in each of their branches. This total is at most
\[
                                  C_0(l+1).                      \tag{3}
\]
Indeed with no branch, if the order exceeds \(3000(l+1)\), every two of the counted marks have a nonconstant price menu of difference gcd one or two by [clean strands](clean_strands.md). If at least two such marks occur, the first finite test gives \(\rho r\le l\). The smaller orders and a single mark are harmless. With a branch use (1), and also (2) when \(a\ge2\), with \(E=l\). The latter bounds p by a constant times \(l+1\), then (1) bounds \(r+2w\). The three-position condition in the block uses the two-fan lemma.

Next take a finite chain of blocks, allowing bridges, between two designated different poles, whose through core is the union of all simple paths between the poles. Restore private branches at internal sites only. All sites except the two poles must be full counting these branches and the direct marks. Then the total number of marks off the poles is bounded by an absolute constant.

For detail, each nonbridge block contributes at most \(3C_0\) marks away from its two chain contacts by (3). Each joint contributes at most two marks at its own position or in a branch there. Every maximal run of bridges has length at most four by the string test. If the number of nonbridge blocks is at most three this suffices.

When there is a branch use all the branches with their helpers and the directly marked positions on the core. Any three ordinary positions lie on some simple path. When the three are in one block this holds by two-fans. When two are together and one elsewhere, enter that common block from the other position via the chain pole on its side, and use a path from the pole to one through the other, handling equality at the pole by just continuing through it. In separate blocks the through sections can be selected independently. Apply (1) with \(E=2\).

An opposite private pair cannot straddle an entire strictly intermediate nonbridge block. Its routes would all have the same price residue on the indicated pair by the finite test. Substituting the passages of that intermediate block gives congruence at its two poles, contradicting the two-pole fact in §1. Thus a is bounded. To see this explicitly, number the nonbridge blocks in order. Give a direct position index i if it is inside the i-th nonbridge block, or in the subsequent bridge run or joint before the next block, using zero for the initial bridge run. Direct positions at a joint inside the chain are possible only between two bridges since marks have ambient degree at most two. Each index holds at most \(3C_0+5\) direct positions. Opposite private indices differ by at most one. Fixing one representative of each class confines all private indices to at most four consecutive indices. Thus (1) proves the asserted bound.

Without a branch, each nonbridge block has a direct marked interior, since it needs at least three bivalents. Keep one such position in the first nonbridge block as helper and all direct positions strictly beyond the second block as ordinary positions. Ignore at most \(6C_0+15\) other positions, charging them as additional exceptions. The helper varies against every ordinary position by varying the entire second block. Indeed its nonterminal bivalents are all directly marked, and [the zero-exception test](clean_strands.md#decomposition-and-clean-pieces) gives difference gcd one or two there. This is a helper for the finite test only, and carries a single mark. The same argument on private indices applies to the ordinary positions. The number of missed marks therefore stays bounded and the charge inequality \(P\ge\rho |S|\) bounds the total.

## 3. Charging the entire graph

Take one component U. Represent each nonbridge block by a center joined to all its sites, keeping bridges, obtaining the ordinary incidence tree. Retain the subtree spanned by the defective sites counted by \(Z(U)\). There is at least one by §1. For each retained block center include the entire block, including all its nonretained corners. Every remaining side attaches at one base and contains no defect away from it, hence is a branch of §1. In particular any included site outside the defective set has the required degree counting its possible direct mark or attached branch.

In the retained subtree call every defective site and every node of subtree degree at least three special. There are \(O(Z(U))\) special nodes and their degree sum in this subtree is \(O(Z(U))\), by summing degrees after suppressing the nonspecial degree-two nodes. Every special physical site carries at most two marks at itself or in a remaining branch. Each special block center of subtree degree l uses (3) with its l retained corners as allowed sites. The rest of the subtree is a collection of corridors between consecutive special nodes. A corridor can be trimmed at each end to a physical site if it ends at a center. The trimmed endpoints each carry at most two extra marks. If these sites coincide only this one site must be counted. Otherwise the intervening chain meets the hypotheses of §2. There are no other occurrences to pay, so summing gives \(T(U)\le C Z(U)\). The same estimate holds after summation over components. Each calculation used a pattern of order at most that of U.

## 4. Many clean links sharing ordered joints

Here is the further assertion used for the expanding graph. Take fixed distinct joints \(x_0,\ldots,x_k\). Each link between \(x_{i-1},x_i\) is a connected open side with edges to both poles, and no direct pole edge. Distinct open sides are disjoint and miss **all** joints. Include only the edges of these links. Require all open sites to be full using just these edges and counted marks. The entire chain is a pattern of order at most s. Write \(t_i\) for the open mark count in link i. Assume the complete simple passage menu on each link

* has no price two or four, in actual edges,
* and has difference gcd zero or greater than two.

Then k is bounded by an absolute constant.

The x,y through core of a link is a chain as in §2. All parts off that core attach separately through one joint, distinct from x and y by connectedness of the open side. They are branches by §1. Thus \(t_i\le C_1\) by §2. We always have \(t_i\ge2\). With no branches all the internal bivalents are directly marked. The zero-exception clean-strand proof then forces a path of length at most three, hence exactly three with both interiors marked. If \(t_i=2\) and there is a branch, there are just two helpers and no marked core sites. There can be at most one internal bivalent of the through core, restored by the branch. A nonbridge block therein gives a difference of one or two by [the fixed two-spare step](fixed_two_spare_step.md), impossible. The remaining path could have length at most two, excluded. Thus whenever \(t_i=2\) it is the direct-mark path of length three. Two such links cannot be consecutive by the marked distance-two test across their joint. Every contiguous list of l links consequently carries at least \(2l+\lfloor l/2\rfloor\) marks.

If a branch occurs, use the second finite test on the whole chain with its helper marks and ordinary positions in the open through cores. Disregard the joint positions \(x_i\); each has degree at least one in the chain and costs at most one. The common-path property for triples is as in §2. The resulting bound is
\[
              \rho\sum_i t_i\le k+1+(1+\rho)p/2 ,             \tag{4}
\]
where p is the total number of private positions and can be zero. If there is no branch we already have \(k\le1\).

Suppose \(p>0\). Every link strictly between an opposite private pair has all passage lengths congruent modulo h, by holding the exterior route on that pair fixed. Thus its through core is a path of length at most four by §1, and it has length three by the price exclusion. Its two bivalents may be directly marked or carry branches. Take the interval of indices from first to last private position. If these are in opposite classes, all links strictly in between have this form. If in the same class, take a position of the other class between them in the weak order of indices. The same holds apart from the link at that middle index. In particular there are at most three exceptional indices in the interval. They contribute \(O(1)\) to p.

On each remaining run of l such links the chain of through paths has 3l steps and direct positions can be private only at sites not indexed by a multiple of three, measuring from the start of the run. There are at most \(l+1\) direct marks among the \(2l\) interior positions of the individual links: each is adjacent to a joint and each joint has at most one marked neighbor. Consequently their \(t_i\) sum to at least \(3l-1\).

We verify the bound
\[
                  \text{number private in the run}
                                     \le l/2+O(1).              \tag{5}
\]
We can assume the direct positions occur on a path joining the indicated ends of this run. Put \(q=h/\gcd(h,2)\). Every opposite private pair on the run has separation \(-2\bmod q\). If \(q>4\), then \(q\ge6\) by (3) of the finite test. Four alternating private positions are impossible, since summing three successive gaps and comparing with the full separation would give \(q\mid4\). There are therefore at most three runs of a single class in the private list. Positions in one class run are spaced by multiples of q, by comparing with one opposite position outside the class run. If the opposite position lies **outside the three-link run being measured**, extend from its corresponding end through a fixed prefix or suffix of the rest of the chain to that position. This supplies the same subtraction on opposite-pair prices. The gaps within each class run are therefore at least six.

If \(q=4\), successive opposite gaps are two modulo four and cannot be two or six by the marked-path test. Successive same-class gaps are multiples of four by the subtraction just given. Any gap that is not four is therefore at least eight, and two four-gaps in a row would put one of the three positions at a multiple of three. The average gap is at least six up to an endpoint correction. This proves (5) in both cases.

Let l be the total length in **links** of these at most two runs. All remaining lists have mark count at least \(5/2\) times their number of links up to a bounded endpoint loss. Also \(p\le l/2+O(1)\). Substitution into (4) gives
\[
                  (5\rho/2-1)(k-l)
                    +(3\rho-1-(1+\rho)/4)l\le O(1).
\]
Both coefficients are positive, proving the uniform bound. All through tests along the chain use one choice per link on one actual route. The arithmetic of (5) compares alternatives and never asks for two routings inside the same occupied piece.
