# Pass 773 — Mixed-band largest-cell cycle bill and logarithmic scale charge

1 January 2027 UTC. **Open.** [Pass 772](Pass-772.md) obtained uniform fixed growth for all sufficiently large cells in one common allowed dyadic band, with arbitrary parallel contacts. We now prove a genuinely mixed-band analytic theorem. An independent handoff at 13:57 UTC supplied a useful bounded-ratio extension; the additional observation here is that the representative contact charge grows only with the **number of occupied dyadic bands**, not exponentially with their ratio. This lets us tolerate an unbounded ratio of cell sizes at sufficiently large scales.

## 1. Every compatible simple cycle pays its largest actual scale

Use the same physical triangle tiling and induced subcubic region U as Pass 769. Cell i lies in an allowed band \(P_i<L_i<4P_i/3\), \(P_i\) dyadic, not necessarily common. Retain compatibility \(d_i\le\lfloor(3L_i-1)/7\rfloor\). A compatible simple cycle of distinct cells has actual Q spectrum with minimum A, maximum C, gap at most G, and
\[
 A=\sum(1+d_i),\quad C=\sum(1+L_i-d_i),\quad
 G=\max(L_i-2d_i),\quad C\ge4A/3.
\]
Let \(P_*=\max_i P_i\) on this cycle (not a globally chosen reference). Then \(G<4P_*/3\). If \(A\ge3G\), the spectral band lemma of Pass 735 gives a forbidden cycle. Otherwise \(A<4P_*\). If A is itself allowed, \(A<8P_*/3\). Should \(C\ge8P_*/3\), either C lies in the forbidden band \([8P_*/3,4P_*]\), or the entire band lies between A and C and is wider than G, forcing an attained forbidden length. Thus C must be less than \(8P_*/3\). Each actual cell contributes \(1+L_i-d_i>4L_i/7\), proving the necessary size bill
\[
               \boxed{\sum_{\text{cycle}} L_i<14P_*/3.}       \tag{1}
\]
In particular no compatible simple contact cycle contains five or more cells in its largest occupied band, however many much smaller cells are present. This is a literal spectral theorem, independent of cell size or graph order.

## 2. Logarithmic rather than ratio-dependent contact charge

Let the m occupied bands of the selected cell tiling be ordered, with n_j cells in band j and \(k=\sum n_j\). In any compatible simple representative contact graph, within a single band, Pass 769 proves the induced subgraph has no cycles on four or more vertices. Thus it has at most \(3n_j/2\) edges.

Between band j and the union of *all* smaller bands, retain only these bipartite edges. This bipartite graph has no cycle on ten or more vertices: such a cycle has at least five j-band cells, contradicting (1). Every nonempty subgraph of this bipartite graph has a vertex of degree at most four. Indeed if all degrees were at least five, a longest path's endpoint has at least five neighbors on the path, at odd offsets at least 1,3,5,7,9 in a bipartite graph. The farthest closes a cycle on at least ten vertices. Repeatedly deleting a vertex of degree at most four bounds the edge count by \(4(n_j+\sum_{i<j}n_i)\). Hence the total selected simple contact count satisfies
\[
 e'\le E_*=\tfrac32 k+4\sum_{j=2}^m(n_j+\sum_{i<j}n_i)
            \le (4m-5/2)k.                                \tag{2}
\]
The coarser last inequality also follows by charging each unordered pair of occupied bands independently. This improves the bounded-ratio argument's linear dependence on the numerical ratio to logarithmic dependence on that ratio. No external theorem about average degree is needed.

## 3. Combine with sublinear parallel multiplicity

Let dyadic bases range between P and RP, R dyadic, P≥32. The number m of occupied bands is at most \(1+\log_2R\). Independently choose the usual uniform compatible cyclic interval of \(\lceil3L/7\rceil\) ports per cell, retaining all actual intercell contacts with both ports chosen (marginal at least 9/49).

The line-set theorem of Pass 772 bounds retained parallel contacts between *any* two cells in this window, as the proof only needs their short-short two-cell cycles and the bound on the total two interval lengths. Their bases need not agree: the monotone subsequence coordinate range plus two is ≤\(7RP/6\) for RP≥128, since both actual intervals have lengths bounded by \(4RP/7\) in edges. Thus exactly the same argument gives
\[
                        B\le(42/25)(RP)^{21/25}.
\]
Select one representative per retained cell pair, apply (2), and multiply by B to restore all retained parallel edges. Taking expectations gives actual intercell port total at most \((98/9)B E_*\). The disjoint distance-two power-eight arc packing from Pass 769 gives, for \(u=3\sum L_i\) physical sites and s exterior labels,
\[
        10s\ge\tfrac12\sum L_i-(98/9)B E_* -1.              \tag{3}
\]
The minus one covers the genuine possible defect. This is a direct mixed-scale full-contact bound, even when some pair has many parallel edges. If
\[
            \frac{98}{9}\frac{42}{25}
                   (4m-5/2)R^{21/25}P^{-4/25}\le1/4,       \tag{4}
\]
we have \(10s\ge \sum L_i/4-1\). In the ordinary full case there is no minus one. In either case with P≥256 we have \(s\ge u/125\): indeed \(\sum L_i>256\), so \(\sum L_i/4-1\ge (6/25)\sum L_i\), which gives \(s\ge (2/250)u=u/125\). This conservatively includes any permitted one defect without needing an end-factor improvement.

## 4. Two explicit classes

For two adjacent bands, R=2 and m≤2. If \(P\ge2^{64}\), bound \(R^{21/25}<2\), \(P^{-4/25}<2^{-10}\), and \(4m-5/2\le11/2\); the left side of (4) is less than 1/4.

More generally let \(P=2^p\), \(p\ge256\), and allow every occupied band up to
\[
                          R\le P^{1/8}.
\]
Then \(m\le1+p/8\), and the left side of (4) is at most
\[
             \frac{98}{9}\frac{42}{25}(4+p/2)\,2^{-11p/200}.
\]
This decreases for integer p≥256 (the linear factor changes by at most \(265/264\), which is less than \(2^{11/200}\)). At p=256 the bound is less than
\[
                   \frac{98}{9}\frac{42}{25}\frac{132}{2^{14}}<1/4.
\]
Both inequalities are elementary exact rational/exponent comparisons. Thus a uniform \(1+1/125\) expansion holds on this **unbounded number of mixed scales**, with arbitrary parallel reconnections, unrestricted port distances and exterior degrees. The numerical onset is conservative. The explicit finer expression (3) may work at much smaller scales when the actual band counts are favorable.

The independent handoff at 13:57 UTC observed the mixed-band spectral argument with a ratio-dependent degeneracy cap and obtained a fixed factor for \(R\le P^{1/16}\). The largest-cell bill and bipartite contact charge (2) improve it to the above \(P^{1/8}\) window. This credits the independent mixed-band insight while retaining the sharper actual charge.

[Control](check_pass_773.js), [receipt](check_pass_773.txt): 35,000 deterministic mixed-band spectral comparisons, including 140 allowed spectra, all obeying the largest-scale budget. The proof and numerical estimates are analytic, not inferred from this finite range. Unrestricted mixtures of extremely disparate scales, the transfer to arbitrary slowly growing balls, radius-six exclusion, and the full Erdős–Gyárfás conjecture remain open. Native Dot only.
