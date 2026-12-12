# Transport across every kind of interior step

Let \(H\) be finite and simple with no square or octagon,
\(s,t\) nonadjacent and \(H+st\) 3-connected. Write \(d,b\)
for the shortest and longest simple \(s,t\) lengths in \(H\).
There are no degree restrictions beyond these hypotheses.

**Theorem.** We have \(b>2d\) unless **both** terminals are
bivalent and each lies on a triangle. In the possible exception,
for \(b\le2d\) we have \(d\ge10\). In every maximal separator
chain, all overlaps are elementary, and each end starts with
exactly one elementary overlap followed by a disjoint cell.
There are at least three disjoint cells or an elementary overlap
between two of them. The estimates below also constrain this
last case.

This is a result for a 3-connected completion. The
[detour equivalence](../shore_push/detour_replay/README.md)
does not supply this hypothesis.

## Two estimates at the same cut

Use the chain of separating pairs and the region caps of the
[separator proof](separator_budget.md), ordered by the open
side at \(s\). This time use **only pairs** in the chain,
so the neighborhood of an end is included if it has size two.
Every site appears in an interval of the chain. Omit edges within
pairs except where specified. At a pair take the prefix from
\(s\), and the longest unrestricted and clean lengths \(U_i,F_i\)
to each site, clean meaning that the other site is avoided.
Use the shortest clean lengths \(f_i\) and \(Z=f_1+f_2\).
As before put \(c_i=U_i+F_i-2Z\),
\(\Phi=\max U+\min F-2Z\), and \(\Psi=U_1+U_2-2Z\).
Use two versions of the estimate
\[
 \begin{aligned}
 I&=\max(\max U,1+\max F)+\min F-2Z,\\
 O&=\max U+\min(\min F,\min U-1)-2Z
                         =\min(\Phi,\Psi-1).
 \end{aligned}
\]
Thus \(I\ge\Phi\ge O\), and \(I=\Phi+1\) precisely
when a longest unrestricted prefix can arrive cleanly.

**Disjoint cell.** We have \(O'\ge I\). When \(I=\Phi\)
use \(\Phi'\ge\Phi\) from the [matching alternative](transition.md)
and \(\Psi'\ge\Phi+1\) from the [prescribed input](input_transition.md).
Otherwise the [clean gain](clean_gain.md) gives
\(\Phi'\ge\Phi+1\), and extending both clean prefixes
by a longest unrestricted matching gives
\[
        \Psi'\ge F_1+F_2-2Z+G-2A\ge\Phi+4
\]
by the [cell bound](overlap_ports.md#extra-gain-when-a-disjoint-cell-can-use-unrestricted-paths).
Each comparison uses two paths separately.

**Overlap string.** We have \(I'\ge O+2m\) across any string
of consecutive overlaps, \(m\) of them having internal vertices.
Use physical rungs at internal pairs of the string. In the
[three-bound induction](mixed_overlap.md#three-bounds-at-a-pair)
start with \(L=\min(1+\min F,\min U)\) and \(H_0=\max U\).
The initial three inequalities hold by construction. At the end
\(\min F'\ge L+\tau-1\) and
\(\max(\max U',1+\max F')\ge H_0+\tau\), by the alternative
after the final elementary run. Also \(Z'\le Z+\tau-m\).
Substitution gives exactly the claim. This includes the empty
string by \(I\ge O\). The induction uses only the region
hypotheses and degree three at internal rail sites.

**Joining.** At a common pair with estimates from opposite
sides,
\[
                        2(b-2d)\ge I_L+O_R .
\]
If \(I_L=\Phi_L\), join the maximum unrestricted path on
each side to a clean path on the opposite side at its actual
end. Their total is at least \(\Phi_L+\Phi_R+2(Z_L+Z_R)\).
Otherwise join both left clean paths to the two right
unrestricted paths at matching sites. Their total is
\(I_L-1+\Psi_R+2(Z_L+Z_R)\). In both cases
\(Z_L+Z_R\ge2d\) by the two shortest clean comparisons.
Each joined path is simple because the sides meet only at
the pair, and at least one witness is clean.

Consequently if end pieces do not overlap in steps, and give
\(O_L,O_R\) directed inwards, then
\[
          2(b-2d)\ge O_L+O_R+2m,                         \tag{1}
\]
where \(m\) counts non-elementary overlaps between them.
Indeed group everything between them into strings of overlaps
separated by single disjoint cells, allowing empty strings.

## End pieces

Assume \(b\le2d\). By the [short replays](short_paths.md),
\(d\ge10\). If the only separating pairs, if any, are entire
terminal neighborhoods, the [single interval](overlap_inner.md#the-single-interval)
gives \(b\ge3d-4\). Call \(O\ge1\) strong. Both \(c_i\ge1\)
suffice, since then \(\Phi\ge1\) and \(U_i\ge Z+1\).

### An end of degree at least three

Use the side up to the nearest pair \(X=\{x,w\}\), with
no edge \(xw\). When neither site sees \(s\), the
[arbitrary-degree end proof](many_exits.md) gives a strong
estimate. That argument up to the individual estimates only
requires this one end to be disjoint from its nearest pair.

If \(sw\) is present the cap obtained by adding \(xw\) is
3-connected. Every component after at most two deletions meets
a surviving site of \(s,w,x\), by 3-connectivity of \(H+st\),
since all exterior contacts there are at these sites.
Disconnection can only separate \(s,x\) after deletion of
\(w\). It takes a second deletion since \(H\) is 2-connected.
It would give an earlier separating pair refining the chain.
There are at least four sites by the degree of \(s\).

Apply the [three proper routes](turn_charge.md#three-proper-routes)
with ports \(s,w,x\), deleting both \(sw,xw\) for the
routes. Let \(D\) be the minimum \(s,x\) length avoiding
\(w\). The longest such path has length at least \(D+2\).
The triangle exception on deleting \(w\) would give a triangle
\(s,h,x\) with \(hw\) present by degree, and the square
\(s,w,h,x,s\). The proper \(s,w\) route has length at least
\(D+1\), and the unrestricted route to \(w\) through \(x\)
at least \(D+2\) by the [two-fan argument](mixed_overlap.md#a-path-through-the-third-port).
Thus \(\min U\ge D+2,\ \min F\ge D+1,\ Z\le D+1\)
using the physical \(sw\). This is strong even if \(sx\)
is also present.

### A bivalent end

Start at \(N(s)\). Use the initial run of elementary steps,
possibly empty, and then the first step that is not elementary.

If the initial run is nonempty the disappearing neighbor needs
the edge across \(N(s)\) by its degree, forming a triangle
with \(s\). Neither a rung after one move nor one after both
rails move once is possible, by the square through \(s\)
or through the original rung respectively. A rail cannot
move twice before an intervening rung since its new site
would have degree two. Hence this run has length at most two
and every site reached at its end is within distance two of
\(s\) by clean paths.

If the next step is disjoint, use the [ordinary estimate](exit_charge.md)
when there were no elementary steps and the [triangle estimate](triangle_exit.md)
otherwise. The only qualification is the one-step triangle
case. Here \(c_i\ge0\) at both outputs, so \(\Phi\ge0\).
Also \(\Psi\ge2\), since before that disjoint step the clean
maxima at both entries are at least two with short sum at most
three, and \(G-2A\ge4\). Hence \(O\ge0\). Call this the
weak case.

If the next step is an overlap with interior sites, the end
is strong. With no initial elementary step let the overlapping
pairs be \(\{a,w\},\{z,w\}\). The same three routes as
above give \(\min F\ge D+2,\min U\ge D+3,\ Z\le D+2\),
including the unit edges from \(s\). Indeed the exceptional
triangle \(a,h,z\) would give the square \(s,a,h,w,s\).
With an initial elementary run take \(L=H_0=2\) in the
three-bound induction, since the starting triangle gives
\(F_i=1,\ U_i=2\) at both sites. Stop just after this first
non-elementary overlap. Then
\(\min F\ge 1+\tau,\ \min U\ge2+\tau\), and \(Z\le1+\tau\).
Again \(O\ge1\).

### Accounting for short chains

If a bivalent end never reaches a non-elementary overlap or
a disjoint step, the opposite extreme pair has both sites
within distance two of that end. The other terminal must have
degree at least three by distance. Its boundary is disjoint
from that pair. The [first interval charts](overlap_inner.md#a-first-interval-with-a-separating-pair)
on that side give \(U_i\ge f_i+2f_j-2\), where
\(f_i,f_j\ge d-2\). Joining a clean path on the bivalent
side gives \(b\ge3d-7>2d\).

The pieces advance from a bivalent terminal up to and including
one step that is not elementary. From an end of degree at least
three they stop at the nearest pair without consuming any
inter-pair step. Thus the only remaining conflict is that both
terminals are bivalent and both pieces use the same step.
If this is an overlap, the stationary site is within distance
two of each terminal. If it is disjoint, use the [one disjoint
region proof](zero_exits.md#terminal-strings-on-both-ends),
which allows both initial runs of elementary overlaps.

All other choices leave the two ends disjoint in steps, even
if the two estimates are made at the very same pair. Thus
(1) forces two weak ends and no intervening non-elementary
overlap. When only consecutive disjoint cells intervene,
the [zero-exit argument](zero_exits.md#terminal-strings-on-both-ends)
also gives a contradiction. This proves the theorem.
