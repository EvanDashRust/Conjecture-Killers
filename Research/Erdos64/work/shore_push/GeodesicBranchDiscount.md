# Shortening with long girth and arbitrarily many unpaired spine sites

Let s,t be distinct sites in a finite connected simple graph H of order k. Apart from s,t and at most U other exceptional vertices, every vertex has degree at least three. Let r≥1 be an integer, and suppose H has girth greater than 4r (a forest has infinite girth). For d=dist(s,t),

    2^r d ≤ k + (2^r−1)U + 2^r−2.

Fix a shortest path Q. At each nonexceptional interior site of Q choose a third edge. Its other end lies off Q: a second edge to a nonneighboring site on a geodesic would shorten the geodesic. Grow a nonbacktracking tree out to depth r from this site, starting with that edge and choosing two different onward edges at each nonexceptional site. Stop a branch on reaching an exceptional vertex. No such tree reaches Q again: a return to another site of Q by a path of length ≤r has endpoints at distance at most r along Q, giving a cycle of length ≤2r. A collision within the tree also produces a cycle of length at most 2r. Trees at different Q sites have disjoint off-path vertices: a first meeting gives an outside path of length at most 2r between their roots, whose distance on Q is at most 2r by shortestness. Their union with that subpath of Q gives a simple cycle of length at most 4r. Thus a tree either charges its root to a distinct exceptional site off Q, or contains at least T=2^r−1 new sites off Q. The s,t exceptions themselves are on Q. There are at least d−1−U roots of the latter kind, counting a possibly negative lower bound harmlessly. It follows that k≥d+1+T(d−1−U), as claimed. The proof has no upper degree assumption.

In particular take a unit path of k sites with m additional chords forming a matching, and U=k−2m. Work only in their physical union, so all interior exceptions are among those U sites. There is a simple terminal path shortening the spine by at least

    2(1−2^(−r))m − 2 + 2^(1−r).

In a girth-nine graph this is at least 3m/2−3/2. It counts actual match endpoints even when many other spine sites have no internal chord. If longer and longer girths are available, internal chords can almost double the elementary one-edge-per-chord discount. No enumeration, kernel assumption, or spanning property in the host is required.

**Ordinary narrow two-poles.** In a connected cubic-interior two-pole let k=b+1 be the number of vertices on a longest terminal spine, let a be the true terminal distance, and let q count spine sites whose spare incidence leads outside that spine. The internal chords form a matching leaving exactly q sites. If the host has girth >4r, restriction to this path and these chords gives

    a+1 ≤ 2^(−r) k + (1−2^(−r))q + 2−2^(1−r).

The strict-ratio counterexample construction requires k<2(a+1). Thus on **every** longest spine it requires

    q > [(1/2−2^(−r))k − 2 + 2^(1−r)] / (1−2^(−r)).

For r=2 this already requires q>k/3−2. Along a sequence with girth and k tending to infinity, q/k must have lower limit at least 1/2. This counts distinct attachment *sites*, regardless of whether many attachments go to one exterior component. The original high-girth graph may have far more vertices outside the spine; the assertion does not substitute their number for q. Without high girth the [dyadic-free chord bound](ChordMatchingPathShortening.md) still requires q>k/27 for the strict ratio (with the displayed path bound's constants, rearrange k<2(a+1)≤(19k+27q)/20).

**At an actual cut.** In a high-girth near-diagonal perimeter as in [the approximation theorem](ArbitraryHamiltonianApproximation.md), apply the sharper estimate in each of finitely many small bins. If θ is the limiting fraction of sites whose matching edges are off the diagonal, bins capture at least (1−θ)N/2 internal chords in total, up to o(N), by weak convergence in their open squares. The total physical winding shortening is at least (1−2^(−r))(1−θ)N−o(N). Every normalized loss below this can be approached with arbitrarily small relative error by making the bins sufficiently fine and using whole simple paths; joining edges, including designated seams placed at bin boundaries, remain. Hence for girth tending to infinity and θ<1/2, both shores together have genuine crossing cycles just below and just above a common macroscopic dyadic. An even exact correction from a private reserve would finish that instance; this estimate alone does not provide one. The hypothesis here concerns actual girth, stronger than the exclusion of dyadic cycle lengths.
