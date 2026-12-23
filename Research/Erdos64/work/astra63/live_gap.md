# Where all three-arm sites lie inside a label gap

This sharpens [the partial mesh lemma](some_exit.md). We retain
its hypotheses with \(h\ge1\), its terminology, and its inequalities
(i) and (ii). Modify coordinates at the physical labels themselves
to equal their given values, leaving f on W unchanged. Thus f
changes by at most \(1+h\) across an incidence to a label,
by the tail bound. A route to a label still has the stipulated
lower bound with one h of slack.

Let Y denote the actual distinct labels and let X be W with their
incident edges. There are no edges between labels. Assume also

1. every nonempty subset of W has at least two neighbors outside
   it in X,
2. for each private piece with poles u,v described below, the
   longest u,v route in the piece has length at least twice
   the shortest minus h.

These additional hypotheses hold when X is an exterior component
with all its label incidences in a 2-connected dyadic-free graph
below the one-defect minimum, with every W site of degree at
least three. For (2) use the block-chain comparison of
[the site estimate](site_deficit.md), losing at most one unit
when only the two ends can be leaves. In the asymptotic use
we assume the physical estimates at every finite order.

**Theorem.** For a gap with consecutive labels 0 and g after
translation, every live w has
\[
                     f(w)\notin(1000h,g-1000h).
\]
A live site has a fan in X to three different labels with arms
sharing only the site and stopping at the first label.
In particular the central interval of the gap, apart from an
absolute multiple of h on each end, has to be crossed in **one**
two-pole piece on every passage from 0 to g.

## Deleting the interiors of two-pole pieces

Take the inclusion-maximal nonempty subsets of W with just two
outside neighbors in X. They are disjoint, by submodularity of
the neighborhood size (apply coverage to closed neighborhoods
and subtract cardinality) and the lower bound two at the union
and nonempty intersection. Nor can two be adjacent, since each
would lose at least one neighbor on union. Each connected component
of a maximal set sees both its poles. It is the open interior
of a private piece. Add both poles with all edges from that
interior, omitting any pole-to-pole edge. All remaining sites
of W are live by the vertex fan theorem to the set of labels,
including permission to cut label vertices. Conversely three
disjoint arms cannot escape such an interior. This also covers
the case of two labels only.

A path from a live site or label to a label, internally in W,
uses any such piece whose interior it meets in one full passage.
In the sequence after deleting all nonlive sites of the path,
each step is either an edge or such a traversal. Distinct
traversals can be replaced independently without spoiling
simplicity. This is true even when consecutive pieces share a
pole. A replacement never deletes a live site. It preserves
the first direction at a live start r for routes to a label,
where directions are the components of \(W-r\) and separate
direct contacts. Indeed a replacement beginning at r has
connected interior and uses the same other pole. If the other
pole is a label the entire replacement lies in the original
component up to the last edge.

## The largest penetration

If the conclusion fails take the largest
\(R=\min(f(w),g-f(w))\) over live sites w and fix a maximizer.
Thus \(g\ge 2R>2000h\). By the central exclusion in
[the partial mesh lemma](some_exit.md) we have \(R<.4g\).
Put \(J=g-2R\), so \(J>.2g\). Every traversal whose endpoints
have coordinates at most R and at least \(g-R\) in either order,
and whose endpoints are live or labels, crosses this interval.
In the sequence of live sites and labels at least one whole step
crosses it. That step is a private piece, since a physical edge
cannot cross. If the coordinate separation in this step is d
then all its paths cost at least \(d-2h\) by the edge and
tail bounds, and some choice costs at least \(2d-5h\).
Thus by substitution we may charge an extra \(J-5h\) over d
in the metric lower bound. Use at most two additional h for
the two outer tails, with a further split allowed at a live
site. This operation applies within a chosen path even when
a live site on it is required to survive.

Use the ports, block B, range \([m,M]\), or formal ports of the
partial mesh proof at w. In place of its .4 and .6 we have
\(M\ge R,\ m\le g-R\). In a genuine block, routes via w
are available between any two distinct ports.

### Separate ports p and q supporting 0 and g

Suppose some other port r has a direction with a label less
than 0. Put \(t=f(r)\). The site r is live. In a genuine
block use a two-fan from r to p,q in B and this third
direction. For formal ports this is the fan at w itself.
As in Case 1 of the partial mesh proof take observers of lengths
A and D from r to 0 and g via p and q respectively, avoiding the
direction in question. We need
\[
 A\ge\max(|t|,2R-t)-h,\qquad D\ge g-t-h .
\]
Use w en route to p for the second bound on A. This also works
for formal ports. We may improve D, if \(t\le R\), to
\[
                        D\ge g-t+J-7h
\]
by the crossing charge. The new route still avoids the
specified direction by preservation of its first direction at r.
The two observers are used separately. Moreover the 0 to g
passage via r, on applying the same charge while preserving r,
gives
\[
             g-2t+J-7h\le 2g+h,\qquad t\ge -R-4h .
\]

If the chosen direction offers only labels below 0, the good
exit there and A give \(A+2t\le5h\). But \(A+2t\ge
2R+t-h\ge R-5h\). Otherwise the split at 0 in the partial mesh
proof, using (ii), gives
\[
       3A+2t\le15h\quad\text{or}\quad 2A+D+2t\le 2g+15h .
\]
The first left side is at least \(5R-3h\).
For \(t\le R\) the second is at least
\(g+J+3R-9h=2g+R-9h\). For \(t\ge g-R\) it is at least
\(g+3(g-R)-3h>2g+15h\). There is no other possibility for
a live r. This excludes the direction. Reflection excludes a
label above g. Reassigning p,q as in Case 1 of the partial mesh
proof now contradicts the three distinct matched ports. In
detail, use a third port supporting 0 after possible reflection,
replace p by it and conclude p too has no labels other than 0,g.
If 0 and g are supported at distinct ports other than q do the
same for q. Otherwise the two ports supporting 0 show that all
ports except q offer only 0.

### Only one port supports the two labels

The estimates of Case 2 of the partial mesh proof need no
crossing charge. Retain g instead of the unit length in all
reflections. Each left kind has \(T_r\ge2M-6h\), and each right
kind \(T_r\ge2(g-m)-6h\), hence all are at least \(2R-6h\).
The opposite-kind test uses
\(3(g+T_r+T_s)\le2(T_r+T_s)+10h\), impossible.
After reflection take all left kinds. The ratio test with
\(T_s\le1.5T_r+3h\) still precludes two different good labels,
since for \(T_s\ge T_r\) one would have
\(3T_r+2M\le T_s+9h\). In the hidden-label tests the strict
comparisons follow from
\(T_r+4M-9h>-2T_r+15h\) and
\(T_r+4T_s+4M-h>2T_r+15h\), the latter by
\(T_r\le1.5T_s+3h\). Thus every port outside the one supports
only the same single label, again impossible. This proves the
theorem.

### Quantitative consequence

In the gap \(g>5000h\), orient a passage between its two
labels from 0 to g. A private crossing from its left to its
right has starting and ending coordinates u and v with
\(u\le1000h,\ v\ge g-1000h\). For its shortest and longest
prices d,b,
\[
 v-u-2h\le d,\qquad 2d-h\le b\le2g+h,\qquad
 |d-g|+|b-2g|\le 6100h .
\]
The rest of the passage has length at most \(4006h\), by
substituting the longest crossing. More generally these estimates
with absolute implicit constants apply if the two exterior
labels are within h of the ends of the gap, with a traversal
crossing the same empty central interval. The estimate is on
actual terminal lengths, regardless of the number of other
pieces.
