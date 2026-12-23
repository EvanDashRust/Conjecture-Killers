# Localization with a one-defect test and large three-contact pieces

Every graph is finite simple and undirected. A dyadic is a simple
cycle of length \(2^k,\ k\ge2\). Lengths count physical edges.
In this note let X be dyadic-free and let Z be damaged sites. Use

* (T3) every nonempty set missing Z with at least three sites in
  its complement has at least three distinct outside neighbors,
* (T1) no nonempty dyadic-free simple J of order below \(|X|\)
  with minimum degree at least two and at most one bivalent embeds
  as a subgraph of X on deletion of at most one vertex of J.

This holds, for instance, when X is a subgraph of a 3-connected
host with all incidence losses marked and \(|X|\le N\). Here N
denotes the [one-defect minimum](terminal_comparison.md).

Fix w≥1. For the exception count q use the following configurations.
Take a nonempty connected U avoiding Z, with **exactly three**
outside neighbors u,y,z in X, one or two incidences at u, one
each at y and z with different U ends. Keep X[U] and these
incidences only. Merging y,z to one new vertex must give a
dyadic-free graph. Finally X[U] contains a path longer than w.
Let q be the maximum number of these with supports
\(U\cup\{u\}\) pairwise disjoint. Nothing is required of y,z
relative to other records. The configuration need not miss a
particular prescribed path.

Let A consist of m vertices of an optimal packing of at most
h paths in X, maximizing total order. A single path longest
between two prescribed distinct ends is also allowed, including
maximization of total **edge weight** in the latter case with
weights between 1 and a fixed constant W. Length statements
continue to count edges.

**Claim.** If \(m\to\infty\), \(h+|Z|+q=o(m)\), then for every
fixed α>0 one can find R with
\[
        |A-R|+|\partial_X R|\le\alpha m,\qquad
        |R|\le B_\alpha m .                                   (L)
\]
Here \(\partial_X R\) counts actual vertices outside R. The
constant may also depend on w,W. This is a modification of
[path localization](path_localization.md). It uses the
[patch supply](patch_t3.md) and the cited counts, including
[bounded menus](patch_menus.md) and the
[weight checks](weights_review.md).

## Large private pieces

At any cut \(C\supseteq Z\) of size \(o(m)\), use the return
core D of [the rank reductions](r2.md#the-return-core-and-a-separator-lemma)
in X−C. That is, take A−C and every vertex on a path between
distinct sites of A−C, all in X−C. Take the induced subgraph.
Every component of X−C outside D but touching D has one attachment
x in D, called the joint. Call it large if the component itself
has a simple path longer than w. It misses A.

The joints supporting large components have only \(o(m)\)
disjoint links inside D to A−C, counting endpoints and allowing
trivial links. Otherwise take a positive multiple of m disjoint
links and one large component per joint. Trim at the first hit
of A. The bodies with joints and links are disjoint. They may
use the same members of C as exterior contacts. We give details
because (T1) alone does not exclude all two-defect folds.

In the component plus x root the incidence tree of blocks
(bridges included) and vertices at x. For each block B, let u
be its entrance vertex and U the set of all vertices below B,
excluding u. This is connected. For the first block U is the
whole chosen component, since deleting x leaves it connected.
Choose a deepest block with X[U] having a path longer than w.
Every branch below a nonentrance site v of B has longest path
at most w after removing v. No such branch can meet a second
site of B. All neighbors of U are in U, at u or in C, and it
has at least two distinct neighbors in C by (T3).

A double contact at one U site gives a path of length two
between different labels in C. Otherwise fold just the U-to-C
edges onto one fresh vertex, retaining X[U], u and all u-to-U
edges. All U degrees are at least three. This graph has order
less than \(|X|\) since U misses A. If it has no dyadic,
both the apex and u have degree at most two. Indeed otherwise
prune a possible leaf u, leaving a nonempty graph prohibited
by (T1). Deleting the fresh vertex gives a physical subgraph
even after this pruning. Thus in this case we have one of
the configurations counted by q, and can discard all these
records at a cost \(o(m)\).

In all other records we have a physical path of power price
\(P_0\), including two, between distinct C sites. A dyadic
from the fold uses the fresh vertex and coincident actual
ends would give a physical dyadic. Its interior may include
u. At each fixed price these records cost \(O(|C|)\) by
the equal-price projection, since parallel pairs or dyadic
cycles lift. Discard \(o(m)\) further records so the remaining
prices tend uniformly to infinity. All paths here avoid C
internally. A price at least four forced in a block uses
neither a formal edge nor a passage at a changed cost.

Each chosen opening now goes through B between **two distinct
sites v and t other than u**. A contact outside B is approached
through a single branch attached at the corresponding site.
These two terminal portions, including the contact edges, each
have length at most w+2. With only one B site or none the whole
opening would have bounded length. Contacts in the fold did not
include any C edge at the entrance, nor any branch above B.
Consequently B is nonbridge and its circumference satisfies
\[
                       c(B)\ge\sqrt{P_0-2w-4}
\]
by [the vine inequality](vine_triples.md). In particular each
u,v and u,t maximum length inside B is at least \(c(B)/2\),
by two disjoint first approaches to a longest cycle.

### A common menu bound without counting old contacts inside a block

We may retain a positive multiple of m records for which **every**
pair of distinct sites in B admits a translated menu with difference
gcd one or two and diameter bounded by one fixed constant.
Indeed, take any positive-density subfamily whose B's failed a
sufficient fixed diameter bound. The union V of their U's has
order divided by m tending to infinity. Its external boundary
is contained in C and the entrances, of total order \(O(m)\).
Apply [the patch input](patch_t3.md) to V at fixed circumference
larger than w+3. In particular a patch with the fixed list of
menus must occur in one U. Any 2-connected subgraph there is
in one block of the original component plus its joint. The
patch is in B, since all deeper blocks have circumference at
most w+2 by deleting their entrance. By 2-connectivity of B,
from any prescribed two different sites we can reach two
distinct patch sites by disjoint first-hit paths, allowing
trivial paths. Appending these paths just translates the menu,
a contradiction for the indicated diameter bound. This argument
never supposes that the number of C labels is small relative
to one particular block. The patch is used for one pair at
a time.

### Using the two actual contacts

Write a for the private tip of the link, y,z for the particular
exterior sites of the opening. Fix the approach from a to u
using the link and the preceding blocks. Use a longest u,v path
in B and the original short terminal portion to y. This gives
a price b for a,y and the translated menu at prices at most b.
The same construction applies to t,z. If either y or z lies
off A, the [private arm inequality](ui_scales.md) counts these
records by \(o(m)\). The arms miss C up to their last edges and
miss A after their starting tips. The long prices diverge by
the circumference bound.

For the remaining records y,z are on A and distinct. Apply the
[log-free joint count](r1.md#using-the-power-witness-to-make-private-tips)
with these changes only.

* The simple dyadic-free projection of each \(P_0\) class allows
  a bounded-outdegree orientation, then a constant fraction
  with private y in that class and with all y separated from
  all z by a common random coloring. The a sites are globally
  private and outside C.
* With b as above, b and the span from a to z are at least
  a constant times \(\sqrt{P_0}\). This uses the single-ear
  longestness test and loses at most the fixed factor W in the
  weighted variant. The ordering in a packing is the formal
  concatenation. Physical comparisons never use the formal
  edges to close a cycle.
* Use a cycle of B through t,v and its arc from t to v missing u.
  From z approach the chosen a,y passage by the short terminal
  portion to t and then this arc, stopping at first hit.
  The terminal portions are disjoint and the hit is not u.
  The approach costs at most \(w+2+c(B)\le w+2+2b\).
  Join it to each side separately. The resulting a,z and y,z
  passages cost at most \(3b+w+2\), with at least one at least
  \(b/2\). They are internally off A, even if a=u. No lower
  bound on the y,z span was used.

These are the hypotheses used there for the rail-bin counts,
with the fixed constant 4 in place of \(3+1/b\) for sufficiently
large b. In particular the dyadic lower scale for the inner-bin
argument can still be chosen of order \(\sqrt{P_0}\) with a
small fixed coefficient. The summation over the dyadic prices,
including the single overall charge to occupied y sites,
gives \(o(m)\). For fixed ends and weights use
[the same bin changes](external_path.md) as there.
This contradicts the chosen linkage and proves the large-joint
assertion.

## Two-exit cut with small branches retained

We apply [the rank proof](r2.md) with the fixed list of translated
menus. Test maximal two-neighbor sets off A in D for a connected
component Q containing a patch L of diverging circumference.
These sets are the slots of that proof. In a disjoint selection
of pole pairs linked simultaneously to A−C, any Q that contains
a joint of a large component can be charged by extending one
pole link into Q, with the other links avoiding slot interiors.
Such selections cost \(o(m)\) by the assertion just proved.

For every remaining Q append to it all components hanging at
its vertices. They have longest path length at most w. This
enlargement misses A and Z, so it needs an outside neighbor c
besides its slot poles by (T3). Necessarily \(c\in C\). Hence
a site of Q has a path to c of length at most w+2 with every
internal site outside D, A and C. The paths for distinct Q in
the selection are disjoint except for c. Use these paths in
place of the single edge wc in the two-exit argument.

In detail, for c off A the same two approaches from that Q
site and the identified poles to L give a long adjustable
arm to c. The bounded extra terminal portion is private, so
the off-path estimate still applies. For c on A take the
longest traversal between the two poles through Q with its
fixed links. Its price b diverges by the two approaches to L.
The approach from the Q site to the interior of the traversal
costs at most twice the traversal length as in
[the two-exit calculation](r2.md#two-exits). After appending
the new portion, the other two prices are at most
\(3b+w+2\), one at least \(b/2\). The third tip c is in the
sparse set \(C\cap A\). Thus the counting consequence of r1
used there still gives \(o(m)\).

This permits exactly the same rank cut, of \(o(m)\) sites,
leaving no tested slot interiors in the new return core.
The three-link selection and first cut are unchanged by
[the menu argument](patch_menus.md#the-patch-input-needed-by-the-rank-cuts).
All these comparisons permit the weight and fixed-end versions
as in the cited rank and weight proofs.

## Taking the final region

Call the final cut C' and its core D'. Delete a separator of
\(o(m)\) sites in D' between A−C' and the joints supporting
large components at C', by the linkage assertion and Menger.
Let R₀ consist of the remaining components of D' meeting
A−C'. Take R to be R₀ **with every hanging component attached
to R₀** in X−C'. None of these is large. Its inclusion keeps
the outside boundary inside C' and the last separator. Thus
\(|A-R|+|\partial_X R|=o(m)\). The earlier rank cuts were
made in the original graph, and adding the hanging components
does not alter them.

For precision about the last contradiction, if (L) fails, every
such admissible region has volume divided by m tending to
infinity. Apply the threshold order of
[path localization](path_localization.md#choosing-three-thresholds-in-the-right-order)
to V equal to this region minus A and Z. All such V have
boundary \(O(m)\) and \(q=o(m)\), uniformly. First choose
the outer envelope circumference tending to infinity sufficiently
slowly for the patch supply on all V, then the patch size bound
in the three-link cut, then the inner patch circumference
sufficiently slowly. The candidate J thereby found in R−A
contains three inner patches of diverging circumference. J
is 2-connected, so it lies entirely in R₀. A hanging component
with its attachment cannot contain it by the w bound, and
a patch extending across the attachment would be separated
there. Thus the rank argument applies to J itself. Its
envelope only needs to be in the original graph off A and
the initial cut Z. The two-site separator would put an entire
inner patch in one tested slot, impossible. This proves (L).
