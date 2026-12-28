# A one- or two-step change on a fixed minimum matching

The [new pairing proof](every_feasible_steps.md) removes the minimization across different pairings. This intermediate result strengthens [the fixed matching theorem](minimum_matching.md). Use exactly its four-pole assumptions. K is finite, simple and 2-connected, has four bivalent ports, is cubic elsewhere, has no square or octagon, and every nonempty set avoiding the ports has at least three edges leaving. A linkage consists of two vertex-disjoint simple paths meeting all four ports at their ends. Its price is their total length.

**Theorem.** Given any split of the four ports into two left and two right, take a minimum-price linkage across that split, allowing either matching in the minimization. Its actual matching has two linkages of prices differing by one or two. The two prices need not include the minimum. Consequently **at least two of all three fixed matchings** have a step of one or two. This follows by testing each two choices as the two allowed matchings of their common split. Both matchings in any proposed exceptional pair cannot fail, since at least one is feasible by Menger's theorem.

The proof uses [the movable bivalent step](movable_step.md) and [the two-spare theorem](fixed_two_spare_step.md). In particular the assertion needs neither a circumference hypothesis nor a minimum order comparison. It gives a stronger supply than just a small difference gcd. All the steps below have hand proofs. The numerical controls do not supply an omitted case.

## A pair among the nonblank bivalents

Let X be a finite simple 2-connected subcubic graph without squares. Mark at least two of its bivalents, calling the remaining bivalents blank. Suppose every two blanks have graph distance at least three in X. Then there are two marked sites joined by simple paths differing in length by one or two.

If X contains a triangle then any two marked sites work. When they are both in the triangle use its arcs. When one is there it has degree two, so a path starting at it uses a triangle edge. If both are outside, take a path between them through a triangle vertex by 2-connectivity. Every such vertex has at most one edge out, forcing use of a triangle edge. The visit to the triangle is contiguous in all cases, since two separate visits with both ends outside would require four edges leaving it, and an endpoint in the triangle already occupies two triangle sites on its exit. Replace the triangle passage by its other arc.

For a cycle of length n, put \(h=(n-1)/2\) when odd and \(h=n/2-1\) when even. The two positions at separation h from any given site have distance one or two from each other. Thus on a cycle X at least one of these positions from a marked site is marked as well. Its two arcs give the step.

Otherwise suppose the claim fails. Suppress the bivalents into strands and designate the strand of a marked site s as virtual, as in [the piece reduction](movable_step.md#the-piece-containing-the-switch). Call the unsuppressed vertices original. On an expanded simple rim avoiding s suppose each original position is accessible by its own path from s meeting the rim only there. Then the rim has **no marked site**. Indeed, from such a site one of its two positions at separation h is not blank. If marked, the two arcs themselves give a step. If original, use the corresponding path from s and then the two arcs to the mark. Each route is simple.

If two nonvirtual strands are parallel, take their rim. Its two original ends are privately accessible from s by connectivity after removing the opposite end. Thus all their subdivision sites are blank. Both strands have length at most two, impossible by simplicity and triangle and square exclusion. So the remaining steps of the cited piece reduction apply. It yields a simple 3-connected graph R with a virtual edge uv, whose expanded nonvirtual graph H avoids s and is accessible from outside only at u,v. Every original site on an expanded peripheral cycle avoiding at least one of the poles is privately accessible from s by the connected-complement argument in [the peripheral step](movable_step.md#peripheral-cycles-force-uniform-strand-lengths). Every nonvirtual edge lies on such a cycle, since it misses at least one pole and the graph after deleting that pole is 2-connected. Therefore every subdivision site in H is blank.

A second marked site t is now outside H too. Take disjoint links from s,t to u,v, which must meet H first at their respective ends. Choose a peripheral cycle through u avoiding v and expand it. At least one near-antipodal position from u is original by blank separation. It has a private path to v off the rim in H by inducedness and the connected complement. Thus the two arcs, followed by that path and extended using the fixed disjoint links, give the required step. This proves the claim.

## Minimum rails and their cyclic attachments

Fix minimum rails P,Q as in [minimum matching](minimum_matching.md#minimum-rails) and suppose prices on their actual pairing never differ by one or two. If a same-rail ear has length h and spans gap x, then
\[
      1\le x\le h,\quad h+x\notin\{4,8\},\quad
      a=h-x\ge0 .
\]
Call a the gain of this replacement. **All** these gains, including zero, have pairwise differences either zero or at least three in absolute value. This uses the two replacements separately on the same original linkage, even if they overlap or concern different rails. For disjoint rungs of combined cost H and combined gap D we still have
\[
              H+D\notin\{4,8\},\qquad
              D\le H\ \text{when the orders are reversed}.
\]
The reversal only uses minimality over both matchings. No small-difference premise on the other matching has been imposed. As before there is no same-rail chord or off-rail vertex with two neighbors on one rail.

Take a component F off the rails and delete its bridges. Each nonsingleton block X so obtained is 2-connected by subcubicity and has at least three bivalents by the port-free cut hypothesis.

Suppose F has a bridge. Each side of each bridge sees both rails. Indeed it contains a leaf in the bridge decomposition. A singleton leaf sees both. In a nonsingleton leaf there are at least two bivalents with contacts directly to the rails. If all went to one rail, mark just those bivalents. There is only one blank, the bridge site. The preceding pair lemma would give a step between marked sites, hence two substitutions of the same rail interval with a step. Each foot is distinct since only one spare incidence is available at a rail site.

Now in any nonsingleton X of this F pick a bivalent u at a bridge. The movable bivalent step gives another bivalent v in X and two u,v paths with a step. Use a foot on a rail via v, then a different foot on the same rail via the branch at u. These approaches are disjoint since the branches of the bridge decomposition are separate. Appending them gives two substitutions of the same interval with a step. This excludes every cyclic component with bridges.

If F itself is 2-connected, its bivalents have direct contacts to one of the rails each. With at most four such sites the two-spare theorem applies at two on the same rail. Otherwise at least three sites contact the same rail P. If at most one contacts Q, marking the P sites gives the preceding pair lemma immediately. Thus suppose at least two sites contact Q.

We show the P sites in F are pairwise at distance at least three. Let v,w have indices i,j on P. For adjacent v,w the gap \(|i-j|\) is three by the gain test at \(h=3\). From a third P site of index k approach v in F avoiding w, using 2-connectivity. Compare the gains of returning immediately to P there or extending by vw and returning at j. Their signed difference is \(1+|k-i|-|k-j|\). The reversed comparison using w first gives \(1-|k-i|+|k-j|\). The absolute displacement of the two absolute gaps is one or three, so one comparison yields a step.

For v,u,w in order at distance two, the gap \(|i-j|\) is one by the test at \(h=4\). The middle site u cannot have a P contact, since its gap to both i and j would have to be three. In \(F-u\) the sites v,w are leaves and the third P site is still present. Approach either leaf while avoiding the other. Repeat the two comparisons, now with signed differences \(2\pm(|k-i|-|k-j|)\). One is one. This proves the separation. Mark the Q sites and leave all P sites blank. The pair lemma now gives a Q substitution with a step. Consequently every off-rail component is a nonsingleton tree.

## Tree verification without congruences

As in [the earlier tree calculation](minimum_matching.md#tree-calculation-with-no-modulus-on-reversed-pairings), put the two contacts of a leaf at zero on the rails. A degree-two vertex in its tree has one contact, and each other leaf also has a contact to each rail. At tree distance t the corresponding h is \(t+2\).

For \(h=3\) the only possible gap is 3. For \(h=4\) the only possible gap is 1, producing gain 3. Once gain 3 occurs, the possible gaps at \(h=5,6\) are respectively contained in \(\{2,5\},\{3,6\}\), since gains 1,2,4,5 cannot occur. Thus the first four positions after a leaf obey the same tests as in the earlier proof. More explicitly, a first contact P has absolute coordinate 3. At position 2 a contact must be on Q at absolute coordinate 1. At position 3 a P contact would have absolute coordinate 2 and make an octagon using the leaf rung and the rung between positions 2 and 3. A Q contact there must have coordinate negative twice the position-2 one. Position 4 permits neither a P gap from 3 of 2 or 5 nor a Q gap from the position-3 coordinate of 3, with the simultaneously required absolute value 3 or 6. Thus no four unary positions can follow a leaf, and a second leaf at positions 2 through 4 would be impossible as well.

If a fork exists choose two pendant branches of a final fork with \(r\ge s\) unary sites, \(0\le s\le r\le3\). The distance of their leaves is \(d=r+s+2\). At \(r\ge1\) orient P,Q simultaneously so the first P contact has coordinate 3. Let x,y be the far leaf contacts. The two gains on P are
\[
                 a=d+2-|x|,\qquad b=d+1-|x-3|.
\]
Their difference excludes \(x=1\) and every \(x>3\), while 0 and 3 are already occupied. Thus \(x=2\) giving \(a=b=d\), or \(x<0\) giving \(a=b+4\).

* At \(r\ge2\) gain 3 is present. Reflect just the Q coordinates for these same-rail tests to put the contact at position 2 at 1. The gains \(c=d+2-|y|\) and \(e=d-|y-1|\) exclude \(y>1\), so \(y<0\) and \(c=e+3\).
* For \(r=3\) the contact at position 3 is at \(-2\) on Q. Comparing its gain \(d-1-|y+2|\) with c excludes \(y\le-3\) and \(-2\) is occupied. Hence \(y=-1\), giving \(e=d-2\). Since \(5\le d\le8\), comparison with gain 3 leaves \(d=5,8\). At 5 the leaf contacts on Q give an octagon. At 8 we have \(e=6,c=9\). The value \(x=2\) gives \(a=8\). For \(x<0\), \(0\le b\le5\) gives b equal to 0 or 3, so a equals 4 or 7. All these cases have a forbidden difference.
* For \(r=2\) we have \(4\le d\le6\). At \(x=2\) comparison of a with 3 requires \(d=6\). At \(x<0\) we have \(b\le d-3\le3\), with b zero excluded by \(a=4\). Thus \(b=3,d=6,x=-1\). In either case \(s=2\). As \(e=5-|y|\in[0,4]\), it equals 0 or 3, so \(y=-5\) or \(-2\). With \(x=-1\) we must have \(y=-5\), since otherwise \(a=7\) and \(c=6\).

  Repeat the x calculation from the far leaf, on whichever rail its first contact uses. The normalized coordinate of the opposite leaf must again be 2 or \(-1\). If this rail is P and \(x=2\), the new contact is at \(-1\), at gap 4 from 3 when h is 6, giving gain 2. For P with \(x=-1\) the new contact is at \(-4\), gap 7 when h is 6. If this rail is Q then \(y=-2\) is necessary and the new contact is at 1, occupied already.
* At \(r=s=1\), \(d=4\), a gap of 2 at the leaves on P gives an octagon. The only other possible x is \(-1\), giving \(b=1\). For \(r=1,s=0\), a negative x must equal \(-1\), making an octagon with the contact at 3. Thus \(x=2\), producing gain 3 and \(|y|\in\{2,5\}\). At 2 the two leaf rungs give an octagon. In the original joint orientation \(y=-5\) would be a reversal with \(D=7,H=4\). For \(y=5\) the rung from P position 3 to Q position zero via the first leaf and the far leaf rung are disjoint and reversed, with \(D=6,H=5\).
* At \(r=s=0\) the two leaves have gap 1 on P. From a leaf in the third branch the two tree distances are equal, whereas the two absolute P gaps differ by one. This is a step.

Hence there are no forks and every off-rail component consists of a single edge. The [two-leaf exchange](minimum_matching.md#moving-a-two-leaf-component) applies verbatim. Its only local gap input is that \(h=3\) forces gap 3 in each minimum linkage with the original pairing. Each one-rail exchange preserves precisely that pairing and its minimizing price. The contradiction proves the theorem.

## Independent arithmetic progression on an actual cycle

Use [the fixed shore transfer](fixed_shore_transfer.md) and install one of these fixed pairings at each double visit. Namely, choose a minimum linkage across the split given by the then current exterior pairing, changing one shore at a time. This never splits the circuit. At each single visit the fixed two-spare theorem provides a step of one or two. Once all pairings are installed, fix two actual realizations witnessing these steps on every shore. No reinstallations are needed. If there are j steps of one and k of two, and L is the physical cost using the lower realization at every shore plus the retained exterior edges, the realized set contains
\[
                 L+\{0,\ldots,j\}+2\{0,\ldots,k\}.
\]
For \(j>0\) this is the whole interval \([L,L+j+2k]\), and otherwise an entire progression of step two. For even L, or for \(j>0\), this gives an exact hit whenever the corresponding interval contains a dyadic. A wholly odd progression alone does not. No order cap on a shore is needed for this conclusion.

Each visited shore uses at least one edge of internal passage and one cut edge on average. More precisely the number of cut incidences is at least twice the number of visited shores and a cut edge is counted at most twice. Thus \(L\ge2(j+k)\), and the independently realized costs include at least \(j+k+1\) distinct lengths in \([L,2L]\), hence at least \(j+k\) different odd parts.

In the setting of [Vivian 316](https://github.com/EvanDashRust/Conjecture-Killers/blob/8183e79/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-316.md), the safe splitting may instead be chosen with this stronger condition on the stored pairing, since at least two pairings are still available. That argument singled out the central edge to ensure a single visit. The current theorem permits an arbitrary double visit as well, or directly marks one vertex per shore in the original cubic graph. For a 3-connected cubic bank of m eligible disjoint shores with \(m\ge2\), [Liu, Yu and Zhang, Theorem 1.1(a)](https://arxiv.org/html/1708.08865) then yields at least \(\lceil m^{4/5}\rceil\) independent steps as above. Anchor visits certify the initial traversal pattern, not a requirement that the changed paths keep their anchors.

See [the independent checks](check_minimum_steps.py) and [receipt](check_minimum_steps.txt). The bipartite control in [the earlier checks](check_minimum_matching.py) precludes universally replacing the step by one.
