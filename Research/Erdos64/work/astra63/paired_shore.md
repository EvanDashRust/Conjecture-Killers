# Changes of total length on two disjoint passages

**Theorem.** Let K be a finite simple 2-connected graph with exactly four bivalent sites, called ports, and all other vertices cubic. Assume no 4-cycle or 8-cycle. For each nonempty set U **avoiding all four ports** suppose at least three edges leave U. Split the ports into two left and two right. Consider all pairs of vertex-disjoint paths joining the left ports to the right ports, **either matching allowed**. The gcd of the differences of their total lengths is 1 or 2.

In particular some two totals differ. The cut assumption holds on any such shore of a 3-edge-connected cubic host. Internal 2-connectivity is a separate assumption, as in [the marker review](chain_audit.md#scope-and-lifting-checks). It uses neither a comparison minimum nor any hypothesis on girth beyond the two missing cycle lengths. It is distinct from the [fixed-matching problem](separated_linkage_gcd.md). Allowing either matching permits a proof using exchanges that reverse the pairing. In a [chain of four-port regions](bounded_four_assembly.md) this gives genuine physical controls through every intermediate piece, including when a simple cycle visits each such piece twice.

We use the [movable bivalent lemma](movable_gcd.md) and the [fixed pair with two extra bivalents](fixed_two_spare_step.md). The only new computer-assisted portion is a local check on paths of at most seven vertices in trees.

## Minimum linkage

Two disjoint left-right paths exist by Menger's theorem. Take a pair P,Q of least total length, orienting both from left to right. Call them the rails and number each rail by distance from its start. Suppose that an integer \(g\ge3\) divides all differences of attainable totals. This includes the case of just one total.

Each rail site has exactly one further edge. In particular each contact to a component outside the rails uses a different rail site. For any path of length h joining two sites on the same rail with all its edges and interior off both rails, let x be their coordinate difference in absolute value. Then
\[
        x\le h,\qquad g\mid h-x,\qquad h+x\notin\{4,8\}.       \tag{1}
\]
Replace the interval on the rail, or close the path with that interval. There are no same-rail chords by minimality. No vertex off the rails has two contacts to the same rail. That would give \(h=2\), forcing \(x=2\) and a square.

A rung is a P,Q path internally off both rails, including a single edge between them. For two disjoint rungs let h be their total length and let x be the sum of the two absolute rail gaps. Then
\[
       h+x\notin\{4,8\}.
\]
Moreover, if their orders along the rails are opposite, then
\[
                    x\le h,\qquad g\mid h-x .                 \tag{2}
\]
The two rungs and both intervening rail intervals form a simple cycle. In opposite order we may instead use the first part of each rail, a rung, and the last part of the other rail. These paths are disjoint and give the other left-right matching.

## Eliminating cyclic parts outside the rails

Take a component F outside P and Q. Delete all its bridges. The remaining components are singletons or 2-connected blocks B, since the degrees are at most three. Their incidence through the deleted bridges is a tree. Every vertex of F is cubic in K. Each nonsingleton B has at least three bivalents, all at different incidences to bridges or rails, by the three-edge condition.

No B can have three direct contacts to the same rail. Suppose the three feet occur in order \(i<j<k\), and write \(u,v,w\) for their neighbors in B. By (1) all u,v paths in B have length \(j-i-2\pmod g\), and likewise for the other two pairs. A simple u,w path through v exists by 2-connectivity. Its two parts would give
\[
              k-i-2\equiv(j-i-2)+(k-j-2)\pmod g,
\]
impossible.

If F itself is a nonsingleton block, it therefore has three or four bivalents. Two meet the same rail. Their simple paths in F have a single length residue by (1), contradicting the fixed-pair lemma, which supplies a difference of one or two in any square-free 2-connected graph with at most two further bivalents. A singleton F is also impossible since it needs three rail contacts.

Suppose F has at least one bridge. Each side of every bridge contains contacts to **both** rails. Indeed it contains a leaf of the block tree. A singleton leaf has two rail contacts, necessarily different in rail. A nonsingleton leaf has at least two direct rail contacts. Three on one rail are impossible, and if it has just two direct contacts both on one rail, the previous fixed-pair argument works with the bridge attachment as the only other bivalent.

Now if there is a nonsingleton B take a bivalent u at a bridge. For each other bivalent v in B choose a rail foot on its branch, using the direct contact when it has one. Choose a foot on the **same rail** via the bridge at u, possible by the preceding paragraph. Approaches to B can be fixed disjointly since they are direct contacts or in separate branches. Thus all simple u,v paths in B extend with the same additional cost to ears as in (1). This asserts a single residue for every such v with u fixed. The movable bivalent lemma supplies some v with difference gcd dividing two, a contradiction. Consequently every F is a tree with at least two vertices.

## The small tree calculation

A leaf of F contacts both rails. A vertex of degree two in F contacts just one rail, and a vertex of degree three has no rail contact. Use the letters B for a leaf, P or Q for a degree-two vertex named by its contact, and X for a degree-three branch. Here B as a letter is unrelated to the earlier block.

Along a path in this tree beginning at a leaf put both its first rail coordinates at zero. At position i any contact has signed coordinate of absolute value at most \(i+2\) by (1) with the first leaf. Try all such coordinates independently in each rail, keeping them distinct in that rail. For positions i,j touching one rail apply (1) at \(h=|i-j|+2\). Each P-contact at i and Q-contact at j also gives a rung with this same length through the interval of tree positions from i to j. This includes a leaf at \(i=j\). Two such rungs on disjoint closed intervals must pass the cycle test and, in opposite orders, (2).

The [checker](check_paired_shore.py) does just this. Here are the complete outcomes.

* A leaf followed by three consecutive degree-two vertices of F is impossible, over all eight assignments of P and Q.
* For a path component test B, then at most two P or Q letters, then B. Only BB survives.
* For a tree having a branch take a branch vertex with two pendant arms ending at leaves and no intermediate branches. Such a vertex exists by rooting at a leaf and taking a last branch. Test B, at most two P or Q letters, X, at most two P or Q letters, B. Among these 49 words the only survivor is BXB, and only for \(g=3\).

It suffices to run \(3\le g\le17\) because the two-rail gap sum in these words is at most 16 by (1). The total cost of disjoint rungs is at most nine. A larger modulus imposes precisely equality in every divisibility test. For BXB, the two leaves are at tree distance two. On either rail the gap has to be one, since the other candidate four makes an octagon. The third branch at X leads to another leaf. Its P contact is outside the two consecutive positions of the first leaves. The two paths from it through X to those two P contacts have equal length, whereas their rail gaps differ by one. This contradicts (1).

Thus each F is a single edge. Both ends of that edge are leaves in F. Their two associated length-two rungs have feet separated by three positions on each rail, by (1).

## The permutation obstruction

Every rail position is now in a direct rung of cost one or a leaf rung of cost two, giving a bijection between all positions in P and Q. Write it as a permutation \(\pi\) of \(1,\ldots,m\) using one-based positions on each rail. Here \(m\ge2\) because the four ports are different. For an inversion the rung total is at most four and the sum of gaps at least two. By (2) the two sums are equal. Equal rung costs would produce a square or octagon. Thus every inversion joins unlike costs and
\[
               (j-i)+(\pi(i)-\pi(j))=3\quad (i<j,\ \pi(i)>\pi(j)).
\]
In particular the two rungs from any one off-rail edge have the same order on both rails. Each cost-two rung has a mate three positions away on both rails, with the same displacement \(\pi(i)-i\).

The permutation consists of consecutive blocks of types 1, 231, 312. To prove this take the first still-unassigned index i, with earlier indices permuted among themselves. If i is moved then \(\pi(i)>i\) and the place j of value i gives an inversion. For \(j=i+2\) we have \(\pi(i)=i+1\), and the inversion between \(i+1,j\) forces \(\pi(i+1)=i+2\). For \(j=i+1\) the place of value \(i+1\) is forced to be \(i+2\), by its inversion with i. Each case consumes exactly a block of three.

In either three-block the two positions not inverted with each other are adjacent on both rails and have the same cost. That cost must be two by square exclusion. Their displacement is +1 for 231 and −1 for 312. In the first three-block take its first cost-two position. Its mate of equal displacement cannot be earlier. To be three positions later it needs the next block to be a three-block of the same type, since the alternative alignment would overlap the first block. But the second cost-two position in the first block and the first cost-two position in the next block would then have both gaps two, an octagon. Hence every block is a fixed point. Two mated cost-two rungs in this identity permutation would force both intervening positions to have cost one by octagon exclusion at gap two. This gives a square. Without a cost-two rung there is again a square. The contradiction completes the proof.

## Scope and controls

The [receipt](check_paired_shore.txt) also gives a completely specified bipartite control with two disjoint passage totals 10 and 12. Every total has even parity by bipartiteness. It is obtained by deleting two disjoint chord edges of an explicitly given cubic Hamiltonian graph with no cycle of length at most eight and no cut of size at most two. The Hamilton cycle remains, and a set away from the four ports retains its old cut. This proves sharpness of gcd two under the stated hypotheses. Longer dyadics are allowed in this control.

There is also an obstruction to omitting the cut condition. Keep the same cubic graph and delete just the chord between 0 and 17 to obtain a two-port F. Take two parallel disjoint rails of equal order \(m\ge2\), and at each position attach one private copy of F by two edges, one from each rail to a different port. Only the four rail ends are bivalent. The graph is 2-connected since F remains 2-connected after the edge deletion by its Hamilton cycle, and after deleting any one site a connection between the rails survives at another position. It has no square or octagon since an outside traversal of F between its ports together with the missing chord would already be a cycle of length above eight. Yet the only disjoint left-right passages are the two rails. Both edges of each seam must be used, one per path. Between consecutive seams a path using F would have to occupy both rail sites at one position, precluding the other path. Thus the total is constant. Each F is itself behind a two-edge cut.

Run `python -B check_paired_shore.py` with assertions enabled. The proof uses actual arcs and the stated earlier written lemmas. No order comparison or numerical extension enters the word test. No Lean certification is claimed.
