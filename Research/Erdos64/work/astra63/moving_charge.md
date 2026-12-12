# Carrying an estimate through a repeated vertex

Suppose \(H\) is a finite simple graph with bivalent terminals
\(s,t\) at distance \(d\ge3\), \(H+st\) is 3-connected, and
there is no square or octagon in \(H\). Take any maximal chain
as in the [separator budget](separator_budget.md) whose first
and last regions are between disjoint pairs. Call a matched
pair of sites \(i,j\) on opposite sides of a disjoint region
available if some chart omits it. The [chart lemma](chart_ports.md)
provides a perfect matching of available pairs.

**Theorem.** Suppose one can choose a site on every separating
pair from the right of the first region through the left of
the last, with these rules in the intervening regions.

1. In a disjoint region the chosen sites form an available pair.
2. At an overlap \(\{a,w\},\{z,w\}\) the chosen sites are \(a,z\).

Then the longest simple terminal length \(b\) satisfies
\(b>2d\). This includes any **single stretch with a common
stationary site** surrounded on either side by arbitrarily many
consecutive disjoint regions. There is no size, degree or internal
structure bound on the regions in this stretch. One may choose the
moving site there and extend both ways by the perfect matchings.
Any number of separated stretches is allowed if the choices match
as stated. With just one region use the [one-region proof](end_charge.md#one-region).

## A one-site inequality

Use the prefix quantities \(U_i,F_i,f_i,Z\) from the
[budget](separator_budget.md#how-much-freedom-is-left), without
physical edges within the separating pairs. Thus \(Z\) is the
sum of the two shortest clean lengths. At a chosen site record
\[
                    c_i=U_i+F_i-2Z.
\]
It is at least one at either exit of the first region by the
[individual estimate](exit_charge.md). We need it at only one.

In a disjoint region use proper minima \(d_{ij}\), proper
maxima \(L_{ij}\) and unrestricted maxima \(M_{ij}\).
Write \(\bar i,\bar j\) for the unused sites at left and right.
A chart omitting \(ij\) gives
\[
 M_{ij}\ \ge\ d_{i\bar j}+d_{\bar i\bar j}+d_{\bar i j}.
\]
Use an unrestricted prefix with a proper extension and
vice versa. The first ends cleanly at \(j\) and the second
can use the other exit. Thus
\[
       F'_j\ge U_i+L_{ij},\qquad U'_j\ge F_i+M_{ij}.
\]
Every single concatenation is simple because only the interface
can be shared and at most one of the two pieces uses both sites.
If \(A\) is the smaller proper matching sum, \(Z'\le Z+A\).
Consequently
\[
      c'_j-c_i\ge L_{ij}+M_{ij}-2A\ge0
\]
by summing the four proper minima.

In an overlap discard the stationary site \(w\) from the
region and use a shortest and a longest \(a,z\) route there,
of lengths \(D,B\). Such routes exist by deleting \(w\) and
truncating at the two separating pairs. Then
\[
       F'_z\ge F_a+B,\qquad U'_z\ge U_a+B,\qquad
       Z'\le Z+D ,
\]
using the old clean path to \(w\) unchanged for the last bound.
The long extension avoids \(w\) even if the prefix already
visited it. We have \(c'_z\ge c_a+2(B-D)\), with gain at
least two for a non-elementary overlap by the
[punctured graph lemma](apex_width_one.md).

Finally use the reversed estimate at the same chosen site
on the left of the last region. At that pair concatenate the
left unrestricted path with the right clean one and conversely,
both times at the chosen site. For the two short comparisons join
clean paths at each of the two sites separately. With subscripts
for the two sides this gives
\[
       2b\ge2(Z_L+Z_R)+c_L+c_R\ge4d+2 .
\]
No compatibility of the two long witnesses with each other
is necessary. In particular the control extends through a fixed
site that persists across arbitrarily many regions without any
concatenation repeating that site.
