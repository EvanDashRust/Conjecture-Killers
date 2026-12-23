# Proper crossings with two sets of possible ends

Apply [weighted exit](weighted_exit.md) and its
[terminal-neighbor improvement](terminal_losses.md) on both sides.
This controls proper passages across any prescribed gap.

## Two artificial terminals

Let F be finite simple and connected with distinct nonadjacent
s,t, with F−{s,t} dyadic-free and \(|F|<N\). For i=s,t let
\(\nu_i\) be the maximum number of dyadic cycles in F with
the **other** terminal removed, disjoint outside i. Count
low sites (degree below three) off s,t, using z for those adjacent
to neither and r for the rest. Set \(M=1+z+r+\nu_s+\nu_t\).
On every edge at either terminal choose a nonnegative integer.
Write \(w(P)\) for the sum of the two numbers on the first and
last edges of a simple s,t path. For
\(d=\min_P(|P|+w(P)), b=\max_P(|P|+2w(P))\) one has
\[
                   b\ge 2d-20-6z-24\log_2 M.                \tag{7}
\]
This uses the same physical detour inputs as the one-sided result.
There is no restriction on dyadics using one or both terminals.

### Proof on the block chain

Retain the blocks on the s,t chain. As in the one-sided proof,
each new internal loss can be charged to a separate old low site
in an omitted component at that site, necessarily adjacent to
neither terminal. Otherwise the component with its one contact,
pruned if necessary, is a physical one-defect graph. The
ordinary loss count and total loss count do not increase.
Surviving nonterminal neighbors of s or t keep their corresponding
incidences. Both \(\nu_i\)'s can only decrease.

If the first and last blocks are different, apply (5) of the
terminal-neighbor result in each end block, taking the junction
with the rest as the unweighted root. A bridge is allowed.
Only the local terminal can carry dyadics inside an end block.
Internal sites in it have no edge to the remote terminal.
On the intervening chain use the physical bound twice minimum
minus \(1+6j\), with j internal losses there. The empty chain
costs zero. Costs add by disjointness of charged interiors, and
the three choices concatenate. This gives 17 instead of 20 in (7).

If the entire chain is one nonbridge block J and deleting its
terminals disconnects it, take one component with s,t and all
its incidences. It contains an s,t path. All edges of this side
are on such paths by 2-connectivity of J. Restriction changes
no interior degrees or contact edges, and can only raise the
minimum and lower the maximum. The side is a chain of blocks,
so use the preceding argument if its ends are in different blocks.
Otherwise we have a nonbridge block with connected terminal
deletion, also the remaining case for J.

### Single nonbridge block

Prune the arms as in (2) of the weighted exit proof. For each
end i use
\[
 c_{ij}=\max(0,2a_{ij}-1-B_{ij}),\qquad
 C_i=\max_{j\ne k}(c_{ij}+c_{ik}),
\]
where j is a core port for i and \(a_{ij},B_{ij}\) are the
minimum and maximum on that arm with the two different weights.
For \(z_0\) counting ordinary losses outside all arm interiors,
the same composition gives
\[
                  2(b-2d)\ge-4-6z_0-C_s-C_t.               \tag{8}
\]
Indeed, in the initial comparison sum two distinct arm debits
at each end. The prefix estimates use only the two minima and
maxima on that side, with the corresponding \(C_i\) as its debit.
The interior steps are entirely in the physical core. Each
nonterminal incident with a terminal edge is either a boundary
port or has gone into its terminal arm. Thus no low site adjacent
to a terminal is charged as a physical deficiency in an open
interior. Joining the two prefixes uses both weights on each
path, once each. These are exactly the arguments in
[the one-sided review](weighted_exit_review.md) applied at both
ends. They do not require a square exclusion at a weighted terminal.

Each arm omits the other terminal, with all incidences of its
interior retained. It can therefore use (5), giving
\[
                  c_{ij}\le7+6z_{ij}+12\log_2 M
\]
with \(z_{ij}\) its internal ordinary losses. The four selected
arm interiors are disjoint and avoid the sites counted in \(z_0\).
Substitution in (8) gives the required estimate.

## Application to proper crossings

Take W connected with disjoint nonempty sets X,Y of actual
outside labels, every label occurring. The graph consisting of W
and these incidences is dyadic-free. Assume \(|W|+2<N\),
and let Z count its low sites in W. Suppose every proper
passage between **distinct** labels of the union has length
at most L, where \(L\ge2\). A proper passage has a nonempty
interior entirely in W. Choose arbitrary nonnegative integer
costs on the exterior edges. For just the proper passages from
X to Y use \(w(P)\) as in (7). Then
\[
 \max_P(|P|+2w(P))\ge 2\min_P(|P|+w(P))-
 O\big(1+Z+\log(1+|X|+|Y|)+\log\log(2L)\big).               \tag{9}
\]
In fact at every W site keep one arbitrary edge into each set
it meets, then identify all of X to s and Y to t. The graph
is simple and its terminal paths lift with exactly the prescribed
weights. Restricting the paths can only increase the minimum
and reduce the maximum. We have \(z\le Z\) and
\(z+r\le Z+O(|X|+|Y|)\) by the two-edge projection. Each
\(\nu_i\) is \(O((|X|+|Y|)\log(2L))\) by the same
[fixed-power argument](weighted_exit.md#physical-exits-with-reuse-of-destinations)
within its own side. This proves (9).

### Price near a prescribed gap

Put integer coordinates \(f(v)\) on all actual labels. Assume
\(f(x)<f(y)\) whenever \(x\in X,y\in Y\), and every proper
passage between them costs at least \(f(y)-f(x)-h\). Use
weights \(f(x)-\min f\) and \(\max f-f(y)\). It follows that
**some actual crossing** has length
\[
          p\ \ge\ 2(f(y)-f(x))-2h-
           O(1+Z+\log(1+|X|+|Y|)+\log\log(2L)).             \tag{10}
\]
Indeed the weighted minimum in (9) is at least
\(\max f-\min f-h\). Real coordinates cost only a constant
by rounding. For a geodesic take its site indices, with h=0.
At a gap between successive feet a,b in a single exterior
component this can be applied with all its labels up through a
on the left and the rest on the right. It does not force the
crossing ends to be a,b.

Conversely, if all crossing prices are at most
\(2(f(y)-f(x))+h\), the same calculation gives **some**
crossing with ordinary price at most \(f(y)-f(x)\) plus
half the combined error in (9) and h. For a path longest between
its ends use half the site indices. The upper bound for all
proper passages is then immediate. These comparisons use the
true graph with the interior restricted to W. There is no
assumption about chords or other components, and no simultaneous
disjointness assertion for two different choices of the cut.

One may also charge one or more lost sites on the W side, for
example applying (10) inside a branch wholly in W and treating
its exposed entrance as a low site. This controls ordered
crossings in different branches independently. The price
hypotheses for each call must concern its own actual labels.
