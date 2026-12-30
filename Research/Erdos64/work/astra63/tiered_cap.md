# Separating the low and high label budgets

30 December 2026 UTC. This quantitative variant of
[single-power service](single_power_cap.md) is for a cut obtained
by a matching bound at more than one scale. Here and below
superpolylogarithmically sparse means a count bounded by
\(o(n/\log^A n)\) for every fixed A. We use this convention
for counts, not for prices.

## 1. A three-level cap test

Use the private stations, possible paired conflicts and full
negative sign in [the earlier statement](single_power_cap.md#1-conclusion)
on a path of n sites. There are three groups of labels.

* A set of \(o(n/\log^A n)\) labels for some sufficiently large
  absolute A may have arbitrary positions but only power prices
  bounded by a fixed constant Q. It suffices to take \(A=100\).
* A second group of labels, on or off the rail, has prices at
  most K. For every fixed B the number of these labels times K
  is \(o(n/\log^B n)\). Here K is bounded by a fixed power of
  \(\log n\), or grows faster than every power of \(\log n\)
  with \(\log K=o(\log n)\). In either case require also
  that their count be at most \(n/U\) for
  \[
              (\log(2K)+\log\log n)^2=o(\log U),\qquad U=n^{o(1)}.
  \]
* The remaining labels are off the rail. The sum of their
  maximum actual power prices is at most \(n^{1-\alpha}\)
  with \(\alpha>0\) fixed.

The conclusion is
that the served fraction is at most \(1-c_\alpha\) for large n,
where \(c_\alpha>0\) is independent of the low rates and K.

We give the main calculation first with both low counts
superpolylogarithmically sparse and K bounded by a fixed
power of \(\log n\). A label can always be put in the
highest applicable price class, as long as that class pays
its actual cap. Assume \(K\ge4\).

For fixed dyadic prices \(D\ge E\) and a dyadic sum S, a
collision has separation \(S-D-E>0\). It concerns different
groups of stations. As in
[the one-sign proof](paired_cap_service.md#3-descending-blocks-with-only-one-full-sign),
we need same-sign collisions at \(S=2D\), and opposite signs
at certain translations \(S\ge4D\).

For \(D>K\) and \(S\le D n^{\alpha/10}\) use the proof of
[single-power service §§2–4](single_power_cap.md#4-finishing-the-collision-argument).
Here are the rate checks.

1. The number of labels with cap at least D is at most
   \(n^{1-\alpha}/D\), and they are all exterior. Every
   occurrence of that estimate in the high-end projections
   and the final group count therefore still holds.
2. In the exterior test the summed cap at **all** labels is
   superpolylogarithmically sparse under the initial convention. This pays the losses
   of low stars with fewer than 100 times their cap in
   surviving pairs. The surviving bins of size \(16S\) have
   \(16S\gg\log^B n\) for each fixed B if any contrary count
   of order \(n/\log^b n\) occurs. Indeed a localized pair
   list at a single low label fits in one bin, with distinct
   positions in it. The estimate uses only superpolylogarithmic
   sparsity of the number of low labels.
3. The local test uses bins of size at least
   \(n^{2\eta}\), with \(\eta=\alpha/10\). Start the two-grid
   deletion at \(n^\eta\) in place of \(n^{\alpha/3}\).
   The loss to expensive bins is \(o(n)\) by summing all
   on-rail caps times \(O(\log n)\). The one-time mixed-price
   bad-bin loss is still \(O(n/G)\) at fixed large G.
   The high station is exterior by \(D>K\), so the previous
   lower bound on D from counting nearby labels is unnecessary.
   For the congruence check \(2D\) is a growing power divisible
   by the two-part of every \(g\le G\) when K tends to infinity.
   We can always increase a bounded K to \(\log n\).

Thus all these collisions are \(o(n/\log^b n)\) for each
fixed b after the one deletion. The block proof needs only
\(b=4\). When the first-group count is just \(o(n/\log^{100}n)\)
use \(b=4\) throughout. The bin size is then at least
\(\log^{90} n\) in step 2, more than needed for the
normalization and the common power-of-two modulus.

For \(D\le K\) take translations no larger than \(16K^2\).
If all low counts are superpolylogarithmically sparse and
K is polylogarithmic, these collisions have the same bound
directly. Discard starts within \(32K^2\) of an on-rail label.
In a maximal collection of disjoint collision spans every
pair now gives a simple physical power path between distinct
labels. Thin at constant loss to remove reused pairs of
station supports, since a group has size at most two.
The fixed-power projection costs at most twice the total
number of labels. Each selected span blocks \(O(K^2)\)
collisions of the specified prices and direction. This is
negligible even after summing over powers.


### The additional low scale

For general K, or with the weaker first-group count, increase
K to at least \(\log n\) and use one bottom block through G,
with translations from \(4G\) through \(\log n\), or twice
that upper endpoint if needed. Here G is fixed, larger than Q, and
rounded up to a power. The direct projection in the preceding
paragraph now costs \(O((\#\text{labels})\log n)\) per test,
which suffices at \(b=4\). Use one further block \(G<D\le K\)
with translations between \(4K\) and \(16K^2\). Top prices use
the same blocks of ratio at most \(n^{\eta/2}\) as before.

For this middle block repeat the same two collision tests
with \(U^{1/10}\) in place of \(n^\eta\). Count **all**
labels of the second and third groups as high, so
\(h\le2n/U\), irrespective of D in this block. All remaining
low labels have cap at most Q. The following checks deal
with the high labels that are on the rail.

* Use \(W=\lceil S U^{1/5}\rceil\) as the macrointerval
  length. Since \(S\le16K^2=U^{o(1)}\), drop the positions
  within \(200W\) of any high label on the rail at cost
  \(O(hW)=o(n/\log^4 n)\). Thus every selected macrointerval
  of the exterior test and every used B-bin of the local
  test misses the high labels. The corresponding high
  station arms may now end at occupied high labels without
  meeting any tested rail or horizontal path in their open
  interiors. In the exterior test, select the macrointervals
  at random as before to avoid the other low target sites.
  Both-high pairs are paid immediately by fixed-power
  projection on disjoint spans. Local pairs can now have
  only a first-group low target nearby.
* For the local test start the two-grid deletion at \(U^{1/10}\),
  once for the whole range, using only the first-group
  on-rail chords in these menus. All occupied test bins
  have size at least \(32W\). Again the expensive-bin loss
  is \(o(n)\), and the mixed-price bad bins cost \(O(n/G)\).
  The two-part of the local gcd divides \(2D\) since \(D>G\).
  In the exterior test use all stars of the first-group
  low labels. The lower bound on exterior bin size from
  their count is still \(\log^{90}n\).
* The final groups have \(\lfloor U^{1/10}\rfloor\)
  designated stations. All density and common-gcd losses
  are still bounded by powers of \(\log n\). Incomplete groups
  in the exterior case cost \(O(n U^{1/10}/W)\), negligible
  relative to \(n/(16S\log^{O(1)}n)\). The angular test has
  \(\Omega_G(\log U/\log\log n)\) tested levels, dominating
  \(\log\log n\). Finally \(B\le U^{1/5+o(1)}\), so
  \(n/(B U^{1/10}\log^{O(1)}n)\) dominates \(h\log n\).
  The same projection contradiction holds.

In total the initial deletions cost \(O(n/G)+o(n)\) with
absolute leading constant. There are a bounded number of
blocks depending only on \(\alpha\), with a growing number
of translation choices in each. For the power blocks above K
take the **largest power** present as their upper threshold,
so four times that threshold fits the stated range of S
with room for averaging. The same one-sign argument as
[paired service §3](paired_cap_service.md#3-descending-blocks-with-only-one-full-sign)
gives a fixed unserved fraction depending only on \(\alpha\).
Choose G large enough to absorb the initial deletions.
This proves §1.
