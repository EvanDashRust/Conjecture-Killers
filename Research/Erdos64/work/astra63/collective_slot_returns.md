# Collective slot intervals against shortest turns

This extension of [the single-slot argument](wide_return_slot.md) will let us remove its cheap-return hypothesis for an individual wide slot. It also retains a large **width on the outside return**. All constants and distances in this note are finite. The proof uses the [marked count](wide_return_count.md), including its cited comparison inputs.

## The projected test

Use an opened rigid atom with its actual physical expansion X and the same smaller-body hypothesis as in the single-slot argument. Let F be any nonempty set of nonbare slots, each with an actual integer interval \([a_e,2a_e+c_e]\), \(c_e\ge1\), of width \(w_e=a_e+c_e\). Replace them by single links and keep all other slots fully expanded. Call the resulting graph P. Contract the components left on deleting the links, retaining all vertices before contraction. This gives a multigraph Q on the links. A simple circuit D of Q includes the possibilities of a loop and a parallel pair. Write \(j(D)\) for the sum of the **shortest** light turns between successive link incidences in their respective components. Define
\[
             h=\max_D j(D),\qquad W=\min_D\sum_{e\in D} w_e .
\]
These are actual shortest distances with all other links omitted. P is simple and 2-connected by the slot rules. Thus every link is cyclic also in Q. Each shortest lift of a simple D is a true circuit and the interval test gives \(j(D)\ge3+\sum_{e\in D} c_e\).

Write \(R=10^9,\ A=10^6(2R+2)\). If
\[
                         W>(2A+2)h,                             \tag{1}
\]
there is an actual 2-connected block B of the two-level construction with exit sites x,y such that
\[
 \begin{split}
 b=\operatorname{dist}_B(x,y)&\ge (W-2h)/(2A),\\
 [\alpha,\beta]\text{ on independent physical outside returns},\quad
 \beta-\alpha&\ge W,\qquad 2\alpha-\beta\le500(2R+2)b .           \tag{2}
 \end{split}
\]
Every outside path meets B just at x,y. In particular it can be used with **any** internal x,y path. The return uses all the intervals on some simple circuit of Q. Once constructed, there is no freedom to change the pair of contacts or reuse its other interior vertices in an additional simultaneous operation.

## One block suffices

We may work with just one block of Q, regarding each loop as a block and each maximal nonseparable set of other cyclic edges as a block. Restore every omitted link by its original physical slot. Off-block parts of Q meet the selected block at single vertices, so the new quotient is exactly that block. No two different vertices of this block merge and shortest turn costs can only decrease. Its width minimum is at least W. Keep the original h and W for the bounds. This reduction matters because pairs of edges at a cut vertex of the full quotient need not be on a common simple circuit.

At each remaining light component U, take its set T of **distinct** sites incident to links. For each two distinct sites x,y of T one can choose a simple quotient circuit using the corresponding incidences consecutively at U. This follows by connectivity after deleting that quotient vertex, with the other-end connection trivial in a parallel pair. For a loop take the two ends of that loop. If \(|T|=1\) then U must be a single vertex, since otherwise its attachment would be a cut vertex. The single-loop quotient has two different attachments.

Fix the circuit and use shortest turns outside U. It offers an outside return with variable part \([a,2a+c]\) and fixed part f, where
\[
              a+c\ge W,\qquad f+d_U(x,y)\le h,\qquad c\ge1 .
\]
The interval comes from the sum on all the links. Its exterior open part misses U. With \(d=d_U(x,y)\), let P' be the preceding power at \(a+f+d\). We have
\[
             c+f+d+1\le2(P'-a),\qquad P'-a<f+d .
\]
Thus \(c<h,\ a\ge W-h\). Every simple x,y passage in U within this band costs at most \(2h\), while a passage in a later band costs at least
\[
                 2P'-a-f+1\ge a+c+d+2\ge W+2 .
\]
The test uses the chosen circuit for this one pair only. There is no requirement that the other pairs use the same links.

For each U let S be the union of all its simple paths of length at most \(L=2h\) between different sites of T. For a singleton U take S equal to U. This gives a connected base containing T of diameter at most \(2L\), by going from each site to a closer witness end and then between witness ends. Each pair of sites in S has disjoint flanks in S at total cost at most L to two **different** sites of T by the all-pairs half-flow in [the low hull calculation](two_level_gates.md#simultaneous-low-hull-inside-a-block). Consequently S is induced. Each proper passage through a component off S costs at least \(G=W-2h\). Every such component meets at least two distinct real contacts, by 2-connectivity with the original links in place. We do not need the occurrence of a high path in each U.

## Retaining the marked count

Use \(D_0=\lceil G/A\rceil-1\ge L\) for the exit threshold and \(K=(2R+2)D_0\). Apply [the two marked levels](wide_return_slot.md#the-marked-chambers) over these bases together. Here are the changes needed to both proofs.

* Initially there are still at most two formal leaves, from s,t off their respective bases. A region missing all contacts cannot hang from a single joint since the actual P is 2-connected. All attachment sites of the initiating links are in their bases. Full stars at all other required sites and the smaller-body license therefore persist. All newly compacted chains are in single light components.
* The shortest return within a level-zero base now costs at most \(2L\), still below K. The level-zero hull test holds with \(H_0=10K\) as before. For the three-interval test take the two distinct level-zero tips and the disjoint flanks in their S to two sites of T. Use the indicated quotient circuit **for this pair**, with all other turns shortest. This supplies the first interval in place of g. Its lower price is at least \(W-h\) and the extra fixed cost through other components is at most h. The whole circuit leaves this U until it returns to the opposite site. The test with this first interval alone uses a shortest path of U between the chosen sites. The other two individual tests, the two consecutive pair tests and the triple test have fixed costs at most \(30K\) and are independent exactly as in [the three-interval proof](wide_return_slot.md#why-level-one-cannot-have-a-surviving-pair). In particular no interval needs to survive a routing through a second copy of its U.
* If no pair stops, keep **all initiating links** of the selected quotient block in H. Use T in the count for the total number of exterior real leaves, distinct from the local attachment notation above. The mark and link bounds (1)–(2) of [the count](wide_return_count.md) still apply, even with T zero. The extra links give at least the one extra link used there. H is connected through the selected quotient.
* On contracting the unit components of H, each level-zero tree of links meeting its base is attached at a single quotient vertex. Thus any simple projected circuit is either a circuit of the initiating quotient block or local to one tree. For the former the original shortest turns are still in the respective bases and cost at most h in sum, and the width is at least W. The latter case has the previous bounds \(3K,G-2K\). The unit blocks in bases have diameter at most \(2L\le2H_0\), so [the same pricing calculation](wide_return_count.md#pricing-and-the-damage-bound) applies.
* All initiating link ends are original anchors. Every later chain interior misses all of them and both s,t. Their union has at least three distinct anchors even in a single loop, since no outgoing slot joins s and t. Thus the mixed site and edge deletion argument of the count keeps the original anchor cut condition. At a singleton base an unmarked site has all its incidences, with at least three logical directions. At a nonsingleton base, a site with just one base edge must be an original attachment. Unless marked it has the necessary other distinct directions, either more initiating incidences or an exterior direction. This follows because the original skeleton has degree at least three there and a logical direction cannot contribute two different initiating edges. If no exterior direction is present, all noninitiating incidences there are unchanged.
* In the minimal unmarked shore argument every initiating link end is outside the shore. Each base edge is on a witness between two such ends, so a cut meeting any base from the inside uses both crossings in that one base. The restricted witness proof and the three-direction argument off all bases now apply literally. In the zero-deletion case the initiating links are nonbridges. Thus the same two-mark contradiction holds.

This proves that a pair stops. Only one level of refinement below the initial components was needed.

## Keeping a wide outside return

Select the stopping center B with largest accessible distance \(b_*>D_0\) at the first stopping level. We specify how to keep an original quotient circuit on the return, by continuing beyond the current low base.

For any two distinct current base sites i,j there is an independent outside construction using the following paths. At level zero use their disjoint flanks in S to T, then the appropriate initiating circuit with shortest turns elsewhere. At level one first take the disjoint flanks in the parent low hull to one tested pair. Take its stored level-zero flanks to the previous base and use the preceding construction there. At either level this gives a simple i,j path. Its part inside the current base consists only of the two disjoint flanks, with the joining part outside that base. Its variable intervals include initiating width at least W. The total of fixed costs is at most \(H_0+K+L+h\le14K\).

If B meets the current base at most once, take a maximizing pair of accessible exits, constrained to include that one contact if present. Their distance \(b\ge b_*/2\). Follow their tree directions to their first base contacts as in [return selection](returned_exits.md#building-the-return-in-that-chamber), using shortest other central turns and all chain intervals. Join the tips by the preceding outside construction. The only possible base site in B is already one of the tips. Hence there is no additional meeting. The fixed part costs at most \((2R+1)b_*+14K\). Every variable interval has positive excess so (2) follows.

If B meets the current base at least twice, start with **any two** of those contact sites and the outside construction between them. Along each base flank, approaching from the outside, truncate at the first hit on B. These hits are distinct since the two flanks are vertex-disjoint, including when one has length zero. The newly chosen contacts are accessible real exits. All variable intervals are intact, since only parts of the final base flanks were removed. The distance in B of the two hits is at least \(G/2\), since splitting at successive base hits gives proper passages. Thus (2) follows in this case as well.

This proves the claim. No ratio on the true maximum of an individual link was required. The separation in (1) uses different extrema. Requiring a large ratio only on each circuit separately would change this argument.
