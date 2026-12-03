# A terminal spectrum bound without an upper degree assumption

Let H be finite simple with two distinct nonadjacent degree-two
terminals s,t, all other degrees at least three, and no square. Suppose
F=H+st is 3-vertex-connected. These are genuine hypotheses of a minimum
ordinary pole from `UnrestrictedPoleCuts.md`; arbitrary physical shores
are not automatically 3-connected after adding their terminal edge.

**There is an induced cycle Z avoiding s,t with H−Z connected.**
First find an s–t path and a disjoint cycle. Otherwise F has no pair
of vertex-disjoint cycles whose union uses e=st. Apply Theorem 8 of
*Rooted Prism-Minors and Disjoint Cycles Containing a Specified Edge*.
For orders four and five a square follows by counting pairs of
neighbors: 2+3(n−2)>binom(n,2). At larger orders case (b) is
impossible since the two marked edge ends have degree three. In (a)
there are at least two tree components outside s,t,w. Each must see
both s and t by 3-connectivity. There are exactly two, each receiving
one edge from each terminal, and by the theorem one neighbor of w.
A tree with k vertices of original degrees at least three needs at
least k+2 edges out, so each is a singleton. They give a square.
[Original paper, Theorem 8](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v30i2p38/pdf/#page=6).

In (c) the two rope bridges from the paper have centers s,t, and share
only x,y. In each rope the center already uses its two available H
edges on its two rails. By RB0,2,4,5 a step can have no internal
vertex: such a vertex would have degree only two. Every internal rail
vertex therefore needs a unit step to the other rail. In a crossing
pair of steps with upper ends i<j and lower ends l>k, there can be
no upper site strictly between i,j: any step from there crosses at
least one of the pair, which already cross one another, violating RB3.
The same argument holds below. Thus the two steps and the unit rail
edges between their ends would give a square. All steps are consequently
noncrossing in the common rail order from the center.

With a step present the occupied upper and lower position sets are
initial intervals starting at 1 (each rail interior needs a step).
Noncrossing puts all steps in product order and the first is (1,1).
A second must be (1,2),(2,1) or (2,2). The first two make a square
using the center and the third one makes a square using the first
step. Thus each rope has at most its (1,1) step. Its two rails have
length one or two; in a step-free rope both have length one. Each of
x and y has one incident rail edge per rope and needs degree at least
three. Therefore for each exit, at least one step-bearing rope has
rail length one there. If both ropes have steps, the four rail
lengths sum to D in [4,6], and in each rope its x–y path through the
center can be shortened by one by using the first step. Selecting
D−4 shortenings gives a physical square. The two selected x–y paths
meet only at x,y and cannot both be the single shared edge at total
length four. If fewer than two ropes have steps, all four rails must
have length one by the exit degrees; their union is already a square.
This excludes case (c), completing the path/cycle existence argument.

Fix the resulting terminal path P. Maximize the component K containing
P in H−Z over all cycles Z disjoint from P. Any additional component
W of H−Z has at least three distinct neighbors on Z by 3-connectivity
of F (the added edge has both ends on P). Some site x on Z meets K;
choose two W feet different from x, connect them through W and use the
arc of Z omitting x. The enlarged main component contradicts maximality.
Thus H−Z is connected. An alleged chord also admits the shortcut
avoiding a K contact different from its ends: there are at least three
such contact sites in all by 3-connectivity. This proves inducedness.

**Arithmetic consequence.** Take ANY induced Z avoiding s,t with
H−Z connected and put h=|Z|. In its complement take any s–t path P.
Every rim site has an exterior neighbor by minimum degree, hence can
reach P with no internal visit to Z or P. There are three independent
Z–P links by vertex Menger in F since P has at least three sites.
Their interiors avoid the virtual edge. As in `PeripheralMateStep.md`
the linkable sets on the cyclically numbered rim give a loopless
matroid of rank at least three. Partition its sites into parallel
classes. The shifts in the cyclic group Z/h preserving the class of
every site form a subgroup of index at least three (each coset lies
in one class). For EVERY integer j outside this subgroup some pair of
sites at clockwise displacement j has distinct classes, hence can be
linked disjointly into P. The two opposite arc choices give genuine
terminal-path lengths differing by |h−2j|, taking 1<=j<h. In
particular shift one always works. If d,b are the shortest and longest
simple s–t lengths, then b−d>=h−2. Any strict-ratio ring donor in this
3-connected class therefore has every such induced cycle of length at
most d+2, and its girth is at most d+2. No cubicity or census enters.
The actual two paths for different j may have different base lengths.
