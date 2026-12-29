# Two missing pentagon sockets with arbitrary pairs and triples

29 December 2026 UTC. Computer-assisted finite extension of [three-port links](three_port_links.md) and [mixed links](mixed_links.md). The method for keeping defective sites away from the endpoint comes from [mixed factor holes](mixed_factor_holes.md).

**Theorem.** In a simple graph take a nonempty finite collection of disjoint pentagons. Partition all but at most two of their sockets into pairs and triples. A pair supplies a direct edge outside the pentagons or both paths of lengths three and four. A triple supplies three seams to distinct vertices of a triangle. The interiors for different parts avoid each other and all pentagons. The two alternatives of a pair may overlap. Then there is a simple dyadic cycle.

**Consequence.** A cubic graph with a triangle and pentagon factor containing pentagons has a dyadic if at most two triangles have exactly one seam to pentagons. More generally, in a dyadic-free graph any nonempty subfamily of the designated pentagons must have at least three sockets not paired directly to this subfamily or attached to a triangle with at least two seams into the subfamily. Indeed a triangle with exactly two seams into it supplies a suspended pair. The test allows the other triangle seams to go anywhere.

Assume the theorem fails and minimize the number of pentagons. Apply the grouping and assignment of the three-port proof to the available links. Nothing uses a missing socket for an internal assignment. Each missing socket is now a thin hole. Sites containing holes are defective. Every counted site had at least three thin sockets before recording the holes. In particular at least one live thin socket remains at every such site. The graph of sites has no loop, and we may use any component in case of disconnection.

## 1. A reversible version of the endpoint argument

Use either the forward or the reversible rule for old D turns in [the earlier hole proof](mixed_factor_holes.md#one-constrained-endpoint). Require a run of seven successive direct edges between ordinary pentagons on the segment between consecutive D turns. At each D require such a run immediately before it in the forward rule, or immediately before or immediately after in the reversible rule. Here edges mean actual unit seams. In a suffix with exactly one old D and only one direct connection the seven-edge rule must use the preceding side, so the D immediately follows the pivot. In a suffix with two successive old D the run separating them provides six A turns. For a grouped pivot and one old D either side of the rule supplies the six A turns and seven direct links of test 2.

Allow every strong or H or \(J_0\) internal group turn **in either direction**, still with at least one thin socket. Impose just this end condition on the oriented path.

> The last edge may not leave a group through an exposed socket z.

All tested extensions in the three-port proof satisfy this automatically, including the reserved H exit. Its sole rotation takes place in a pure direct tail and also preserves the end condition. For the reversible D rule, each earlier D that used the following side keeps its seven edges by the required spacing from the deleted D.

Here are the changes to the endpoint argument of [Sections 3–6](three_port_links.md#3-path-and-suffix-rules). They show that the same contradiction holds whenever all tested terminal exits are available and the tie-breaking rotation and the extensions to new sites preserve the path restrictions.

### Exposed sockets at the pivot

A suffix can now use two exposed sockets at one pivot. No other grouped turn on that suffix can do this. Omit the two assigned suspensions and take the union of reduced rows from either endpoint of the first to either endpoint of the second. Add two T increments, one for each of the two used exposed sockets. The two triangles are disjoint and the internal route avoids both, so all these sums are genuine.

The [extra checker](check_three_port_holes.py) runs through the normalized groups and all pairs of suspended links, enumerating the simple paths after both deletions even when they leave disconnected pieces. Of 262 choices, 259 contain, after adding both T, a strong two-thin row plus both T. Three choices in C with exactly two suspensions have reduced row D or \(\{2,3,4,5\}\). Use D in those cases. For a suffix at this pivot the strong subrow works in the strong-turn tests. If there is an old D, the grouped pivot with the seven direct edges gives test 2, or in the D case the mixed hit with two D. Without an old D the remaining D case merely gives one effective D at that pivot and uses at least two suspensions. The middle circuit retains the same forward row at its earlier pivot.

At two counted sites a two-z pivot is impossible. For a triangle terminal its closing seam arrives at a thin socket. For any counted terminal the exposed outgoing edge would be the last path edge. Likewise the strong digon analysis at a counted terminal is unchanged, since the preceding counted site cannot exit through z when there are no further counted sites before the terminal. In the exceptional case of a triangle terminal the two-site obstruction could now use L entered thin and leaving via z, followed by C. As in the opposite order, the longer suffix has both C and an L turn of type H or \(J_0\) internally, ruling out both test 3 exceptions.

### Two exits to the same pivot

For an ordinary or L terminal the distinct-pivot argument is unchanged when the pivot leaves by a thin socket. If it leaves by z, any missed suffix is longer than two counted sites. An old D would hit by the grouped-pivot argument or the mixed hit. A strong forward row at that pivot also hits, as does a weak B turn. At C or E every z-thin turn is strong. A weak two-z turn can only occur in C with two suspensions, leaving just one possible z closure. At L the two closures would both reach thin sockets of the same original pentagon from the same terminal pentagon, which is impossible. This accounts for the new orientation.

### L as a possible later pivot

Consider the later pivot p on a longer suffix where the old turn at p is H or \(J_0\), now entered thin and leaving through z. The closure uses a thin socket at p. Its forward turn is H or \(J_0\) with a suspension at the outgoing connection, and its backward turn is F or G. In the uses in Sections 5 and 6 where the shorter suffix otherwise consists of A turns and suspensions, it hits whenever \(x_p\ge2\). A terminal triangle supplies a second suspension, as does L entered through z. At an ordinary terminal, if the entire shared tail is suspended then \(x_p\ge2\) by the end condition, since the z edge from p cannot go straight to the terminal. This includes the all-suspended tails in the one-F exception and the analysis using the reserved H exit. If p were before that F, the interior strong F itself would force the shorter suffix to hit as before.

There remains the longer suffix with exactly one suspension, necessarily the one from p. The only remaining terminal is ordinary. The shorter closure must be direct and the earlier pivot uses A. The middle circuit now has a strong turn F or G at p and only one D at the terminal. It has at least three counted sites, since the sole suspension is already at p so the earlier pivot is counted. This gives test 1 directly.

These observations recover the pure direct tail in the three-port proof. The final D-exit test is unchanged. An earlier pivot using two exposed sockets has both a suspension and the seven direct edges, so the listed subrows give the same hits. All pivots of the terminal diagonal argument are again ordinary. In particular no middle circuit ever relies on a nonphysical double visit to an assigned triangle.

## 2. A starting pair of live thin edges

If there is just one defective site, start there with a live thin exit and use the forward rule, fixing the start. No later endpoint is defective and the rotation leaves the start fixed, so Section 1 gives the contradiction. The zero-hole case is already the three-port result. Suppose therefore that X and Y are distinct sites with one thin hole each.

We first seek a site X among them with a permitted A or strong turn using two live thin edges to distinct neighbors of the actual graph of sites.

* At an ordinary site the four live sockets form a consecutive path. If no such pair existed all four edges would go to one neighbor. An unassigned triangle or an ordinary pentagon cannot receive them, nor can L, since L would offer only one exposed and at most one thin connection to the same original pentagon. In B, C or E a transition between a thin destination and an exposed one on a consecutive pair gives a hit, by the strong or weak B test against A. All thin is impossible since each original pentagon of the neighbor can receive at most one such connection. All exposed would require E with assignments from both bundles. Using a triangle from each, connect the ordinary site to a leaf and to the center. A remaining suspension of that leaf's bundle gives the forbidden three-suspension triangle.
* At B, C or E, after one hole there is either a strong pair crossing between different original pentagons or a triple of live sockets on one pentagon with all three pairs strong. This is checked for every hole by the [finite enumeration](check_three_port_holes.txt). A strong crossing cannot have both edges to a single neighbor. In the three-pair case that neighbor would need to furnish a missed digon for every pair.
  The only possibilities for a single pair are a B crossing with no suspension, a turn using the unique z of L, or a two-z turn in a two-suspension C. For the last case use the two-z calculation of Section 1, since these starting pairs are not subject to the last-edge condition. None can accommodate all three pairs. In B one cannot cross between different pentagons on every pair of three edges, at L not all pairs can use z, and at C three distinct exposed sockets are unavailable in the indicated group.
* At L the two remaining thin edges use F or G. F always forces different neighbors. The only obstruction at G is an L neighbor W using H with one suspension. The two-z cases here give hits directly with either F or G.

Thus if no such starting pair exists at either site both are L, with the hole at the central thin socket \(c=1\). Each has its two other thin edges going to one L neighbor W via a direct connection to its c and a connection to its exposed z. In particular W is full.

Fix one of these sites X. If X has no exposed socket, remove its pentagon and loop. The triangle at W formerly using the seam to X now supplies a suspended pair within W. Its c is the only newly missing socket and the hole at X is gone. This contradicts minimality of the number of pentagons.

If X has an exposed socket, it leads to a full site V different from W. Indeed V cannot be the other defective L since its thin edges are reserved for an L with intact c. An extra connection to W would have to reach its thin socket 3 or 4. Together with the connection from W's z to X this gives \(J_0+J_0+T+T\), containing eight. Thus we can begin
\[
                            W,\ X,\ V,\ U
\]
using the direct W-to-X connection, the X-to-V exposed connection and a permitted thin exit at V to a fresh site U. To see the last choice, V is entered at a thin socket and has two A or strong exits. Neither can reach X, whose sockets are all accounted for. Both cannot reach W, whose remaining contacts are thin on the same original pentagon. From an ordinary site they would form a bundle and from a grouped site the turn between the two exits at V faces G at W, a hit on that two-edge circuit since both exits at V are thin. This starting path has the required last edge, and the first edge reaches a thin socket at X.

## 3. Moving both defects away from the terminal

In the usual case take the two-edge start through X from Section 2. If either neighbor is Y, start at Y, pass through X and end at the other neighbor. This already supplies the initial path for the last optimization below. Otherwise fix this two-edge start. In the exceptional case fix the three-edge start just constructed.

Optimize by length and then by fewest D turns under the forward rule and these fixed initial edges. All tested extensions preserve them, as does the rotation, which can only act at index at least seven. Section 1 therefore requires a hole at the terminal, necessarily Y. Continue through that hole with one direct seam to a new pendant pentagon. This uses the permitted extension that was missing, with the required spacing if it was a D. The seam is a bridge, so it has created no dyadic cycle and no grouping changes.

Reverse this path. It obeys the reversible rule. The last edge leaves X through a thin socket by our choice of start. All holes are at X, Y or the new starting pentagon. No D turn immediately precedes X or Y. Indeed Y is second on reversal, and the vertex preceding X was originally at index two, too early for a D in the forward rule.

In both cases we now have a positive-length path starting at a defective site, with all other defective sites internal and no D immediately before any of them. Optimize under the reversible rule preserving just these restrictions, the fixed start and the last-edge condition. No tested extension to a new site can end at a defective site. All use a thin departure if grouped. The only required rotation deletes a D and reverses part of the pure direct tail. Its new endpoint was immediately after that D and hence is full. It preserves all earlier D successors, loses no site and respects the spacing and last-edge rules. This contradicts Section 1, proving the theorem.

The proof is finite, with computer-assisted local checks. The new [checker](check_three_port_holes.py) uses the paired checker in the same directory. No proof-assistant verification is asserted. Three or more uncovered pentagon sockets are outside the theorem.
