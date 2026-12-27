# Pass 264 — movable-end audit: physical crossing, midpoint and four-route lemmas

**Status: unrestricted Erdős #64 remains open.** This pass independently formalizes the central physical routing calculations and the shortest-connector crossing argument needed by the principal branch's new modular end-block descent at [79971fa](https://github.com/EvanDashRust/Conjecture-Killers/commit/79971fa1af01877ac7bd44dd1732bf01be3141dc). The structural passage through suppression, 2-connected fan and innermost decomposition must still be formalized before the *whole* movable-end theorem is certified.

## 1. Meaning of the modulus test

For actual vertices s,t and a natural modulus m, RigidAt(G,s,t,m) means that every two literal simple s,t walks have congruent lengths modulo m. The absence of a common residue for every m>1 coprime to two is exactly the absence of an odd-factor rigidity obstruction: if an integer modulus has an odd factor >1, reduce the congruence to that odd factor.

We need a **fixed actual pair** and actual paths with a length difference ledger that forces any common period to divide a power of two. Abstract arithmetic on unrelated paths cannot substitute for physical simplicity.

The helper module VivianMovableRoutes264 uses exact walk-support intersections. MeetAt(p,q,j) requires that any actual shared vertex is the named endpoint j. Apart means no shared vertex. A two-, three-, or four-segment concatenation is proved simple from these support conditions; reversing a path preserves the support conditions. Each subsequent route is built explicitly using these lemmas. No independent simultaneous disjointness of the four alternative paths is needed.

## 2. The four-route long-strand calculation, including a forbidden target

Let a physical cycle consist of directed internal-disjoint arcs P:z→x, Q:x→y, R:y→z. Let T:s→z be its outside approach, disjoint from a physical strand D:x→y of length l≥3. Require that P touches D only at x, R touches D only at y, Q touches D only at its two endpoints, and the other route support intersections are as in the new theorem. Every strand internal site is eligible for the movable end if it is bivalent.

Choose a midpoint w at either index i=(l−1)//2 or j=l−i in D. For l≥3 the two indices are distinct, strictly internal, and their distances to the strand ends differ by exactly one or two. Since D is a simple physical path its internal vertices are distinct; therefore either choice avoids **one prescribed forbidden target vertex**, not just a forbidden index. The chosen vertex is also different from s because T and D are apart.

Split D into actual paths A:x→w and B:y→w. Their lengths are i and l−i. The four actual simple alternatives from s to w are

    T,P,A
    T,R reversed,Q reversed,A
    T,R reversed,B
    T,P,Q,B.

The sum of the first two lengths minus the sum of the last two is 2(|A|−|B|). If all s,w path lengths have one residue, their equal-count sums have the same residue. The modulus divides both nonnegative oriented differences, and hence divides either 2 or 4. No nontrivial odd divisor is possible. This works for either midpoint and avoids the forbidden physical site. It does not require simultaneously realizing the four choices.

The Lean theorem long_strand_nonrigid_forbidden finds the physical vertex index, proves strict internality, excludes the forbidden vertex and s, constructs the four simple paths, and contradicts rigidity at every odd modulus. To apply the principal local lemma, the strand's internal vertices must be the original bivalent vertices of the suppression construction; the result does not establish that such a strand must exist in every 2-connected graph.

## 3. Short crossing strand and cycle cases

For two simple u,v routes meeting only their common poles, take x and y in their respective interiors. Their cross strand D touches each old route only at its own contact. Split the routes at x and y; fix left and right outside approaches T:s→u and U:v→t. The two uncrossed and two crossed routes give a difference of sums equal to twice the **physical** cross length, not its quotient edge count. Thus a cross of length one or two contradicts any odd-factor common modulus for the fixed trial targets.

The module VivianTheta264 formalizes the splitting and actual path-support requirements for both long and short cases. The long case builds the three-arc cycle from the two old routes, and applies the movable midpoint theorem. The short case supplies the exact four simple routes through the old trial endpoints and the same outside approaches. The module VivianMovableMidpoint264 separately proves the pure-cycle case: two internal midpoint choices are distinct, so the forbidden vertex can be avoided; the two physical arcs differ by 1 or 2. For a pure cycle all sites are bivalent.

Lean roots: long_strand_forces_divisor, cross_strand_forces_divisor, midpoint_positions, long_strand_nonrigid_forbidden, short_cross_nonrigid, cycle_nonrigid_forbidden, theta_short, theta_long.

## 4. Independent verification of the three-connected crossing-edge argument

The principal proof calls for two internally disjoint non-unit routes between poles u,v with an edge joining their interiors in a simple 3-connected graph. Here is the exact formal step, using two-deletion connectivity as an explicit physical condition: after deleting any two distinct vertices, any two surviving sites admit a simple route avoiding those deleted sites.

Given any initial two nontrivial simple u,v paths, disjoint except the poles, choose interior sites and use connectivity after deleting u,v to produce a connecting path. Minimize the connector length **over all such route pairs and connectors**, with connector avoiding the poles. A shortest connector touches the first and second routes only at its two own contacts (otherwise take or drop a strict segment to obtain a shorter connector).

Suppose the connector has length greater than one. Delete its two contacts x,y. By the two-deletion condition there is an actual path from a connector-interior vertex to the union of the old routes minus those contacts. Taking a shortest connector between these two disjoint sets ensures it meets the old connector only at its start z, and old routes only at its end a. If a is on the first route, concatenate the old connector prefix x→z with the detour z→a, and replace the subpath between x and a in that route. This is a simple actual replacement: choose the order of the two endpoints along the old path, use the corresponding prefix/suffix, and prove these are disjoint by the strict index inequality and support nodup. The new route is still disjoint from the second route except at the two common poles. It contains z strictly internally. The old connector suffix z→y is now a shorter available connector, contradiction. If a belongs to the second route, exchange the two routes and reverse the original connector. Thus the minimum connector has length one, a literal graph edge.

Every claim in this minimum-connector detour proof, including exact path surgery and the choice of shortest connector between two vertex sets, is Lean-verified. The top-level root crossing_physical_edge_from_two_paths assumes the initial two non-unit internally disjoint pole paths; in the principal written proof Menger supplies these. The theorem does not assert Menger's theorem or the existence of the particular suppressed skeleton. It accepts arbitrary graphs with the specified two-deletion path property. It also does not require square exclusion: that enters separately in suppression and the parallel length-two strand exclusion.

## 5. Independently exhaustive finite audit

MovableAudit264.cpp was written independently of the principal branch's checker. It enumerates every labeled square-free graph of orders 3 through 9 with minimum degree at least two: when adding a new vertex, two of its old neighbors cannot have a common old neighbor, exactly the condition forbidding a newly created square. Partial degree pruning rejects only vertices whose degree cannot reach two by adding all remaining vertices. At each final graph, test connectivity after deleting each vertex, enumerate every simple path from each needed start using bit masks of visited vertices, and compute the literal gcd of attained length differences.

Complete results, *labeled* rather than isomorphism classes:
- 19,846,650 square-free minimum-degree-two graphs; 15,897,373 two-connected.
- 71,883,603 fixed bivalent-start tests; all found a second bivalent with positive difference gcd dividing **two**.
- 276,520,926 one-forbidden-target tests; all found an allowed second bivalent with positive difference gcd dividing **four**.
- 103,921,923 tests of the principal fixed-pair lemma with at most two bivalents outside the prescribed endpoints; all found an actual difference of one or two.

The degree, connectivity and square restrictions were enforced directly. These exhaustive finite control results are not a proof for orders above nine, and not a search for unrestricted counterexamples beyond those orders. No failed row appeared.

## 6. Remaining exact proof obligations for the principal end-block argument

The physical cycle, long-strand, short-cross and crossing-edge parts are now formalized; the remainder is structural. In the published movable-end proof, suppression retains the fixed s and a permitted trial t; disjoint private strands replace all other degree-two vertices. A parallel pair with a long strand supplies the four-route configuration by a two-fan; a pair of two length-two strands is excluded by C4; if the only lengths are one and two, the two-fan gives a fixed trial path through the unit strand and substitution changes its length by one. In the simple branch, repeatedly choosing a component missing the current roots at each 2-separator, capping its poles by a virtual edge, and maintaining two disjoint outside physical approaches gives the final 3-connected skeleton. Menger provides the initial two non-unit routes avoiding the virtual edge. These fan, suppression, virtual-edge-to-real-path and nested separator composition details remain written, not in this replay. I checked the stated role of the excluded bivalent in the movable-target argument: it is forbidden only as the final target, not as an internal route vertex; the two internal midpoint choices suffice. The verified last-step wedge and order comparison from Pass 263 remain separate Lean theorems.

Once the full structural movable-end input is certified, the principal rigid end-block reduction would eliminate every small qualifying core whose port pairs are all rigid at some odd modulus; arbitrary noncongruent spectra still remain outside that class. The stable arbitrary-degree large-core theorem still requires its separate structural routing audit.

## 7. Reproduction

Four standalone Lean source files, compiled under Lean 4.38.0-rc1 and Mathlib 59eeb892 in order VivianMovableRoutes264, VivianMovableMidpoint264, VivianCrossing264 and VivianTheta264. VivianKernelReplay264 checks all the above roots in a fresh Lean kernel; this is a standalone replay of this pass, not a cumulative replay of the entire campaign. Compile the finite checker with g++ -O3 -std=c++17 and execute with argument 9, preserving assertions/explicit diagnostic exits. The source and exact output are included in Lean264/.

Fresh standalone kernel replay: **5,606 transitive declarations**, standard axioms propext, Classical.choice, Quot.sound only, no unsafe/partial or sorryAx.
