# Half coverage forces adjacent tip pairs at boundedly many hubs

Let \(P\) be a longest path between its two specified ends, of length
\(m\), in a finite simple dyadic-cycle-free graph. At each marked site
\(i\) of \(P\), choose one physical path of length \(a_i\in
\{1,2,4,8,\ldots\}\) from \(i\) to one of at most \(H\) hubs outside
\(P\). Its interior misses the spine and every hub. The paths are
pairwise disjoint except for possibly sharing their terminal hub.
The integer \(H\) is **fixed**.

**Written theorem.** There are \(\delta_H>0\) and \(M_H<\infty\) such
that on every \(m\ge M_H\), if at least \((1/2-\delta_H)m\) sites are
marked, at least \(\delta_H m\) pairs of consecutive spine sites are
both marked. The constants here are ineffective. This strengthens the
half-density obstruction in its asymptotically independent case. It
does not bound separately the number of such consecutive pairs in an
arbitrary longest path.

Drop singleton hub classes, losing at most \(H\) marks. For each hub,
two consecutive tips of that hub have gap at least the sum of their
arm lengths, since a longer two-arm replacement would extend \(P\).
Summing consecutive gaps shows \(\sum a_i\le Hm\). Write the price of
two distinct tips for \(a_i+a_j+|i-j|\).

For each fixed power \(D\ge4\) there are at most \(O(DH^2)\) sites
incident to a tip pair of price \(D\), uniformly in \(m\).
A pair heading to the same hub would already give a simple dyadic
cycle. Otherwise its two arms and the spine interval form a physical
path of length \(D\) between distinct hubs. In a collection whose
closed spine supports are disjoint the paths have private interiors,
and two with the same unordered hub pair would form a dyadic cycle of
length \(2D\). A maximal such collection has at most
\(\binom H2\) supports. Every other support meets a selected one and
has length at most \(D\), so both its ends lie in one of the selected
intervals extended by \(D\) each way.

Suppose the theorem fails along \(m\to\infty\), with marked density
at least \(1/2-o(1)\) and only \(o(m)\) consecutive marked pairs.
Root the integer coordinates at a uniformly chosen site of \(P\).
The mark is its price or zero for unmarked. The mean-price bound
gives tightness of prices at every fixed window. Pass diagonally to
a stationary labelled line. Its average price is at most \(H\) by
truncation. Almost surely no price-\(D\) pair occurs anywhere, for
each fixed dyadic \(D\), by the preceding count. The marked sites
are independent and have density in expectation at least one half.
Hence almost surely exactly one of every two consecutive sites is
marked, since their two indicators have sum at most one and expectation
at least one. The marks are therefore one parity class of the line.

Here are two injective displacements used in the limit. For any power
\(K\), use all sites with price between one and \(K\) and send two copies
of a site \(i\) to \(i+a_i\) and \(i-a_i+4K\). Equal images of two
different tips in the same direction would have price
\(2\max(a_i,a_j)\), a forbidden dyadic (equal unit prices would give
identical tips). A mixed collision of different tips would have price
\(4K\), since \(4K>a_i+a_j\). The two images of one tip also differ.
Thus all the images are distinct.

We induct at \(p=2^j\), conditioning on any phase of positive
probability produced so far. The sites with price at least \(p\) are
exactly one congruence class \(\beta\) modulo \(2p\). The conditioned
law is invariant under translation by \(2p\). Initially \(p=1\) and
this is just the parity phase. Density below means mean count per
\(2p\)-site period divided by its length, under this conditional law.

Apply the displacements at \(K\ge2p\). The two images of any price-\(p\)
site lie in class \(\beta+p\bmod 2p\), and the two images of any site
of price strictly larger than \(p\), up to \(K\), lie in class
\(\beta\bmod 2p\). Each class has capacity \(1/(2p)\) per integer
site. Bounded displacements preserve the source density when counting
with multiplicity, by translation invariance or by letting the length
of a counting interval tend to infinity. Injectivity therefore bounds
each of the two source densities by \(1/(4p)\); let \(K\) grow through
powers for the second group. Since both groups partition a full class
of density \(1/(2p)\), both inequalities are equalities.

Two price-\(p\) sites cannot be consecutive within that class, since
their distance \(2p\) would give a pair of price \(4p\). As in the
initial independent-set argument, at density half the class they must
alternate throughout it. One of the two classes modulo \(4p\) thus
contains all and only the sites of price greater than \(p\), which is
the same as price at least \(2p\). Conditioning on this new phase
preserves invariance under translation by \(4p\), completing the
induction. Unconditioning and averaging over residues, the original
line has price-\(p\) density \(1/(4p)\) for every \(p=2^j\).
Its mean price is infinite, contradicting the bound \(H\).

This is a written, unformalized argument. Its two-adic step is related
to the open transfer sketch in [the earlier path witness](path_witness.md);
here the two displacement injections arise directly from actual
bounded-hub passages. A growing number of hubs can invalidate the
uniform mean bound used in the last step.

## Recurrent savings on the complementary sites

Retain the hypotheses on the finite longest paths and bounded \(H\).
In a uniform-root stationary limit record all finite-span chords in
addition to the prices. Take an ergodic component. A **bounded saving**
\(s>0\) means a finite spine interval in which a simple path on its own
sites using the retained chords connects its ends in exactly \(s\) fewer
edges than the interval; require such an interval of a fixed shape to
occur at positive frequency. Suppose the component has positive
frequency of some tip price \(p\).

If the bounded savings are nonempty with gcd \(g\), then necessarily
\[
                         v_2(g)>v_2(2p).
\]
In particular every retained chord on any such component with positive
tip frequency has span \(1\bmod4\). Two interlacing retained chords
with distinct ends have even overlap. Consequently chords having the
same parity of left endpoint do not interlace. This gives an embedding
of the local chord diagram in two half-planes, one per parity.

Here is the proof. Select a finite list of recurrent savings
\(s_1,\ldots,s_q\) of gcd \(g\). In a long prefix a linear number of
pairwise disjoint occurrences are available for **each** type,
simultaneously. To see this, take a positive common frequency lower
bound, then choose a sufficiently small common linear quota per type.
Each selected bounded interval destroys only boundedly many possible
starts of another type. If \(v_2(g)\le v_2(2p)\), there are arbitrarily
large powers \(D\equiv2p\bmod g\): divisibility at the 2-primary part
is automatic, and repeat the exponent of \(2p\) modulo the
multiplicative order of 2 at the odd part.

Choose a class modulo \(g\) in which price-\(p\) tips have positive
asymptotic frequency, fixing one such tip \(i\). Such classes have
almost-sure densities by applying the ergodic theorem to translation
by \(g\); one has positive density since their union does. For any
small fixed \(\alpha>0\), choose a second such tip \(j\) of this same
class with
\[
               (1+\alpha)D < j-i+2p < (1+2\alpha)D.
\]
For all sufficiently large \(D\), a positive-density set with a
one-sided asymptotic density has a point in every such interval.
The saving required, \(j-i+2p-D\), is a positive multiple of \(g\).
All sufficiently large such multiples are nonnegative combinations
of the \(s_l\), by the elementary numerical semigroup fact after
division by \(g\). At most the saving itself many terms are needed.
Choose \(\alpha\) below the common quota factor, so each term can be
assigned a different private interval inside \([i,j]\). The resulting
simple chord-and-spine path between the tips, together with their two
disjoint private arms, has exactly \(D\) edges.

In the limit a finite return pattern of this kind is impossible. For
fixed \(D\) and a fixed bound on the coordinate support, disjoint
copies in an approximant would either already be simple dyadics at
one hub, or would form price-\(D\) passages between distinct hubs.
At most \(\binom H2\) disjoint copies are possible by the two-passage
cycle argument. A maximal packing and bounded support therefore bound
the number of starts, uniformly in the spine length. Such a pattern
has zero probability at the root, and stationarity rules it out
anywhere. This applies to each finite shape and dyadic \(D\).

For the stated consequences, each chord of span \(t\) supplies saving
\(t-1\). Every particular finite positive-probability pattern is
recurrent in the ergodic component; zero-probability finite patterns
occur nowhere almost surely. For interlacing chords with ordered ends
\(a<b<c<d\) and edges \(ac,bd\), hopping \(a,c\), following the spine
backwards to \(b\), and hopping to \(d\) saves
\((b-a)+(d-c)-2\), possibly zero. Subtract this saving from the sum
of the separate chord savings to obtain \(2(c-b)\). Every saving is
divisible by four, so \(c-b\) is even and \(a,b\) have opposite
parities. The assertion is vacuous when there is no finite-span chord.

If there are recurrent bounded savings at all, their gcd is finite.
The valuation bound also implies the positive-frequency arm prices
are bounded by \(2^{v_2(g)-2}\) on that component. This is the
arithmetic modulus needed by the [finite decorated slot theorem](armed_slots.md).
Its graph hypotheses, in particular suitable two-contact slots with
enough interior incidences, still need to be obtained. Finite-span
chords of positive frequency have not been proved to exist in every
relevant component.

## Periodic displacements and the constant-price case

Suppose an ergodic component attains marked density one half and its
prices are bounded by a power \(L\). Write
\(B_+=\{i+a_i:i\text{ marked}\}\) and
\(B_-=\{i-a_i:i\text{ marked}\}\).
For both \(D=4L\) and \(D=8L\), \(B_+\) and \(B_-+D\) have disjoint
images by the collision proof. Their intensities add to one, so
almost surely they partition the entire line. Comparing the two
partitions gives \(B_-+4L=B_-\). Thus \(B_+,B_-\) themselves partition
the line, with period \(4L\). This is a conclusion about the
displacements; it does not by itself give a period for the prices.

If all positive prices equal the **same** \(p\), then the marked set
\(A\) is \(4p\)-periodic as well. Indeed no two tips at distance \(2p\)
can coexist (pair price \(4p\)), and at density one half this implies
\(A+2p=A^{\rm c}\) everywhere almost surely. Suppose also that marked
vertices have no internal chord, as in a cubic host with the physical
external arm supplying the only nonspine incidence. At least
\(1/(4p)\) of all line sites are unmarked with **no bounded-span chord**.

To see this, put \(U=A^{\rm c}\). Every consecutive run of \(U\) has
length at most \(2p\). Every bounded chord joins two \(U\) sites and
has span \(1\bmod4p\) by the recurrent saving result. Thus the first
site of a \(U\) run cannot be the right end of such a chord: its
left end would have the same residue as the preceding marked site.
Symmetrically the last \(U\) site cannot be a left end. If every
site in this run has a bounded chord, assign any such chord at each
site. Somewhere a left end is directly followed by a right end.
The two edges cannot be one chord since the spine already joins
consecutive sites. They therefore interlace with overlap one. The
reordering saving above would then give \(4p\mid2\), impossible.
A singleton \(U\) run cannot carry a bounded chord either.
There is thus a missing chord in every run, and their claimed density
follows since \(U\) occupies half the sites.

For a fully cubic complementary set whose sites all have their third
incidence on the original spine, this means a positive density of
endpoints whose chord escapes every fixed coordinate span in the
limit. Additional exterior neighbors at unmarked sites give another
possible explanation in a more general host. No claim of local
escape is made for an arbitrary mixed-price component.
