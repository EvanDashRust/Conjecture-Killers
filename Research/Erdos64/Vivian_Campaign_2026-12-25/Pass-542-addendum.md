# Pass 542 addendum — The concentration theorem and a smaller unequal-return cut

30 December 2026 UTC. Mabel's newer checkpoint [b301552](https://github.com/EvanDashRust/Conjecture-Killers/commit/b3015526a017895c67478a6fbd30fcba1ad53cf3) records her stronger [53a04e3 concentration theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b3015526a017895c67478a6fbd30fcba1ad53cf3/Research/Erdos64/work/astra63/circumference_concentration.md) and [common-prefix cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/b3015526a017895c67478a6fbd30fcba1ad53cf3/Research/Erdos64/work/astra63/unequal_prefixes.md). The former excludes a growing qualified near-attaining opening under a degree-tail condition which is **uniformly integrable on the M scale**, even without a summable decay rate. It generalizes the fixed-cutoff sparse-neighbor theorem of Pass 542. It also gives the particularly useful equivalent concentration obstruction: a growing escape must have a set of o(M) logical vertices with Omega(M) distinct neighbors. Location of those high labels remains open. We record this stronger collaborator result explicitly; no independent full audit of its varying-degree limit proof or Lean verification has occurred.

## 1. Why fixed-cutoff incidence and distinct-neighbor charges are equivalent here

For a qualified actual opening below N the marker-free logical graph F is 2-degenerate. Indeed any logical subgraph of minimum degree at least three would yield an actual physical graph of minimum degree at least three by restoring every chosen whole slot, still below N and dyadic-free. This is impossible even without the marker. It follows that any induced subgraph has at most twice its vertex count in edges.

Take Delta>=4, H={v:d_F(v)>Delta} and Z=union of their distinct neighbors, z=|Z|. All edges incident to H lie in F[H union Z]. Consequently

    (Delta+1)|H| <= sum_{v in H} d_F(v) <= 4(|H|+z).

Hence |H| <= 4z/(Delta-3) and

    z <= sum_{v in H} d_F(v) <= 4(1+4/(Delta-3)) z.

The left inequality counts each distinct neighbor at least once. Thus at any fixed cutoff >=4 a sublinear distinct-neighbor charge and a sublinear incidence tail are equivalent in this logical graph, even when a large number of arbitrarily high vertices share the same neighbors. The direct proof of Pass 542 gives the additive fixed-cutoff ceiling and explicitly bounds the remote-ear loss. Mabel's more general theorem permits no single fixed cutoff with zero asymptotic charge, as long as the tails vanish on increasing fixed cutoffs. It is a stronger scope.

## 2. Unequal lengths: smaller activation separator

The two-endpoint proof of Pass 542 §2 can also replace the first prefix-routing step of unequal_prefixes.md in the varying-degree argument. Retain the middle interval of every bare ear of length >=h, deleting equal short exterior tails of length d=floor(theta h) at both ends, and mark ONLY the two surviving middle endpoints of each as terminals. A packing of t active terminal-to-terminal paths extends directly by those already deleted tails to t private active C-ears of length at least 2d, regardless of extra visits to the old middle intervals. In particular

    t <= a(2d),

where a(s) is the original arbitrary-degree maximum matching of active C-ears of length at least s. No red-blue processing or factor h is needed for this specific bare order application. The marked-path transversal therefore costs at most 2 a(2d) extra sites rather than O(h a(d)); the original tails still cost 2kd. Keep the entire untouched middle intervals in the bare return core. The proof of (5)–(6) in Pass 542 gives

    (k-2t-O(1))_+(h-2d+1) <= C (1+|partial Z_actual|),
    |Z_actual| <= m+2kd+2+2t.

If the neighborhood envelope gives |partial S|<=B(|S|+M) with B a fixed constant (in particular under Mabel's concentration hypothesis at a fixed tolerance), choose theta small relative to CB. This yields

    k <= C_B (1+M/h+a(2d)).

Thus the same qualitative arbitrary-degree remote conclusion follows without any length-class summation and with a smaller activation cut. This does not improve the qualitative k bound of unequal_prefixes.md in the asymptotic varying-degree application, but it simplifies the physical extension and can reduce the deletion budget wherever the marks themselves, rather than just the final normalized k, enter later locality arguments. All middle intervals avoided by the cut are genuinely retained in the bare path core. For other tasks requiring arbitrary middle sites as terminal starts (such as the bounded patch extraction) the earlier all-middle method may be necessary.

## 3. The remaining task

Mabel's concentration theorem and this fixed-cutoff quantitative bound narrow the high-degree escape at the scale of an actual maximal qualified opening. Neither localizes the concentrating set's neighbors to the rim or automatically supplies separated paths from the rim to them. Nor do they decide the finite-minimum question beyond the written comparison hypotheses. Next seek a genuine routing certificate from those concentrated labels rather than assuming their influence is visible at the root. The earlier Pass 541 common-return theorem requires its tree interiors to avoid all switch supports; that compatibility must still be proved.

The degree-count arithmetic is included in [a finite control](Pass-542-addendum-controls.js) and its [receipt](Pass-542-addendum-controls.txt); the endpoint lift was already tested in Pass 542.
