# Simultaneous access to the short members of a global maximum packing

30 December 2026 UTC. Written combination of [incidence width](incidence_width.md) and the source quota of [Vivian 521 with addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/2dcfd1b0/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-521-Addendum.md). No upper length cap is imposed in the optimization. This preserves the rank license of [Vivian 520](https://github.com/EvanDashRust/Conjecture-Killers/blob/764326d5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-520.md) whenever the specified exchanges avoid the other members.

## Local estimate

Let G be finite simple dyadic-free of order at most N with physical circumference c increased to at least three. Let X contain all sites of degree below three. Choose **any** maximum-cardinality packing \(\mathcal P\) of cycles of length at least \(L\ge4\) in \(G-X\), subject to no upper length limit. Names, order, and tie-breaks can otherwise be arbitrary. The empty case is allowed. Write \(K=C L^d\log_2(2c)\) for the threshold of incidence width, increased to at least L. With \(A=A(L)\) a sufficiently large fixed polynomial in L, define
\[
                   R=4A(K+1),\qquad
       W=\bigcup_{\substack{P\in\mathcal P\\ |P|\le R}}V(P).
\]
Call members of length greater than R large, and the others short. There is a polynomial B in L times \(\log_2(2c)\) with this property:

For **every** \(H\supseteq X\) of h sites and any union U of components of \(G-H\) missing W, every vertex-disjoint family of cycles of length at least L **inside U** has size at most \(2h\). The covering assumption here is only that a component being considered avoids the surviving short members. No condition is imposed on remote components. For \(h=0\) we use the separate argument below.

Moreover, prescribe a vertex-disjoint family of genuine cycles of length at least L and t paths in G. Suppose every component of \(G-H\) meeting a surviving site of that family avoids W. Give each path its actual interval excess or any upper bound \(e_i\) on that excess, and put \(e_i=0\) on cycles. With \(m_i\) the physical lengths and \(\eta>0\) from local pricing,
\[
                         \sum_i(\eta m_i-e_i)_+\le B(h+t).    \tag{1}
\]
In particular no length or price of a large packing member is paid separately. The source bank need not be a subset of the chosen packing.

### Proof

Let k be the number of large members completely inside U and l the number of large members meeting H. We have \(l\le h\). Any remaining member outside H that meets U must be wholly in U and large. Thus a disjoint family inside U of cycles of lengths at least L has at most \(k+l\) members. Otherwise remove the large members wholly in U and those meeting H **among the large ones**, and insert this family. No short member is touched, even if some of its sites were in H. This would increase the count in \(G-X\).

Independently choose an inclusion-maximal packing in U of cycles with lengths in \([L,K]\). Add its sites to H, making \(H'\), at cost at most \(K(k+l)\). Pad \(H'\) to one site if empty. Every component off \(H'\) meeting the k large members avoids the band by maximality. The local cycle estimate of [incidence width §3](incidence_width.md#3-no-branching-graph-survives), with the cut \(H'\), now gives
\[
                   kR\le A(h+K(k+l)+1).
\]
This is a payment by the **lengths** of those old members. No price choice on a newly inserted cycle is used. Since \(R=4A(K+1)\), this gives \(k\le h\), including \(k=0\) if \(h=0\). This proves the count. With \(h>0\) we also have
\[
                             |H'|\le (1+2K)h .
\]
Apply the same local theorem at \(H'\) to the prescribed family of (1), using for U the union of all qualifying components. For zero h any cycle wholly inside U of length at least L is already excluded, and the one padding site can be absorbed by t for a nonempty path family. This proves (1).

We may also add an actual transversal of order \(O((1+2K)h\log(2L))\) hitting **all** cycles of length at least L in U, by the local cut part of incidence width. This includes \(H'-H\). There is a different possible bound \(O(h(L+\log(2+h)))\) by the [long-cycle packing and covering theorem](https://arxiv.org/abs/1603.07588) applied with the count just proved, when \(h>0\). The first bound uses the potentially smaller logarithm of physical circumference.

### With an upper cutoff as well

The same proof of (1) works for the [wider-band optimum in Vivian 522](https://github.com/EvanDashRust/Conjecture-Killers/blob/050947ba/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-522.md) with **any** upper cutoff at least K. For that version keep the comparison of \(k+l\) only for competitors within the wider band. The auxiliary packing used to obtain \(H'\) has all its lengths at most K, so the rest of the local test and the quotas go through. The count of at most \(2h\) by the elementary exchange then concerns families within that wider band only. The unrestricted optimum used here gives the same control without such a qualification. In particular the local quota concerns which parents are reachable from the specified sources, in addition to the global short-parent mass condition.

## Quotas to different globally optimal short cycles

Write \(x=|X|\). Enlarge B so that (1) gives a total cycle-length bound \(B h\) in the case of cycles alone. Fix **any** family of disjoint source cycles of lengths \(m_i\ge L\). Give source i an integer request \(b_i\ge1\) satisfying
\[
                          m_i\ge 2 B R\, b_i.                  \tag{2}
\]
There are mutually vertex-disjoint accesses in \(G-X\) to short packing members, with one tip per short member, fulfilling all but at most \(\lfloor x/(2R)\rfloor\) of the total requests. The source paths can pass through other source cycles. A shared site is counted as a trivial access.

Use the [whole-source network](https://github.com/EvanDashRust/Conjecture-Killers/blob/0665eafe/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-515.md#33-a-stronger-quota-theorem-for-whole-source-cycles), giving source i capacity \(b_i\), actual vertices capacity one and each short target capacity one. Only the first target is reached on each path. In a minimum cut pay the cut source arcs separately. The remaining cost z is on individual sites and target groups. Put those individual sites and the **whole** cut target cycles into H together with X. Then \(h\le x+R z\) and every component meeting a surviving uncut source misses W. Otherwise a path from that uncut source to its first target would have survived. By (1) the uncut sources have total length at most \(B(x+Rz)\), so their total requests are at most \(x/(2R)+z/2\). This proves the quota by integral flow. Trim each start to its last visit to **its own** cycle. This preserves physical disjointness and the distinct destinations.

A separate family can require **no internal visits to any packing member**. Take all large packing members as the source, and keep the same short targets. Use one source per physical source site, and prohibit physical incoming arcs to source sites, as in [the grouped path cut](local_path_cut.md#4-simultaneous-access-without-crossing-other-source-rims). If their total length is M, at least
\[
                              (M/B-x)/R
\]
disjoint direct paths reach globally distinct short parents. This follows by translating the entire cut to sites, with \(h\le x+Rz\), trimming any alleged surviving source-to-target path at its last source. Here **every** access is nontrivial, since the two subfamilies of the same packing are disjoint. One actual simple path in this conclusion uses one source site and one short-target site and meets no further packed site. No quota per individual large source is claimed in this version.

For a packing protected only at a possible single defect, each large source of assigned length at least \(2BR\) has its complete whole-source quota under (2). With \(L=\lceil\log^b(2c)\rceil\), R and B are polylogarithmic in c. In particular a prescribed genuine cycle of length comparable to c reaches \(c/\log^{O_b(1)}(2c)\) **different short members of this same global optimum** up to constant factors, with private approaches missing all other short members. It need not itself be a member. The same whole-source construction applies at a fixed low-excess path by using (1) with t and the stated excess.

## Scope of exchanges

If passages with tips in d short parents miss every **other** packing member and X, any replacement producing more than d disjoint cycles of length at least L contradicts the global maximum, regardless of how long the replacement cycles are. In particular the subcubic rank obstruction with separated actual tips in [Pass 520 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/764326d5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-520.md) applies. This resolves the upper-length license on such exchanges. If an operation passes through j other parents one must instead allow those j losses. No argument above makes a quota path that crosses other sources usable as if it missed them. A single contact per short parent is also not a pair of tips on it.

[Finite controls](check_short_optimum.py) and [receipt](check_short_optimum.txt) check local replacement counts on small packing systems and the algebraic transfer. The comparison, including the unrestricted lengths in the optimization, is a written proof.
