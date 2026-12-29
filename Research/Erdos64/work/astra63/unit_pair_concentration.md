# Unit connections concentrate in almost full bin pairs

29 December 2026 UTC. Strengthening of [the simple projection saving](unit_path_saving.md). The effective degree variable is the path size divided by the **allowed multiplicity**, even if the multiplicity grows much faster than any power of this variable.

## Theorem

Take vertex-disjoint physical paths with at most \(B\) sites each and a matching of actual unit edges joining different paths, with all cycles in the union avoiding powers of two. Let \(t\) be the number of paths, \(h\ge1\) an integer bound on the number of matching edges between each unordered pair of paths and \(z=B/h\). Suppose
\[
                         \log_2(2B)\le z^{1/10000}.
\]
The **total** number of matching edges is
\[
                            O(t B z^{-1/1000}).                       \tag{1}
\]
The constant is absolute. The size assumption matters when \(z\) is very small compared with \(B\). Use the trivial matching bound at bounded \(z\).

This result also bounds a selected subbank obtained by throwing out all connections on pairs of multiplicity exceeding \(h\). One must throw out the entire pair to use it as a bound on the mass of thin pairs. The *other* pairs may have as many as \(B\) connections each.

## Small core and long turns

Suppose there are at least \(t h z^{.999}\) edges with \(z\to\infty\). On the simple graph of occupied pairs place the number of edges divided by \(h\) as weight. Every weight lies in \((0,1]\). Use the [small-core proof](unit_bin_core.md#choosing-f) at \(k=z^{.999}/2\) with weighted edge count in the minimality criterion. This produces a core on \(n\le B^{3000}\) bins of minimum **weighted** degree at least \(k\). Here are the reasons the change is legitimate.

* The order test at 400 still fails by the upper weight bound. One deletion gives weighted minimum degree, so the count of **different** neighbors is also large. In the two induced sides every edge weight is counted at least once, giving exactly the same expansion and connectivity inequalities. No use of integer weights occurs there.
* In the large-order contradiction retain one arbitrary original edge per occupied pair. The underlying simple neighbor sets are unchanged. Its maximum degree is at most \(B\), every selected edge is still a genuine unit with distinct contacts and minimum degree and connectivity are available. All the pruning, reserve, residual-flow and two-step assembly arguments use this graph. No missing multiplicity enters the physical test. We do not need the extra robustness assertion for small cores.

Return to all actual links inside that core. Use [Sections 1–5 of the simple projection proof](unit_path_saving.md#1-turn-the-paths-into-long-parents) with the following changes. They specify where the large multiplicity is paid.

Let \(T=\lceil\log_2^5(2B)\rceil\). Make cycles until \(n z^{-.001}/16\) bins have been used. Removing one bin costs at most \(z\) in weighted edge sum. The same minimal subgraph argument yields weighted degree at least \(z^{.999}/16\) and the same \(c/\log^2(2B)\) vertex expansion. Pruning the \(T-1\) internal bins for the closing path is valid since \(T\log^2(2B)=o(z^{.999})\). A greedy turn can enclose at least \(h z^{.999}/100\) actual contacts, because each previously visited bin excludes at most \(h\) choices. Discounting all other edges to bins of the same constructed cycle now costs at most \(2Th\) per bin. This is negligible.

The random choice of active cycles therefore gives \(\Omega(n h z^{.998})\) links to passive bins. Take
\[
       D=h\lfloor z^{.998}\rfloor,\qquad U=h\lceil z^{1.001}\rceil.
\]
Every constructed active cycle has length in \([D,U]\) since \(2TB=o(U)\), and its pair multiplicity with each passive piece is at most \(m=2Th\). Split into sectors and passive paths of at most \(D/128\) sites as before, numbering \(O(nz^{.003})\) in all. Each label still has at most \(U\) contacts.

## Sampling incidences instead of different neighbors

Use
\[
 W_0=\lceil z^{.010}\rceil,\quad \tau=h\lfloor z^{.990}\rfloor,
 \quad \pi=z^{-1/4},\quad t_0=h\lfloor z^{.710}\rfloor .
\]
Peeling sector and class thresholds costs \(O(nh z^{.993})\), smaller than the retained lower bound \(nh z^{.997}\). Sample passive labels for ends at rate \(\pi\). In an active class write \(d_i\le m\) for its number of links to passive label \(i\). The number available to sampled ends has mean
\[
        \mu=\pi\sum d_i\ge\pi\tau/W_0^2=\Omega(h z^{.720})
\]
and variance at most \(m\mu\). Thus the probability of fewer than \(t_0\) **links** is \(O(m/\mu)=O(z^{-.718})\). Retain lists of \(t_0\) links to sampled labels, where a label may appear repeatedly. Exactly the previous sampling count gives \(O(n z^{-.247})\) sampled paths and \(O(nz^{.003+.020-.718})\) deficient classes simultaneously. Deleting sampled labels and sectors with a deficient class for interior use costs \(o(nh z^{.997})\).

## Turn process and end choices

Put
\[
 K=\lceil z^{.100}\rceil,\quad F=h\lfloor z^{.990}\rfloor,
 \quad N_0=h\lceil z^{1.020}\rceil,\quad C_0=\lceil z^{.010}\rceil .
\]
Excluding visited labels still costs at most \(2m(K+W_0)=o(\tau/W_0^2)\) actual contacts. All remaining contacts have different coordinates in a sector, even for links to the same next label. Thus \(|Y|\ge\tau/3\) on the chosen side at a turn. Its span \(H\le D/128\) has \(H/(|Y|-1)=O(z^{.008})\). The proof of the integer identity with the local \(W=2\gcd(Y-\min Y)\) now has exactly the same bounds, including \(df/H=O(1)\) for \(f\le F\).

The clipping bound \(C_0U<WN_0/2\) holds and \(L_0=O(z^{.030})\). Even the logarithm of the clipping range is \(O(z^{.0001})\) by the size assumption. One process ends by \(O(z^{.070}\log(2B))< z^{.080}\) total active turns. Apply the packet proof unchanged, extending by at most \(W_0\) pairs of labels. The tails have residue one modulo the odd part of their own step. The progression still begins below \(KD/16\) and ends above \(3KD/4\) since \(z^{.080}U=o(KD)\). We obtain \(\Omega(n z^{-.104})\) interior-disjoint chains because \(KU=O(h z^{1.101})\).

Choose one recorded **link** uniformly and independently at each end of each chain. The largest probability of an individual end label is \(m/t_0\), so the loop probability is at most \(m/t_0\). Each sampled label occurs at most \(U\) times counting multiplicity across all lists, since they use distinct matching edges and the active parents of their end turns are distinct. For one orientation and a given chain, let \(x_i\) be its first-list counts and \(y_{j,i}\) the first-list counts on earlier chain \(j\). Then
\[
 \sum_j\Pr(\text{first labels agree with }j)
    =\sum_i x_i\sum_j y_{j,i}/t_0^2\le U/t_0 .
\]
Multiply by \(m/t_0\) for agreement at the other end and add both orientations. The total conflict bound \(m/t_0+2Um/t_0^2=o(1)\) is independent of the size of \(h\). Returning to one link per neighbor would lose this cancellation.

The end graph and the common window of [Section 5](unit_path_saving.md#5-end-cycles-with-prescribed-length-residues) now apply exactly, with \(z\) replacing \(b\) in the counts. The end edge-to-order ratio after step, initial-residue and contact thinning is \(\Omega(z^{.103})\), larger than the required \(O(W)\). This forces a dyadic, proving (1).

## Simultaneous local consequence

Let \(P,Q\) be disjoint physical paths with at most \(N\) vertices each in a dyadic-free graph. Put \(L=\lceil\log_2(2N)\rceil\). Suppose the matching of unit rungs has at least \(N/L^a\) members, with fixed \(a\ge1\). At each dyadic scale \(B\le N\) independently partition each path into consecutive bins of at most \(B\) sites, with at most \(cN/B\) bins altogether for fixed \(c\). For any fixed \(s\ge1\), take \(A>10000+1000(a+s+2)\). Except for \(o(N/L^{a+s})\) individual rungs, **simultaneously** at every such scale the rung belongs to an original bin pair carrying at least \(B/L^A\) rungs.

Indeed for \(B\le L^A\) this is automatic. Otherwise apply (1) just to the rungs in pairs of multiplicity less than \(B/L^A\) with \(h=\lfloor B/L^A\rfloor\). Then \(z\ge L^A\), satisfying the size condition. The total at one scale is \(O(N L^{-A/1000})\), so the union bound over \(L\) scales suffices. This does not require a single partition to be optimal. The thick pairs are measured before the deletions.

There is also a fixed-density version. At each scale take \(h=\lfloor B/\log_2^{12000}(2B)\rfloor\), starting at \(B_0\) large. The bad mass summed over dyadic \(B\ge B_0\) is \(O(N/\log_2^{11}(2B_0))\). Thus with \(k\ge\delta N\), all but any fixed prescribed fraction of the rungs can be protected at every sufficiently large scale, with the initial scale depending only on that fraction, \(\delta\) and the bin-count constant.

The result forces repeated nearby contacts on both rails at the same time. A permutation can reverse or rearrange different groups at different scales. No global monotone order is claimed.
