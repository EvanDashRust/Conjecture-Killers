# Near-doubling covers have at most four contact incidences

Use the [general covering model](proper_pair_trees.md#a-more-general-covering-obstruction) with the weaker interval hypothesis introduced in [Vivian 353](https://github.com/EvanDashRust/Conjecture-Killers/blob/6234ebf61dc7a75367705c2f27485ab8fb6ce45e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-353.md). Thus the finite connected simple dyadic-free core S has order below the one-defect minimum N, two named sites s,t, diameter at most L and circumference at most \(2L\). Every bridge separates s,t. Each of h regions lists \(t_Y\ge2\) different contacts in S, \(T=\sum_Y t_Y\). Each pair e within a region offers an integer interval
\[
                      [\ell_e,2\ell_e-1],\qquad \ell_e\ge2L .
\]
All three covering tests hold, including the circuit test for lists taking **at most one pair from each region**. No restriction on the arities or common scale is imposed.

**Finite implication.** If \(h>0\), the only remaining possibilities are a single two-contact region, or two regions with two contacts each. In particular a single genuine three-or-more-contact region among regions passing the hypotheses already suffices for contradiction. The two-region case would require equality in the comparison below, including loss of the last unit of doubling on both pairs. The [four-site argument](two_pair_equality.md) excludes the two-region case as well. See [the independent review and one-pair control](near_cover_audit.md).

The step is to isolate one side of every exceptional bridge. One-region comparisons there cost only the two end marks, however many other regions the original graph held. In the application this is on the actual low core above a gap of size at least twice its low cutoff, without minimizing that cutoff. The comparison inputs include the earlier computer-assisted [site deficit](site_deficit.md) estimates.

## Arithmetic and the common comparison

Here is the part of the near-doubling calculation needed below. A dyadic-free integer interval of cycle lengths must have twice lower minus upper at least three. Thus there is no listed pair adjacent in S, and two regions cannot both list the same pair. For a single pair let \(d_e,b_e\) be the extreme simple return lengths in S. All these return lengths use the same lower band power \(D_e\), since path changes by cycle flips cost at most \(2L-2\), while moving between admissible bands needs at least \(\ell_e+1\). With \(r_e=D_e-\ell_e\) we have
\[
                1\le r_e<d_e\le L,\qquad b_e\le2r_e .           \tag{1}
\]

For any circuit in a list using k pairs I and y core edges, \(k\ge1\), write D for the lower band power. As in the [single-use proof](proper_pair_trees.md#a-test-using-at-most-one-pair-per-region), extend the core edges to a spanning tree and use parity of the circuit on each fundamental cut. This gives
\[
  y\le\sum_I b_e\le2\sum_I r_e,\qquad
  (y-k+1)/2\le D-\sum_I\ell_e\le y-1 .
\]
For \(k\le3\) it follows that
\[
 \left|D-\sum_I D_e\right|\le\sum_I r_e+1
           \le D_f-\ell_f+2(L-1)+1<D_f\quad(f\in I).
\]
Thus at two pairs the powers agree and D is their sum. A shortest list circuit in number of pairs among those using at least three cannot exist. Split it by paths in S joining distinct core segments and otherwise disjoint from the circuit. The adjacency graph of segments so joined is connected. For three pairs, two splits force three equal powers whose sum is too far from every power. For four or more, all splits must be two plus two by minimality, leaving only opposite adjacencies on four segments. Consequently
\[
              k\le2,\qquad y\ge 1+\sum_I r_e .                  \tag{2}
\]

Use paid offsets \(c_e=r_e+1/2\), or \(c_e=r_e+1\) when there is only one region. Then \(y\ge\sum_I c_e\). Apply [the signed-tree construction](proper_pair_trees.md#a-tree-of-signed-charges) with these costs. Use its notation R for total tree charge, \(\Lambda\) for the retained cut mass crossing one tree edge, and \(B=\sum x_e b_e\) with unit degrees in the pair weights per region. Write H for the core with the trees attached. The argument [splitting repeated tree visits](proper_pair_trees.md#a-repeated-tree-need-not-lift) and the [dual payment](proper_pair_trees.md#dual-payment) apply unchanged. In particular
\[
        B+T/2\le2R\le2\Lambda,\qquad
        B+T\le2R\quad\text{if } h=1 .                          \tag{3}
\]
Here \(2c_e\ge b_e+1\) and in the single-region case \(2c_e\ge b_e+2\). The sum of the pair weights is \(T/2\).

Call a bridge of S exceptional if it forms a two-edge cut of H together with one tree edge. Write \(b_*\) for their number. Recall the [block calculation](proper_pair_trees.md#exceptional-bridge-count).

* If one nonbridge block has both marks away from its exits, there are no bridges of S and \(2\Lambda\le B+2\).
* Otherwise \(2\Lambda\le B+b_*-u\), where u may be the number of any distinct unmarked two-exit nonbridge blocks used for credit. In particular \(2\Lambda\le B+T-h\), using (10) of the cited calculation.

By (3) a single region must therefore have exactly two contacts and the core has **no bridge**. We use just this last restriction in the next step.

## Every exceptional bridge has a side meeting just one region

Assume \(h\ge2\). In addition to H form the graph on S with a private **star** for each region, using a center also for two contacts. It is 2-connected by test 3. Deleting a center leaves S connected, and deleting a core site permits all required surviving contact connections by the stars. Two centers therefore lie on a common simple cycle. Such a cycle visits each center at most once. Contract its turns to listed pairs, so (2) shows that it visits no other center. The test does not charge any numerical price to an individual star edge.

At any exceptional bridge f exactly one region Y is split between its two unit shores. This follows by deleting the partner edge in the tree of Y, which puts a leaf on each side. No other tree is split. All other regions are on **one and the same side**. Otherwise choose centers on opposite sides from two other regions. Their common cycle, avoiding the center for Y, cannot cross f and come back. In particular the side with no other region is well defined even if \(h=2\).

## An isolated side cannot separate any of its contacts by another bridge

Write W for this side of S, p for its one original mark and v for its end of f. Let \(T'\) be its nonempty set of Y contacts. Suppose there is a bridge inside W separating two members of \(T'\). In W take the union U of all simple paths between distinct members of \(T'\). This is the chain of blocks, possibly branching, spanned by those terminals. More explicitly use the minimal subtree joining the terminal sites in the incidence tree of vertices and blocks, taking each block on that subtree in full. Every edge of a nonbridge block lies on a path between its prescribed entrance and exit by the two-fan test. Consequently U is connected, contains the separating bridge, and every omitted component attaches at one site. Distances between U sites do not change on restriction, since a simple path between them cannot enter an omitted part. The order, cycle and diameter conditions are inherited.

Every component of \(W-U\) must contain v. Otherwise deleting its attachment disconnects H, since there are no further contacts anywhere in W and f is its only exterior core edge. Project v to its attachment in U if necessary and likewise p, calling the images \(v',p'\). Every bridge of U is a bridge of S, since the omitted parts attach singly. It separates \(p',v'\), as it separates the two original marks and the route out of W uses f. Thus \(p'\ne v'\).

Use these two marks and the single region with contacts \(T'\) on U. Test 1 restricts from the original data. Test 2 holds since all lost core edges touch \(v'\), p is accounted for and no other region had any contact here. For test 3, after deleting any one site every nonempty remaining component contains a surviving contact. Indeed each surviving site is either such a contact or is on a path between two of them before deletion and can still reach at least one. They can all be joined by the one star. This contradicts the no-bridge conclusion for one region. Hence **all the contacts on this side of f lie at the same position in the bridge chain**, meaning no unit bridge separates them inside W.

## At most two unpaid bridges

Group the exceptional bridges according to which original mark is in their isolated side. In each nonempty class the isolated shores are nested. For any two such bridges the split regions agree, since the larger isolated shore contains the contacts of the smaller one and has contacts of just one region. There is **no contact between them** by the preceding result applied to the larger shore. In particular their partner edges are the same by uniqueness of a tree edge with a prescribed leaf split.

For clarity the two lists of bridges do not interleave. An isolated s shore and an isolated t shore can have no contact in their intersection if the split regions differ. If their union covered S, each of these shores would have a contact of its own split region on either side of its boundary, forcing that region to be present in both isolated shores. The split regions would then agree and every other region would be absent, impossible. Thus the isolated shores in the different classes are disjoint.

Each gap between consecutive exceptional bridges of the same class therefore supplies a distinct unmarked two-exit block, as in [the empty-gap calculation](proper_pair_trees.md#exceptional-bridge-count). The nonempty intervening portion has full stars and only the two bridges leading out. A chain with no nonbridge block would have a bivalent site. No off-chain piece can attach at a single site. The two directions out both lead to contacts of the split region. Hence \(u\ge b_*-2\) in the second block case, including empty classes. We have proved in all cases
\[
                                2\Lambda\le B+2 .
\]
With (3) this gives \(T\le4\) when \(h\ge2\). Thus \(h=2\) and both contact counts are two. Equality in (3) forces \(b_e=2r_e\) on both pairs, since each pair has weight one. If either permitted interval extended one unit higher, the upper band test would instead give \(b_e\le2r_e-1\). One can choose any qualifying intervals at the start. This proves the stated necessary alternatives.

There is no converse assertion, and this result does not force an interval in a general multi-contact exterior. An initial singleton failure with all smaller full two-port pieces giving actual doubling intervals rules out the two-contact exceptions **only** where the region is itself a qualifying private two-port with the stated real shifts.
