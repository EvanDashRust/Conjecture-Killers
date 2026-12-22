# Physical interpolation with a tight exterior distribution

A dyadic is a power of two at least four. Paths and cycles are simple,
in original edges. Write N for the one-defect minimum, allowing
infinity. The order language below can equivalently be avoided using
explicit local tests as specified below. The detour input to this
argument has computer-assisted dependencies.

## A finite menu visible in a bounded interval

Consider a simple graph of minimum degree at least three, containing
a distinguished oriented double ray P, such that every component
off P is finite. Assume there is no square and no finite subgraph
of minimum degree at least two and with at most one bivalent.
A substitution replaces a finite interval of P by another path with
the same endpoints, missing the rest of P. Its change is new length
minus old length. The zero change is always allowed.

**Lemma.** On some single finite interval the available changes have
gcd one or two. No stationarity or maximum degree bound is needed.

If there is no off-line component, use the [chord proof](even_perimeter.md#bounded-adjustments-on-the-line).
Otherwise take one component W. It has at least two different feet
on P. Indeed any finite nonempty set with just one outside neighbor
gives a forbidden subgraph on adjoining the neighbor, pruning the
neighbor first if a leaf.

Suppose W has a nonbridge block B. Mark vertices of B with an
incidence off B. For each mark take all possible labels, the P sites
reachable by one such incidence and a path avoiding the rest of B
and meeting P first there. Every exterior branch in W at that mark
has an exit to P by the preceding one-neighbor observation. The
marks include all bivalents of B and number at least two. Their
label sets together give the feet of W. Routes to different labels
from distinct marks are disjoint since branches off B inside W
have only one attachment to B.

Join two marks if their B-paths have two lengths differing by one
or two. If such a pair allows different labels, use the approaches
and both paths for the same two feet. This proves the lemma. Otherwise
by [the marked-pair theorem](movable_marks.md) each connected class
must have a single common label, since no class has isolated marks.
So B must be a cycle of length 2 modulo 4. Its parity classes are
the marks of two distinct labels. If a mark v has any indirect
branch in W, that branch with v and its unique foot y is a
two-terminal piece with full interior degrees. It has a pair of
v–y paths differing by one or two. Indeed its blocks form a chain
since there is no finite branch off one site. There must be a
nonbridge block, since otherwise an interior vertex has degree two.
Use the [fixed-pair lemma](fixed_two_spare_step.md) in it. Continue
through B to any opposite mark and out to its foot. This again
proves the desired assertion. With direct incidences only, two
marks at separation two have a common foot, a square.

For a tree W append individual leaves for the contacts, labeled by
the corresponding P sites. There are at least three labels. A
singleton needs three, and in a nonsingleton tree two leaves of
the original tree each require two distinct labels. With only two
labels those leaves would have two common neighbors. Choose a
nonextreme label y and its neighbor w in W. Every direction at w
except this single edge contains some other label. This follows
from simplicity for direct contacts and by taking a farthest tree
vertex for an indirect direction. There are at least two such
directions. Choose labels x<y<z in distinct directions from w.
If both signs occur only together in one direction, use the other
sign there from that of a different direction. The tripod to x,y,z
has middle arm of length one. If the changes on [x,y] and [y,z]
are A,B, the changes on [x,z] include

    0, A, B, A+B−2.

These are separate choices, the last using just the outer arms.
Their gcd divides two, proving the lemma.

## Statement of the interpolation result

Take the [localization hypotheses](tight_exteriors.md) with one
path P from s to t of length m tending to infinity. The distinction
of one site between order and length is immaterial. In particular
degrees are bounded, z=o(m) sites in G have degree below three, and
the proportion of P sites touching a component of G−P larger than
K tends uniformly to zero as K grows. Require also that, eventually
for each fixed B, the [site deficit bound](site_deficit.md) holds
in every connected subgraph of order ≤ B for any two terminals.
Both local comparisons hold in the order formulation |G|<N,
along a putative growing sequence. They can instead be assumed
directly, with no appeal to comparisons above the fixed cutoffs.

Prescribe any o(m) vertices or edges of P to be retained. There
are integers l≤m≤u with

    u ≥ 2l − o(m),       u−l ≥ m/2 − o(m),

such that **every** integer of parity m in

    [l+o(m), u−o(m)]

is the length of a simple s–t path retaining all prescriptions.
Here the endpoint losses are nonnegative and can be chosen to tend
to zero relative to m, uniformly over the lengths in one instance.
Both l and u themselves are attained by paths with the prescriptions,
without a parity assertion. In particular

* for P longest, u=m and one gets [ (1/2+ε)m, (1−ε)m ] in the
  specified parity for every fixed ε>0,
* for P shortest, l=m and one gets [ (1+ε)m, (2−ε)m ] similarly.

The first endpoint m/2 in the longest case and the second endpoint
2m in the shortest case are not included by this proof.

## Independent intervals and actual paths

Pass to a subsequence on which the local limit along P exists.
It has a unique line and finite exterior components by localization.
The lemma and countability give a bounded menu of changes with
gcd one or two, on a bounded interval and with a bounded support,
occurring at a positive fraction of positions. The occurrences
transfer by bounded local tests. To see that they avoid the rest
of P in the finite graphs, retain the P membership of all visited
vertices, and identify the displayed interval by the directed edges.
Keep one fixed finite set of allowed changes including zero. We
may prescribe the entire incident exterior components used by
the menu, including all their feet, with a fixed bound on their
order and on the interval containing their feet. Enlarge the
interval, using P before and after the change, to include these
feet. Greedy selection leaves linearly many disjoint such intervals
and their menus with disjoint interiors off P. Discard those touching
the prescribed items.

Reserve r=⌊√m⌋ copies, with their whole enlarged intervals. All
other intervals will be chosen to have order, including their
retained exterior, o(r). Start with cuts at both ends of reserved
intervals, all prescribed sites and both ends of every prescribed
edge. On the unreserved portions cut further into lengths at most
h, where h tends to infinity sufficiently slowly. There are o(m)
cuts. Keep a prescribed edge alone as a one-edge interval with
only that edge allowed.

On each unreserved interval retain its path edges and internal
chords, and restore whole components off P of order ≤ K whose
feet all belong to the interval. Require at least one foot
strictly inside. These choices are disjoint off P. No reserved
support can meet them. The order of a piece is at most
(h+1)(1+ΔK). Choose K tending to infinity sufficiently slowly
after h that K times the number of cuts is o(m), the order bound
is o(r) and within the allowed site deficit cutoff, and K=o(h).
Such h,K exist by diagonal choice, as the number of required
cuts before subdivision is o(m). For example first hold h fixed
and K=⌊√h⌋ until the cutoff and the bounds relative to the
required cuts and r permit an increase.

The sum of the deficits in these pieces, charging a terminal
against degree two and any other site against three, is o(m).
Indeed the ends cost at most two per interval. Interior P sites
lose no incidence except within K of a cut or at sites exceptional
for localization at radius K. The sites off P retain all their
incidences. Original deficiencies count O(z) times in total away
from the cuts. This uses the physical component including all
contacts, with no artificial merging of labels. Apply the site
deficit estimate in each piece to its minimum and maximum terminal
lengths d_i,b_i. The result is

    Σ b_i ≥ 2 Σ d_i − o(m).

Both sums are realized by independently concatenating passages.
The pieces meet only at consecutive boundary sites, which are
visited once. The O(r) edges in reserved intervals can be used
unchanged for both extrema. Let l,u be the resulting lengths.
Then l≤m≤u and u≥2l−o(m), which also implies u−l≥m/2−o(m).

## Filling the interior exactly

Choose first a parity-m baseline within o(r) of l. If l has the
wrong parity, switch one unreserved interval whose shortest choice
has parity different from its original length back to its original
path. Such a choice exists by addition of parities. Freeze that
interval. On the remaining intervals the available increments
from minimum to maximum are nonnegative and uniformly o(r).
Pair odd increments, dropping at most one. Their paired and even
increments sum to u−l−o(r). Each is even and still o(r).

On each reserved interval the same fixed menu is available.
In total they permit all sufficiently large even changes up to
r/2 in one fixed direction, with threshold independent of m.
Indeed negate the menu if necessary so it has a positive element.
Nonnegative combinations of its changes realize all sufficiently
large multiples of their gcd. Modulo that positive element, the
nonnegative combinations form a subgroup. Use one fixed expression
for each permitted residue, then copies of the positive element.
A bound of r/2 on the desired change suffices for the number
of terms to be at most r, even if some generators are negative.

For a target farther than 2r from l and u, use a prefix of the
even increments to get within o(r) of the target minus a signed
r/4 in that direction. This is possible by the bound on the
largest increment and the covered range. The remaining change
is even and available in the reserve. Use one distinct copy for
each generator and keep all unused copies unchanged. This proves
the claimed interval. If a fixed pattern with an odd change is
also present at a positive fraction, include it in the repeated
menu by pairing disjoint occurrences (the two sets need not be
close). The same argument gives both parities. For this variant,
reserve the two sets of disjoint intervals separately.

The subsequence convention is harmless. Equivalently minimize
the largest error divided by m in the three displayed conclusions
over all attainable choices of l,u and interval losses. A subsequence
where that error is bounded away from zero would have a further
subsequence with the construction just given.
