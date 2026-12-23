# Positive limiting measure at unrestricted degrees

Let G be a finite simple dyadic-free graph of order below the
[one-defect minimum](terminal_comparison.md) N, with distinct connected
terminals s,t. All lengths count edges of simple paths. Let P be a longest
s,t path of length m and A any subsequential Hausdorff limit as
\(m\to\infty\) of
\[
           A_m=\{1-|Q|/m: Q\text{ an s,t path in G}\}.
\]

**Theorem.** If the number of vertices of degree below three is bounded,
A has positive Lebesgue measure. Neither the maximum degree anywhere in G
nor the ratio of order to m is restricted. The same holds for \(o(m)\)
low sites if the components off P containing any low site have in total
\(o(m)\) distinct feet on P.

This removes the on-path degree and joint foot assumptions in
[the earlier result](positive_terminal_measure.md). It uses the physical
[site comparison](site_deficit.md) with its computational inputs.
It does not assert positive density of the *integer* lengths or the
presence of any specific power offset.

## A finite bound on the exceptional feet

Write W for a connected component off P. Its feet are its distinct
neighbors on P. Proper passages join two different feet, all internal
sites in W. Write \(p_W(u,v)\) for their **maximum** length. It is at
most \(|u-v|\), in the coordinates on P, by longestness. For any three
different feet,
\[
                p_W(y,z)\le p_W(x,y)+p_W(x,z).
\]
Reach the interior of a longest y,z passage from x through W to first
hit and use each continuation separately.

**Claim.** Fix \(a>0\). There are \(O_a(1)\) path sites H and
\(O_a(1)\) exceptional components such that in every other W, whenever
three feet have all three p values at least am, at least two of the three
feet belong to H.

Partition P into a bounded number of consecutive bins of diameter
less than \(am/8\). The three feet occupy different bins. Fix a pair
of bins X,Y in increasing order. Take a maximal family of such triples
with one foot in each of X,Y, requiring distinct W and no repeated X
or Y feet. There is no restriction on repetitions of the third feet.
As x increases in X the corresponding y strictly decreases in Y.
Otherwise for \(x<x'<y<y'\) the order
\(x,y,x',y'\) using both long passages and reversing the middle
P interval gains at least \(2am-(x'-x)-(y'-y)>0\).
Thus the pairs are nested, with feet in the order
\[
                  x_1<\cdots<x_k<y_k<\cdots<y_1.
\]

The middle third-foot argument of [the ladder proof](r1.md#middle-targets-are-far-away-in-the-formal-order)
gives \(k=O(1+1/a)\). Here is a direct check for large k using
\(i=\lfloor k/2\rfloor\) and its third foot z.

* If \(X<z<Y\), use P to \(x_{i+1}\) and weave through an odd
  number of consecutive ranks from \(i+1\) onwards. Each step crosses
  on the long passage and continues on its arriving rail to the next
  rank. End at the last used y, follow P backwards to z, take its
  passage to \(y_i\) and follow the suffix.
* If \(z<X\), use the prefix to z and its passage to \(y_i\).
  Go backwards along P to \(x_i\), then weave from X through ranks
  \(i-1,i-2,\ldots\) for an odd number of ranks to a y. Finish with
  the suffix there.
* If \(Y<z\), go to \(x_1\), weave through \(1,\ldots,i-1\), go
  to rank i on the arriving rail, use its passage to z and take the
  suffix.

In each weave use all available ranks up to the stated parity adjustment.
The rail pieces are disjoint by the ordering, and every traversed W is
different. The new s,t path has at least \((k/2-3)am\)
edges, proving the bound. Include all chosen components as exceptions
and all their paired tips in H, over all bin pairs. By maximality every
pair in a remaining triple meets H, proving the claim.

## If the spectrum were null

Assume A has Lebesgue measure zero. The number of distinct lengths
is \(o(m)\), by covering their scaled points with grid cells of size
\(1/m\). Thus **every** component has \(o(m)\) feet uniformly by the
[tree estimate](terminal_length_count.md). This gives the hypothesis on
low components automatically when the low-site count is bounded.

Assign to all but \(o(m)\) sites x of P one incident **full** connection
(a chord or a W with no low site). Such a W has at least two feet by N.
We use the following two established consequences.

* The union of hulls of full connections of span \(o(m)\) has \(o(m)\)
  sites, also in the iterated sense as the allowed relative span tends
  to zero. This uses the [fractional saving on a hull](terminal_difference_measure.md#a-fixed-fraction-on-the-hull-of-any-full-component)
  and greedy interval selection.
* The [survival lemma](surviving_ears.md#a-limit-consequence) gives for
  each \(\delta>0\) that only a vanishing fraction of sites are incident
  to an ear of span \(\ge\delta m\) and price \(\le\epsilon m\), in
  the iterated limit \(\epsilon\downarrow0\).

In particular the assigned chords have negligible mass. We show for
the W assignments and every fixed \(\tau>0\) that
\[
 \#\{x:\exists y,z\text{ feet in its W with }
       \min(p_W(x,y),p_W(x,z),p_W(y,z))\ge\tau m\}=o(m).       \tag{T}
\]
The feet in (T) are distinct.

Suppose instead there is a positive fraction, called the sampled sites.
Sample uniformly from these sites. Any single W then has probability
\(o(1)\), uniformly. Record x and the nonempty compact set of pairs
\((y,l)\) of other feet and *all* corresponding proper x,y prices.
In records use coordinates and prices divided by m. Pass to a weak
limit on the compact space of these data with Hausdorff distance
for the sets. The x marginal has bounded density.
By survival, almost surely every pair in a limiting record with
\(y\ne x\) has \(l>0\). Indeed test open events with separation
bounded below and price below a positive threshold, then decrease
the threshold. Every recorded saving \(|x-y|-l\) belongs to A.

### Near feet must be almost rigid, and separated in scale

Fix \(\kappa=10^{-10}\). In almost every limiting record there is
\(r_0>0\) such that
\[
        0<|x-y|\le r_0\quad\Longrightarrow\quad
                   l\ge(1-\kappa)|x-y|.                      \tag{4}
\]
Otherwise take a compact positive-probability family of records in the
support with counterexamples at arbitrarily small spans. Its x projection
has positive Lebesgue measure. For any small b use intervals centered
at these x of radius the violating span, less than b. One can select
finitely many pairwise separated such intervals of total radii bounded
below independently of b. For instance take a finite open cover of
the projection using these intervals, then greedily keep closed intervals
of decreasing length disjoint from the previous ones, using their triples
to bound the covered measure. We can stay away from the two endpoints
by restricting the projection.

Approximate the selected records simultaneously in finite graphs,
using distinct W since each fixed neighborhood of a support record
has probability bounded below and any single W has probability \(o(1)\).
The offending ears still have disjoint closed spans. Their cumulative
savings starting at zero are all attainable individually by successive
compatible substitutions. The total normalized saving is bounded below
by a positive constant and the largest normalized step is at most 2b.
Sending b to zero forces an interval in A, a contradiction.

On **either** side of x, two different positive spans \(s<r\le r_0\)
obey
\[
                         2s\le\kappa(r+s).                    \tag{5}
\]
Indeed take two distinct W approximating this same support record.
On the right, at the earlier x use the nearer tip, at the later x
the farther tip. The two ears interlace, so reversing the middle
section of P costs at most \(r-s+o(1)\) in scaled units for the
omitted portions. The two prices sum to at least
\((1-\kappa)(r+s)-o(1)\). This proves (5), and reflection gives
the other side. Distinct x sites are guaranteed by sampling only
the assigned component at each site.

### Far feet use a finite list of actual sites

Pass to a common subsequence on which the fractional part of \(\log_2 m\)
converges to \(\theta\), and for each positive rational a the bounded
lists \(H=H_a\) in the claim have normalized positions converging
as finite lists. Let T be the countable union of their limits.
Almost surely, all limiting feet \(y\ne x\) in our records belong to T.
In fact, if a finite pair in a record has price at least \(am\) in
physical units, combine that foot with x and one of the two feet
of (T). One of the latter has maximum to the given foot at least
\(\tau m/2\) by the triangle inequality, choosing the other if
there is a coincidence. For \(a<\tau/2\) we can apply the claim.
Except when x is one of the boundedly many hub sites or its W is
exceptional, the given foot belongs to \(H_a\). Those exceptions
have negligible sampling mass. Pass at each strict positive price
threshold and use survival.

Let
\[
             \mathcal P=\{0\}\cup\{2^{j-\theta}:j\in\mathbb Z\}.
\]
Almost surely no price to any limiting foot different from x is in
\(\mathcal P\). Otherwise \(|x-y|\in A+\mathcal P\) for a member
\(y\in T\). This constrains x to a countable union of translates and
reflections of the null set A. In particular for any fixed positive
cutoff on the separation, compactness gives a positive distance of
all such prices from \(\mathcal P\), within each such record.

Fix any arbitrarily small upper bound B on b below. We will keep at
least half the sampled sites, **uniformly in B**. Use \(0<\delta<\tau/4\) with \(2\delta<r_0\) and
\(\rho>0\) so that prices to feet of separation at least \(\delta/2\)
stay more than \(2\rho\) from \(\mathcal P\). Choose
\(0<b<\min(B,\rho/100,\delta/10)\) so the record has no separation
in \([b/1000,b]\). Such rational b exist arbitrarily small by (5).
Indeed taking three separated intervals of this form at consecutive
ratios 2000, any one side can meet at most one of the three since the
ratio of their smallest to largest endpoints exceeds \(\kappa\).
Finally choose a small positive rational \(a<\tau/2\) below every
price to a foot of separation at least b. All choices can be rational.

Use finitely many parameter tuples covering limiting mass greater than
three quarters. They transfer to at least two thirds of the samples by
the open-set bound for weak convergence. Explicitly
use absence of separations in the closed gap, price greater than a
for separation at least b, and require for those feet
\[
 \begin{cases}
 l>0.99|x-y|&\text{if } |x-y|\le\delta,\\
 \operatorname{dist}(l,\mathcal P)>\rho &\text{if } |x-y|\ge\delta .
 \end{cases}                                                 \tag{6}
\]
Both tests may be imposed at equality. The absent failure sets are
closed. Decrease a to a common positive rational value and exclude the
exceptional W at a and the x sites in \(H_a\), keeping at least half.
All remaining feet at distance at least bm are now **actual members
of the same bounded set \(H_a\)**. These are the far feet R of this
particular W. The others L, including x, are within \(bm/1000\) of x.
Take one retained representative x per W and use its tuple throughout
that W. All constants in the argument that follows may depend on this
finite list. All other retained samples
assigned to this W lie in L because they too avoid \(H_a\).

## Cutting off the far feet

Work in physical units again. For \(|L|\ge2\) take the connected core C
of neighbors in W of L, exactly as in the
[two-group comparison](terminal_difference_measure.md#a-long-passage-between-two-small-groups).
In the vertex-block tree of W retain the subtree spanned by those
neighbors, including the full blocks whose centers are used. A single
neighbor gives just one site. Every point of C lies on a proper
passage between two different L feet of length at most \(2bm/1000\).
In a retained block choose two of the incident branches with neighbors
of different feet and use a path through the given point between the
corresponding block sites. This works also for a bridge. Consequently
every point is reachable from the representative x inside C after the
first edge, with length at most \(4bm/1000\). To see this, use the
indicated route from an L foot. If that foot differs from x, first
reach its very same W neighbor via C from x and erase loops. The
initial route to that neighbor has length at most \(2bm/1000\)
since it extends by the foot edge.

No point of C can have a direct R incidence. It would give an x,R
passage much too short in (6), using \(0\in\mathcal P\).
Each component off C in W has just one attachment q in C. Call it U
if it has some R incidence. There is no L incidence in U.
If \(L=\{x\}\), instead take \(U=W,\ q=x\), with a zero-length
initial route. This includes every singleton case since R is nonempty.

For every distinct attachment q select just one such U. The selected
sets \(U\cup\{q\}\) are disjoint, also across components. A representative
x used as q is on P outside \(H_a\) and all other selected sites are
off P.

**Claim.** Each selection gives a path of power length at least two
between distinct R feet, with interior in \(U\cup\{q\}\).

Keep U and all its edges to q and R. If a site sees two R feet we have
price two. Otherwise identify the R feet to one new vertex. A dyadic
in this fold uses the new vertex and opens to the claimed path,
possibly using q internally. Coincident actual ends would already give a
physical dyadic. The fold has order less than N and retains the full
degrees in U. If there is no dyadic there, at most two edges go to R.
Indeed with three or more, prune q if a leaf. At most one bivalent
remains, contrary to N. This argument also applies when q is the
representative x.

Suppose then there are at most two such edges. Choose one \(vy\)
with \(v\in U,\ y\in R\). Consider the connected physical graph on
\(U\cup\{q\}\), retaining q's edges to U only. For terminal pair
q,v its total [deficit](site_deficit.md) is at most two, one for a
possible leaf q and at most one for the remaining missing incidence
after allowing v as terminal. Prepend the fixed x,q access of length
\(l_0\le4bm/1000\) and append \(vy\) to every q,v path. This yields
proper passages without overlap.

* If \(S=|x-y|\le\delta m\), then \(S\ge bm\). Every q,v price
  lies between \(0.99S-l_0-1\) and S, contradicting the site
  comparison \(B\ge2d-2\) for large m.
* If \(S\ge\delta m\), every q,v price exceeds \(\rho m-l_0-1\)
  by (6). Move q to its neighbor if it was a leaf, and likewise
  v if necessary, removing the leaf edges. The large distance
  ensures the stripped terminals stay distinct, are nonadjacent
  and have no common neighbor. To justify the comparison when
  a **second** lost incidence made v a leaf, note that then both
  R edges were at v, a case already dealt with. Thus v has degree
  at least two. The neighbor replacing a leaf q might itself have
  degree two before stripping because of the remaining R edge.
  In that case strip it as well, leaving no remaining loss off
  the terminals. In all cases after at most two deletions the
  terminals have degree at least two and at most one other site
  is bivalent. Identify the terminals. This preserves simplicity
  and gives a graph forbidden to be dyadic-free by N. Its dyadic
  must open to a path between the stripped terminals, as elsewhere
  it would have been a physical dyadic. Restore the leads and the
  fixed access and exit. The resulting price differs from a power
  by at most \(l_0+3\), contradicting (6). Indeed all powers at
  most m after normalization approach \(\mathcal P\) uniformly.

This proves the claim. At any one price no pair of R sites can occur
twice, since the two private passages would give a dyadic cycle.
There are \(O(\log(2m))\) prices since even when q is on P, their lengths are at most 2m. In
that case split the passage at q into two proper ones if it uses q.
As R is in the common bounded set \(H_a\), the **total** number of
selected attachments, and in particular the number of singleton L
cases, is \(O(\log(2m))\).

### Recovering a positive total saving

For each remaining W keep C, all components off C without an R
contact and all L incidences. The retained interior is connected.
All its sites retain degree at least three except possibly the
\(j_W\) attachments counted for W. The L hull has length
\(S\le Bm/500\).

If \(j_W=0\), the fractional saving on a full hull gives an option
saving at least \(S/10\) inside the hull, using just its own retained
connection. If \(j_W>0\) and \(S\le100j_W\), discard W. This costs
only \(O_B(\log(2m))\) assigned sites in total. Otherwise the same
fractional saving works, with the following explicit loss check.
Write M for the maximum saving between the extreme feet in the
retained connection. On a longest such passage of length
\(S-\Delta\), the [internal exposure estimate](two_band.md#a-contact-estimate-allowing-arbitrary-multiplicities)
counts at most \(\Delta+1\) exposed interior sites, since all other
feet are within this hull. The proof uses only longestness in P
and disjointness of approaches assigned to different least labels.
Dropping other feet and branches reaching them as in that estimate,
the total deficit is at most \(\Delta+3+3j_W\). The two terminals
cost at most two. Thus
\[
        S-\Delta\ge 2(S-M)+1-3(\Delta+3+3j_W)/2 .
\]
Since \(\Delta\le M\) and \(S>100j_W\ge100\), this implies
\(M\ge S/10\).

The union of the remaining hulls contains a fixed positive fraction
of all P sites independently of B, for sufficiently large m depending
on B. Each hull has length at least two as two different feet are
joined through W. Greedily keeping disjoint closed hulls in decreasing
length therefore keeps total length at least a fixed positive multiple
of m. All the choices use different W. Add the savings successively.
This gives a uniformly positive range with maximum normalized step
at most B. Since B is arbitrary, A contains an interval of positive
length, a contradiction proving (T).

## The last two groups

For completeness the final reduction is as in
[positive terminal measure](positive_terminal_measure.md#two-groups-in-the-passage-metric).
The full-hull bound and survival allow a fixed positive fraction of
assignments with some foot y at distance \(\ge\delta m\) from x,
every x,y price at least \(pm\), for fixed \(0<p<\delta/10\).
For each fixed \(\epsilon<p/10\), discard a further small fraction
so every price from x to a foot at distance \(\ge\epsilon m\)
is at least \(c_\epsilon m\). Use (T) with
\(\tau=\min(\epsilon,c_\epsilon,p)/2\). Except on \(o(m)\)
assignments, all passages between any two such remote feet cost
at most \(\epsilon m\). The near feet have all internal prices at
most \(2\epsilon m\) by longestness. Hence the two-group comparison
gives a cross passage from u near x to v in the remote group of
price within \(O(1+\epsilon m)\) of zero or of a power. Its cost
is at least \((p-3\epsilon)m\). Join x to the same W neighbor at
u and likewise y at v, erasing loops, to check this claim.
Allow \(\epsilon\to0\) slowly.

Fix two bins for u,v of diameter below \(pm/8\) retaining a positive
fraction of all x. Across different W within this bin pair u increasing
forces v weakly decreasing by reversal. For the same W, all the u
sites in these bins for the selected representatives lie within
\(O(\epsilon m)\) of one another. Otherwise another u in the remote
group of the first x reaches y at cost at most \(\epsilon m\)
(or equals y). It can be approached from that x for less than
\((\epsilon+p/8)m\), with the same incident neighbor, contradicting
the x,y lower bound. Keep one pair per W, still serving all its
assigned x in the two bins to \(o(m)\) positional error on u.
The weak opposite order makes the normalized span distribution
absolutely continuous in the limit. In fact a span interval of
width b forces all u coordinates in an interval of width at most b,
and all their x coordinates within \(o(1)\) of it. This gives a
bounded density. But the limiting spans belong to \(A+\mathcal P\)
by the cross price and the actual terminal substitution. This set
is null, the final contradiction.

The two uses of opposite order are different. The three-foot bound
controlled the *actual* repeated path sites before taking a limit.
At the last step a weak order suffices for a density bound even if
all v sites coincide.
