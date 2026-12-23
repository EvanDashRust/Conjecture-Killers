# A gap after an entire band of possible savings

Let P be a simple path of m≥1 edges between prescribed distinct
terminals in a finite simple graph G. Use

    z = number of sites of degree below three in G,
    Δ = maximum degree in G along P.

For a path between the same terminals, its saving is m minus its
length. Assume P is longest, with neither parity prescribed. Assume
also the hereditary distance comparison of [two bands](two_band.md).
In particular it suffices that G be dyadic-free and of order below
the [one-defect minimum](terminal_comparison.md), using the
computer-assisted input to the [site inequality](site_deficit.md).

For any integers 0≤h≤g≤m, if no saving lies in (h,g], then

    g = O( z + sqrt(Δ (h+1)(m+1)) ).                             (1)

All constants are absolute. No upper bound on the ambient order
relative to m or degree off P is used. Unlike a first gap bound this
applies repeatedly to the **same original maximum**, with an entire
initial band of alternatives. It does not say which parity occurs.
A separator used in the proof works also if P is longest of some
chosen parity and the prohibition concerns that parity only.

## Separator with a band of errors

We prove this more general separator statement first. Allow either
all lengths or a single parity, and assume P is longest among those
allowed, with no allowed saving in (h,g]. Suppose g tends to
infinity along a sequence. A connection is one component W off P
with all its contact edges to P, or a chord. An ear through W
joins two different feet (neighbors of W on P) with interior in
W, and we also allow a chord as a unit ear. Color an ear by the
parity of its saving. All lengths count physical edges.

A connection has at most h+4 feet in any interval of diameter at
most g. For a component take a tree through W with one contact
edge to each of those feet as a leaf. Group leaves by the parity
of depth plus P index. Within one group of f≥2 leaves all tree
passages give even savings between zero and h. Go through the
leaves in index order by the tree passages. The walk costs at
most the extreme span. It uses the extreme tree path, of cost
at least that span minus h, and the f−2 other leaf edges at
least twice each. Thus f≤2+h/2 per group.

Partition P into K consecutive bins of w sites and a possible
last shorter one, with w≤g/4. A pair of different bins is large
if 40 ears between them in distinct connections can be chosen
with their tips in each bin pairwise at distances greater than
10(h+1). No two large bin pairs strictly interlace. To check
this use the physical [two and four ear traces](square_root_gap.md#reversals-and-four-ears).

* In a common-color selection ordered by increasing first feet
  x_i, an increasing subsequence in the second feet y_i satisfies,
  writing p_i for the prices and t_i=x_i+y_i,

      t_j−t_i = p_i+p_j+e_ij,       0≤e_ij≤h         (i<j).

  Indeed the reversal has even saving at most 2w. For three
  successive terms the middle price satisfies 2p_j≤h by
  subtraction. Four terms would give t_3−t_2≤2h, impossible.
  Hence among 40 ears at least four of one color are in strictly
  reversed order, by partition into at most three decreasing
  sequences after retaining a majority color.
* If a second large pair strictly interlaces, discard those
  four connections from its chosen 40. There are still two
  reversed ears of one color. For every choice of two of the four
  initial ears, the four-ear trace 1,6,7,4,5,2,3,8 in index
  order uses pairings 16,25,38,47. Here the four-ear list is
  taken from the pair beginning first. The trace has even saving
  at most 4w. For u_i=x_i−y_i of the initial list and a fixed
  constant c this gives

      u_j−u_i = p_i+p_j+c+e_ij,       0≤e_ij≤h       (i<j).

  Subtracting on triples 123 and 234 gives 2p_i+c≤h at each
  middle term. Thus u_3−u_2≤2h, again impossible.

For each pair that is not large one can mark O(h+1) **actual
sites** in the two bins so that no connection has an unmarked
foot in both. Take a maximal selection as above. Mark all feet
in these bins of its at most 39 connections, and the neighborhoods
of radius 10(h+1) around each selected tip in its bin. Every
other connection with two unmarked tips would extend the selection.
No degree is charged yet.

Choose w=⌊g/100000⌋, d=100 and b=40000. Among large pairs at
index difference ≥d choose one of minimum such difference if
possible. We choose consecutive bins I with L sites in all,
and a small subset of I at which no coverage is needed.

1. If the selected difference is at most b, take I from the
   first bounding bin through the second, **inclusive**, and
   exempt just the two bounding bins. All pairs from other
   bins of I to outside I are not large by strict interlacing.
2. If the difference is larger, take b full bins strictly
   between those two. If no pair had been selected take any b
   consecutive full bins (possible since m≥g). Exempt the
   first and last d bins of I. From any other bin of I, a
   large pair going outside would have difference at least d.
   In the bounded case it either interlaces the selected pair
   strictly or ends within the two bounds including either bound,
   decreasing the selected difference. In the unbounded case
   there was no such pair at all.

In either case Ω(g)≤L≤g, exemptions number at most L/40
eventually, and we need only O(K) pairs since I uses at most
b+1 bins. Mark as above for every relevant pair going outside.
The total number of marked sites on and off I is

    a = O((h+1)(m+1)/g).

Form F from the path on I, all internal chords, and every component
off P meeting some unmarked nonexempt site in I. Keep its interior
and all its incidences in I, deleting only those to the rest of P.
Include deficient components in this rule. The graph is connected.
Any incidence lost by a retained component goes to a marked
outside site. A chord lost at an unmarked nonexempt site of I
does also. Write E for the sum of degrees in G of marked outside
sites. At most

    z + 2 + L/40 + a + E                                        (2)

sites in F can have degree below three. This counts the two ends,
and charges exempt sites only once even if of arbitrarily high
degree. In case 1 the exempt fraction can be made arbitrarily
small by increasing d, then b and the denominator in w. This is
also possible in case 2. Every path between the two ends in F
substitutes legitimately on P. Thus within the allowed lengths
(relative to the L−1 edges replaced) the maximum in F is L−1
and the minimum is at least L−1−h. There is no gap or maximality
assertion for the other parity if a parity was prescribed.

## Applying the comparison for ordinary lengths

Suppose (1) fails with unbounded ratio. Then g→∞, z+h=o(g)
and a+E≤(1+Δ)a=o(g). Apply the comparison in F. The total
deficit k in that inequality is at most three times (2). Hence

    L−1 ≥ 2(L−1−h)+1−3k/2,        L ≤ 2h + 3k/2.

This contradicts L=Ω(g). More generally, writing D_G(j) for
the sum of the largest j degrees **on P**, capped at all sites,
the same proof gives for sufficiently large g

    g = O(z+h+j+D_G(j)),   j = ceil(C (h+1)(m+1)/g)

for an absolute C. In particular if the sum of degrees on every
o(m) sites of P is o(m), and z=o(m), then after any band of
width h=o(m) there is a saving larger than h and still o(m).
For every Hausdorff limit A of the normalized savings, zero
is then nonisolated. Indeed if all limiting positive savings
avoid (0,2c], one may use g=⌊cm⌋ and as h the largest actual
saving ≤g, which has to be o(m).

For fixed Δ,z successive distinct savings from m starting at
0 are O_i(m^(1−2^(−i))) at each fixed positive rank i, by
induction applying (1) just below the next one, or taking g=m
if none exists. This concerns distinct lengths of alternative
paths. It does not justify adding their savings, exact shortening
by two or iteration from a path no longer maximal.
