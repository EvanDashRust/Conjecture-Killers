# Starting the same proof with a whole projected block

I find the proposed extension of [wide-return slots](wide_return_slot.md) valid with the details below. It suffices that a **single block B of Q** have minimum summed width W on simple projected circuits greater than \(10Ah\), where h is the largest summed shortest cost just on simple circuits of B. Thus global small-turn control is unnecessary. All original links must be real slots of one rigid opening, not intersecting nodes at arbitrary levels of a derivation. Use the explicit A,R of the wide-return argument.

## Restoration and the initial gap

The original projection has no bridge. Deleting a link in the 2-connected compressed opening does not disconnect, and one can project after that deletion. Every edge outside B is now physically restored as light. Each connected group of restored edges off B meets B at just one vertex, by the block tree, including for loops. Thus the new light components correspond one-to-one to the vertices of B. Distinct old incidence sites are not identified physically. Distances can only decrease, since the old unit paths remain. With a loop block this reduces to the single-slot setup. Otherwise use B as the new projection.

Fix a light component U. Its contact set C consists of actual sites incident to links of B. If C is a singleton, U is just that site, since a different site would be stranded after deleting it. Take the singleton as a base and price no outside chamber there. Otherwise any two distinct contacts x,y are the two incidences of some simple projected cycle D at U. Use the connected graph after deleting the projected vertex U to connect the two other ends, allowing a trivial connector at parallel links. On a loop use its two distinct endpoints.

Use a shortest turn at each other component and the link intervals on D. This gives an independent actual exterior interval \([a+f,2a+c+f]\), where f is the fixed other-turn sum, \(a=\sum\ell_e\), \(c=\sum c_e\ge1\), \(a+c\ge W\). It meets U only at x,y. With \(d=d_U(x,y)\) we have \(f+d\le h\). The shortest-lift band power P has
\[
           0<P-a<f+d,\qquad 2(P-a)\ge f+d+c+1 .
\]
Thus \(c\le f+d-3\le h-3,\ a>W-h\). A return b at the same power satisfies \(b<2d+f\le2h\), while a later band begins at
\[
          2P-a-f+1\ \ge\ a+c+d+2\ \ge\ W+d+2.
\]
This bound holds on **every** x,y path in U, including ones visiting other contacts. It uses no powers from different exterior tests on a single physical cycle.

Take the union S of the paths of length at most \(3h\) between distinct contacts in C. They actually all have length less than \(2h\). Its diameter is at most \(3h\): reach the nearer end of each witness at cost at most h, then use the shortest contact connection of cost at most h. Arbitrary two sites of S have disjoint flanks of total cost at most \(2h\) to some distinct x,y in C by the unrestricted two-witness flow. The outside passage selected now must be the one for these **resulting** x,y. Thus S is induced, and every proper passage through a component off S has cost at least \(W-2h\). It is safe to use
\[
                      G=\lfloor W/2\rfloor,\quad
                      D_*=\lceil G/A\rceil-1\ge 3h .
\]
If using \(G=W\) instead, one should pay for the possibly mismatched flanks or justify a sharper test. The stated half does not require this.

Some chambers may have no exterior at all. A hanging branch off the contact subtree is still impossible. The only exits from U in the original full graph are its contacts, which all belong to S. The \(\le2\) old deficiencies s,t travel as labels, not as hypothetical price incidences. All ordinary two-direction blocks have full interior stars in the original body for exactly the reason of [the private refinement](private_refinement.md); this permits the V-minimum license as well.

## Two levels

Run the two rounds with \(G,D_*\) as above on all these bases together. The fixed support estimates of the single-slot proof still hold. The initial variable interval can vary with the x,y chosen at the very last disjoint-flank step. Each closure uses its own stored pair. Use the same introductory cycle D in each of the individual, first-two and triple tests requiring this pair. The extra fixed cost f is at most h, so a bound of \(31K\) on all fixed pieces is more than enough. All lower prices are still greater than \(G/4\) and the two consecutive sums must give equal individual powers, then the triple is impossible. No return ever uses another site of U. Thus the last level has no surviving pair if neither level has a distant accessible pair.

The count of real contacts T at level zero may now be zero. The incidence estimates are unchanged with the sum over components, since the formal roots still total at most two. The retained graph includes every original B link and each full base. It is connected. Its link count is at least \(|E(B)|+T/2-e_0\), and the same upper bounds on charges hold. After contraction of unit components each residual tree is attached at the single vertex of its own base or is detached. The simple projected circuits are either old B circuits or one-tree paths at that single vertex, never a mixture. The shortest turns of an old circuit are still available since its shortest contact paths are retained in the bases. The whole-width bound is W for them and \(G-2K\) for the new circuits. A common shortest total bound is \(3K\), as in [the count](wide_return_count.md).

## The cut

In the full master graph no original logical anchor is lost inside a freshly collapsed chain. Each such interior misses s,t and the ends of all original B links. There are at least three distinct protected original anchors, since no real opening edge is st. At most two deleted sites or owning edges of the restored rigid skeleton cannot disconnect its surviving sites. Thus an interior anchor would reach a protected third anchor independently of the chain poles. This is impossible by privacy. Different logical edge realizations remain edge-disjoint after the projections. Restoring the missing marker crosses no cut with an unmarked shore, so a hypothetical unmarked two-edge shore J contains **no original anchor**, in particular no B link end.

The connected J is therefore in just one light component U, and all its base contacts are outside J. If it misses the base, the original fan to real contacts or physical formal sites applies even for an augmented center with exactly two real directions. If it meets S, its two boundary edges must both be in S. Every witness passing inside joins two outside contacts, so its restriction traverses the two attachments. Such sections give the diameter bound intrinsically on the restricted base. The pricing argument applies again on J because its regions are whole and no B link is required inside. Any new link lies on a circuit there and these one-tree circuits have the same lower bound on their summed widths. This is where one uses the light base with **all** of its short witnesses, rather than a tree just spanning the initial contacts.

The same last arithmetic makes \(e_0=0,T_1=0\). With no cut, the trimmed material discards no physical block and only the original markers are needed. Any old B link gives the final two-mark contradiction. At a stopping pair the short exterior interval construction in its own chamber is unchanged. No old B link need be included in that final return. Its new distance is at least \(G/(2A)\), so is a fixed fraction of W.

## Sharper location of the alternative

If no such conclusion is available, in every projected block there are two simple circuits \(D,C\) sharing **an edge**, with
\[
                         w(D)\le20A j(C).
\]
Indeed take D minimizing width and a circuit maximizing j in the block. If they do not share an edge, join two sites of the latter by a path internally off it through at least one D edge. With two common sites use a D arc, with one use connectivity after deleting the common site, and with none use two disjoint connections in the block. Closing this path by either arc of the maximum circuit gives two circuits both sharing a D edge. Together their shortest turn costs are at least that maximum, by the triangle inequality at the two joins. Use the larger one as C. Loops and digons are included. This observation does not force D itself to have high turn cost.


## Collective slot returns

The written version sharpens the preceding conservative choice. It uses \(G=W-2h\), \(W>(2A+2)h\), \(L=2h\) and \(D_0\ge2h\). The base diameter is safely at most \(2L<K\). This choice works. Even when there is no hidden region on any base, the initiating projected block is still present. On a nontrivial restricted cut the two base contacts are original anchors outside that shore.

The wide-return enhancement is sound. At the second level the only possible older-base site in the parent center is the mandatory tested contact, so the portion outside the current base misses the entire newer center. The final two base flanks can be shortened at first hits on B when it contains two current contacts. Their disjointness ensures distinct hits, and no shortened portion contains a variable chain. Thus the entire initiating-circuit width remains present. No need to charge another encounter with the same physical light component arises.

Using the sharpened constant, in the absence of the asserted alternative each projected block has a minimum-width circuit D and another cycle C sharing an edge with D such that \(w(D)\le(4A+4)j(C)\), by the ear comparison just given.


## Every slot return

The sharper formula for the upper endpoint when w is the largest qualifying width also passes. A remapped chain C has all its internal stars in the original body by the formal boundary rule. A through path of it cannot encounter a skeleton anchor other than the ends. If the two ends are both anchors, simplicity of the original opening implies that different passages lie on the same original slot. If either end is inside a slot it already determines that slot.

When the chain spans more than one block there, its intersection with each nonbridge block traversed is whole. At an end block where the proposed chain end is internal, all vertices of that block other than that end are reachable from the onward attachment without passing either chain end. This uses 2-connectivity and the fact that the other chain end is beyond the block. Privacy forces all incident edges there, including the opposite original block port and its onward interface. Thus the end cannot stop internally. When both ends are in a single child, a further descent is licensed by protecting a child terminal outside C. Neither child terminal could be strictly internal to C by its degree. If both are C's boundaries, rigidity of the opening gives a connected interior after their deletion, so C is the whole child. This uses the absence of a parallel root and thus also of a direct terminal edge.

Extending a consecutive segment to its whole slot must use the pretruncation through intervals of its children. At least three per ordinary child minus at most one more unit than the child count pays positive excess, at no smaller lower price. Thus the chosen width of the segment is at most the maximum qualifying slot width across the derivation. With at most two initiating intervals and at most \(2R+1\) variable terms per retained flank level, their actual chosen upper endpoint bound follows. It need not bound any path price above the retained interval.
