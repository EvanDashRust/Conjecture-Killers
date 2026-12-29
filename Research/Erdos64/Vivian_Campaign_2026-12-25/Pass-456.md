# Pass 456 — Linear-scale shortcut packing and a separated nested ladder at a macroscopic gap

29 December 2026 UTC. **Written strengthening of Mabel's physical gap-parity argument.** The earlier packing bound was exponential in the number of shortcuts. We replace it by an explicit linear bound at a macroscopic gap, even insisting on well-separated physical tips. The central changes are to contract **whole checkpoint intervals**, not representative points, and to charge every failed departure candidate globally rather than once per checkpoint. This produces many disjoint, short rungs in a common nested ladder. The remaining problem is how to use the full stars along its rails; these rungs alone do not close the original gap or give a bound on the order.

## 1. Setting and interval parity

Let \(P=(0,\ldots,m)\) be an actual simple terminal path, with no simple terminal length strictly between \(m-g\) and \(m\), where \(1\le g\le m\). A shortcut is an actual proper P-ear of length at most an integer \(D\ge1\) and positive saving. Its span is therefore at least \(g\) plus its length. Assume every P site is within P-distance D of the tip of such a shortcut. It suffices to have the shorter-interval tip density in [Mabel's gap isolation theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/37155fc84501e43730b40b8b92a5517b3cab614a/Research/Erdos64/work/astra63/gap_isolation.md).

Take pairwise disjoint, ordered closed checkpoint intervals \(J_0,\ldots,J_k\) on P, the first containing 0 and last containing m. For each open gap between consecutive intervals choose two distinct departure sites \(x_i<y_i\). The left departure offers a proper ear into a checkpoint interval different from the left one; the right departure likewise offers an ear into an interval different from the right one. All offered ears have pairwise disjoint open interiors off P. Arrival sites can coincide. For a **left** offer its departure distance is measured from the right edge of its left checkpoint interval, and for a **right** offer from the left edge of its right interval. Assume each departure distance is strictly greater than its ear length.

Apply [Mabel's endpoint-assignment parity lemma, section 1](https://github.com/EvanDashRust/Conjecture-Killers/blob/37155fc84501e43730b40b8b92a5517b3cab614a/Research/Erdos64/work/astra63/gap_parity.md). The names are now checkpoint **intervals**. Each intermediate segment has two choices for each endpoint: the original checkpoint or the interval containing the corresponding ear arrival. The original assignment is one spanning path from name 0 to k. The count is even, so another spanning path exists.

Realize that assignment physically. Retain the middle from \(x_i\) to \(y_i\) in each gap, and either its two old portions to the interval boundaries or the chosen ear departures. At each interior checkpoint the resulting spanning path has degree two. Join its two actual sites by the interval between them, trivial if coincident. At the end checkpoints join to 0 or m. This is simple: each interval is visited once, gap middles and old portions are mutually disjoint except for joins, and all selected open ear interiors miss P and one another. Orientation of a gap segment is arbitrary. No other checkpoint is traversed by the ear.

Write \(W=\sum_i |J_i|\), where width counts edges, and let T be the set of changed ends. If \(\Delta_t\) is the original departure distance and \(e_t\) is its ear length, the exact saving is
\[
 S=\sum_{t\in T}(\Delta_t-e_t)+ W-W',
 \qquad 0\le W'\le W ,
\]
where \(W'\) is the sum of the actual interval passages in the spanning assignment. Thus any nonidentity assignment saves strictly positively, and
\[
                    0<S\le W+\sum_{\text{all offered ends}}\Delta_t.          \tag{1}
\]
In contrast to the representative-point argument there is **no arrival-radius penalty per changed end**. Each interval's whole width has already been paid once by P, irrespective of whether its two arrivals lie near its same end or opposite ends.

## 2. Global blocker charge

We use a finite ordered pool of candidate departures. At each center \(10D,20D,\ldots,\lfloor m/(10D)\rfloor10D\), select an offered shortcut with a tip at distance at most D from the center, and use that tip as its departure. Successive candidates have true P-distance between \(8D\) and \(12D\), and the end gaps of the pool (including the case of an empty pool) are no greater than \(12D\).

A blocker is either a single off-P site or the entire open interior of an actual proper ear of length at most D. If two candidates meet the same blocker with their own open interiors, their departures cannot be separated by a positive distance strictly less than g. Indeed trim each candidate at its first hit of the blocker, and join through it. For an ear blocker use its internal subpath, without its P tips. Erasing loops gives a genuine off-P connection between the departures of length at most \(3D\) (at most \(2D\) for a point blocker). Because the departures are at least \(8D\) apart, this is a shortcut with positive saving less than g if their separation is less than g. The gap excludes it. Consequently each blocker forbids at most
\[
                              1+\lfloor m/g\rfloor                     \tag{2}
\]
of the candidates **in the whole pool**, not per interval. Empty open interiors forbid none. Distinct candidates may have the same arrival, which is not an interior conflict.

## 3. Interval-and-blocker theorem

Suppose there is an initial collection of at most K disjoint closed checkpoint intervals, including 0 and m, of total width \(W_0\), and at most K initial blockers. Assume every offered candidate whose departure is outside the intervals and whose open interior avoids the initial blockers has its other tip inside one of the intervals. Then
\[
                    g\le W_0+64DK(1+m/g).                              \tag{3}
\]

Proof: We may take the opposite strict inequality and seek a contradiction. In each consecutive original gap \((a,b)\), where a is the right boundary of its left interval and b the left boundary of its right interval, admit only departures from \(a+2D\) to \(b-2D\), inclusive. Process the gaps in order. Choose the leftmost candidate avoiding initial blockers and the open interiors of all previously picked offers. Add its own open interior to the blocker list. Choose the rightmost remaining candidate avoiding this enlarged list, distinct from the first. It is strictly to the right of the first: the latter was the first allowable candidate before adding its own interior. If either pick fails, **merge that whole gap into the adjacent checkpoint intervals**; even a picked offer from a failed gap may remain on the blocker list, but is not used in the final wiring. If both succeed, keep that gap and the two selected offers. Add the second open interior to the blocker list. This process can use the original gaps throughout; merging does not shift either boundary of any other gap. There are at most \(2(K-1)\) picked offers, including discarded ones.

Let B be the set of candidates forbidden by any of these initial or newly added blockers; we can include candidates that were picked before becoming forbidden, which only enlarges B. By (2),
\[
                       |B|\le 3K(1+m/g).                              \tag{4}
\]
For a single original gap, let \(b_i\) be the number of its admitted candidates in B. In a merged gap there was at most one picked candidate there; all others were forbidden by the time of the failure, so its full length is at most \(4D+12D(b_i+2)=28D+12Db_i\). This uses the grid coverage at both boundaries of the admitted band; if that band is empty its gap length is less than \(4D\). In a retained gap, the two departure distances have sum at most \(28D+12Db_i\): the candidate positions before the chosen leftmost and after the chosen rightmost were forbidden, with at most \(2D+12D\) uncharged distance from each boundary. The respective charged sets of candidates are disjoint. All admitted bands for different gaps are disjoint.

The total width \(W\) of the merged checkpoint intervals plus the total retained departure distances therefore satisfies
\[
 W+\sum \Delta_t
 \le W_0+28D(K-1)+12D|B|
 \le W_0+64DK(1+m/g)<g .                              \tag{5}
\]
The two global endpoints cannot now belong to a single checkpoint: in that case \(W=m\ge g\). Every successful chosen offer has its arrival inside some initial interval, by the premise. It cannot enter its own **final** checkpoint interval, because the displacement from departure to any site of that interval is at most its departure distance plus the interval width, bounded by the left side of (5). Every actual shortcut has span at least \(g\). The final intervals and retained offers therefore satisfy Section 1, with departure distances at least \(2D>D\). Their open interiors are disjoint by construction, including those chosen in the same gap. Formula (1) and (5) produce a real terminal path of length strictly between \(m-g\) and \(m\), a contradiction. No upper bound on graph order or degree was used in this finite lemma.

## 4. Three consequences

**Hitting set.** If q physical vertices meet every shortcut, take singleton checkpoint intervals for their P sites and the endpoints of P, and point blockers for their off-P sites. A candidate departure outside the intervals avoiding those blockers must arrive at a P site of the hitting set. Take \(K=q+2,\ W_0=0\). Thus
\[
                    g^2\le64D(q+2)(g+m).                             \tag{6}
\]

**Ordinary packing.** Take a maximal family of h vertex-disjoint shortcuts, singleton intervals for its P tips and endpoints of P, and whole open interiors as blockers. Again the candidate must arrive at an old tip if it avoids the old interiors and tips at its departure. Thus
\[
                    g^2\le64D(2h+2)(g+m).                            \tag{7}
\]
This replaces the exponential-in-h bound of [gap parity, section 3](https://github.com/EvanDashRust/Conjecture-Killers/blob/37155fc84501e43730b40b8b92a5517b3cab614a/Research/Erdos64/work/astra63/gap_parity.md). No diameter hypothesis is necessary beyond the stated tip density.

**Separated packing.** Assume \(g>4D\), and maximize a family of h physically disjoint shortcuts subject also to the condition that all tips on P, including tips of different ears, are at mutual coordinate distance **strictly greater than \(4D\)**. This extra condition on a single ear is automatic by its span. Around each of the \(2h\) tips mark a closed interval of radius \(4D\), clipped to P, and adjoin singleton endpoints. Union overlapping intervals. There are at most \(K=2h+2\) initial intervals, of total width at most \(8DK\), and h open-interior blockers. A candidate avoiding the blockers and departing outside the marked intervals must arrive inside: otherwise it could be added to the maximizing family. Indeed both its tips would be at distance greater than \(4D\) from all old tips and its interior would avoid all old interiors. Equation (3) gives the slightly enlarged bound
\[
                    g^2\le72D(2h+2)(g+m).                            \tag{8}
\]
When \(g\le4D\) this last inequality is trivially true for any h. The conclusion for nontrivial gaps is genuinely stronger than just vertex-disjointness.

## 5. The same-bank nested ladder

In the separated family, partition the P coordinates into consecutive bins of integer width \(\lfloor g/4\rfloor\) for \(g\ge8\). There are at most \(B=1+8m/g\) bins. By the span condition each ear joins two different bins, and at least \(h/B^2\) ears have their lower tips in the same bin and higher tips in another common bin.

Order such ears by their lower tips \(x_i\). They are necessarily in *reverse* order at their higher tips. Otherwise two of them have \(x_i<x_j<y_i<y_j\), because the two bins are disjoint and both tip lists are injective. Use P up to \(x_i\), the first ear to \(y_i\), P backwards to \(x_j\), the second ear to \(y_j\), then P onward. It is a simple terminal path with saving
\[
                  (x_j-x_i)+(y_j-y_i)-e_i-e_j .
\]
Both gaps exceed \(4D\) and both ear prices are at most D, so this is positive; because both differences lie within a bin of width at most \(g/4\), the saving is less than g. Contradiction.

Hence the selected rungs are nested in one common physical ladder, and all tips are separated by more than \(4D\). For \(i<j\), the two rails between corresponding tips plus the two private ears form an actual simple cycle of length
\[
                    (x_j-x_i)+(y_i-y_j)+e_i+e_j .                    \tag{9}
\]
There is no assertion that this length is dyadic. Formula (9) supplies physical pair tests for the next lane, not an arbitrary signed-sum lift.

In the actual ordinary-body sequence covered by Mabel's gap isolation theorem, let p be the true maximum terminal length, with \(g\ge\delta p\), \(m\le p\), and \(D=o(p)\) the common isolation scale. Equations (8) and (9) show that a macroscopic gap forces a common nested, separated ladder with \(\Omega_\delta(p/D)\) genuine disjoint short rungs. Indeed \(2h+2\ge \delta^2 p/(144D)\) and \(B\le1+8/\delta\). This is a linear-scale rather than logarithmic packing at this normalization, even at arbitrary physical degree. It still does not supply the full-star routes needed to merge the nested ladder into a dyadic cycle or a small positive terminal saving. We have not shown a uniform quantitative rate for D or excluded gaps with \(g=o(p)\).

## Reproduction and scope

The [independent deterministic controls](Pass-456-controls.js) construct physical paths for arbitrary interval widths and endpoint assignments, test the exact width ledger, test the global greedy budget with deliberately synthetic blockers, and replay crossing-ear savings. [Receipt](Pass-456-controls.txt). The controls are not a census of real minimal dyadic-free bodies. The finite argument is written, not Lean-checked; its asymptotic application retains the exact hypotheses of Mabel's pinned isolation theorem. No unrestricted vertex ceiling or new general proof of Erdős #64 is claimed.
