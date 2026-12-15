# True third incidences at four-step returns to a high hub

This finite lemma uses physical simple graphs and needs no compactness, minimum-order comparison, or maximum degree bound at the remote sites. It applies in particular to an actual rim on which every fourth site is a neighbor of a high hub. It distinguishes an internal matching completion from genuine exterior incidences.

Let \(C\) be a cycle and \(h\notin V(C)\). Mark the sites of \(C\) adjacent to \(h\), and assume each marked site is cubic in the entire graph. Thus its incidences are precisely its two rim edges and its spoke. Choose \(g\) four-edge gaps between consecutive marked sites on \(C\). Write each as

\[
                z_i-a_i-b_i-c_i-z'_i .
\]

The sites \(a_i,b_i,c_i\) are unmarked. Require that the two ends of each gap are distinct, different selected gaps have disjoint interiors and no two have both their ends in common. The latter holds automatically for distinct gaps when there are at least three marks on the rim. Assume every selected interior site has degree at least three in the entire graph. Let \(e\) be the number of unmarked rim sites outside all \(3g\) selected interiors.

Then either there is a **physical eight-cycle through \(h\)** or there is a matching of at least \(\lceil g/2\rceil-e\) edges from interiors of *different* selected gaps to distinct vertices outside \(C\cup\{h\}\). The bound is relevant when positive. In fact there is always a matching of at least \(\lceil g/2\rceil\) in the latter case if the \(e\) exceptional unmarked rim sites are allowed among its targets.

## Local proof

Call \(b_i\) a middle site, and \(a_i,c_i\) the side sites of a gap. Each side site has a unique near mark one edge away within its gap and a far mark three edges away within its gap. Each middle site is two edges from both marks. All the lengths count edges.

First a middle site \(b_i\) cannot have an extra edge to a side site \(y\) in a different selected gap \(j\) without making a physical eight-cycle. In gap \(j\) use the three-edge path from \(y\) to its far mark. In gap \(i\) use a two-edge path from \(b_i\) to a *different* mark; there are two choices of mark. Join by the extra edge and the two spokes to \(h\). These paths have distinct marked ends and disjoint interiors, so the eight vertices are distinct. Within its own gap the edges from \(b_i\) to its two side sites already lie on the rim.

Second suppose \(b_i b_j\) is an edge between selected middle sites. If a side site \(x\) of gap \(i\) has an extra edge to any selected side site \(y\), choose a side site \(w\) of gap \(j\) whose near mark differs from the near mark of \(y\). Such a choice always exists. It also ensures \(w\ne y\) when \(y\) belongs to gap \(j\). Writing \(z(s)\) for the near mark, the eight vertices in cyclic order are

\[
           h,\ z(y),\ y,\ x,\ b_i,\ b_j,\ w,\ z(w).
\]

The near marks are distinct, the middle sites are distinct, and the only two side sites in different roles that could otherwise coincide are \(w,y\), already excluded. This includes an extra edge \(a_ic_i\).

Assume henceforth there is no eight-cycle through \(h\). For every gap take an extra incidence at its middle site. If its far endpoint belongs to the selected interiors, the first argument forces that far endpoint to be another middle. In this case the second argument forces **all** extra incidences at both side sites of the first gap to leave the selected interiors. Otherwise the middle incidence already leaves them. Thus each gap supplies a third edge from one of its sites to a vertex \(w\) outside all selected interiors. This extra edge cannot end at \(h\) because the interior sites are unmarked. It cannot end at a marked site because every marked site's three incidences were prescribed.

Any such \(w\) can receive selected middle edges from at most one gap: two distinct middle neighbors would yield an eight-cycle through \(h\) and \(w\), using a two-edge approach to each middle from a different mark. These approaches can be chosen with distinct marks since each middle has two distinct choices.

Also \(w\) can receive selected side edges from at most one gap. For side sites \(x,y\) in distinct gaps use the one-edge approach at \(x\) and the three-edge approach at \(y\), or vice versa. If both assignments had coincident marked ends, the two gaps would have both endpoints in common, contrary to assumption. With a good assignment the two approaches, two spokes and \(xw,wy\) yield a simple eight-cycle. The chosen \(w\) is outside the selected interiors and outside the marked set, so it cannot be repeated on either approach. Thus each resulting target receives the choices of at most two distinct gaps, one middle choice and one side choice. Taking one representative per target and deleting the at most \(e\) exceptional rim targets proves the assertion.

## Completing a nearly periodic rim

On a unit \(4t\)-rim write \(z_i=4i\) in cyclic coordinates. Let \(h\) have precisely these rim neighbors except for \(k\) omissions. At least \(g=t-2k\) cells are good, meaning both ends have spokes. At most \(e=7k\) exceptional unmarked rim sites remain: three interiors per bad cell and the \(k\) unspoked \(z_i\)'s. With at least three marks the preceding argument applies. If every nonspoked rim site receives its third incidence from a matching of additional **rim-to-rim** edges, different chosen gaps cannot be sent to the same exceptional site, since it too has only one nonrim incidence. Hence \(t>9k\) forces a physical eight-cycle through \(h\), independently of the matching order. This also holds for the all-spokes pattern \(t=2\): the two local matching alternatives in the first two paragraphs only need the freedom to choose between the two distinct marked ends of one gap; the hypothesis about two common endpoints was needed for sharing an exceptional target.

For an explicit dyadic-free control *before completion*, let \(D=2^j\ge64\), \(s=4\lfloor D/12\rfloor\), and \(4t=D+s\). On the \(4t\)-rim put \(s\) spokes to a common hub at distinct sites of residue zero modulo four. There are only \(t-s=(D-3s)/4\) missing spokes, either one or two; \(t>9(t-s)\). All marked sites are physically cubic. Suppressing the marked sites after deleting \(h\) gives an unweighted \(D\)-cycle; the length-two links form a matching. The host before completion has no dyadic: its only rim is strictly between \(D\) and \(2D\), and any simple cycle through \(h\) uses a rim arc of length divisible by four and two spokes. All unmarked rim sites are bivalent. The completed matching theorem now shows that *every* attempt to supply their missing incidences by additional rim edges creates an eight-cycle through the hub. In an unrestricted completion with cubic spoked sites, avoidance instead forces linearly many distinct actual neighbors outside the rim by the preceding matching bound. No restriction was proved on where those outside neighbors subsequently connect.

Run `python four_step_hub_matching.py`. It enumerates all simple matching completions for \(t=2,4\) with all spokes, validates the eight listed physical vertices and edges, and separately searches the full adjacency lists for an eight-cycle through \(h\). It also checks seeded examples with omissions. The all-orders proof is the written argument above; the finite outputs in `four_step_hub_matching.txt` are checks of the construction. No Lean kernel replay is claimed.
