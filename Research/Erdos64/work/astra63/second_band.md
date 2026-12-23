# Detours at the start of a second band

Working note. Uses the strict weighted crossing (3) of weighted_bouquets.md,
including its written and computer-assisted dependencies. Write N for the
one-defect minimum there and λ>2 for its slope. Length counts edges.

## Pair selection with arbitrarily many exterior labels

Let W be connected, |W|+2<N, with actual exterior labels Y, |Y|≥2, each
used by at least one incidence from W. Assume simplicity and no dyadic
cycle in W with these incidences. Count z low vertices in W (degree below
three with the listed incidences). A proper passage between distinct labels
has nonempty interior in W and all its internal vertices in W. Suppose
all such lengths are at most B, B≥2 integral. Write d(y,v), b(y,v) for
ordinary minimum and maximum of such passages. Then for **some** y≠v,
\[
 b(y,v)\ge \lambda d(y,v)-O(1+z+\sqrt B).
\]
There is no dependence on |Y|. This conclusion need not select one of
the pairs crossing a prescribed cut.

First, for a chosen y the weighted crossing from y to all others, with
weights zero at y and M−d(y,v) at every incidence of v≠y where
M=max_{v≠y}d(y,v), gives the claim for some v with error
\(O(1+z+\log(1+|Y|)+\log\log(2B))\). This suffices when
\(|Y|\le 1+T,\ T=2^{m+2}(B+2)(m+2),\ m=\lceil\sqrt B\rceil+2\).
Also a W site touching two different labels gives d=2, so assume
at most one label per site.

In the other case root an undirected depth-first search tree of W at a
site touching y₀. Use the other labels as colors. A site with a colored
descendant, possibly itself, has depth at most B by the proper passage
using the tree route from the root to that descendant. Count distinct
colors in each rooted subtree. Take a deepest vertex whose count exceeds
T. Starting there, continue down the child of greatest count, stopping
when no child has positive count. We may break ties arbitrarily.

There are at least m off-spine child subtrees of this descent assignable
pairwise distinct incident colors. Indeed, at each level greedily select
such children and assign a new color to each, avoiding all colors
assigned so far. If fewer than m are obtained in total, at every level
with r selected children the current count is at most (r+1) times the
next count plus m+1. Unselected side subtrees use only assigned colors
and the current site has at most one. The final count is at most one.
Since the product of (r+1) is at most \(2^m\) and there are at most B+1
levels, this contradicts a starting count greater than T.

Take m of those disjoint subtrees U. Retain all incidences there by
using as labels the incident old labels and the ancestor sites adjacent
to U. All latter sites lie on the same root-to-last spine, by DFS in an
undirected graph. The proper passages within U between its assigned y
and any other label cost at most B. Indeed for an ancestor endpoint
extend along the tree to the root and y₀, outside U. Other pairs cost
at most 2B, by approaching the first interior vertex of the passage
from y inside the connected U and using each half separately. Hence
apply the chosen-y result inside U with at most T+B+2 labels (the
bound on T follows by the deepest choice) and error
\(O(1+z_U+\sqrt B)\). If it gives an old endpoint v, this is sufficient
since the global maximum increases and the global minimum decreases.
Otherwise each output ends on the common ancestor spine. Two such ends
have distance ℓ≤B/(m−1) there, allowing coincidence. Join the two
selected long passages by this spine segment. The same assembly with
shortest passages also works. Both concatenations are simple since the
two subtrees are disjoint and miss the spine and the assigned old
labels are distinct. This proves the claim with the extra loss
\((\lambda-1)\ell=O(\sqrt B)\).

## A short terminal band and its outside components

Let G be simple, connected, dyadic-free, of order below N, with z low
sites off s,t. Let d,b be the ordinary extrema for distinct s,t. Assume that
D=d+g is the first path length above d+h with integer h≥0. Let T be the union
as a graph of all s,t paths of lengths at most d+h, and let f,q be the
distances **inside T** from s,t respectively. In particular
\(d\le f(u)+q(u)\le d+h\) on T.

For any distinct u,v in T there are disjoint tails in T from s,t to
u,v in some order with total
\[
             d-|f(u)-f(v)|+O(h+1).
\]
The lower bound with zero error is automatic. For f(v)−f(u)>2h+1,
use shortest tails to u and v, disjoint since f(u)+q(v)<d. Swap if
needed. In the remaining case set
\(a=\min(f(u),f(v))-2h-2,\ c=\min(q(u),q(v))-2h-2\).
In the slab f>a, q>c use the two short witnessing paths through u and
v, clipped at the last prior visit to f=a and first subsequent visit
to q=c, replacing those contacts by artificial s*,t*. A negative cutoff
means no clipping there and the true end is used. The interiors lie
inside the slab. Indeed along either oriented witness, the position
of any vertex differs from f and its reverse position differs from q
by nonnegative amounts of sum at most h. Thus prior to the designated
site q>c and thereafter f>a. Both clipped routes have length
at most \(d+h-\max(a,0)-\max(c,0)=O(h+1)\). Use Menger in their union
to obtain disjoint tails to u,v in some order as in short_return_core.md
(trivial coincidences allowed). Restore each artificial incidence via
the actual contact and a shortest tail in T. These restored parts have
f≤a and q≤c respectively, avoiding the slab and one another since
a+c<d. This proves the estimate.

If a component W of G−V(T) has at least two distinct neighbors in T,
regard them as labels. Every proper passage of length p through W
between u,v extends by the tails to a path costing between D and b,
so
\[
              g+|f(u)-f(v)|-O(h+1)\le p\le b.
\]
The pair-selection result on W and the lower bound on the tails now
give
\[
       b\ge d+\lambda g-O(1+z+h+\sqrt b).
\]
We used |W|+2≤|G|<N. No bound on the attachment multiplicities, number
of labels, order relative to d, or maximum degree enters this deduction.

## Packing rules out a short band covering every undamaged vertex

Here is a second argument, independent of the pair-selection proof.
It uses the sharp gap lemma of short_return_core.md, the first
two observations of geodesic_poles.md and the ordinary site-deficit
and weighted-crossing estimates used there.

**Claim.** In the same setting, if \(\min(d,g)/(1+z+h)\) is sufficiently
large, some component outside T has at least two neighbors in T.

Suppose otherwise along a sequence with \((1+z+h)/\min(d,g)\to0\).
All edges of G between vertices of T are in T, by including an omitted
edge between the disjoint tails above. The new path would cost at most
\(d+O(h+1)<D\), so it would be short. A singly attached outside
component must contain a low site of G, by keeping its attachment
and pruning it if it is a leaf, which otherwise gives a one-defect
contradiction. Thus T itself has at most \(2z+2\) low sites, including
its ends. Call the paths costing at most d+h short witnesses. Every
site of T is on one.

Let \(r=\lfloor\min(d,g)/1000\rfloor\), so \(1+z+h=o(r)\).
A witness on any integer band [a,a+r] within [0,d] supplies the set
of **all** its vertices with f in that band. Maximize k, the number of
pairwise disjoint such sets for a common band, over the band and the
witnesses. Pick a maximizing band and witnesses \(P_1,\ldots,P_k\).
Certainly k≥1. The proof will replace half these witnesses by more
than twice as many in a single new band. They may and usually do
meet outside the band.

### The wide slab

Put A=a−4r if positive and A=0 otherwise, B=min(d,a+5r).
In T keep the slab \(f>A,\ q>d-B\). At A=0 omit the first restriction
and keep s as the left terminal. Otherwise install a fresh terminal
adjacent to all slab sites having a neighbor with f=A. Do the symmetric
operation for the right terminal, keeping t if B=d. The distance
functions f,q remain those in T. Every simple terminal crossing extends
to a simple s,t path by actual attachment edges and shortest routes to
the two outside contacts. Its cost increases by \(A+d-B\), since those
shortest routes lie outside the slab on opposite sides.

Put \(w=B-A\). Thus every crossing has length in [w,w+h] or at least
w+g. Every original short witness clips to a crossing of length at
most w+h by using its last left contact and its first right contact
at the specified cutoffs. Along an oriented short witness the position
differs from f by 0 through h and the reverse position differs from
q by 0 through h. In particular the contacts occur in the required
order and every witness site away from both boundary belts survives.
The union X of the slab crossings of length at most w+h has *all* its
terminal paths of length at most w+h, by short_return_core.md since
\(w+g-1\ge3(w+h)-4\). It is induced in the slab.

The only sites in X that can have lost incidences of T, apart from
artificial terminals, are in the belts
\[
 f\le A+3h+4\quad(A>0), \qquad
 q\le d-B+3h+4\quad(B<d).
\]
Indeed every site outside the belts and every neighbor of such a site
survive on a clipped witness, and X is induced. There is **no** damaged
belt at an uncut end. Artificial incidences lead only to belts.

### Many private arms from a boundary

Fix i. Write R for the clipped \(P_i\). Mark an interior site on R
if off R it sees a component of \(X-V(R)\) touching a belt, or if
it is in a belt itself. Every closed interval of positive fixed
relative length in the middle third of the chosen band on R has
\(\Omega(r)\) marked sites. Here one can use the actual positions
on \(P_i\) or f-coordinates, moving margins by O(h).

For completeness, the quantitative observation of geodesic_poles.md
applies inside X with \(e=h\) and bounds the number of distinct R
feet of *each* component by \(O(h+1)\), regardless of degrees or
belts. The untouched-interval argument there works on this middle
third. Here are the details of the loss count. If there were an
interval J with o(r) marks, shrink it a fixed positive amount. Each
unmarked component with feet inside the shrinkage and outside J has
all successive-foot gaps o(r). Indeed proper prices are their R spans
within h by substitution. The weighted comparison across a gap uses
at most \(9r+h+1\) labels and prices \(O(r)\), with at most
\(2z+2=o(r)\) physical low sites in the component. No artificial
terminal is among these labels because an unmarked component misses
the belts. The graph used is physical, with |component|+2<N. Thus a
crossing must cost at least twice its span minus o(r). There are at
most two such components, since two covering the same fixed strip of
the shrinkage with o(r) spacing give interlacing feet, permitting the
two passages and a reversed R overlap of positive relative length.
That would exceed the crossing length bound. Hence these components
cost o(r) feet. For a further fixed interior section retain the
section and all unmarked components with all feet there. Components
crossing one of the section ends and reaching any fixed positive
relative depth into the section again cost o(r) feet by the same
two-strip test. Shallower crossings cost only the two arbitrarily
small end bands. Nontrivial chord spans together cover \(O(h)\)
R sites, by disjoint substitutions and a triple cover (or by
geodesic_poles.md). Thus the physical section has o(r) low sites,
including all original losses. The ordinary site-deficit estimate
contradicts that all its terminal lengths agree with the section
length within h. This proves the assertion uniformly in i, since
otherwise we can select a violating sequence.

Take three separated strips of fixed positive relative lengths in
the middle third, for example with relative coordinates [.34,.37],
[.48,.51], [.62,.65]. Each supplies arbitrarily many different
marked components, using the \(O(h+1)\) bound. Assign a side to
each strip giving at least ten different components there touching
that belt. At least two strips get the same side. Group at least
k/2 of the witnesses according to this common side, which must have
an actual cut. We treat the left side. The other case reverses the
path direction and uses coordinate \(d-f\) in place of f. Its
difference from q is at most h, so every separated-band argument
below is unchanged, and a common band in \(d-f\) is a common band
in f. Under reversal the slab cutoffs become \(d-B,d-A\).

For each retained i choose three distinct components from the nearer
strip (smaller f), and three other distinct ones from the farther
strip. Take one foot y in the indicated strip per component. In each
component there is a proper route from an early R site ℓ to y,
internally in this component, with ℓ the artificial left end or
\(f(\ell)\le A+5h+6\). Indeed approach a left belt site of the
component by a short crossing passing through it, from the left end.
After its last prior R contact the approach lies in the component,
and all earlier coordinates obey the indicated bound by extending
the crossing to a short witness in T. Connect to y inside the
component. Call the resulting route an arm. Replacing R from ℓ
to y by this arm gives a simple slab crossing inside X. It therefore
extends to an actual short witness. In particular the part of the
new witness before the arm has f at most \(A+O(h+1)\). Its vertices
in the band
\[
                         [a-2r,a-r]
\]
all belong to the arm interior. This band exists since A=a−4r>0.
Call the three nearer arms ordinary and the three farther arms
reserve arms. All six have disjoint interiors within this i.
Every reserve tip x is later than every ordinary tip y on \(P_i\)
by at least \(.09r-O(h)\).

### Different witnesses give disjoint new sections

All arguments here take place physically in T. A path made from an
initial segment of a short witness, a bounded number of middle pieces
of length \(O(r)\), and the end of another short witness will be
forbidden if it travels backwards from a reserve x to an ordinary y
on \(P_i\) and has the explicit length bounds below. Its length is
at least \(d+2(f(x)-f(y))>d+h\), by f and q on T. We check the other
bound and simplicity.

For each j let \(C_j\) be the segment of \(P_j\) from the first
visit to level \(a+.10r\) to the last visit to level \(a+.90r\),
rounding to integer levels. The \(C_j\) are disjoint, since they
lie strictly inside the chosen band for large r. They lie in X and
meet none of the other full \(P_i\), still by the packing on the
entire band.

No ordinary arm at i meets \(C_j\) for \(j\ne i\). If it did, its
component of \(X-V(R)\) would contain all of \(C_j\). Follow any
reserve witness from s to its tip x, reverse \(P_i\) to the ordinary
tip y, reverse the ordinary arm up to its first hit of \(C_j\), and
continue on \(P_j\) to t. The reserve interior uses another component,
the pre-arm segment lies far to the left, and the \(P_j\) tail beyond
\(C_j\) lies strictly farther right than all earlier used sites.
The reversed arm portion before hitting \(C_j\) has f at least
\(a+.10r-O(h+1)\) by near monotonicity along its own witness, so
cannot touch the pre-arm segment. Thus this is a simple path.

Suppose two ordinary arms at i,j have a common point in the new
band. Join their tips \(y_i,y_j\) by the two arm portions from that
point toward their tips, erasing loops. They stay in
\[
          a-2r-O(h+1)\le f\le a+.66r+O(h+1).
\]
They miss \(C_i,C_j\) except at the respective tips by the preceding
paragraph and their own arm condition. Append the segment of \(C_j\)
from \(y_j\) to its right end. This is still simple. Extra contacts
of this joined path with R after \(y_i\), if any, must be strictly
earlier on R than \(y_i\), with \(f\le a+.10r+O(h+1)\), since
\(C_i\) is avoided. Replace everything between the first and last
of these extra contacts by the R segment between them, in either
direction as needed. One or no extra contact requires no replacement.
The result is simple. Its first and last off-R portions are internally
off R, the inserted R portion meets neither and misses R from \(y_i\)
onwards. The new route thus uses at most two components of \(X-V(R)\),
and the inserted segment stays at f at least \(a-2r-O(h+1)\).
Pick one of the three reserve arms at i in a different component.
Use its witness up to x, reverse \(P_i\) to \(y_i\), use the new
route to the right end of \(C_j\), and follow \(P_j\) to t. Again
the prefix before the arm and the suffix beyond \(C_j\) are separated
by coordinate from the other pieces, except their intended joins.
This is a simple path. The compression between extra contacts is
important, since the two witnesses may have common vertices outside
their packed band.

In both constructions the prefix to x costs at most \(a+r+h\), the
suffix from the right end of \(C_j\) costs at most \(d-a+h\), and
the remaining part is covered by at most six segments of clipped
short witnesses of lengths at most \(9r+h\) each. Thus the path has
length less than \(d+100r<D\), as required for the contradiction.

It follows that all three ordinary arms per retained i give disjoint
sections in the new band, including between different i. This gives
at least \(3k/2>k\), contradicting maximality and proving the claim.

## Consequences and a stronger conclusion under a width condition

Combining the two results gives the unconditional estimate
\[
 b\ge d+\lambda(D-d)-O(1+z+h+\sqrt D).
\]
Indeed if b≥λD there is nothing to prove. When g=O(1+z+h) the
inequality is trivial. If d=O(1+z+h) and there is a multi-attached W
use pair selection as before. If there is no such W in this last
case, a sufficiently large g compared with d+h+1 would put all paths
in T in the short band by the sharp gap lemma (use short cutoff
max(3,d+h)). T is then induced by the two-tail test. Single-attachment
components occur on no simple s,t path, contradicting D. The other
cases follow from the packing proof.

Here is a route to the stronger \(b\ge\lambda D-o(D)\). First a
generic switching observation. For any edge set F of T such that
some simple s,t path survives in G−F but none survives in T−F,
the surviving minimum is at least D. Thus
\[
                 b\ge\lambda D-O(1+z+|F|).
\]
Apply damaged_margin.md, on the component containing the path,
with λ decreased if necessary. Only endpoints of deleted edges can
be newly low. The same assertion counts the actual newly low sites
instead of |F|. No restriction on degrees is required.

For example suppose T has a multi-attached W as above, with labels
u,v. Use the two disjoint short tails from the first section and let
P be the tail from s. Delete all T edges incident to its vertices
other than its consecutive edges. The restriction of G to T after
deletion now isolates s from t, but there is still an actual route
by P, a proper passage and the other tail. **No exterior edge need
be deleted**, even at a vertex of P with many exterior neighbors.
We may also force the other tail instead. Forcing P costs at most
the sum of T-degrees there.

There must be some multi-attachment very near a terminal, unless
even the short band has exponentially large order. More precisely,
when g is larger than a sufficiently large constant times h+1,
let c be the minimum f-coordinate of a multi-attached label, if
one exists. Then
\[
 \min(c,d,g)=O(1+z+h+\log(2+|V(T)|)).
\]
To prove this put \(\rho=\lfloor\min(c,d,g)/100\rfloor\) and suppose
ρ is large compared with h+1. Use the wide slab with A=0 and
B=2ρ as above, independently of the packed band. Every vertex of
T with \(q\ge d-\rho\) is in its short crossing core X, including
all edges between such vertices. Even a shortest continuation in
T from a site with \(q=d-\rho\) towards t up to the right cutoff
has its clipped segment inside X. Here is the check avoiding
possible intersections with a prefix.

For a site u with \(q(u)=d-\rho\), take a shortest q-descent in T
to t and a shortest f-ascent to u from s. Their total length is at
most d+h. Any intersection after u on the descent occurs within
h steps of u, since removing the corresponding closed part still
leaves an s,t walk of length at least d. Erasing loops gives a short
witness containing the entire descent beyond h steps. All its
remaining earlier vertices on the descent are within the inner
portion \(q\ge d-\rho-h\) of X already. By inducedness the clipped
descent up to the artificial terminal therefore lies in X.

Use the component U of s in \(T[\{q>d-\rho\}]\) with actual exterior
labels its neighbors in T, all at \(q=d-\rho\). Every proper s exit
from U to a label has length between ρ and ρ+h. Indeed append the
strict q-descent just proved to be in X, disjoint from U. It gives
a crossing inside X, hence short. Any proper passage between
different labels costs at most \(2(\rho+h)\), by reaching its
interior from s and using the two continuations. In U there are at
most \(2z+2\) low sites when labels are counted. The singly attached
outside components cost at most z sites as before, T is induced
by the tail test, and every vertex here has \(f<\rho+h<c\), so
no multi-attachment is present. Apply weighted_bouquets.md (2).
The order requirement holds since t is absent, and the comparison
gives
\[
       \rho+h\ge\lambda\rho-
       O(1+z+\log(1+|\partial_T U|)+\log\log(2\rho+2h)).
\]
This proves the estimate, and the identical one from t. The sharper
layer-size dependence is available in place of the order.

In particular along any sequence \(D\to\infty\) with
\[
     (1+\Delta(T))(1+z+h+\log(2+|V(T)|))=o(D)
\]
we have \(b\ge\lambda D-o(D)\). For g=o(D) this is the usual
damaged margin. For d=o(D) the unconditional estimate suffices.
Otherwise thin to d,g both of positive relative size. The packing
result supplies a multi-attachment. Choose one minimizing f and
use the s tail in its two-tail construction with a second label of
that same component. The tail length is at most c+O(h+1), since
the second f-coordinate is at least c and in the ambiguous case
the coordinates differ by \(O(h+1)\). Thus its deletion cost is
\(o(D)\), proving the stronger bound.

This last conclusion does not require a degree cap off the short
band, or any bound on the size of its outside components. The
unrestricted \(\lambda D-o(D)\) estimate remains open here. A
failure with \(z+h=o(D)\) would have to survive *all* sublinear
short-cut deletions preserving a terminal path. In particular on
each side, either every available forcing tail costs linear total
T-degree, or the exponentially wide-layer obstruction has to
intervene before the first forcing tail. Even the latter obstruction
does not by itself refute the estimate.

### No maximum degree in the subquadratic regime

Here is a different way to absorb the prefix which needs **no**
degree condition. It suffices that \(z+h=o(D)\) and
\[
                         |V(T)|=o(D^2).
\]
Only T is counted. The proof does not use the first-label estimate.

Restrict to d,g comparable to D and a contrary family
\(b\le\lambda D-\epsilon D\) as above with a fixed ε>0. Consider
any fixed positive η sufficiently small, and suppose at some level
\(k\in[\eta D,2\eta D]\) the edges of T from f=k to f=k+1 number
\(o(D)\). Delete exactly these edges. If s,t are still connected,
the generic switching observation gives a contradiction.

Otherwise let L and R be the actual components at s and t. They have
at most \(o(D)\) low sites in total. An original s,t geodesic crosses
the cut just once, by an edge xy, with x in L, y in R. Its two
portions are still shortest there, of lengths k and \(d-k-1\).
Every s,x path in L gives a physical s,t path by appending xy and
the geodesic suffix in R. Thus its length is at most k+h or at
least k+g. The ordinary damaged margin gives maximum at least
\(\lambda k-o(D)>k+h\), so the second band really occurs. Applying
the unconditional second-band result in L gives maximum at least
\(k+\lambda g-o(D)\). Independently the ordinary damaged result
in R gives maximum at least \(\lambda(d-k-1)-o(D)\). These maxima
concatenate physically via xy, so
\[
 b\ge\lambda D-(\lambda-1)(k+1)-o(D)
 \ge\lambda D-2(\lambda-1)\eta D-o(D).
\]
Take \(2(\lambda-1)\eta<\epsilon\) to contradict the assumed deficit.
Thus **every** such level has \(\Omega(D)\) T edges, uniformly,
and similarly near the other end. Summing over k and using the
hereditary linear edge bound for dyadic-free graphs as in
weighted_bouquets.md gives \(|V(T)|=\Omega(D^2)\), as required.

In fact this argument works at an arbitrary edge cut F of T with
\(|F|=o(D)\) crossed just once by a geodesic and separating T's
terminals. Even without the small-prefix restriction, if the two
parts are macroscopic and the cut disconnects G, the same second-band
estimate applies on both sides, giving
\(b\ge d+2\lambda g-o(D)\).
