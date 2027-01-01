# Paying distant exits separately after deleting most incidences at a hub

1 January 2027 UTC. This strengthens the **second** kind of long path in [the exterior-arm argument](expander_outside_arms.md#2-the-long-paths-and-the-remaining-openings) from a superquadratic to a supercubic order bill. It also applies to a large private opening with widely separated actual contact incidences. Its input beyond the arm proof is [the robust quotient estimate](robust_rank.md) with the indicated uniform power and signed inputs. The first kind of path, a long but not necessarily distance-minimizing path, remains separate.

## 1. Robust support after a covered edge deletion

Let G be simple, dyadic-free and 2-connected of order \(n\le2N\), with z original sites below degree three. Let J be obtained by deleting vertices and edges, with a set S of s original vertices containing all deleted vertices and at least one endpoint of every deleted edge. Some sites of S may stay in J with **arbitrarily chosen surviving incidences**. Fix a quotient of its binary cycle space of dimension \(1\le k\le n\). The cyclic edge count of some subgraph mapping onto this quotient is
\[
               O\left(z+n^{1-\beta}(k+s)^\beta\right),\qquad
              \beta=1/2+(\delta/4)^2/10^5                       \tag{1}
\]
under the same signed-distance inputs as [robust support](robust_rank.md#1-supporting-any-quotient). Here \(\delta>0\) is a uniform all-scale path exponent at most \(1/4\).

Use componentwise connected minimization in J with a common image, exactly as in that proof. There are \(O(k)\) segments before further subdivision, all the kernel-exchange inequalities hold for actual ears in J, and the total rank equals k. Now split the segments additionally at **all surviving occurrences of S**. Each degree-two site splits only once; the total degrees at branching sites are already \(O(k)\). Treat isolated cycles by opening their coordinate list at a chosen site. The new segment count is \(O(k+s)\). There may be many edges leaving S in J outside this representative. None enters this count.

For completeness, put \(p=1/(1-\delta)\), \(a=k+s\) and \(R=20+\lceil(n/a)^{1/(1+p)}\rceil\), assuming \(a\le n\), and use the further fixed subdivisions and protected margins in the [minimum representative proof](minimum_support.md#3-disjoint-neighborhoods-of-long-segments). If \(a>n\), the minimizing rank alone bounds the required edges by \(n+k\). Every central site being tested is now off S. Use **only** paths in \(G-S\) for its off-representative neighborhoods and separating cuts. These paths are edges of J, so the replacement and nonoverlap inequalities on those neighborhoods follow from minimization in J. A new piece lies in an old segment, so distances from the old ends can only increase relative to the tested margins. If necessary split the old segments at thirds first for the same-segment lower bound. No pair of tests in different components in J can be joined off S either. The disjoint Menger paths are still in the original G, giving a total \(O(1+z+n/R^p)\) cut sites by the uniform path estimate.

In the aggregate signed-distance test restore **all** incidences from the central neighborhoods to the original S, even those edges absent in J. This auxiliary graph is a true subgraph of G. Delete S when measuring distances and through intervals. Thus the initial low count paid is \(O(z+aR+n/R^p)\), with no charge for the degree of S, and the measured paths lie back in J. The signed-power cost is
\[
                  O\big(z+aR+n/R^p+n^{1-\beta}a^\beta\big)
                    =O\big(z+n^{1-\beta}a^\beta\big)
\]
since \(\beta<p/(p+1)\). The same [single-circuit and averaging argument](minimum_support.md#4-independent-physical-choices-and-one-averaging-step) applies to the new subdivision. Interior choices still avoid the whole representative away from their required segment and remain in J. This proves (1). In particular the incidence cover here is a payment at the **original** order, not a claim of bounded degree loss in J.

## 2. Choosing just the useful incidences

Return to [the exterior-arm setting](expander_outside_arms.md). Keep the reference \(P^*\), the outside list Z, and write \(R=r\) there for the length threshold and h for the order of the compact expander. Use G at most one original low site. Let j distinct links f each have a designated contact \(a_f\in O_f\) and incidence into a nonprivate component W for which the distance-to-another-contact test of §2 there fails. Thus every approach beginning at this contact with the designated incidence and continuing through W to a \(P^*\) site outside \(O_f\) and its two poles costs more than R.

In an auxiliary J retain \(G[P^*]\) and the internal graphs of the W used. Keep precisely the designated incidences into each W. If W received only one of them retain also one incidence to a contact outside that designated opening and its poles, which exists by nonprivacy. Remove Z, and keep all unused open components as separate components with no retained boundary edges. The deleted sites and edges are covered by \(S=P^*\cup Z\), of order \(O(h)\). The contact starts for different links in the same W are in distinct openings and hence qualify as each other's outside targets.

For each f, take parity at the single selected edge. This functional is nonzero on the cycle space of J because \(P^*\) and W are connected with two distinct surviving contacts. Every simple cycle with this edge must use a W portion of length at least \(R-1\) before it can leave through a different incidence. For different f in the same W the sites of the first \(\lfloor R/3\rfloor\) steps there lie in disjoint balls in W. A meeting would give a forbidden shorter approach by concatenation. Different W give separate charges as well.

Project onto the image of all these tests, of dimension at most j. A representative as in (1) must witness every single coordinate by some simple cycle, regardless of the dependencies. Thus
\[
                       jR\ll 1+n^{1-\beta}h^\beta.               \tag{2}
\]
In particular when \(j=\Omega(h)\), putting \(Q=1/(1-\beta)>2\),
\[
                     \boxed{n\gtrsim h\,R^Q
                             \gtrsim h^{1+Q}/L^{200Q}.}         \tag{3}
\]
The selection of just one incidence at a contact was intentional. If every earlier edge at a high vertex were left in J, a short cycle via one of those edges could witness the parity without taking the long approach.

## 3. A private opening at large contact diameter

For a collection of different **private** components W with contacts among \(P^*\cup Z\), select in each two actual incident edges whose W ends have distance at least R in W. Retain those incidences only, retaining \(P^*\) and Z but no other edges needed at Z. Make a multigraph on one symbol for the connected \(P^*\), plus the distinct Z sites, with one edge per selected W between the names of the indicated contacts. Loops count. At most \(|Z|\) of these edges are bridges. Every other edge belongs to a simple circuit of the multigraph, which lifts to a genuine simple cycle using its selected W, all the contacted Z sites at most once and a path in \(P^*\) at most once. When the two contacts on one such turn coincide, the needed passage there is trivial. Even a loop gives an actual simple cycle since the two selected W ends are distant.

Consequently all but at most \(|Z|\) of these edge selections give nonzero coordinates in the auxiliary J. Every witnessing cycle must pay R edges in its own W since there are just two retained incident edges. The same bound (2) follows with j the number of nonbridge choices when at most \(O(h)\) components were selected. In particular \(n=o(h R^Q)\) forces all but \(o(h)\) of the links paying for the exterior paths to pay through **private** components for which every pair of actual contact incidences has W-distance below R. This does not bound the longest simple path from the contact inside such a component.
