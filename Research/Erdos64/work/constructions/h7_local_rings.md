# Short quotient rings in an abelian cover of an H7A network

The three ports of an H7A pole are 0, 1 and 2. The base edges are 05, 06, 13, 15, 24, 26, 34, 35 and 46. In a clean pole all voltages can be removed by changing sheet coordinates. In an active pole choose such coordinates so the only nonzero voltage t is on one specified edge. Each path through a clean pole can be chosen to have any length in [4,7] when its outgoing connector is included, for any two distinct ports. The voltage of this traversal is independent of which path is used. The literal certificate includes paths realizing all four lengths for every port pair.

## One active pole on the ring

A simple quotient cycle of length h containing exactly one active pole forces a simple dyadic cycle for h∈{3,5,6,7}. In the active pole call its two ring ports a,b. The rest of the ring is an outer path between a,b, of arbitrary voltage w and any chosen length x in [4(h−1)+1,7(h−1)+1]. The extra 1 is its first connector. Internally, its poles are disjoint from the active pole and from one another. The four integer choices in each clean pole fill the full interval by independent addition.

For each h, twist edge and pair a,b, the certificate gives three paths X,Y,Z between the same two distinct vertices in the active pole augmented with the virtual edge ab. The three paths have pairwise disjoint interiors. X and Y are real paths, and precisely one passes through the unique twist edge. Z uses the virtual edge exactly once. Replace that edge by any of the actual outer paths. The two local transports therefore differ by ±t, which is nonzero. The third transport is independent of the chosen x.

Normalize the terminal coordinates to make the first transport zero. Write t'≠0 for the second and u for the third. If u=0, the simple lifted cycle using X and the reverse of Z has length |X|+|Z|. If u=t', use Y and the reverse of Z, of length |Y|+|Z|. Otherwise traverse X, reverse Y, Z, reverse X, Y, reverse Z. Its three visits to the first endpoint are at 0,−t',u−t'. At the other endpoint they are at 0,u−t',u. Within X, its two traversals differ by u−t'. Within Y they differ by u, and within Z they differ by t'. These conditions imply distinctness for any abelian group. In particular, u=−t' is allowed as long as u≠t' and u≠0. The length of this simple cycle is 2(|X|+|Y|+|Z|). All endpoints and interior paths admit the indicated independent sheet translations by the definition of a voltage graph.

For each literal theta all three intervals obtained by varying x, namely |X|+|Z|, |Y|+|Z| and |X|+|Y|+|Z|, contain a power of two of size at least four. Choose x after deciding the transport-equality case. In the third case double the certified power. This proves the assertion for every exterior voltage and arbitrary torsion, including orders two and three.

## A clean ring near an active pole

Let C be a simple clean quotient ring of length h, linked to an active pole by a path of d quotient edges with clean internal poles, disjoint from C except for its end. The ring attachment uses its third port. A simple dyadic cycle is forced for (h,d)=(3,1),(3,2),(4,1),(5,1).

First suppose C's transport is zero. The C traversals have any length in [4h,7h], which contains a certified dyadic for each indicated h. Their projected simplicity ensures their lifts are simple. If its transport is nonzero, take a local circuit crossing the twist edge in the active pole and a stem from the appropriate port to that circuit. Also choose a path through the attachment pole on C and a stem from its third port to that path. Each stem meets its own circuit only at the end. Use the d quotient edges and traversals through the d−1 intermediate clean poles to join the two disjoint circuits. Changing the internal routes only in clean poles preserves their circuit voltages.

Let T be the active circuit length plus twice its stem length. Let R count the attachment-pole route on C, including its outgoing ring connector, plus twice its stem length. The barbell base length is

    T + R + 2 + 2k + s,

where 4(d−1)≤k≤7(d−1) and 4(h−1)≤s≤7(h−1). The 2 accounts for the additional connector traversed in both directions in the joining path. The remaining ring and path poles are disjoint, giving every indicated integer independently. In all four distance cases and all 81 assignments of twist edge, active port and attachment port, the certificate selects stems and an admissible k,s giving a dyadic base length. Both circuits have nonzero commuting transports, so VoltageBarbell gives a simple cycle of this length or twice it.

## Reproduction

`H7LocalRings.lean` is a standalone certificate with all paths included. Its 108 theta and 324 barbell cases use Lean 4.33.1's kernel decision procedure. `VoltageBarbell.lean` and `VoltageTheta.lean` implement the underlying graph transfers as actual Mathlib simple cycles. The pinned Mathlib revision is 0df444a360eaa60ab8c11dca51a86af692955474. The independent Python verifier checks the serialized literal paths using the standard library.

    python verify_h7_ring_witnesses.py
    python check_h7_ring_lean.py PATH_TO_PINNED_MATHLIB
