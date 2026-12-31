# Linear counts with a shared terminal arm at each outside hub

31 December 2026 UTC. This is a grouped version of [dense weighted rails](dense_weighted_rails.md) on an arbitrary path, using its existing induction. It does not require the reference path to be longest. The change is to the geometry of a tie, where literal traversal of two indicated links via their common last arm would not be simple.

## 1. Geometry

On a unit path P take disjoint groups of distinct designated P sites; in each group distinguish one site y as anchor and denote its other sites by x. Thus the anchor sites, all the other sites, and the sites used by different groups are distinct. Each group has a hub off P, a physical arm from the hub to y, and one physical arm from every x to the hub. Arm supports meet only at their hub in a group and otherwise avoid P except at their prescribed contacts. Different groups have disjoint supports. At each arm allow independent choices of path lengths at its endpoints.

For a record i use \(x_i\) and its anchor \(y_i\), and write
\[
              R_i=L_i+B_{y_i},\qquad p_i=\max R_i
\]
for the combined menu through its hub. The two summands are the arm menu at \(x_i\) and the anchor arm menu respectively. Suppose \(R_i\) contains a unit change and \(|R_i|\ge c p_i\) for a fixed \(c>0\). As in the dense theorem take weights \(w_i\ge1\), \(p_i\ge c w_i\), paid by intervals of length at least \(c w_i\) containing the \(x_i\), pairwise disjoint in their interiors. A unit weight is allowed.

Then the number of ordinary P-end prices minus one is \(\Omega_c(\sum_i w_i)\). In counting them one need only allow each used hub to connect
* an x to its y, or
* two of its x sites, without visiting y.

Both arms are taken once, with no restriction on their internal order or price. In particular there is no cycle-length test involving two visits to the same hub.

## 2. Two rails

First separate the x sites onto X and the y sites onto Y as in [the weighted proof](dense_weighted_rails.md#1-data). Keep the anchor arm for each y throughout restrictions to subfamilies using this anchor. We check each place the supports are needed in the induction of §§2–4 there. Use the same fixed-\(\rho\) induction on the number of records and the interval charge by centers.

The inversion test of §2 is at **different** Y sites. The partners used by induction all have Y before the pivot in the local orientation, so no use of its hub is needed. Blocks with a shared Y endpoint are already separated by keeping alternating positive-span blocks. A block that is allowed to use a direct two-x turn at some y is still assigned its full Y range, including y, for this separation. Thus any jointly used blocks have different hub sets.

In §3, consider the local U,V difference in the notation there: the pivot f is first on X and last on Y, the X range length is r, and record e is at X coordinate i and Y coordinate j. Fix an available maximum \(p_f\) at the pivot. When the Y contacts differ, the old comparison is unchanged. When f and e share their Y contact y, let the pivot x arm and the anchor have maxima \(l_f,b_y\), so \(p_f=l_f+b_y\). In U use the direct path through that single hub between the two x sites, taking the first x arm at maximum and any fixed length \(l_e\) on the other, followed by the X suffix of length \(r-i\). In V take the X prefix i, then e and the shared anchor to y. The signed difference set contains
\[
                      l_f+r-2i+l_e-R_e .
\]
These are \(\Omega_c(p_e)\) distinct prices within \(3p_e\) of \(p_f+r-2i\), since \(b_y\le p_e\). The same centers and the interval charge from §3 therefore work, allowing the harmless constant three. The straight-X and pivot-only options used to pay pivot weight are unchanged. Rank blocks there have strictly separated Y locations, including under ties, and the skipped pivots and guards have their own Y ranges. Consequently neither of the two physical path families needs a repeated hub.

In §4 the payment at one fixed Y uses one record at a time. The four ordered groups use disjoint Y ranges. The strict-drop calculation in the last case uses two different y sites, so also remains unchanged. This proves the same bound for the two prescribed ends on X,Y. There is no requirement that an anchor terminal itself be visited when a same-hub turn joins two X sites.

## 3. One path and a lower price threshold

Apply [§5 of the same proof](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path). At each cut use §2 on the records straddling the cut, separating orientations. Their two-rail prices are genuine P-end prices. For the diameter test, disjoint closed spans of records cannot use the same y, so the substitutions of one x-to-y path per selected span are private. A nonempty subsystem still has difference gcd one. After deleting all crossing records in a median split **every remaining record at one hub is on the same side**, since its y is fixed. Thus the two recursive systems remain independently usable, including direct two-x turns. The ordinary count follows by the cited induction.

In the [sparse-prefix setting](prefix_ear_transfer.md#2-a-sparse-initial-parity), assume in addition that **every pair of different arms at a common hub** gives a combined menu of maximum at most \(H/16\), containing a unit change and at least c times its own maximum in each parity. Then the total number of nonanchor x sites is \(o(m)\). Indeed on any traversal each use of a hub is just one link from §1 of the prefix transfer. A hub is never visited twice. Taking an extremal subword preserves this property, and all the prices at the used pairs are independent. The same transfer gives \(o(m)\) prices in the whole traversal system, so §1 gives the conclusion. In particular a collection with only repeated labels and no singleton label has just \(o(m)\) starts, since at least half the starts are nonanchors.

The requirement on **every** pair in this last assertion can be weakened to the particular direct turns and anchor turns needed. The full assertion about actual prices was used to transfer the upper bound, as distinct from the signed calculations in the lower bound. No simultaneous use of two arms that meet earlier than the designated hub is justified.
