# Exact cycles with a prescribed exterior return

Use [the stable modulus theorem](stable_expander.md) and its [physical construction](prescribed_anchors.md) with the same J, E, T, R, n and H. These consequences are written implications. Up to the last applications no degree or order comparisons, computation or exclusion of dyadics are assumed.

## Fixed returns and the cycle spectrum

Let A be any simple path between distinct anchors x and y in a larger physical graph. Write s for its length. Suppose its interior meets E only within a set D of at most \(R^{10}\) sites off x,y. In \(E-D\) require the endpoint test of the theorem, automatic when D is empty. Then A is on a simple cycle of **every** length p satisfying
\[
    R^{40}\le p-s\le n/R^{14},\qquad
    p\equiv s+\phi(x)+\phi(y)\pmod H.                              \tag{1}
\]
Indeed take the prescribed return of length \(p-s\) in \(E-D\). It is disjoint from the interior of A. An edge xy cannot be on a longer simple x,y path. Thus there is no shared-edge problem even when A is just that edge. No bound on s itself is used. Conversely any return in \(E-D\) has the displayed residue after adding s.

In particular **the simple cycle lengths of E in \([2R^{40}, n/R^{14}]\) are exactly the multiples of H**. A cycle meeting at most one anchor lies within one slot or one branch at an anchor, by simplicity. With exactly two anchors, both passages must be in their one common slot by simplicity of the skeleton. These small cycles have at most \(20R^2\) sites. A longer cycle is a lift around T, so has zero residue. To obtain each multiple, take a single link xy with any passage of price s as A. Put all its slot interior in D. Even after deleting one further site, the surviving anchors remain connected using T minus this link, losing at worst another link or anchor. Their number puts them in the majority component. Now (1) applies since \(s+\phi(x)+\phi(y)=0\bmod H\). This proof even prescribes the passage on that link.

A similar description holds for **any** fixed pair of vertices u,v of E. Record the residues of their paths of length at least \(2R^{16}\). In \([2R^{40},n/R^{14}]\) they realize exactly the integers in those residues. Indeed on such a witness retain its prefix up to the first anchor x and its suffix from the last anchor y. The paths have distinct anchors, since before the first and after the last, or with at most one anchor in all, only small sides can be used. Each retained tail costs at most \(20R^2\). Put its vertices other than the anchor in D. The old middle path certifies the length test with \(R^{16}\), so one can prescribe its new length anywhere needed in (1) of the stable theorem. A path of the desired total length must belong to the recorded residues tautologically. The result does not ask the whole graph J to have only these residues.

## Counting exterior prices at a common site

Assume the larger graph avoids dyadics. Then H has an odd factor greater than one, since the interval for cycles in E spans a factor larger than two and starts above H. Every link has prices divisible by \(g=H/\gcd(H,2)\), so has minimum price at least three. This last conclusion already excludes any physical unit link between anchors.

Take distinct anchors \(x_i\) with sets \(A_i\) of physical prices to the same outside site z. Each realizing path avoids E after its start. Between different indices require disjointness except at z, but options within an index may overlap. Form \(B_i=A_i+\phi(x_i)\) in the cyclic group modulo H. For any dyadic p with \(R^{40}\le p-a-b\le n/R^{14}\) for **all** \(a\in A_i,b\in A_j\), one has
\[
                        p\notin B_i+B_j\quad(i\ne j).              \tag{2}
\]
Simply concatenate through z and apply (1). In particular \(|B_i|+|B_j|\le H\) for each such pair. A corrected residue r with \(2r=p\bmod H\) can occur at most once across a family satisfying this common price test. This uses an actual shared vertex once. No identification of different vertices is implicit.

For a more general outside construction, suppose the prices s above have the form \(c+\sum a_i\) with independent choices in fixed sets, each giving such a path off E or meeting E only in the same allowed D. Then all choices have the same available inside progression, namely the integers in the theorem's interval congruent to \(\phi(x)+\phi(y)\) modulo H. Any subprogression with step H may be used in [the residue window test](residue_windows.md) with \(h=H\). This yields the exact hit under its range and generation tests even when none of the exterior pieces individually has bounded gaps within a single parity.

## Two slots and an actual shared label

Here is a test for using only parts of two slot passages. For a matching of skeleton links, assume that each selected link has an ordered pair of anchors x,y, an x,y passage P, an **internal** position i counted in edges from x, and a path of price a from that position to one common site q outside E. The latter path must miss P except at its start, meet no anchors, and stay in the slot until its last edge. Assume the record
\[
                        (\phi(x),\phi(y), |P|,i,a)
\]
is the same on all these links, where \(|P|\) counts edges. This can be used, for example, with the powers from [nested power spokes](nested_power_spokes.md) when its separate hypotheses hold.

If the matching has more than \(R^{10}\) members, choose e and f such that **\(T-e-f\) is 2-connected**. Here is the reason. Fix e. Connectivity after removing both links follows from 3-connectivity. If deleting a further vertex v disconnects it, a component S of at most half the order of T has outside boundary in T of at most three, from v and the two original links. Thus \(|S|\le C R^2\) by expansion. Since the complement outside S and its boundary is nonempty, 3-connectivity requires three different boundary vertices. In particular S meets each of e and f. There are only \(O(R^6)\) possible connected S containing a given endpoint of e. Start there and repeatedly inspect the first unclassified neighbor of the included set in a fixed order. Include it or classify it outside forever. Connectedness finds all of S, with at most three exclusions among \(C R^2+3\) inspections. Their positions determine the set. There are two possible starting endpoints, and each set meets at most \(O(R^2)\) matching links. Exclude these \(O(R^8)\) possible f. Arbitrary disjoint links do not have this connectivity guarantee.

Use the prefix from x of e, the two paths through q, and the suffix to y of f. This is an actual simple path of price \(|P|+2a\), with endpoints in the specified roles on the two copies. Put both slot interiors in D. In \(T-e-f\) one site or edge loss preserves connectivity, so the endpoint condition holds. Equation (1) now requires only
\[
             p\equiv 2a\pmod H,\qquad
             R^{40}\le p-|P|-2a\le n/R^{14}.                     \tag{3}
\]
The two copies do not require a second use of q. Both the order-two condition and the opposite portions of P matter.

For example let a be a power of two, allowing one and two, and \(2a\ge2^{v_2(H)}\). For a bounded H this forces a dyadic by (3) for large R, since a and \(|P|\) are at most \(20R^2+1\) and powers repeat modulo the odd part. More precisely it suffices to have a full period of consecutive exponents in the range in (3) past \(v_2(H)\). This applies also for \(H\le(\log_2 n)/4\) since the exponent interval has size at least \(\log_2 n-54\log_2 R-O(1)\) and the period modulo the odd part is at most H. For larger H a formal power residue alone need not guarantee an appropriate scale.

## Scope and checks

There is no claim that every graph in the conjecture has the required expander at large order, that the chosen large skeleton is free of stretched links, or that every exterior price family spans a compatible residue. Even a fixed odd stretch can be a genuine obstruction in the general theorem. Replacing all edges of a simple graph by paths of length three makes every cycle a multiple of three and creates many bivalent sites. It does not meet the degree requirement of #64.

[Local checks](check_stable_expander.py) and [receipt](check_stable_expander.txt) enumerate physical paths on subdivided and expanded complete graphs, verify the restriction formula on changing skeletons, check two-link losses on small 3-connected graphs and construct literal cycles through a common label. They also test the signed-sum calculation. They give finite controls for the proof, without testing existence at the asymptotic sizes, the pruning and routing construction at those sizes, or any unresolved order comparison. The proof is written, without Lean verification of these graph assertions.
