# A bare edge with two robust ends suffices at every step

31 December 2026 UTC. A physical joining criterion under the buffer assumptions of [expander entrances](expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports). The two endpoint sites need not supply four disjoint escapes. We use **two separate triples** of disjoint paths retaining one identical access. This produces an integer identity on six actual prices with common ends. None of the paths below uses a virtual length in the final cycle.

## 1. Hypotheses and conclusion

Use \(t=n^{1/1000}\), \(Q=\lceil t^{13}\rceil\), the first dyadic P at least \(1000Q^2\), and the same buffers of size \(\lceil t^{50}\rceil\) and diameter at most \(t^2\), now reserving \(15P\) instead of \(6P\). The proof there is unchanged since \(15P\le t^{29}\) for large t. Use a graph G of order n with the indicated vertex expansion at least \(1/t\). All estimates are for sufficiently large n.

At each of \(3P\) stages use five fresh buffers. All buffers, and all previously reserved vertices outside the buffers, are forbidden in the **working graph** J. We require at this stage a subgraph J on \((1-o(1))n\) vertices with vertex expansion at least \(1/(2t)\), avoiding these forbidden sets. The pruned graph of the cited construction suffices whenever it has the local configuration below. Call a vertex of J robust if, after any at most two other vertices of J are deleted, it belongs to the component containing more than half of J. The latter is the giant.

**Bare edge criterion.** If at each stage one can take a real edge ab of J with two distinct robust ends, G has a simple cycle of length P. It suffices to supply this choice after the preceding stages of this construction, whose total reservations outside the buffers are at most \(3PQ<t^{42}\). No maximum degree, comparison order or assumption on previous short cycles is needed for the implication.

For the local construction we also allow an open set U of at most \(t^3\) vertices of J apart from a,b, with all J neighbors outside it among a,b. Keep any actual simple a,b passage of p edges internal to U, or use \(U=\varnothing,p=1\) for an edge. The local conclusion is a signed combination with value \(2p\). This more general conclusion alone does not make a prescribed power.

## 2. Three short escapes with multiplicity at a pole

Name three of the five assigned buffers \(B_1,B_2,B_3\), the others C,D. We seek two disjoint paths from a and one from b, going to the three distinct B buffers. The paths are disjoint except for the common source at a. Also seek the opposite multiplicities. A path meets no buffer until its final actual edge to a site in the indicated buffer. After its own start it must avoid both a,b and all of U.

Use the directed auxiliary graph of [short simultaneous attachments](expander_entrances.md#6-two-simultaneous-short-attachments). Retain all available sites of G outside the buffers, earlier reservations and \(U\cup\{a,b\}\), with ordinary edges usable in both directions. Adjoin the three B sinks, recording the actual final edge for every possible contact. Use three separate source vertices, two copies of a and one of b in the first test, with arcs only to their respective neighbors in \(J-(U\cup\{a,b\})\). In the second test use one a and two b. A source cannot be used as an interior point. Buffer vertices themselves are absent.

After any deletion of at most two vertices of one of these graphs, a source can still reach a sink in at most
\[
                           L=\lceil t^{4.1}\rceil
\]
edges. Let Z be the deleted ordinary sites that belong to J. In \(J-(Z\cup U\cup\{a,b\})\) there is a giant by [the expansion estimates](expander_entrances.md#2-two-elementary-expansion-facts). Its diameter is \(O(t(t^3+\log n))\). When \(|Z|\le1\), either remaining pole can reach it by a first edge. Indeed delete Z and the opposite pole in J, and apply robustness at the chosen pole. It lies in the same component as that giant. A simple path from it cannot visit U and continue outside, since the opposite pole is absent. The first edge therefore enters the giant. When \(|Z|=2\), both poles are available. Reach the giant in \(J-Z\) from a by robustness. After the **last** visit to either pole, the path cannot use U. Again one first edge enters the giant.

Choose any surviving B sink. Its preassigned buffered graph with the other buffers excluded can be freshly pruned to avoid earlier reservations, the entire local set \(U\cup\{a,b\}\), and the deleted ordinary sites. Those exclusions cost less than \(t^{43}\). By the [buffer property](expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports) the fresh graph meets the requested buffer, has diameter \(O(t\log n)\), and intersects the giant just found, since both miss only \(o(n)\) sites. Reach a common site, continue until the first buffer contact, and erase any loops. This gives the length bound and respects the source directions.

Retain a short path for the empty deletion. For each of its vertices retain a short path avoiding that vertex. For each such second path and each of its vertices retain a path avoiding both specified vertices. The union survives deletion of any two vertices, including terminals. Its order is at most
\[
                   (L+1)+(L+1)^2+(L+1)^3=O(t^{12.3}).
\]
Directed vertex Menger, allowing deletion of terminals, gives three vertex-disjoint paths in the union. They necessarily use all three sources and sinks. Do this separately with the reversed multiplicities. All ordinary vertices needed in either result lie in the two small unions together.

## 3. Keeping one a path unchanged

Restrict to the two triples just obtained. Merge source copies back into a and b, both with outgoing arcs only. Split every other vertex, including each B sink, into an input and output joined by a unit-capacity directed edge. All directed arcs between sites have unit capacity. Keep distinct final edges into the same buffer as alternatives, with their physical endpoints recorded. An output of a B sink has no outgoing arc.

Let F be the integral flow with supplies 2,1 at a,b and demands one at all three sinks, and let G' be the flow with supplies 1,2. Positive differences of \(G'-F\) in their own direction, and negative differences reversed, give a unit flow from b to a in the residual graph of F, possibly with cycles. Take a simple b-to-a path there. Stop at its first contact with either of the two old a paths, counting either split copy as a contact. This must occur by the final edge into a, which reverses an old outgoing arc. From that first hit follow the old a path backwards to a in the residual graph, including the reversed capacity edge if first met at an output. This is simple since no earlier point was on either old a path. In particular it misses the other old a path except at a.

Add the resulting unit of residual flow. The new integral flow has supplies 1,2 and the same sink demands. The untouched old a path is still present with its **same final physical edge**. Unit capacities at all nonpoles allow it to be retained verbatim when separating the three paths and dropping cycles. This proves the simultaneous description below, after naming the sinks according to the original triple.

| Access | Start | Last buffer | Used in |
|---|---|---|---|
| x | a | \(B_1\) | both triples, unchanged |
| l | a | \(B_2\) | first |
| r | b | \(B_3\) | first |
| s | b | \(B_2\) | second |
| u | b | \(B_3\) | second |

Here x,l,r are jointly disjoint except at a, and x,s,u except at b. We assert no disjointness between l and s, or between r and u. In particular an open part of one may coincide with part of the other. For a given pair of accesses we will only use two that occur together in the displayed triples.

## 4. Common external ends and the signed identity

Using the same buffer routing bound, make four actual connections between these pairs of buffers, in any fixed order:
\[
                  C B_2,\qquad B_2 B_1,\qquad
                  D B_3,\qquad B_3 B_1.
\]
For each, avoid all other buffers, earlier reservations, the local set \(U\cup\{a,b\}\), the two small unions of Section 2 outside the buffers and the open interiors of the earlier connections here. There are fewer than \(t^{43}\) forbidden sites off the buffers. In this use one has length \(O(t^2+t\log n)\) per connection by the actual proof of the buffer bound. Truncate to the first arrival at the second buffer from the last previous visit to the first. This gives a connection with no internal buffer visits. Its interior is disjoint from all the others.

Use the first connection's C site as the designated left outside root, and its neighbor toward \(B_2\) as the left end of the support. Likewise use the D site and its neighbor toward \(B_3\) for the right. The ends are distinct, even if both connections are single edges. From the left end approach an input access l or s via the first connection and one simple path within \(B_2\), or approach x via \(B_2\), the second connection and \(B_1\). From the right end approach r or u via \(B_3\), or x via \(B_3\), the fourth connection and \(B_1\). In each used buffer join two actual contacts by one simple internal path of length at most \(t^2\), possibly trivial. These paths can be chosen separately for the different requests. Stop short of the C,D roots when measuring through prices.

For each allowed input i write \(A_i\) for this whole left approach cost, including the reversed access from the buffer to its pole. For output j define \(B'_j\) from the right. Fix these choices per directed role. A requested crossing will use \(B_1\) on at most one side, never on both. In the six ordered pairs below the two approaches therefore stay disjoint except possibly at a common pole. At different poles continue by the indicated p-path inside the reserved piece. At the same pole turn there with no additional cost or second visit. These are simple real paths, with prices
\[
              H_{ij}=A_i+B'_j+p\,{\bf1}_{\text{different poles}} .
\]
We get
\[
       H_{sx}+H_{xu}+H_{lr}-H_{su}-H_{lx}-H_{xr}=2p .       \tag{1}
\]
Indeed all directed exterior costs cancel individually. The three positive terms cross the piece and just one negative term does. The pairs \(sx,xu,su\) use the second triple and \(lr,lx,xr\) the first. In particular no incompatible links are combined and no symmetric cost for a reversed connector is postulated.

Take the union of these six routes, optionally including all of U, excluding the two outside roots. The reserved order is \(O(t^{12.3}+t^3+t^2+t\log n)<Q\), including just the finitely many internal buffer paths, not their whole buffers. Earlier reservations are avoided in full. The three inner buffers are globally reserved as buffers, so their other sites are also unavailable to later tests. Only C,D will serve as this support's protected end sets in the final joining argument. Their roots are both adjacent to the designated ends. All later joins avoid the whole support and all buffers except the two specified outer ones. This follows from \(3PQ+10P<t^{43}\), using the outside-buffer union and the stronger exclusions already built into the buffer property.

## 5. Matching at linear cost

For a bare edge set \(p=1\). Write the three positive prices minus the three negative prices in their displayed order as \(d_1,d_2,d_3\), so each is in \([-Q,Q]\) and their sum is two. Among more than \(4(2Q+1)\) supports there is a pivot k whose first difference occurs at least three times and whose second difference also occurs at least three times. Indeed at most \(2(2Q+1)\) records can fail either given requirement. Pick different \(i,j,k\) with \(d_1(i)=d_1(k)\), \(d_2(j)=d_2(k)\). Use the corresponding two choices on i,j and those of the third difference on k. The total changes by exactly two. No individual sign matters.

Repeat disjointly on the first \(100Q\) supports of each of the three chains of [the short joining test](signed_chord_chain.md#3-a-routing-test-that-has-no-surplus-requirement). At least \(30Q\) triples result for large Q. Start each triple at the negative terms in (1), which give the smaller aggregate. Thus changes totaling any even amount up to \(60Q\) are available in each chain, more than the \(24Q\) required there. The initial length bound still holds since every route costs at most Q and the number of supports is unchanged. Make the chain and the two closing trees with exactly the cited budgets. Only one route per support is ever used. This proves the bare edge criterion.

For general p, whenever the same p is used in the above selection, the same triple calculation supplies changes of exactly \(2p\). Also, for any other allowed through price \(p'\), the same pair of opposite access paths gives a change \(p'-p\). Converting this larger lattice to a dyadic requires additional input.

The [synthetic controls](check_three_port_buffer.py) and [receipt](check_three_port_buffer.txt) test the residual exchange on intersecting triples and the signed price and disjoint-matching identities. They do not prove the expansion, pruning or linkage arguments. The deduction is written and has no formal verification.
