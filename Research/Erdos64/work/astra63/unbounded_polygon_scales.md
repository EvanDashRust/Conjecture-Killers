# Long polygons with arbitrary ratios of their lengths

30 December 2026 UTC. A finite all-power theorem. This develops [online polygon turns](online_polygons.md) using individual socket blocks, disjoint short pieces of the larger polygons, and a return argument that only needs control modulo four. There is no upper bound on the polygon lengths or their ratios. There is no order comparison, minimum-degree hypothesis or external interval theorem.

## Statement

In a finite simple graph take a nonempty collection of pairwise vertex-disjoint cycles, called polygons, each of length at least \(2^{100}\). Let S be the total number of their vertices. Take **unit edges** between different polygons, called seams, with at most one at each vertex. Additional edges of the graph may be ignored.

For each pair of polygons let \(b=2^k\) be the greatest power of two at most the **smaller** length. Suppose the number of their seams is at most
\[
                           m_k=\left\lfloor\frac{2^k}{10^{24}k^3}\right\rfloor .
\]
For \(k\ge100\) this is at least one. If there is no simple dyadic cycle, the number of seams is strictly less than \(2S/5\).

In particular a cubic graph with a spanning 2-factor with every component of length at least \(2^{100}\), at least four fifths of the sites matched outside their own component, and the indicated multiplicity bound has a dyadic cycle. A simple quotient of an induced cycle factor always meets the seam conditions. Shorter polygons may be omitted from the family if the remaining sites still have the required coverage. Nothing here forces such a factor in every cubic graph.

## 1. Sparse choices on a short block

Fix a scale \(b=2^k,\ k\ge100\). Put
\[
                  L=10^{15}(k+1),\qquad N=1000L,\qquad H=1000N.
\]
These are local integers, independent of the order minima used elsewhere. A list of choices is specified by a block of D consecutive integer positions, \(b/64\le D\le b/32\), a position x in the block and at least \(0.36D\) allowed positions y. Each offers
\[
                            h=C-|y-x|\in[1,2b],
\]
with one integer C for that entire list. Repeated h's are allowed. The next list may depend on every choice so far.

**Claim.** In a batch of \(2L\) lists, one can choose one h per list so that the subset sums hit every even residue modulo every even \(q\le4b\), and every residue modulo odd \(q\le4b\).

### Averaging the shifts

Take a uniform random allowed position in the current list. For any \(2\le q\le4b\) and a character \(x'\mapsto\exp(2\pi i\alpha x')\) of the cyclic group of order q with order greater than two,
\[
                      {\mathbb E}\,(1-\cos(2\pi\alpha h))\ge10^{-12}.
                                                                    \tag{1}
\]
To verify it set \(\delta=10^{-5}\), and use distance \(\|\cdot\|\) to the nearest integer. On each side of x the values of \(C-|y-x|\) are consecutive. Include x on just one side for this count. If both \(\|\alpha\|\) and \(\|2\alpha\|\) exceed \(2\delta\), at most one out of three consecutive positions on either side can have \(\|\alpha h\|\le\delta\). This accounts for at most \(D/3+2\) positions.

Otherwise \(1/(4b)\le\theta=\|2\alpha\|\le4\delta\). Split each side by position parity. In each list of d positions so obtained, the phases advance by \(\theta\) or \(-\theta\) modulo one. On unwrapping they visit at most \(d\theta+2\) of the intervals of radius \(\delta\) around integers, with at most \(2\delta/\theta+1\) visits per interval. Summing over the at most four lists bounds the count by
\[
                        6\delta D+64\delta b+8.
\]
In both cases the exceptional count is below \(0.34D\). At least \(0.02D\) allowed positions have distance above \(\delta\). Use \(1-\cos(2\pi t)\ge8\|t\|^2\) to obtain (1).

For an accumulated subset-sum set R modulo q, let \(s=|R|\) and \(f(h)=|(R+h)-R|\), where the minus here denotes **set difference**. Thus s increases by f. Write
\[
                    c_j=q^{-1}\sum_{x'\in R}\exp(-2\pi i j x'/q).
\]
Expansion and orthogonality of the cyclic characters give
\[
                    f(h)=q\sum_j |c_j|^2(1-\cos(2\pi jh/q)).
\]
Indeed \(q\sum |c_j|^2=s\), and the cosine sum similarly gives the size of the intersection with the translate. By (1) the expected gain is at least \(10^{-12}\) times the average of f on the subgroup of even residues, since that average retains exactly the characters of order above two.

For odd q this subgroup average is \(s(1-s/q)\). For even q, with \(s_0,s_1\) the sizes of the parity classes of R, it is
\[
                           \sum_{i=0}^1 s_i(1-2s_i/q).
\]
Before any odd choice has been made this is \(s(1-2s/q)\). After one odd choice both \(s_i\ge s/3\). In fact toggling that odd entry in a representation sends each value to the opposite class by one of two translations, giving at most a two-to-one map. Thus after such a choice the average is at least \((2/3)s(1-s/q)\).

### A simultaneous strategy

Initially each R contains zero alone. Until the first odd choice use target \(d_q=q/\gcd(q,2)\). After the first odd choice use \(d_q=q\). At a step with the current targets, the expected drop of \(1/s\) is
\[
                {\mathbb E}\frac{f(h)}{s(s+f(h))}
                        \ \ge\ 10^{-13}(1/s-1/d_q)
\]
since \(0\le f(h)\le s\). Choose one h achieving at least the expected total drop over q. With unchanged targets this contracts the sum of \(1/s-1/d_q\) by a factor at most \(1-10^{-13}\). During L consecutive steps with the same targets and the corresponding parity condition, this reduces the initial bound \(4b\) to
\[
                         4b\exp(-100(k+1))<(4b)^{-2}.
\]
A single missing target residue would cost more than this.

If an odd h occurs in the first L choices, there are still L choices with full targets in the batch. Otherwise the first L choices already cover the even subgroup and those residues remain available. In particular the argument does not assume the old target remains valid during a change of parity. This proves the claim. Restart the rule at the beginning of every batch.

## 2. A consequence for prices divisible by four

For a single complete batch, keep just its even subset sums, divided by two. The resulting set A includes zero, lies in \([0,2bL]\), and projects onto every residue modulo each \(h\le2b\) by the claim with modulus \(2h\). This is a set of attainable **joint** choices, not a list of independent halved odd entries.

Use two complete batches independently in this way. Other independent optional gains in these divided units can be any integers from 1 through \(2b\). Write \(M=2bL\) and W for the sum of the two batch maxima and all the further gains. If \(W\ge5M\), every integer in
\[
                                   [2M,W-2M]                        \tag{2}
\]
is obtainable. Here is the short argument. Start one side at each batch set and add each further gain to the side having smaller current total maximum. Adding an optional gain h increases that side's size by at least h, by translating the largest representative in each class modulo h. The residue property persists. Each side thus misses at most M of the integers in its hull. The final maxima differ by at most M, since this holds initially and each new gain is at most M. Hence each is at least \(2M\). Every integer in (2) has at least \(2M+1\) decompositions in the two full hulls, of which at most \(2M\) are lost.

## 3. Paths at one scale

At the scale b use as **active** sites the polygons with \(b\le n<2b\). Partition the positions on each into consecutive blocks of sizes in \([b/64,b/32]\). For instance take blocks of size \(b/64\) with any remainder added to the last one. The blocks only control the short turns. A visit to an active site uses its actual entire polygon as available.

Partition each larger polygon of length at least \(2b\) into consecutive **windows** of at most \(b/32\) vertices, using the minimum number of such windows, and retain the path in each window. Each window is one passive site. Ignore all other vertices in this scale test. Use just seams between two active sites and between an active and a passive site. This gives a loopless multigraph on the sites. Every seam has its own physical contact at either end, the sites have disjoint physical supports, and the multiplicity between any two sites is at most \(m_k\).

The following two conditions on a nonempty **subfamily** of these seams cannot hold in a dyadic-free graph.

1. At every active site each block of D positions with any surviving contact has more than \(3D/8\) surviving contacts.
2. Every passive site with any surviving contact has more than \((H+5)m_k\) incident seams.

We first specify how a simple path of distinct sites will grow. At an internal active site take the exit y in the same block as the entrance x, choosing from a list of at least \(0.36D\) eligible contacts. Keep the short arc of length \(d=|y-x|\) for a base path. Replacing it by the complementary arc gives a gain
\[
                              g=n-2d\ \ge\ 15b/16 .
\]
At a passive site use its path between contacts. There are no consecutive passive sites.

For even n record a completed choice \(h=g/2\). For odd n keep the first such gain pending, then on the next odd cycle record \(h=(g_{\rm old}+g)/2\), with no pending entry left. Continue this pairing in order, regardless of intervening even cycles. The physical option associated to each completed entry is an increment \(2h\). At a paired entry both arcs are changed together or neither is changed. Each list when making a completed choice satisfies §1, including the formula \(h=C-|y-x|\). Use the rule of §1 in successive batches of \(2L\) completed choices along the path. A pending gain may persist across a batch boundary.

### A long section in a physical circuit

Consider a simple physical circuit following one or two disjoint consecutive sections of this path, with at least N internal active turns on one section. Besides the internal turns of these sections, allow at most twenty additional site visits. Each site may occur only once altogether. At the extra sites allow arbitrary simple passages, including a single vertex, in their site supports. Seams between successive visits are the physical unit seams.

**If the base price v of this circuit is divisible by four, it admits a dyadic choice.** Use the short arcs at the internal active turns and fix all other passages for the base price. Let s count all internal active turns. In the sections there are at most \(s+2\) internal passive visits. Counting one seam per visit and using \(n<2b\) at active sites gives
\[
                  v\le (2s+2)b/32+40b+2s+22
                        \le sb/8+100b.
\]

Use only completed choices with every member internal to a single section. At most four odd turns are lost at the boundaries of the two sections, since the odd turns were paired in order. The long section has at least \((N-1)/2\) consecutive completed entries made within it before discarding a possible crossing pair at its start. Even after discarding the two partial batches at its ends and the batch containing that pair, it contains two full batches.

Take two of these full batches as in §2. Outside them, an even h gives a physical change by \(4(h/2)\). Pair up the odd h entries, giving physical changes by \(4((h+h')/2)\), discarding at most one h. All corresponding gains in units of four are at most \(2b\). They are independent of each other and of the two batch sets, since the original active cycles are disjoint.

In these units let W be as in §2. Even disregarding any contribution to the maximum from the two initial batches,
\[
                      4W\ge (15/16)sb-12b-16bL.
\]
Here four possible lost original gains cost at most \(8b\), one discarded h costs at most \(4b\), and each initial batch involved at most \(2L\) gains \(2h\le4b\). Since \(s\ge1000L\), this gives \(W\ge5M\) and \(4W\ge v+24M\). Thus every multiple of four from \(v+8M\) to \(v+4W-8M\) occurs, and the upper end reaches twice the lower. This proves the assertion. All choices are made on separate physical polygons, even when the original path visits several different passive windows of one larger polygon.

## 4. Bounding the number of unusable new neighbors

Suppose the current simple path has sites \(X_0,\ldots,X_t\), with the previously chosen transitions. Call a site Y outside the path blocked if it has at least H **distinct neighbors** on this path. We claim there are at most four blocked neighbors of \(X_t\). The conclusion holds for either type of terminal site. No return around the complementary arc of a passive window is used.

Suppose instead there are five such sites. Fix a seam from each to \(X_t\). Let P be the actual short path along \(X_1,\ldots,X_{t-1}\), including their internal turns and the intervening seams. Give P integer length coordinates from its first site. For each blocked Y use one link to each of its distinct neighbors among these internal sites, at least \(H-2\) choices.

For a link from \(X_i\) to Y, form an approach from P to its Y contact. Inside \(X_i\) take the link contact itself if it lies on P. Otherwise travel from it to the first hit of P within that site and reverse the approach before appending the seam. Write \(p_i\) for the coordinate of the resulting tip on P. This notation is local to the chosen Y. Each approach is disjoint from P except at its tip. Approaches at distinct indices have disjoint interiors up to their Y contacts.

In each Y fix a spanning tree of the site, using a path obtained by cutting a single polygon edge if Y is active. Continue each approach through that tree to the chosen Y–\(X_t\) seam and take that seam to \(X_t\). Let \(e_i\) count the length from the tip on P through this last seam. In \(X_t\) similarly take a spanning tree rooted anywhere and let \(u_Y\) be the distance of the arriving contact from the root.

For each Y retain at least \((H-2)/4\) distinct indices with the **same two parities** \(p_i\bmod2,\ e_i\bmod2\). At least three of the five resulting lists have the same bit
\[
                                 p_i+e_i+u_Y\bmod2.
\]
Of these three choose the list A with earliest first index. From the remaining two choose C with latest last index, writing B for the third. Take the earliest index i of A and latest l of C. The whole B list is in \([i,l]\). Thus in B choose positions \(j<k'\) such that
\[
                          j-i,\quad k'-j,\quad l-k'\quad
                                          \text{are all at least }2N+4 .
\]
Indeed the list has more than \(200N\) distinct integer indices, so the one-third and two-thirds ranks suffice. Each such gap gives at least N internal active turns.

Now construct the following three actual circuits. The outer one takes P from i to l between the chosen tips and returns through C, \(X_t\) and A using the specified approaches and tree paths. It is even by the equal bits above, since the tree path in \(X_t\) has parity \(u_A+u_C\). The inner one takes P from j to \(k'\) and returns through B using the tree path between its two contacts there. Its parity is even, since \(p_j,p_{k'}\) agree in parity and the B return has parity \(e_j+e_{k'}\). The latter equality uses cancellation of the common terminal portions in a tree. It does not require using \(X_t\) in the inner circuit.

Finally take the outer circuit with the P portion from j to \(k'\) replaced by the B return. This is simple. The four tips belong to four different sites with the assigned index gaps, the approaches use only those sites, and A, B, C and \(X_t\) are distinct and outside the chosen portion of P. At each junction site the approach meets P for the first time at the tip, so there is one simple passage. All three circuits have at most eight extra sites besides their one or two sections of internal turns.

If the two even prices are v and w, this last circuit has price
\[
                             v+w-2(p_{k'}-p_j) .
\]
The subtracted term is divisible by four. Thus one of the three prices is divisible by four. Section 3 gives a physical dyadic, a contradiction. This proves the claim.

## 5. Extension and counting

With a nonempty subfamily satisfying both conditions of §3, start with any seam. The terminal has fewer than H distinct neighbors among its predecessors. Maintain this invariant. Do not go to any previous site or any of the at most four blocked new neighbors of §4. A permitted next site then has fewer than H neighbors on the old path, exactly what is needed after extension.

At a passive terminal these restrictions exclude at most \((H+4)m_k\) seams. At an active terminal they exclude at most this many contacts of the arrival block, including the arrival itself. We have
\[
                (H+5)m_k \le 0.015\, b/64 \le 0.015D .
\]
Indeed \(H=10^{21}(k+1)\) and \(m_k\le b/(10^{24} k^3)\), with \(k\ge100\). Thus an active terminal has at least \(0.36D\) eligible departures in that block, and a passive one can also extend. Make the prescribed online choice at each active extension, and any eligible choice otherwise. This would give an arbitrarily long simple path of distinct sites in a finite graph. Hence the two conditions of §3 cannot hold for a nonempty subfamily.

For every scale \(b=2^k\), take all the seams indexed by that smaller scale. These are exactly the active–active and active–passive edges in §3. Until none remain, remove all the current contacts in a nonempty active block with at most \(3D/8\) of them, or all the seams at a nonempty passive window of degree at most \((H+5)m_k\). One of these steps is always possible. Charge each removed seam just once to the site of that step.

An active block is charged at most \(3D/8\) in total. Each polygon is active at one scale only. A polygon of length n that is passive at a given scale has at most \(33n/b\) windows. Consequently the total number of seams is bounded by
\[
 \frac38 S+33 S\sum_{k\ge100}\frac{(H+5)m_k}{2^k}
 \ \le\ \frac38 S+0.066 S\sum_{k\ge100} k^{-2}
 \ <\ \frac25 S .
\]
This bound works for an arbitrary spread of lengths. A seam connecting very different lengths is always charged at the scale of its shorter polygon.

The theorem is a written proof. The pressure conclusion is on the number of actual links between the disjoint polygons. It leaves open short factors, numerous chords and concentrations on a few partner polygons.

The [finite checks](check_polygon_scales.py) and [receipt](check_polygon_scales.txt) cover the inequalities, the character identity, small adaptive choices, small batch sums and physical nested returns. The [directed version](directed_polygon_scales.md) treats repeated receiving contacts and bounded-length paths.
