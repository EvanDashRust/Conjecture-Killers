# Counting many contacts without reusing a component

Let G, H, Δ, P and F(W,x,y) be as in
[counting between bins](detour_bins.md). In particular the connected
nonempty sets W are pairwise disjoint off P, may have edges between
them, and need not be whole components. We count lost sites of F
relative to H. They include losses to other pieces. Assume the
hereditary site test there, which has computer-assisted inputs. No
upper bound on |G| is used separately. P is longest between its
ends **of its own parity**, m is its length.

## A reserve tolerating larger losses

Use the [independent passage theorem](widening_runs.md) with its
bound on lost sites replaced by at most Z sites per graph, where

    S = min b_i,      b_i ≤ B,      S/√B → ∞,
    Z ≤ C S^(1−δ),    Q = max(√B, Z),    q ≥ ρ Q.

Here δ>0 and C,ρ>0 are fixed, q is the number of graphs. The
same conclusions hold. In particular for U=Σ b_i, one can add any
T in [0,μU/2] and hit a dyadic if an even shifted sum is possible.

To see this, the margin still applies by the polynomial loss bound
in each graph. In a dyadic range [R,2R) put V=max(√R,Z).
Start the initial run at width ≥AV, using ⌈AV/(2k)⌉ graphs.
The short runs are uniform since Z=o(R). The band argument there
works verbatim with the error bound

    O_Δ(Z + √c v + √R)

for v=min(w,R), since AV=o(R), v≥AV and A can be large. Thus
⌈ηV⌉ graphs suffice to reach width 4R for arbitrary fixed η>0,
using R/(AV)≤V/A. There is one point to address in combining the
scales. There may be many dyadic ranges with V=Z, so we cannot
afford to pay ηZ at **every** such range.

If Z≤√B use the original range selection for R≥Z². More generally
try those same ranges, allowing Z>√B. If a range in the lower
half after the parity set-aside supplies at least

    2η√R + 10 B/R + 5,                R≥Z²,

use it as in the original proof. Their total population if none
qualifies is at most 8η√B+O(B/S+log B). Thus for small η there
are Ω(q) graphs left in the lower half with b_i<2Z². Start with
width ≥AZ via ⌈AZ/(2k)⌉ of these, using k so large that this
costs at most ηQ+1. Now at width w, use fresh graphs from this
same pool, testing each against its **own** maximum b_i.

* If b_i≥w, obtain savings in (c w²/(2Z²),w/2] as before,
  since b_i<2Z² and w≥AZ.
* If w/2≤b_i<w, test with v=b_i, obtaining a saving >c b_i
  and at most w/2.
* If b_i<w/2, take the saving b_i−d_i≥S/2.

Hence at widths w≤4Z², every fresh graph offers a saving at
most w/2 and at least a constant times min(w²/Z²,S).
Use enough to double w, pairing odd savings and paying for
one discarded graph. This costs O(1+Z²/w+w/S) per stage.
Stop at width ≥2B or ≥4Z², whichever comes first. At widths
up to 2B the total number used in these stages is

    O(log B + Z/A + B/S).

Beyond 4Z² the full changes of these graphs (≤2Z² each) may
be paired immediately to reach width 2B for O(1+B/S) more.
As B/S=o(√B), the reserve is an arbitrarily small fraction of q
by first choosing A, then k. Its price is o(U) by the lower-half
ordering and a slow diagonal choice. The remaining filling and
parity correction are unchanged. This proves the extension.

## Distinct bins per piece

Let B→∞ and use parameters S,Z,Q as above, now allowing S to be
a lower bound. Use disjoint bins of diameter at most εS along P,
with ε fixed sufficiently small. Suppose W has f_W≥3 selected
feet, each in a different bin for that W. For **all** distinct
selected feet x,y of that W require

    S ≤ b_W(x,y) ≤ B,      lost sites in F(W,x,y) ≤ Z.

There need be no choice of more than one compatible passage in a
single W. Let v count bins. Then

    Σ_W f_W = o(v Q).                                        (1)

For the proof call a pair of bins heavy when at least 20Δ pieces
use both bins. The [two and four reversals](detour_bins.md#counting-triples-even-with-repeated-bin-pairs)
still apply. A site on P is incident with at most Δ different W,
so the heavy pairs form an outerplanar graph. Further, the total
number of pieces is o(vQ). To see this choose three feet of each.
Those using three heavy pairs contribute O_Δ(v) by the same triangle
count and three-bit test. Among the others keep one representative
per light pair after choosing one such pair per piece, losing a factor
at most 20Δ. The graph of the chosen pairs has average degree o(Q)
by the bit assignment in the simple graph argument. In fact if the
average degree were ≥ρQ for fixed ρ>0, retain half by that assignment
and peel to minimum degree ≥ρQ/4. An end of a longest path gives a
simple cycle of ≥ρQ/4 edges by closing to its farthest neighbor.
For large B the F are proper, and the extended reserve gives a
dyadic as before. This proves the piece count.

Color the bins properly with five colors on heavy pairs, by
peeling at degree at most four. Retain one color with at least
one fifth of all incidences. The codegree of any two retained bins
is at most 20Δ. In each W take a spanning tree, and add one edge
to each of its selected feet as a leaf. Choose a root in W. Sign
each bin-piece incidence with the parity of the leaf's depth plus
its P index. For two feet of one piece the sum of these signs
is the parity of their tree passage plus their indices' sum.
Give bins and pieces independent fair bits and retain an incidence
if its sign is the sum of its endpoint bits. Some assignment keeps
at least half. This deals with the possible failure of shortest
passage parities to come from vertex colors.

If (1) fails along a sequence, the retained bipartite incidence
graph has at least ρvQ edges for some fixed ρ>0. Repeatedly peel
pieces of degree below two and bins of degree below ρQ/2.
The first deletions cost o(vQ) in total by the piece count.
The second cost at most ρvQ/2, so edges remain.

Choose a longest simple path starting at a bin x in the remainder.
If ≥ρQ/4 of x's neighboring pieces are on the path, closing to
the farthest yields a simple cycle on Ω(Q) pieces. Otherwise
there are ≥ρQ/4 unused pieces at x. Choose for each a different
bin from x among its neighbors. Each such bin must be on the
path, since otherwise we could prepend this bin and the unused
piece. By the codegree bound at least ρQ/(80Δ) different bins
occur. Close to the farthest via its unused piece. Again the
cycle has Ω(Q) distinct pieces and distinct bins.

Lift inside each bin by the P interval between the two indicated
feet, possibly just one site. Take the chosen tree passages. Their
total with the turns is even by the signs and the incidence cycle.
All turns are disjoint, each W is used only once, and every change
to an arbitrary passage of its F preserves simplicity. There are
at least three visited bins for large B, so every F omits a P
site. The sum of turn lengths is ≤ε times the sum of maxima.
The extended reserve gives a dyadic, a contradiction proving (1).

## Application without a bound on the number of pieces

For example let 1/2<σ≤1, 0≤κ<σ and suppose that, outside
components touching o(m) sites, the components W of G−V(P) are
full in the sense of the earlier proof and satisfy

    f_W ≤ C B_W^κ,
    min over distinct feet x,y of b_W(x,y) ≥ c B_W^σ.          (2)

Here f_W counts **all** distinct feet, B_W is the largest
pair maximum and C,c>0 are fixed. Assume ordinary maximality of P,
or set aside the ≤Δ+1 possible exceptions of the earlier proof,
requiring them also to touch o(m) sites for this application.

Then the [tightness condition (T)](beyond_tight.md) holds. For the
range B/2<B_W≤B take S=c(B/2)^σ and Z=2+ΔC B^κ. Bins of
⌊εS⌋ sites on each side of the common cut (if one was needed)
give distinct bins for all feet. In fact any two on one side have
distance ≥S. Fullness and 3-connectivity give at least three feet,
so m≥S if this scale occurs. Use (1) with v=O(m/S) and sum the
geometric majorant

    O(m B^(max(1/2,κ)−σ)).

For bounded B the component orders are bounded by the same
three-fan and degree argument as before. This proves (T).
Under the remaining hypotheses of strict interpolation we thus
obtain the same D−r and protected-item conclusions as
[before](detour_bins.md#from-the-number-of-feet-to-the-actual-target).

For σ=1 any fixed κ<1 is allowed. A direct way to ensure the
second inequality in (2) is a cycle of length Ω(B_W^σ) in a
2-connected W with the feet having distinct chosen neighbors in W.
Link any two of those neighbors disjointly to the cycle and take
its longer arc. The same observation allows thinning repeated
neighbors by bounded degree when enough distinct ones remain.
If the chosen neighbors number at most two the bounded-foot
argument applies instead. In general the three-foot theorem
gives no lower bound on the **minimum over all pairs**. Short
local branches and shared attachment sites have to be accounted
for separately.
