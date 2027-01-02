# Pass 920 — Leviathan: the true boundary matching, not label multiplicity

A large number of actual labels need not make a prescribed-cut signed test expensive. We compress the boundary by a minimum vertex cover of its **physical incidence graph**, without any identifications, artificial edges, degree-repair cycles, or loss of ordinary stars. In the short-exterior bounded-ratio branch this forces enormous matchings of distinct physical incidences, not merely many labels. This is independent of the Pass918 edge-reduced host.

## 1. Physical cover compression

Take a strict-order dyadic-free test (as in Mabel II's radial_cut_power): connected ordinary open set Z, used true exterior labels L=A disjoint-union H, both colors nonempty, all actual Z-to-L incidences and no label-label edges. Let z count the low ordinary sites, and let D,P be its actual minimum and maximum transverse proper prices. Assume D>=4. Let F be the bipartite graph of the actual incidences between L and Z, and (U,V), U subset L, V subset Z, any vertex cover of F. In particular every neighbor in Z of a deleted label in L\U belongs to V. Each v in V has at least one actual original exterior neighbor (discard useless cover vertices). Every v with an exterior neighbor sees labels of only one color, since otherwise there is a transverse proper path of length two. Color v by that unique color.

Retain labels U individually and promote V to labels. Delete L\U; omit edges between new labels. Remaining ordinary vertices in Z\V keep every original incidence: a lost label would have forced them into V, and a promoted ordinary neighbor is still an actual neighbor. This construction is a literal subgraph of the original host, so is dyadic-free and strict in order, and the number of low ordinary sites across its components is at most z. Each ordinary connected component is used with its true adjacent labels.

There is at least one component with both colors. To see it, take an old transverse proper path, discard either original endpoint if it was deleted (its next site is a promoted vertex of the same color), and split the retained path at all new labels. Its first and last labels have opposite colors. Some consecutive label pair has opposite colors. No opposite-color labels are adjacent: an adjacent pair would extend, using at most two exterior incidence edges, to an old transverse proper path of length at most three. Thus their intervening ordinary segment is nonempty, and in a component Z' of Z\V meeting both colors.

Take any actual transverse proper path in that component from x to y. If an endpoint is a promoted vertex, append one original incidence to any fixed exterior label of its color; otherwise append nothing. These extensions use distinct labels of opposite colors, and their interiors miss the entire path. The resulting path is a genuine old transverse proper path. Thus the actual new extrema satisfy
```
D - 2 <= D' <= P' <= P.
```
No claim is made about paths whose ends are the same color. Each new label used is an old label in U or one physical ordinary vertex in V, so |L'|<=|U|+|V|. By Konig's bipartite matching theorem, this may be taken to be the maximum size tau of a matching of actual label-to-ordinary incidences with both ends distinct. The theorem does not require a bound on label degree, component order or distinct-name multiplicity.

## 2. Exact external passage inheritance

Suppose for every old opposite-color pair an actual exterior simple connector (or a fixed full interval) avoiding Z exists. For each new opposite-color pair use the two fixed appended incidence edges above, together with the old exterior route. The extended exterior route is simple; it misses the new open component entirely. Its fixed length increases by at most two, or its full interval shifts by at most two, preserving width and decreasing signed excess by at most two. The route may pass through unused labels, which is harmless: the new proper passage uses only its two end labels. This argument uses only actual old exterior routes, not a quotient path.

In particular suppose old exterior connectors have length at most h. Apply the guarded signed theorem radial_cut_power (Mabel II, main inputs at fa0d9ae) to the new component with its true color cut. For fixed alpha,eta>0, it supplies a real pair with signed interval E' >= gamma*d' - eta*P' - C(alpha,eta)(1+z+|L'|^alpha). Using the true exterior path of price at most h+2 closes a simple old cycle with an interval of excess at least E'-(h+2). An integer interval [a,b] with b>=2a and a>=3 contains a forbidden power of two (indeed the next dyadic at or above a is <2a unless a was already a power). Here all closed lengths are real simple cycles and the lower endpoint is positive; D>=4 suffices. Consequently the following necessary inequality holds:
```
gamma*(D-2) <= eta*P + C(alpha,eta)*(1+z+tau^alpha) + h+2.
```
It is conditional exactly on the strict-order guarded signed theorem; the compression in §1 and physical extension in §2 are unconditional finite deductions.

## 3. Apply to Pass917's short-exterior class hulls

Use Pass917's actual multi-class component and label graph with threshold D_* and disjoint r-hulls, where r<=D_*-2. Take any bipartition of the represented classes into two nonempty colors. The true transverse minimum is >=D_*-r and maximum <=P, and actual exterior prices <=h+r. No promoted foot can touch both colors when D_*-r>=4. Equation (1) gives
```
gamma*(D_*-r-2) <= eta*P + C(alpha,eta)*(1+z+tau^alpha) + h+r+2.
```
If P<=R D_* for fixed R, choose eta=gamma/(8R). Along any family D_*->infinity with (r+h+z)/D_*->0, the inequality forces tau^alpha >= c(alpha,R)D_* for every fixed alpha>0. Thus for every fixed p>0 the actual matching size grows faster than D_*^p: take alpha<1/p. This is a stronger statement than superpolynomial distinct label counts, because abundant names concentrated at a few feet do not contribute to tau. It also forces superpolynomial *distinct ordinary contact sites*, rather than merely high-degree labels or far-away interior volume.

For the poor classes of Pass919, retain their at most four robust labels and promote their at most nineteen distinct weak-neighbor sites. This covers every incidence in those classes; no artificial degree repair is needed even when the number of weak names is unlimited. Retain all labels from the remaining rich classes (or use a smaller physical cover there). With m classes and rich-class physical cover cost tau_rich, there is a cover of size <=23m+tau_rich. Hence an all-poor family with m polynomial in D_* is excluded in the same bounded-ratio short-exterior asymptotic regime. More generally the remaining large matching cannot be hidden in arbitrarily many poor-class weak labels: either the number of classes or the rich-class physical incidence cover must grow faster than every fixed polynomial in D_*. The bound applies to the real receiver after class-hull extraction, not directly to a synthetic menu.

## 4. Limit and next target

The result forces a large set of private **one-edge** attachments, not yet internally disjoint long detours. It does not bound tau from above by D or P. Nor does it apply to receivers with P/D unbounded or long actual exterior costs, or if the low-site bill is not small relative to D. A physical matching may consist of many leaves supported along a highly connected common body; arbitrary arity cannot be dismissed merely by counting. The next target is a path-packing or separator argument for such a matching, especially simultaneous actual P/D and boundary exposure bounds. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Deterministic controls](check_pass920.js) and [receipt](check_pass920.txt) enumerate small physical cover, promoted-foot and crossing-path controls. They do not verify Mabel's asymptotic signed input.
