# Three-port triangles together with direct and suspended links

29 December 2026 UTC. Computer-assisted finite proof. We use the local calculations and path argument of [mixed links](mixed_links.md), extending them to genuine three-terminal triangles.

**Theorem.** In a simple graph take a nonempty finite family of disjoint pentagons. Partition their sockets into pairs and triples. Each pair has a direct edge outside the pentagons or private paths of both lengths three and four. Each triple has three seams to the distinct vertices of a private triangle. Internal supports of different parts avoid one another and all pentagons. The alternatives at a single pair may overlap. Then there is a simple cycle of length \(4,8,16,\ldots\).

**Application.** In a simple cubic graph with a triangle and pentagon factor containing a pentagon, suppose no triangle has exactly one seam to pentagons. Triangles with two such seams furnish the suspended pairs, those with three furnish the triples, and unrelated seams between triangles can be ignored. The theorem applies. It includes the [triangle-independent result](mixed_factor.md) in the cubic case and also allows arbitrary direct pentagon links. We make no assumption that a minimum obstruction has this factor.

Suppose no dyadic occurs. We write P for an ordinary pentagon, T for the price increment \(\{2,3\}\), and call a triple a triangle. Every path used below is simple. Retain the notation A, D, F, G and the four group types L, B, C, E from the paired proof.

## 1. Assigning and grouping the triangles

Use a triangle on any two of its seams as a suspended link, temporarily leaving its third seam aside. Call this assigning the triangle. Different triangles assigned this way supply independent links.

* First assign any triangle meeting the same pentagon twice to that repeated pair. Three contacts on one pentagon would give four using adjacent sockets.
* While possible, assign a triangle to a pair of different pentagons already joined by a direct or suspended link, including one from an earlier assignment. Also assign two unassigned triangles simultaneously whenever they see a common pair of different pentagons, assigning both to that pair. Stop when neither operation is possible.

Apply the bundle construction of Sections 1 and 2 of the paired proof to the resulting partial pairing. The tests there use only actual links present. Unused sockets do not affect them. We get ordinary and grouped sites. Every assigned triangle belongs to a loop or bundle internal to a group. We now restore its third seam, making its spare triangle vertex an **exposed socket** z of that group. Every original pentagon socket is called thin. An exposed socket always meets a thin one.

An exposed seam cannot return to its own group. For a triangle assigned to a repeated pair this could only happen in a looped B, joining z to the other pentagon. The three free sockets of that other pentagon each give an internal dyadic with this seam, checked below. For a triangle assigned to distinct pentagons, the third is distinct as well, so all three would be in E. Reassign this triangle to the two leaves. On each bundle of E at least one other suspension remains. This gives a triangle of three suspensions on the pentagons, forcing 16.

Retain each unassigned triangle as a separate site. It has three **distinct** neighboring ordinary or grouped sites. Indeed the pentagons are distinct, already linked pairs are excluded by the assignment rule, and a triangle linking the two leaves of E gives the preceding 16 construction. No two unassigned triangles use a common pair of original pentagons.

Let J be the resulting loopless multigraph of ordinary sites, grouped sites and unassigned triangles, with actual external links and seams as edges. We always choose a simple circuit in J before compressing it for arithmetic. On each visited triangle between its specified seams we can use either arc, supplying a suspension. No triangle is required twice, including one allocated inside a group.

## 2. Prices and finite checks

Count h ordinary or grouped sites on the circuit. Each intervening unassigned triangle contributes a suspension when suppressed. Count these, the actual external suspensions, and all used exposed sockets in x. These charges are disjoint, one at most on each connection after suppressing unassigned triangles. Thus \(w=h-x\ge0\) counts ordinary unit connections between thin sockets, and \(h\ge2\) by the absence of loops and by the distinct neighbors of unassigned triangles. In the calculations below each grouped turn uses at least one thin socket.

For two thin sockets use the entire row of the paired proof. For a passage from z to a thin socket, suppose the assigned suspension joins a to b. Omit that suspension inside the group, take the union of passage rows from a or b to the specified thin socket, and call this the reduced row V. Add T as already charged in x. This works because from z to either chosen endpoint one may use the triangle and its seam at length two or three, with the rest of the passage avoiding that triangle. Each row still includes one unit for the external connection. No other site ever uses that triangle.

At L with a triangle assigned to the loop \(0,2\), the reduced rows from z to \(1,3,4\) are respectively
\[
               H=A,\qquad J_0=\{2,3,4,5\},\qquad J_0 .
\]
Thus \(J_0\) gives both A and D. Use H and \(J_0\) as A unless specified otherwise. For the other groups call an exposed turn strong when its reduced row has excess at least four, or excess three with even minimum. Keep the old rule on two thin sockets. In particular F is strong. Every thin entrance has at least two **thin** strong exits as before. In B, C, E every exposed entrance also has at least two thin strong exits.

The [additional check](check_three_port_links.py) imports [the paired checker](check_mixed_links.py). For each surviving pattern mark each suspension in turn, recalculate the reduced rows as above, and count strong exits. Marking one suspension suffices since every other exposed triangle can act just as a suspension for this passage. This verifies the looped-B calculation by adding T to each reduced row toward its other pentagon. The additional rows number 77 strong and five others. Among the five, two are H and \(J_0\) and the other three occur only at B. All rows have successive gaps at most seven and excess at least \(-2\).

Use **permitted** for A, H, \(J_0\) and the strong rows. All circuit tests of Section 3 of the paired proof apply with these conventions.

* Count H and \(J_0\) as A in those tests, retaining the suspension in x. In particular a reference to a grouped row in test 2 means a grouped row other than H and \(J_0\). In test 3 a remaining A may include H or \(J_0\). The three-site exception still requires two thin sockets on the same original pentagon of C and \(x\le1\).
* In a digon in the **compressed** count \(h=2\), use actual \(J_0\) where available. With a strong turn, all possible misses require that turn between two thin sockets on the same original pentagon. The opposite site cannot be ordinary. This would give two connections between the same two original pentagons, either both already forming a bundle or involving an unassigned triangle, contrary to the assignment rule. The remaining possibilities are

| Strong site and turn | Opposite turn | x |
|---|---|---:|
| C, same pentagon | B, weak crossing \([6,11]\) | 0 |
| L, G | L, H | 1 |
| C, same pentagon | L, H or \(J_0\) | 2 |

For the finite verification take the same prefixes as in the paired proof, remembering that each exposed row charges one obligatory T. All other charges can be distributed over the remaining rows, including when a required number of direct links is specified. For long sums use the interval argument there with the same excess and parity bounds. The four finite searches again empty at sizes \(10,10,4,6\). The [receipt](check_three_port_links.txt) records their sizes and the short exceptions.

## 3. Path and suffix rules

Take a longest oriented simple path of J, minimizing the number of D turns among ties. Use the following rules.

* At every grouped site the outgoing socket, if used, is thin, including at the start. Every internal group turn is strong, H or \(J_0\).
* No restriction is needed at an unassigned triangle. At an ordinary pentagon A is allowed. A D requires seven immediately preceding direct edges between ordinary pentagons, and at least seven such edges between consecutive D turns.

There is a positive-length path. Any permitted extension respecting the thin exit rule closes to a pivot by maximality. With terminal v and pivot i we refer to the suffix circuit, and to forward and backward turns at a pivot, just as in the paired proof. The pivot has a thin outgoing socket if grouped, so all suffix prices above apply. Any middle circuit between two pivots used below has at least one thin socket in every grouped turn as well. In particular its earlier pivot keeps the forward turn.

Let r count old D turns strictly inside a suffix with permitted terminal, allowing an unassigned triangle at either end. As in Section 4 of the paired proof \(r\ge2\) gives an interval hit. For \(r=1\) we have at least one direct link and a grouped pivot other than H or \(J_0\) gives test 2. A strong turn then requires a D pivot and one of the two test 3 exceptions. For example, if the pivot is an unassigned triangle it contributes no D, and a strong turn and one D hit by test 1, including the digon exclusions. With no strong turn, the same seven-link argument rules out any grouped pivot other than H or \(J_0\), and a **mixed** suffix with \(r=1\) hits by the one- or two-D test.

**Eliminating terminals with strong exits.** Suppose the terminal is grouped, except for L entered through z. Take two thin strong exits.

A miss at \(h=2\) requires the opposite turn to be at the **pivot itself**. Indeed an internal weak B is forbidden. An internal H or \(J_0\) at the only other counted site would require entrance through z from a preceding counted site. A pivot at an unassigned triangle cannot supply this entrance, since that triangle meets only thin sockets.

If one exit gives such a digon, both cannot. They would use the same original pentagon at v and the same preceding counted site. At B the two closures would both go to the opposite original pentagon from its outgoing socket, making a bundle with v. At L both would need its one exposed socket. Consider any longer suffix by the other exit.

* For opposite B the interior B turn is now strong. Two strong turns exclude every miss.
* For opposite L and terminal C, the old turn at that L is strong since its z was reserved for the digon closure. Again there are two strong turns.
* For opposite L and terminal G, the connection into v is direct. The other strong exit is F. Its only possible exception would require one old D with the sole direct connection going into that D, impossible.

Without digons both exits would need test 3 exceptions. The three-site one needs terminal C, since the two other turns are D. Both closures would have to join the same original pentagon to the same ordinary pivot. For the other exception the terminal is L, the only strong turn F. Again both closures would go to the same ordinary pivot, immediately preceding the last old D since \(w=1\). These double connections would already be bundles. Thus v is ordinary, an unassigned triangle, or L entered through z.

## 4. Two closing links

At an ordinary v take the two A exits. At a triangle take its two unused seams. At L entered through z take the two \(J_0\) exits. Both may be treated as A, with D additionally available. Keep the H exit in reserve.

A triangle terminal has three distinct neighbors among counted sites. For the other two terminals the chosen pivots must also be distinct, as follows.

A common pivot cannot be ordinary or an unassigned triangle, by grouping and the distinct neighbor condition. For a grouped pivot we have \(r=0\) by Section 3, since an H or \(J_0\) pivot adds a suspension. Any interior strong turn forces a hit, even at \(h=2\) since both ends are counted and no other counted site would then be internal. Weak B is excluded by test 2, with all other turns treated as A. A strong forward pivot would hit except possibly with the terminal \(J_0\) against C on a two-site suffix.

If the pivot is L, at least one closure reaches a thin socket there, giving a strong turn. For the other groups a closure to z gives either a strong turn with an exposed socket or a weak B, both excluded. The two closures must then reach different original pentagons. At B one gives a same-pentagon strong turn. At C or E they cannot reach adjacent bundle members. Use either of two suspensions joining those members with the two closures, giving an original triangle of pentagons. Avoiding a hit requires both closures direct and every turn diagonal on both triangles. Thus the two suspensions use adjacent sockets at both ends, impossible. This argument uses only the pentagon of v so holds also at L. For E only the two leaves remain possible and at least one strong forward turn follows, whether the pivot's outgoing socket is at a leaf or at the center. This proves distinctness.

Write \(i<p\) for the pivots. Both suffixes have at least two counted sites. If v is an unassigned triangle, the longer has at least three. For an ordinary terminal a forward strong turn in a two-site suffix is impossible.

In fact neither of the two suffixes can have a missed strong digon.

* At a triangle terminal it could only be the shorter suffix, with x at least one for the terminal triangle itself. The only possibility is C followed by L entered through z, with C the pivot, since the triangle closure meets a thin socket at that pivot and its outgoing socket is thin. But then the longer suffix has an interior strong C and an interior L with row H or \(J_0\), precluding both test 3 exceptions.
* At L entered through z, such a digon needs the preceding counted site C, with a single seam from C to z. A suffix with at least three counted sites would contain that strong C internally, impossible since test 3 with an A terminal cannot have an internal strong C. So both suffixes have two counted sites. The distinct pivots must be C and an unassigned triangle immediately preceding it. Via that triangle we have a suspension from the pentagon of v to a pentagon of C. The other closure cannot use an exposed socket at C, since this gives a strong exposed turn and hits. A thin closure to the same pentagon of C contradicts the assignment rule. A thin closure to the other gives a triangle of original pentagons with at least two suspensions, using a bundle link inside C.

## 5. The one-old-D case with a strong turn

Suppose the longer suffix contains an old D strictly inside, at s, and has a strong turn. The three-site test 3 exception could only occur with an unassigned triangle terminal, as otherwise the terminal itself uses A. There would be a D pivot i, another D at s, and a strong C. There is just the one suspension, at the terminal triangle, and the old D immediately follows i by its predecessor rule. The last neighbor of the terminal is C, so the other pivot p must be s. The shorter suffix would have a strong digon, already excluded.

Hence the only strong turn is F, the forward turn at i is D, and the sole direct connection goes from \(i=s-1\) to s. Denote the counted suffix sizes by \(h_i,h_p\). Then \(h_i\) is a power of two. Every other compressed connection of that suffix is suspended.

The later pivot p must come after F. Before F, the shorter suffix would have that strong turn and no old D. At F itself the forward turn could be F or G, likewise impossible, or could use an exposed socket for the closure. In this last case all connections are suspended and all reduced turns A, a hit.

The later pivot is ordinary. Indeed an internal grouped site after F would be L entered through its exposed socket. It cannot close through that occupied socket and thus gives strong F or G at the pivot. An unassigned triangle pivot would give only A turns and all connections suspended. Thus p is ordinary with a D forward turn, all shorter connections suspended and \(h_p\) a power of two. To justify this last step, a direct closing link would give a mixed suffix with \(x=h_p-1\), always hitting if \(h_p\ge3\). At \(h_p=2\), an ordinary terminal and ordinary pivot cannot make a two-site suffix by grouping and assignment. A triangle terminal already supplies a suspended closing connection. At L entered through z one can choose D at the terminal to force a hit in the mixed case.

Take the middle circuit via both closures. It has \(w=1\). In each case its sum is a full interval by the D turns and F.

* At a triangle terminal, its counted size is \(h'=h_i-h_p+1\) since the terminal itself has no counted site. This is odd and at least three. The D count q is two or three, including i and s, and there is one F. The minimum \(4h'-1+q\) is five or six modulo eight and the excess is \(2-3q\). The interval hits.
* At an ordinary terminal, \(h'=h_i-h_p+2\ge6\) is two modulo four since \(h_p\ge4\). Now q is three or four including the terminal D. The minimum \(4h'-1+q\) is 10 or 11 modulo 16 and the excess is \(2-3q\ge-10\). This also hits.
* At L entered through z, the two closures use G at the terminal. If \(h_p\ge4\), again \(h'=h_i-h_p+2\ge6\) is two modulo four. For \(q=2,3\), the minimum \(4h'-1+q\) is nine or ten modulo 16 and excess \(4-3q\) suffices.

For the last case at \(h_p=2\), p immediately precedes the exposed terminal. Use the reserved H exit. It cannot return to i or p as this would create a bundle between the pentagon of L and an ordinary pivot. An earlier pivot than i would see the same last old D and F, requiring the very same \(i=s-1\). A pivot strictly between i and F would have F internally and no old D, impossible. A pivot at F itself would give either a strong turn, or an exposed closure with only A and all suspensions, also impossible. In these latter cases the intervening ordinary p makes the suffix size at least three.

Consequently the H pivot lies strictly between F and p. Even an unassigned triangle directly before p would close with two suspended connections and only A, a hit. All other choices give at least three counted sites. As above, a grouped pivot must have a strong forward turn, an unassigned triangle pivot would have all A with all suspensions, and a direct closure would give a hit. This gives another ordinary D pivot with an all-suspended suffix of size \(h_*\ge4\) a power of two. Use it with i on the middle circuit. The H and \(J_0\) closures together use F, so now there are two F, \(q=2,3\), \(w=1\) and \(h'=h_i-h_*+2\ge6\) two modulo four. The minimum \(4h'+q\) is 10 or 11 modulo 16 and the excess is \(3-3q\), a hit.

This disposes of all cases with an old D and a strong turn. An old D and no strong turn force an ordinary terminal and the entire longer suffix ordinary and direct. Indeed a suspension would give the mixed one- or two-D hit, a weak grouped pivot other than H or \(J_0\) would give test 2, and H and \(J_0\) entail a suspension. The rotation and overlapping-range calculation of [Section 5](mixed_links.md#5-excluding-an-old-d-in-the-longer-suffix) now apply verbatim. Every site of this longer suffix is an ordinary pentagon, so the p closure is still just a direct or suspended pair. The rotation preserves the thin exit rule. Hence there is no old D strictly inside the longer suffix.

## 6. The case without an old D

Both suffixes have no strong turn, by test 1 and the digon exclusions. No weak B pivot is possible by test 2. Any internal grouped site in the longer suffix is therefore L entered through z. Such a site cannot be p, since its z is occupied by the old incoming edge and its forward turn would be strong. If i has a weak C or E turn, expand its row arithmetically as in the paired proof. Use this same expansion on the middle circuit. Write \(h_i,x_i\) and \(h_p,x_p\) for the counts after expansion, if any. The longer suffix has only A turns except possibly one D at i or in its expansion. At a terminal L the additional D alternative in \(J_0\) remains available.

**At least two suspensions on the longer suffix.** A miss requires \(x_i=h_i\), a D in the forward row at i or in its expansion, and \(h_i\) a power of two. If p is an unassigned triangle, the shorter suffix still has all connections suspended with only A, a hit. Thus p is ordinary. As in Section 5, the shorter suffix must also be entirely suspended with a forward D and \(h_p\) a power of two. We have \(h_i>h_p\ge2\).

* At a triangle terminal the middle circuit is all suspended of size \(h_i-h_p+1\), odd and at least three. With one or two D turns this hits.
* At an ordinary terminal \(h_p\ge4\), so the all-suspended middle circuit of size \(h_i-h_p+2\) is two modulo four and at least six. It hits with two or three D turns.
* At L entered through z the all-suspended middle circuit has size \(h'=h_i-h_p+2\), a G terminal and \(q=1,2\) D turns. The minimum is \(4h'+q\), the sum full and the excess \(2-3q\). At \(q=2\) the minimum is even, so even excess \(-4\) suffices.

**Exactly one suspension on the longer suffix.** Then its turns are all A. An L terminal can switch to D to force the mixed hit. At a triangle terminal the only suspension is the terminal triangle itself. Every counted site on the longer suffix is an ordinary pentagon and all links along their segment direct. The shorter suffix also needs a good forward pivot to avoid a mixed hit. Its old good turn makes its backward turn D. The middle circuit has one suspension and one D, a hit.

At an ordinary terminal, if p is an unassigned triangle, the middle circuit retains this one suspension and uses D at v, so it hits. Otherwise p is ordinary, \(h_p\ge3\), and the same split as in the paired proof works. A suspension in the expansion, at the i closure or along the segment from i to p leaves one or two suspensions in the middle circuit with at least one direct link and one or two D turns. Indeed this middle circuit has at least three counted sites. If it had only p and v, then i would be an unassigned triangle immediately preceding p, seeing p and v despite their direct or suspended closing link. If the suspension is after p, its shorter suffix forces a direct closure with an A forward turn at p. Thus the backward turn at p is D and the wholly direct middle circuit has two D turns.

We conclude that the longer suffix is wholly ordinary and direct. The last inequality and the diagonal argument in [Sections 6 and 7](mixed_links.md#6-forcing-a-direct-tail) now finish the proof, with the following details on possible earlier D-exit pivots. The first two closures give at least seven successive direct edges between ordinary pentagons after the last old D. A D exit at v is legal and reaches a pivot. An old D inside its suffix gives the same full-interval hit as in Section 7. With no old D, a pivot before i has the final seven direct edges. A grouped pivot other than H or \(J_0\) is excluded by test 2. If a strong turn occurs, tests 1 and 3 apply. An H or \(J_0\) pivot, or an unassigned triangle pivot, entails a suspension and gives the mixed hit with the terminal D. A pivot at or after i uses only ordinary pentagons. Thus both D-exit suffixes must be wholly ordinary and direct with good forward turns. All four pivots are distinct ordinary pentagons, exactly the hypotheses of the last diagonal contradiction there.

## Scope

This proof uses integer-set checks, without proof-assistant verification. A triangle that sends just one seam to the chosen pentagons does not in general give either a triple or one end of an independent suspended pair of prices three and four. The result leaves this case and the lack of a suitable factor open.
