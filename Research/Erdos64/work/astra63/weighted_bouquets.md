# Strict detours for weighted exits and proper crossings

Use the [one-defect minimum](terminal_comparison.md) N, infinity allowed.
All graphs are finite, simple and undirected. All paths are simple, with
length in edges. A dyadic cycle has length a power of two at least four.
This is a written argument using the [margin with degree losses](damaged_margin.md),
including its earlier computer-assisted dependencies.

## Statements

In a graph with a designated vertex t, take any collection of simple paths
from t to centers \(v\ne t\). Require the following.

* Each length D is a power of two at least **two**. Each combination
  \((v,D)\) used occurs at least twice.
* The paths are distinct. They are disjoint off t except that paths to the
  same center share that endpoint.

Let \(\mu_t\) be the maximum number of paths in such a collection, called
a bouquet. It is monotone under subgraphs retaining t. Each individual
path belongs to a dyadic cycle through t by using a second one in its
group. Conversely splitting any dyadic cycle through t at its antipode
gives a group of two. In particular \(\mu_t\ge2\nu_t\) for the packing
parameter in [weighted exit](weighted_exit.md).

Let F be connected of order strictly below N, with distinct terminals.
Specify either just t or both s,t as artificial. Deleting all artificial
terminals leaves a dyadic-free graph. At each artificial terminal i measure
\(\mu_i\) after deleting any *other artificial* terminal. Count sites of
degree below three off s,t, with r adjacent to at least one artificial
terminal and z adjacent to none. Set
\[
                M=1+z+r+\sum_i\mu_i .
\]
On edges incident with artificial terminals use nonnegative integer
weights, zero elsewhere. Write w for their sum along a path. The
two-artificial case can assume s,t nonadjacent. For some absolute
\(\lambda>2\) we have
\[
 \boxed{\displaystyle
 b=\max_{P:s\to t}(|P|+\lambda w(P))\ \ge\
 \lambda d-O(1+z+\log M),\qquad d=\min_{P:s\to t}(|P|+w(P)).} \tag{1}
\]
The size of the weights and the number of incident edges are unrestricted.
The new feature is the strictly larger slope with only logarithmic cost
for terminal-adjacent losses and for exceptions to the cycle hypothesis.

For connected physical W with a root s and at least one incidence to exterior labels Y as in
[terminal losses](terminal_losses.md), assume \(|W|+1<N\) and z low
sites off s counting the exterior incidences. Assume dyadic-freeness of
W with all its listed incidences. Suppose every proper passage between
distinct labels has length at most L, \(L\ge2\). For **some fixed final
incidence e** the ordinary longest and shortest proper exits to e satisfy
\[
               B_e\ge\lambda d_e-
 O(1+z+\log(1+|Y|)+\log\log(2L)).                            \tag{2}
\]
A proper path has all internal sites in W. For [proper crossings](weighted_crossing.md)
between nonempty disjoint sets X,Y of labels, assume every label occurs,
\(|W|+2<N\), count all low sites in W and impose the same upper bound on
passages between any two distinct labels of their union. Then
\[
 \max_P (|P|+\lambda w(P))\ \ge\ \lambda\min_P(|P|+w(P))-
 O(1+z+\log(1+|X|+|Y|)+\log\log(2L))                        \tag{3}
\]
over proper X,Y passages with arbitrary nonnegative integer exterior costs.
In particular the ordered-cut conclusion (10) of weighted_crossing.md
holds with \(\lambda\) in both places occupied by 2. The two endpoints
of the resulting passage are choices, not prescribed labels.

### Counting and projecting

To deduce (2),(3) from (1), retain one arbitrary exterior edge at each
interior site into each set it sees. Identify the labels within each set.
The new terminal paths open to actual passages without any change in
length or cost. New losses of degree are adjacent to a terminal.
The number of sites with two original neighbors in one set of m labels
is \(O(m)\) by the [two-edge projection](weighted_exit.md#physical-exits-with-reuse-of-destinations).
Indeed internally disjoint paths of the same power length between
distinct labels give a simple dyadic-free graph on the labels, since
parallel paths give a dyadic and a dyadic cycle lifts to a simple dyadic.
Here all path interiors avoid the entire label set. We use the
[hereditary linear edge bound](https://arxiv.org/abs/2010.15802).

For a bouquet based at the merged site, fix one price D. Every group at
this price opens to paths from distinct labels to its center, since
repeating a label gives a physical cycle of length 2D. Choose two per
center. This gives internally disjoint passages of length \(2D\le L\)
between distinct labels. Thus the number of centers at D is \(O(m)\).
Now project **all** the D paths onto the bipartite graph of labels
and those centers. All interiors avoid this set and are disjoint.
The same simplicity and lifting argument bounds the number of these
paths by \(O(m)\). Summing gives \(\mu=O(m\log(2L))\).
This proves (3). For (2), choose the weight at a retained last edge e
to be \(D_0-d_e\) with \(D_0\) the largest such minimum. Every such
edge can be reached in W. The minimum is \(D_0\). Reading off the final
edge of a maximizer proves (2) because the proper paths before that edge
were left completely intact. For the ordered cut, use the two boundary
weights of (10) there and round coordinates with constant loss.

### One exceptional label at slope two

For use in the proof of (1) we need a different extension of **the old
slope-two result only**. Let one exterior label s be exceptional, so
that the graph after deleting s is dyadic-free. Measure \(\mu_s\) on
the unmerged graph. Keep the same hypotheses on the order after merging,
on the labels, and on the upper bound L. In (9),(10) of weighted_crossing.md
one may add \(O(\log(2+\mu_s))\) to the loss.

Indeed apply (7) there after choosing incidences and merging as above.
A packing of dyadics through one merged terminal, avoiding the other,
opens to paths of power length with disjoint interiors. Those with two
ordinary labels have different endpoints and the preceding fixed-price
bound applies. Those with both ends at s give at most \(\mu_s/2\) by
splitting the cycles. Those with exactly one end at s, grouped by the
other label and price, give at most one singleton per label and price.
The nonsingleton groups **together** form a bouquet. All their interiors
are in W, so no label is interior. There are \(O(\log(2L))\) prices for
the distinct-label paths. The same counting at price two bounds the
number of W sites losing degree by \(O(|X|+|Y|+\mu_s)\), using two
distinct original neighbors per site. Every new low site is charged in
the logarithm. This proves the extension even if cycles through s with
no other label are extremely long.

## Proof of (1) by changing the complexity in the physical argument

We use the independently developed [physical proof](weighted_damage.md),
which proves (2),(3) directly. We give the modifications to prove (1)
without the assumption that one can undo the terminal into actual labels.
This generalization also explains the exceptional-label test.

First take just one artificial terminal t. Throughout that proof replace
its \(D=1+z+r+\nu\) by \(M=1+z+r+\mu_t\). Replace its entire charge
\(\phi(D)\) by \(K\log_2 M\), *including at one*. In particular the
desired stronger assertion on a 2-connected graph when \(M>1\) is
\[
                   b\ge\lambda d-Kz-K\log_2 M .
\]
Allow a further absolute loss C in general. Use its choices of the
physical slope \(\lambda_*>\lambda>2\), the absolute base/chain loss
and large K.

* At \(M=1\) the whole graph is dyadic-free by splitting at antipodes.
  There are no interior low sites. Its t degree is at most two, by the
  one-defect argument there. Thus for **every** eligible final edge e,
  \(B_e\ge\lambda_*d_e-C_1\) in ordinary prices by the physical
  [damaged margin](damaged_margin.md) after deleting t. Direct edges
  also satisfy this with a fixed constant.
* Trimming branches, taking a 2-connected side and deleting a redundant
  arm at a high core mark can only decrease \(\mu_t\). These operations
  satisfy the same low-site accounting as in the physical proof. For
  disconnected terminal deletion with no 2-connected side each side is
  a chain of at least two blocks, so no dyadic cycle in that side through
  t visits the other terminal. Every bouquet path belongs to such a
  cycle. Hence the side bouquets add despite sharing that other terminal,
  giving \(\sum(M_j-1)\le M-1\). The saving \(K\log_2(4/3)\) still
  pays the required fixed loss on one side.
* For the connected-deletion block, arm bouquets can be combined by
  disjointness off t, including distinct marks, so again
  \(\sum(M_j-1)\le M-1\) there. Normalize every long t-arm price by
  taking its floor and adding the common integer
  \(h=\lfloor K\log_2 M-K/4\rfloor\). Write \(B_j\) for the result,
  \(a_j\) for the arm minimum using the short rule. The induction on
  the strictly smaller arms gives
  \[
     B_j-\lambda a_j\ge -Kz_j-C_2+K(\log_2(M/M_j)-1/4).       \tag{4}
  \]
  Here \(z_j\) is its ordinary interior loss count. The \(K/4\)
  extra debit is necessary for at most one arm. All other arms have
  \(M_j\le(M+1)/2\le3M/4\). Thus the common-mark and chart tests
  in that proof still apply. In the remaining disjoint-mark 2-connected
  core one may again ensure that a mark on a side of size at least
  three has core degree two. Perform any high-mark arm deletion **before**
  shifting and apply the induction first, as there. This removes a
  possible difficulty with obtaining clean prices at a shared exit.

### Where the proof changes

The only use of the physical label representation in the inductive
step is in the larger disjoint end after the rigid-leg deduction. The
shared case uses just two arm prices and a physical contact, with the
same total debit as before. In the disjoint case use \(Kz_e\) counting
the extra \(K/4\) as there. Repeat through (7) of weighted_damage.md
using (4) above in place of (5) there. The limiting contradiction setup
gives
\[
 Kz_e=o(T),\quad K=o(T),\qquad
 B_j-\lambda a_j=o(T),\qquad \log_2(M/M_j)=o(T)
\]
uniformly in j. The last conclusion uses \(z_j\le z_e\).
The normalized x-to-mark routes in the core avoiding w all have the
same positive limiting length Z, both short prices after translation
are Z, and the translated unrestricted upper bound is \(3Z\).
These deductions use [the two orders](damaged_ends.md#the-marks-are-all-rigid-at-this-scale)
only in the physical core, with the new integer arm witnesses available
at every mark.

Call \(M_j=1\) pure. The number n of impure arms is \(\exp(o(T))\)
or zero, by summing \(M_j\le2(M_j-1)\) over them and using the
uniform log bound. For the far-third test only, replace every impure
arm by a direct edge from its mark to t. Keep **all** pure arms and a
single common t. All marks are full by their two core incidences and
at least one arm edge. Every retained arm has all its internal degrees.
For any eligible edge e at t in a pure arm, of weight w, we have
\[
 B_e+\lambda w\le B_j+1,\qquad d_e+w\ge a_j.
\]
By the strictly stronger base estimate with \(\lambda_*\) this gives
\(d_e=o(T)\) and then \(B_e=o(T)\), uniformly. Every actual t-to-mark
transit in the modified arms now costs \(o(T)\) in physical edges,
regardless of the translated common shift or the weights.

Deletion of t in this modified graph leaves a physical subgraph, and
\(\log(2+\mu_t)=o(T)\) in the modified graph. If no pure arm exists,
there are at most n edges at t, sufficient. Otherwise the log bound
at one pure arm gives \(\log M=o(T)\). In any bouquet remove all
paths using new edges and all resulting singleton groups. At most
\(2n\) paths disappear. The remainder belonged to the original graph,
so the new parameter is at most \(M+2n\). For a two-artificial block
this reasoning takes place at one end entirely omitting the other.

Use the [far-third test](damaged_ends.md#a-contradiction-at-the-far-third-of-a-rigid-leg)
with t and w protected. We spell out how the modified graph is used.

1. Deleting t leaves each arm hanging at a single mark. No competitor
   on the x,d leg L has been added. The untouched-interval argument
   uses only unprotected components and a physical subgraph missing
   t. It gives positive density of protected feet in a closed strip
   strictly inside \((2Z/3,Z)\). As there, neither a direct contact
   to w nor a direct contact to t is possible on that strip. For t
   the contact would occur at a mark, whose prefix from x would be too
   short. The components meeting either remaining chart leg cost only
   \(o(T)\) feet. Remove these, including the c arm when applicable.
2. At a remaining off-leg component W take its actual L feet, w and t
   where present, with coordinates as in the far-third proof. All
   proper prices between distinct labels are \(O(T)\). L,L prices
   equal span to vanishing scaled error, w,L prices to y are at least
   y in scaled units. Indeed the continuation via d uses the original
   short or long d arm and cancels its common translated cost. Any
   passage ending at t uses as final piece a transit through one
   modified arm. Cut that piece off. For L,t from y the rest has
   scaled length \(Z-y\) by prefixing from x to the mark. For w,t
   use the short and long prices at its mark in the original end to
   get the lower bound Z and a bounded upper bound. Such a w,t passage
   avoids x internally since x is on L. Reattaching the modified arm
   costs \(o(T)\). The only low sites in W after retaining its contacts
   are among \(o(T)\) exceptions. There are \(O(T)\) labels, and
   \(|W|+2<N\) since W omits L.
3. Choose a missing bin as in the cited proof. Apply **the exceptional
   label slope-two estimate above**, treating t as exceptional. Its
   log cost is \(o(T)\), since the tested graph is a subgraph of the
   modified graph. With a positive gap the doubled crossing cannot be
   L,L or L,t. A w,L crossing to y gives translated price at least
   \(3y+Z>3Z\) using the w,c leg. For w,t discard its final modified
   arm. Use x,d,w, then this crossing to its actual mark, then the
   recorded shifted comparison at that mark in the original graph.
   The translated price is at least \(4Z\), since the discarded end
   has negligible physical length and the reinstated arm has zero
   translated long price in the limit. The crossing interior avoided
   the chart legs, and the reinstated arm is private. Neither route
   requires any contraction of a physical cycle.

This is the same contradiction as in the physical proof and finishes
the only changed end estimate. The corrected transfer and join there
therefore give
\[
  2(b+h-\lambda d)\ge-1.5K(z+1/4)-C_5 .
\]
The shift saves \(K/2\) on the double budget, leaving \(K/8\) after the
extra debit, sufficient for the fixed loss. This proves the one-end
induction.

### Both ends

Use exactly the two-end reduction of weighted_damage.md with M from
(1) and **no exterior label term**. At two different end blocks use
the just-proved one-end bound on each and the ordinary margin between
them. On a nonbridge block with connected terminal deletion shift at
each artificial end by \(\lfloor K(1+\log_2 M)\rfloor\).
All its arms admit the one-end estimate, and \(\sum(M_j-1)\le M-1\)
at each end separately. Every internal site retains all its incidences
so a low interior counted as ordinary in an arm belongs to the global z.
Both end comparisons therefore have at least the savings in (4).
The preceding rigid-leg argument applies at each end with its own
exceptional label. The physical core has 1-Lipschitz integer short
coordinates in the weighted metric. Each joined route uses exactly
one arm at each end, each with a single common shift. The same bound
with \(2h\) in place of h and \(1/2\) in place of \(1/4\) now
suffices for (1). No two-end recursion is used.

The two proofs give the same physical consequences. In the artificial
version the price of merging is measured intrinsically by the bouquet
count. Neither estimate controls the gaps in the set of realized lengths
for a particular crossing.
