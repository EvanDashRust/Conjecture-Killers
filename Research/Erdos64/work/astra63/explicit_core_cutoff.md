# An explicit version of the physical core cutoff

This note is an arithmetic supplement to the written proofs in Astra63. It depends on their structural steps, specifically [stable expansion](stable_expander.md), [prescribed anchors](prescribed_anchors.md), [the elementary skeleton](trunc_skeleton.md), [bounded spokes](bounded_spoke.md) and [physical closure](trunc_review.md). The purpose is to remove a remaining unspecified “sufficiently large” from the **core** theorem by specifying generous constants. These bounds are deliberately too large for a numerical search. They do not bound the order of a counterexample. The local comparison is still through 2811, with its precise support described below.

Put
\[
              K=2^{\,2^{64}},\qquad \epsilon=2^{-72},
       \qquad f(s)=s/(100\log_2(2s)).
\]
For a finite simple graph X let \(b(U)=\sum_{v\in U}(3-d_{X[U]}(v))_+\).
Suppose a nonempty finite simple dyadic-free X satisfies
\[
                        b(V(X))\le\epsilon|X|+\tfrac12 f(|X|).
\]
Then at least one of the following holds.

* An actual inclusion-minimal ordinary qualifying subset of order at most K, i.e. \(b(U)\le f(|U|)\) and all proper nonempty subsets of U fail.
* A finite nonempty simple dyadic-free graph of order at most 2811 with minimum degree at least two and at most one bivalent, embeddable after deleting at most one vertex as a subgraph of X. This support may be required to avoid one designated vertex of X. The hypothetical graph itself yields a minimum-degree-three counterexample of order at most 5621 by identifying its one bivalent in two copies if necessary.

The first claim at ordinary minimal cores follows as well. If X is minimal for f, replace the premise by \(b(V(X))\le f(|X|)\). More generally the proof starts from \(b(V(X))\le g(|X|)\), where
\[
                    g(s)=\max\{f(s),\tfrac12 f(s)+\epsilon s\}.
\]
Using the maximum keeps exact ordinary qualification on all orders up to K. A conditional formulation excludes the second alternative at the outset. No claim that such graphs through 2811 have been excluded is needed for the displayed disjunction.

## Explicit excess calculation

Take a minimal set W under g, and its induced graph J, of order n. Since \(2^{-72}\le1/(200\log_2(2K))\), if \(n\le K\) the first conclusion holds. Suppose \(n>K\). Set \(L=\lceil\log_2(2n)\rceil,\ \ell=\log_2 L,\ R=200L\). In particular
\[
     L\ge 2^{64},\quad R>2^{71},\quad
     n\ge2^{L-2}>R^{1000},\quad \log_2 R\le\ell+8.
\]
Throughout, comparisons between increasing powers of L and \(\ell\) can be checked at \(\ell=64\) by monotonicity of \(2^{c\ell}/\ell\) for \(c\ge1/2\).

The minimum degree in J is at least two, since removal of a leaf or isolate decreases b by at least one. For a set S of size \(x\le n/2\) with y outside neighbors and \(1\le x,\ y\le x/2\) the vertex expansion computation gives
\[
 6y>g(x+y)+g(n-x)-g(n)\ge x\log_2(4/3)/(200L^2).
\]
The same inequalities exclude \(y=0\). Use the branch attaining \(g(n)\) to lower-bound the two positive terms, noting that the linear part contributes nonnegatively. Thus the expansion is at least \(1/R^2\). Apply the explicit stable bounds in the next section, retaining the notation E, T, H, \(A=|V(T)|\), \(Q=V(J)\setminus V(E)\), \(q\le R^{325}\). The cycle interval forces H to have a nontrivial odd divisor. No link has an empty interior, since no anchor-to-anchor path has a power length, including one. The off-anchor pieces have \(s\le20R^2\) sites and see at most two different exterior anchors.

For a piece let d denote the actual count of bivalents in J, and put \(x_P=d-\epsilon s\). Set aside Q, a piece containing the designated vertex internally if any, and all pieces with a site seeing two Q labels. The latter consume at most \(20R^2\binom q2\) sites. For any selection of remaining pieces of total order t, retain them, their Q labels and the anchors with at least two contacts into their union. This yields a physical set U with
\[
  t\le|U|\le t+q+2\#\text{pieces},\qquad
  b(U)\le \sum_P (d_P+2)+3q.
\]
The term \(3q\) can be omitted for three pieces with identical Q sets. As in [the uniform gap](uniform_core_gap.md) it is essential to count each inherited bivalent just once. Lost incidences are charged to omitted anchors. An anchor kept has at least two contacts and costs at most one.

Set \(h=\lceil\sqrt L\rceil\). Set aside the following further pieces.

1. For \(2809\le s<h\), those with \(d+2\le g(3s)/3\). There are at most two per size and Q set by proper minimality. Their total volume is at most \(2h^2(1+q)^h\), whose binary logarithm is at most \(1405\sqrt L\,\ell<L/4\). Here \(\log_2(1+q)\le700\ell\).
2. For \(s\ge h\), those with \(x_P+2\le s/(200000\ell)\). There are fewer than \(L^{400}\). Otherwise apply the union calculation to that many. Now \(t\ge L^{400}\), \(|U|\le L^{403}<n\), and \(3q\le t/(200000\ell)\), since \(q\le(200L)^{325}\). Consequently \(b(U)\le\epsilon t+t/(100000\ell)< g(|U|)\), a contradiction.

Let e count all sites set aside. These estimates and \(20R^2(1+\binom q2+L^{400})+q<2^{L/4}\) give \(e<2^{L/2}\). The remaining pieces of size at most 2808 with \(d=0\) are good. All others are bad and satisfy
\[
                  x_P\ge1/2,\qquad x_P\ge s/(400000\ell).
\]
For \(s\le20000\) each bad piece has \(d\ge1\), using \(f(3\cdot2809)>6\) above 2808. For \(20000<s<h\), \(x_P>s/(200\log_2(6s))-2\ge s/(400\log_2(6s))\). For larger s use \(h/(200000\ell)\ge 2^{32}/(200000\cdot64)>4\).

Let G count good sites and \(U_0=A+G+e\), and let j count bad pieces. Summing \(x_P\) over bad pieces gives at most \(f(n)+\epsilon U_0\), since each other vertex contributes at least \(-\epsilon\). Hence
\[
       n\le U_0+400000\ell(f(n)+\epsilon U_0),\qquad
       j\le2f(n)+2\epsilon U_0,\qquad U_0\ge n/(10^6\ell).
\]
For the last inequality use \(f(n)\le n/(50L)\) and \(8000\ell/L<1/2\).

Every good piece supplies a power opening of price 2 through 2809 between actual distinct anchors or Q labels by the first fold in trunc_review.md. If a small comparison fails, deleting just the folded apex leaves support in the piece and we have the second conclusion. Both ends cannot be anchors. For each of the eleven prices the pair graph is simple and square-free by private interiors. Its edges inside Q number at most \(\binom q2\), and its edges from anchors to Q at most \(A+\binom q2\) by summing \(d_a\le1+\binom{d_a}2\). Thus
\[
     U_0\le30889 A+30888 q^2+e,\quad
     U_0\le31000 A,\quad A\ge n/(4\cdot10^{10}\ell)>R^{998}.
\]
Here \(30888q^2+e<U_0/1000\). The extra \(1\) in 30889 counts the anchor itself. Also \(j/A\le1.6\cdot10^9\ell/L+62000\epsilon<1/1000\) and \(e/A<1/1000\).

Every nongood link consumes a distinct bad or set-aside piece. A maximal matching of good links has at least \(A/(24R^2)>R^{995}\) edges. If fewer than one quarter of anchors are covered, take \(\lfloor A/2\rfloor\) unmatched sites with no nongood incidence. All their neighbors are matched. Use skeleton expansion at least \(1/(4R^2)\). A good through price gives \(H\le5618\).

Omit the one matched link involving a designated pole if necessary. At most \(2811 q^2\) matched slots can fail the Q-only fold, since the roots too are private and repeated price and unordered Q endpoints would give a physical power. Apply bounded_spoke.md to each remaining slot. A failure of a one-defect comparison there has support after deleting either the folded z or its merger with one joint. Without z or that merger all remaining edges are physical in the slot. No compressed link or auxiliary decomposition edge is in such a comparison. Thus it gives the second conclusion off the designated site. Otherwise the spoke has a real Q end and power price a with \(2a\ge2^{v_2(H)}\).

If \(q=0\) a spoke is impossible. Otherwise the number of records is at most \(4\cdot2811^3 q<R^{326}\), counting two choices per pole potential, through length, position and spoke price. This leaves more than \(R^{10}\) matched links of one record. The two-link lemma needs at most \(2\cdot3(3R^2+1)+1\) to exclude incompatible choices for a fixed link. The [common-label return](outside_residues.md#two-slots-and-an-actual-shared-label) has price \(|P|+2a\le8433\). After forbidding both interiors and deleting at most one more site the surviving anchors are connected, far too numerous for a minority component. Choose the first power \(2a\,2^{jt}\) at least \(R^{40}+|P|+2a\), where t is the order of two modulo the odd part of H. It is at most \(2^{5618}(R^{40}+8433)<n/R^{14}\), and has residue \(2a\bmod H\). The prescribed return therefore closes a physical dyadic. For the initial cycle-interval test when H is a power of two, take a single slot traversal of length at most \(20R^2\) as the return, forbidding the private interior of that slot on the opposite route. For a direct edge a simple route longer than one between its ends cannot use the edge. The same majority test works with one disabled link. The next power at or above \(R^{40}+R^8\) is below \(n/R^{14}\) and divisible by H. The return plus the prescribed path has exactly that length by the endpoint rule. This proves the claim subject to the following endpoint budget.


## Making “sufficiently large” in the stable inputs explicit

The following ledger uses \(R\ge2^{71}\), \(\log_2(2n)\le R\), \(n\ge R^{1000}\). The structural constructions are the written ones in stable_expander.md, trunc_skeleton.md and prescribed_anchors.md. The estimates here bound each of their uses of a sufficiently large R. All exponents are on R.

### Pruning, skeleton and diameter

In a graph of order u and expansion \(\nu\), put \(\lambda=\delta\nu\), with \(\delta\) the fraction of expansion sacrificed. Initial deletion of \(b\le u\lambda^2/8\) sites permits the greedy pruning of stable_expander.md. The loss including the initial deletion is at most \(2b/\lambda\). Indeed if current pruned loss is at most \(b/\lambda\), the next set has size at most \((b+b/\lambda)/\lambda\). Their total is at most \(3b/\lambda^2<u/2\), so expansion bounds the new pruned loss by \(b/\lambda\) again. A graph of expansion at least \(1/(16R^2)\) on at most n sites has diameter at most \(100R^3\) by doubling balls, using \(\ln(1+x)\ge x/2\) for \(0\le x\le1\). A breadth-first prefix tree of a prescribed smaller order has diameter at most \(100R^3\) as well, using twice the one-ball radius bound. If t sites are deleted in a graph of expansion at least \(1/(4R^2)\) with \(4R^2t<u/4\), all components other than the majority have total order at most \(4R^2t\). Otherwise a union of small components just reaching a quarter would have order at most half and boundary at most t.

For graphs of order at least \(n/2\) and expansion at least \(1/(3R^2)\) use the two-round skeleton of trunc_skeleton.md with \(M=3R^2\). First-round sets have order at most M, and the remaining B has at least \(n/(2(M+1))\) sites. Second-round sets with first-round attachments have at most \(2M\) by the complement test since \(|B|/2-2>2M\). Every union of two candidate second-round sets has order at most \(4M<|B|/2\), as needed in the uncrossing argument. Thus slots use at most \(20R^2\) sites and the skeleton expands by at least \(1/(M+1)\ge1/(4R^2)\). Its order A exceeds \(R^{490}\) by \(n/2\le (M+1)A+2M\binom A2\). The two-link argument there uses \(b=3(M+1)\), with \(2b<A/2\). The modulus is at most \(40R^2\) from twice a link price.

Each stabilization trial excludes at most \(R^{320}\) sites before pruning with \(\delta=1/R\), working expansion at least \(1/(2R^2)\). Cost is at most \(4R^{323}\). The modulus restriction and doubling give fewer than \(2+\log_2(40R^2)<R/4\) trials, so expansion stays above \(1/(2R^2)\) from the initial \(1/R^2\), and cumulative cost is below \(R^{325}\). Every one-further-trial working graph has expansion at least \(1/(3R^2)\). The order bound \(n/2\) therefore applies throughout.

### Short augmentations

For an expander of order at least \(R^{490}\), expansion at least \(1/(4R^2)\), let b bound the sum of exceptional sites and currently used flow support, counting additions and omissions and including all terminals. Pad to \(b\ge R\), and assume \(b\le R^{40}\). Delete these sites and half-prune, losing at most \(16R^2 b\). Outside this unused connected part there are fewer than \(40R^2 b\) split-network nodes including additions and source and sink. As in prescribed_anchors.md, the first entrance to the unused part is an in-node and the final exit is from an out-node. Shortcut between these by at most \(2\cdot100 R^3+2\) split traversals. Thus after augmenting and removing flow cycles the exceptional-plus-support bound may be multiplied by \(500R^2\). At most three augmentations are used. This also applies to a skeleton at the same expansion and order lower bounds.

### Protected endpoints and small reserves

Take \(R^{330}\) disjoint target sets of size \(R^{14}\), possible since \(R^{344}+R^{10}+2<n/2\). After one additional deletion the nonmajority sites number at most \(4R^2(R^{10}+1)<R^{14}\). Two augmentations from initial \(b=3R^{14}\) thus suffice for each pair of protected paths and give cost at most \(10^6 R^{18}\) per pair. Protect at most \(10^6 R^{348}\) sites in all.

In E choose \(R^{240}\) candidate trees of size \(R^{200}\) by the breadth-first rule. Each previous deletion plus protection and D uses at most \(2R^{440}\), below the half-pruning limit. For a sampled family of \(R^{110}\), on deleting the others alone the loss including pruning is at most \(8R^{312}\). At most \(16R^{112}\) candidates could lose over half their vertices. Failure at any of the \(R^{110}\) positions has probability at most \(32R^{-18}<1\). A second half-pruning after a further \(R^{130}\) exclusions loses at most \(16R^{132}\). The specified reserve still has survivors, and misses at most \(10R^{312}\) sites in the reachability test. Thus a tail costs at most \(100R^3\) and an inter-reserve connection at most \(200R^3\). Up to three sequential tails can be kept disjoint and reach a chosen set of more than \(R^{490}\) available anchors.

Working graphs formed by deleting all reserves, D and the supports bounded below cost at most \(2R^{310}<R^{320}\) before pruning and \(8R^{313}\) with pruning, always from E. The \(R^{330}\) protected pairs have distinct target ends across all pairs, leaving at least \(R^4\) intact target pairs in the first working graph. Their protected paths use at most \(10^6 R^{22}\). Draw the two tails to different working anchors off these paths as required. The one-deletion rank test uses \(R^4>4R^2+1\) and all surviving anchors in the majority component. Two augmentations with \(b=2\cdot10^6 R^{22}\) give actual terminal stems of combined support at most \(10^{12}R^{26}\).

### Correction systems and short layout

For a physical lifted cycle of price at most \(R^8\), the three separate tails and cycle data need at most \(2R^8\) initial exceptions in the working graph. The three-augmentation bound gives at most \(10^9R^{14}\) total sites for a committed system including its cycle and stems. At a skeleton link the two paths avoiding the link need only \(b=R\) initial exceptions. Their combined skeleton cost is at most \(250000 R^5\). Every theta cycle including expansions costs less than \(10^7R^7<R^8\). A breadth-first fundamental cycle also costs less than \(R^8\) by the diameter bound and \(20R^2\) slot size. Thus every required gcd test is within the inspected budget.

Fewer than \(2+8\log_2 R<R\) rounds of \(R^{50}\) systems give at most \(R^{51}\) systems, using fewer than \(3R^{51}\) reserves and at most \(10^{10}R^{65}\) total nonreserve sites, including both original stems. This verifies the working graph and tail budgets used above. Each signed sum costs at most \(2R^8+2\) occurrences. All \(R^{10}\) groups take at most \(3R^{18}<R^{42}\) systems. Inter-reserve connections, tree turns and all selected options fit inside \(10^{10}R^{32}\) additional sites, including the two original stems. At every step the extra exclusion budget is below \(R^{130}\). The forbidden set for the long part is smaller than \(R^{80}\) and the base length less than \(10^{10}R^{32}\). This leaves \(r=m-b-R^6>R^{12}\) in the notation of prescribed_anchors.md.

### Long extension and completion

Take \(k=\lfloor n/R^{10}\rfloor\), so \(n/(2R^{10})\le k\le n/R^{10}\). For the \(R^5\) large trees all temporary deletions in E total at most \(2n/R^5\) per pruning, below \(n/(256R^4)\), as required by the pruning estimate. Each of the two approaches to a large tree has length at most \(300R^3\) including the short-tree turn. The opposite approaches add fewer than \(400R^8\) extra exclusions. A fixed right tree V costs at most \(8R^2 k\) with pruning and spoils fewer than \(16R^2+1\) other trees at the half threshold. Including both approach-interference tests loses at most \(700R^8<R^5(R^5-1)\) ordered pairs. Choose the two trees as in the original argument.

For the growth step in \(E_V\) the exclusion Z off the current two trees satisfies
\[
 |Z|\le R^{80}+2R^{200}+n/R^{14}+600R^3\le 2n/R^{14}\le 4k/R^4.
\]
The estimate uses only actual used paths and includes the maximum final overshoot. Excluding Z and U together costs at most \(2k\) before pruning. A separate half-pruning after deleting just Z loses at most \(64k/R^2<k/2\) and thus still reaches both required trees. Each extension costs at least one and at most \(200R^3\) edges, counting its tree turn and the connecting path. At termination, pruning E after removing just Z again retains sites of both final trees. The trimmed last connection with tree turns costs at most \(300R^3\). Total excess over r is at most \(600R^3<R^6\). Thus the positive residual deficit from m is at most \(R^6\). By the endpoint congruence it is divisible by H, hence by the signed step dividing H. The \(R^{10}\) groups suffice.

These bounds leave the original structural routing choices unchanged. They certify the size inequalities in the written construction, without a claim that the full argument has a Lean replay.


## A finite packing corollary at arbitrary maximum degree

Let X be any finite simple dyadic-free graph. One may first remove edges joining two sites of current degree at least four, until none remain. This keeps b unchanged, since both endpoints remain of degree at least three. Call the resulting graph Y. Let R be its sites of degree at most three, including every site of degree at most three in X. The remaining sites are independent in Y.

Greedily apply the displayed two-outcome alternative to induced subgraphs of Y, deleting only the R sites of each new support, keeping the original R fixed. Stop once the current graph is empty or its relative deficit exceeds \(\epsilon\). Every ordinary support contains an edge because its minimum internal degree is at least two. The small one-defect support also contains an edge after deleting at most one vertex, since every remaining site retains degree at least one. Thus at least one R site is deleted each time. Different supports intersect only off R. Their retained physical edges are disjoint because no such edge has both ends off R. The exterior contacts of a deleted auxiliary site are optional witness data and need not be private.

For the number t returned and total deleted sites w one has \(w\le Kt\). Every deleted R site raises total deficit by at most three. Consequently
\[
            (3+\epsilon)Kt>\epsilon |X|-b_X(V(X))
\]
for nonempty X, including the case of empty remainder. Here \(\epsilon=2^{-72}\). The qualifying sets use selected edges of X if initial high-high edges were removed. On restoring the original induced edges each such vertex set still qualifies and can be shrunk to an ordinary minimal set. This last shrinking retains disjointness at ambient low sites, though it may reuse restored high-high edges. At an edge-minimized order minimum no initial removal was needed, so both the induced and edge-disjoint statements hold together.

The [arithmetic control](check_explicit_core_cutoff.py) verifies numerical endpoint estimates only. Run `python -B check_explicit_core_cutoff.py` with assertions enabled and compare [its output](check_explicit_core_cutoff.txt). The sequence of finite graph constructions and their hypotheses are written arguments.
