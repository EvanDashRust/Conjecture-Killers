# Pass 661 — What the bounded-core theorem actually bounds; effective compression of bounded two-pole rings

31 December 2026 UTC. **Substantial ceiling consequences, but no unrestricted vertex ceiling for the original conjecture.** Mabel's [latest bounded rounded-core theorem, 99f5c7a5](https://github.com/EvanDashRust/Conjecture-Killers/commit/99f5c7a53096a269736b964044f852199daf24b2), especially rounded_quota.md, removes its previous repeated-two-label alternative by a written compactness argument. This pass audits what follows from the stated result and derives additional finite graph/price deductions. It does not independently replay the entire infinite proof or evaluate its absolute constants. Clarence and Eastern remain 83e9975 and 55ced8d. During this pass Mabel also posted [c74c7ae2](https://github.com/EvanDashRust/Conjecture-Killers/commit/c74c7ae2b13da90541521df55f89dbdbe1d1e37b), asserting the stronger conditional logical diameter O_eta(M^(1/2+eta)+w log^3(2+M)) at arbitrary degree (unbounded_fan_diameter.md). That is a distance bound in terms of unresolved M, not a vertex or circumference ceiling; full audit is deferred.

## 1. The precise new theorem and ceiling in the cubic 3-edge-connected case

For a finite graph B write

    c(B)=2|B|−|E(B)|−o(B)/2,

with o counting its own odd-degree vertices. Mabel's new theorem is that there exist absolute finite constants K,C such that in any simple dyadic-free G on n vertices, if T meets every edge set of a 2-connected ordinary subgraph B on 3 through K vertices with c(B)<=2, then

    n <= C(d+|T|),                                               (1)

where d counts G vertices of degree below three. We take this written compactness result as input. K and C are existential, **not evaluated numeric cutoffs**. In particular (1) says any minimum-degree-three dyadic-free graph contains a *bounded actual rounded-demand obstruction*. This is not automatically a minimum-degree-three subgraph: its degree-two sites need not be absent. At arbitrary degree its high-degree contributions may even balance many such sites.

One real restricted ceiling follows immediately. A 3-edge-connected cubic dyadic-free graph has at most K vertices. Indeed if n>K, let B be the bounded 2-connected subgraph forced by (1) with d=T=0. Each vertex has degree two or three in B, hence c(B) is precisely its number of bivalent sites, at most two. The number of original G edges leaving V(B) is at most the degree deficits of B, at most two. Since B is proper this contradicts 3-edge-connectivity. Missing original internal edges of B would only reduce that cut bound, not invalidate it. Thus the cubic 3-edge-connected class now has a genuine **non-effective** order ceiling conditional on the written theorem. We cannot transfer it to arbitrary minimum-degree-three graphs or to a general cubic graph with 2-edge cuts. At arbitrary degree a site of B with internal degree three can still have arbitrarily many external incidences.

## 2. Linear supply of high-degree or small-cut sites, and metric exposure

Here is a more general direct consequence of (1). Let G be connected dyadic-free of minimum degree three, n>K. Define

    H = {v : d_G(v)>=4},  E = sum_v (d_G(v)-3),
    W = endpoints of all edges belonging to an edge cut of size one or two,
    D = H union W.

Every bounded c<=2 region B meets D. Otherwise all B vertices are originally cubic and the same deficit count gives a nonempty edge cut of size <=2, so its incident endpoints in B belong to W, contradiction. If no such cut exists, every such B must meet H.

Choose a set T leaving at most one incident edge at each v in D (remove any d_G(v)−1 of its edges, take their union). Every B meeting D has internal minimum degree two and therefore uses an edge of T. By (1),

    n <= C |T| <= C(3 E + 2|W minus H|).                          (2)

We used d_G(v)−1<=3(d_G(v)−3) on H. Thus for a 3-edge-connected G of minimum degree three and n>K, E>=n/(3C), giving the **conditional non-effective** density lower bound

    |E(G)|/n >= 3/2 + 1/(6C).

This is only for the specified class, not a committed new left jaw for the unrestricted order minimum. More generally a bound on the number of high-degree excess incidences and small-cut endpoints gives an absolute bound on n via max(K, C(3E+2|W minus H|)). For cubic G it gives |W|>=n/(2C).

There is also an induced-region version requiring no actual min-order license. Every U subset of V(G) minus D has no bounded c<=2 subgraph, by the same argument in the original host; therefore (1) applied to G[U] with T empty gives

    |U| <= C |boundary_G U|,                                     (3)

where boundary_G U counts U vertices with an external neighbor (all original sites in U are cubic). For a distance layer tail U_i={v : dist_G(v,D)>=i}, i>=1, that boundary lies in U_i minus U_(i+1). Thus

    |U_(i+1)| <= (1−1/C)|U_i|

after increasing C to at least two. D is nonempty here, since otherwise G cubic 3-edge-connected larger than K was impossible. Hence every vertex lies within O(C log(2+n)) of these exceptional high or small-cut sites. This is an actual graph bound, not an assertion that those sites are close to each other or already yield a small counterexample.

## 3. Unrestricted minimum comparisons at cuts

Let N be the least order of an actual simple dyadic-free minimum-degree-three graph, if it exists; take one on N sites. It is connected. It has **no bridge**: deleting a bridge would give two connected shores; no shore can have minimum degree three by minimality, so both bridge endpoints have original degree three and each shore has exactly one bivalent, all others at least three. Take the smaller shore S and identify the bivalent sites of two disjoint copies. The merged degree is four, all other stars have degree >=3, graph remains simple, and every cycle lies wholly in one copy. This produces an actual counterexample on 2|S|−1<N, impossible.

The same argument shows that the smaller side of any two-edge cut of an actual order minimum has two distinct degree-three endpoints on its side. If it has no low site after the cut it already contradicts minimality. If the endpoints are distinct with only one degree-two site, identify two copies at that site as above. If the crossing edges share an endpoint v with degree four, v is the sole bivalent, same conclusion. If v has original degree three, it is a leaf in the shore; delete it and the remaining graph has at most one bivalent (or already minimum degree three). Both cases also contradict minimality, as does original degree at least five. All constructions retain only genuine supplied graph edges and exact copied edges; no length-changing suppression is used.

For a two-edge cut that is a matching on both shores, write A,B for their actual simple contact-to-contact path length menus. The original graph excludes a power from A+B+2. Identifying one matched pair and keeping the other cross edge gives minimum degree three at all sites, smaller order, simple graph. Identifying both pairs does likewise; there can be no duplicated contact edge because if both shores had one the original two cross edges would close a square. Any cycle traversing both pieces uses one genuine simple path from each. Hence by actual minimality

    (A+B) and (A+B+1) each contain some dyadic >=4,
    (A+B+2) contains none.                                       (4)

These powers may differ. This is a transfer condition on actual two-edge-cut interfaces, not the auxiliary rounded c<=2 minimum.

## 4. Bounded cores with at most two bivalents: what can be completed

Suppose B is a dyadic-free 2-connected simple graph of order at most K, with all vertices of degree at least three except at most two bivalents. Zero bivalents gives a small actual counterexample. One gives one on at most 2K−1 sites by the bridge-proof identification. Thus a genuinely large actual minimum can admit only the two-bivalent type among such bounded cores. In a cubic host every core guaranteed by (1) is of these types; in a noncubic host there is no assertion that all bounded rounded cores have at most two bivalents.

For a two-bivalent B write a,b for its two ports and A for its actual simple a,b path lengths. If N>2(K+1), adding a fresh z joined to a,b cannot remain dyadic-free, since it would be a one-defect graph and identifying two copies of z gives a smaller actual counterexample. Thus A contains D−2 for some dyadic D>=4. If ports are nonadjacent, adding their edge forces a D−1 path as well. Identifying the two ports forces a path of length D for some dyadic: if the ports have at most one common neighbor (square exclusion), the identification has minimum degree three except possibly that common neighbor of original degree three, which becomes bivalent; if adjacent, the merged site itself becomes bivalent. Adjacent ports cannot share a common neighbor unless B is the whole triangle (otherwise the common neighbor is a cut site, since the ports are bivalent); a triangle has three bivalents and is not in this test class. Thus the identified simple graph is either min3 or one-defect; if it were dyadic-free it could be used directly or doubled with one identified bivalent. Every new dyadic must lift to an actual a,b path of the same length, as a cycle using the merged site with two incidences that can both lift to the same endpoint already existed in B. These are local menu requirements for a sufficiently large actual minimum, not a claim that their powers agree.

Let S=A+1 be the menu when one connector edge follows a port-to-port passage. It is a finite nonempty set of integers in [2,K]. More useful than the separate power-path conditions is the following **bounded ring reduction**.

## 5. Small witnesses from a single nonprimitive or narrow menu

Take q>=3 disjoint copies of a two-port B, and connect b_i to a_(i+1) in a cyclic ring by single edges. All degrees are now at least three. Any simple cycle not contained in a B must traverse every outer connector exactly once and a single actual a,b passage in each visited piece. Indeed a cycle crosses each two-edge boundary either zero or twice, so using one connector forces use of its neighbors around the ring. The crossing length set is q-fold S. Likewise instead of adding connectors, identify b_i with a_(i+1) in a cyclic ring of copies; the joined sites have degree four and total crossing lengths are q-fold A. With q>=3 no two pieces share more than one site, so the ring is simple even for adjacent ports. These are genuine finite graphs, not weighted quotient candidates.

Put a0=min S, b0=max S, g=gcd of all price differences in S (g=0 for a singleton). If g=0, three connector copies have only one crossing length, 3a0, never dyadic. If g has an odd prime divisor p, take p connector copies; every crossing cycle length is divisible by p, hence no dyadic. Here p<=K. If g is a positive power of two, all S prices have the same parity. In the odd case use three connector copies, making every crossing cycle odd. In the even case A is all odd, and three identification copies make every crossing cycle odd. Thus unless g=1 a bounded genuine actual counterexample can be built, of order <=max(3,K)*K.

If b0<2a0, choose the smallest dyadic D>=4K^2. The interval

    D/a0 < q < 2D/b0

has width D(2a0−b0)/(a0 b0)>=4. Choose q integer, q>=3, for example floor(D/a0)+1. Since D<8K^2, q<=16K^2. Every length of the connector ring is strictly between D and 2D, so no dyadic. A bounded actual counterexample exists on at most 16K^3 vertices.

Consequently **in the genuinely large actual minimum, all bounded two-bivalent cores have primitive shifted menus, and max S>=2 min S** (in unshifted lengths max A>=2 min A+1). This does not require the terminal-profile conjecture and applies to all such bounded two-poles, irrespective of their internal degrees. One can also use it as an independent criterion for any eligible two-port graph, not just a bounded-core subgraph.

## 6. Effective compression of arbitrary rings of bounded two-poles

This section proves a concrete finite-order statement beyond the non-effective compactness input.

**Claim.** If any dyadic-free graph is a cyclic connector ring of two-port graphs of order <=K of the above kind (with two bivalents each), then there exists an actual simple dyadic-free minimum-degree-three graph of order <=F(K) for an explicitly computable F below. We prove the single-connector version here, not an unrestricted statement about mixed joins. This is not an assertion every graph is such a ring, or that the compactness theorem forces all series components bounded.

If q<=2, the original ring is already bounded where defined. If an individual piece has a bad type as in §5, construct the bounded graph given there. Otherwise every shifted menu S has gcd difference one and b0>=2a0. Menus lie in [2,K]. There are at most T=2^K different menu types; retain one real piece representative for each of the finitely many actually occurring types. Let c_i be the multiplicity of type i and a_i,b_i its minima and maxima. The ring's crossing menu is the sumset of those many copies. Write

    A_tot=sum c_i a_i, B_tot=sum c_i b_i, delta=B_tot−2A_tot>=0.
    C=K^2, H0=4C, Q0=4C+K.

**Primitive interval lemma.** For any such S with min a,max b and d=b−a>0, q repeated copies contain [qa+C,qb−C] whenever q>=Q0. Their difference set relative to a contains 0,d and has gcd one. For each residue modulo d, a walk in the finite residue graph adding such differences reaches it (gcd one, nonnegative combinations suffice in a finite group), using at most d−1 nonzero terms in a shortest walk. Its sum sigma is at most d(d−1)<C. For a target integer t in [C,qd−C] choose the witness sigma of its residue and add (t−sigma)/d copies of d. The number of terms is at most d−1+t/d <=q, since C/d>=d. Fill remaining positions with zero. This proves the interval. Its width is >=K for q>=Q0. Adding any other menu from [2,K] to an interval of width >=K preserves consecutiveness between shifted extrema, since its consecutive prices differ by at most K−2.

If every multiplicity is below Q0 the original size is already <=K T Q0. Otherwise a frequent type yields, after adding all other pieces, the genuine entire middle interval

    [A_tot+C, B_tot−C]

inside the ring's crossing menu. If delta>=3C its upper endpoint is at least 2(A_tot+C), hence this interval meets a dyadic. Therefore a dyadic-free ring in the large-count case must have delta<3C. In particular all types with b_i>2a_i together occur fewer than 3C times; only equality types can be abundant.

Retain unchanged the counts of every strict type and every equality type with c_i<=H0. For equality types with c_i>H0, keep a baseline count H0 and allow arbitrary nonnegative further copies. Denote the baseline total minimum A_* and the set of these abundant equality types I. Then

    A_* <= K(T H0 + 3C).
    A_tot = A_* + sum_(i in I) t_i a_i, t_i>=0.
    delta is unchanged under any replacement of the t_i.

If I empty the ring is already bounded. Otherwise let h=gcd{a_i:i in I}, 1<=h<=K. Every multiple of h at least C is a nonnegative combination of those a_i. To see this, divide by h, choose the smallest resulting generator p, and use the same shortest-residue argument modulo p. A representative sum per residue is <=(p−1)K/h, so any target of size at least C/h suffices; add p's. This is an effective elementary numerical semigroup bound.

**Endpoint preservation.** Replacing counts of abundant equality types by any other counts >=H0 leaves both sets of attainable offsets of sizes 0..H0 from the global minimum and maximum identical. For a lower offset t<=H0, any representation uses at most t nonminimum choices in total, because positive differences are integers >=1. All small counts were preserved, and each changed count is >=H0. Transfer the nonminimum choices of each type and fill remaining slots with its true minimum. Reverse the argument for converse and use deficits from maxima for the upper endpoint. This proves the exact claim, not just that interval lengths are similar.

Set

    L = A_* + C + 4C + 10 + K,
    L_* = K(T H0 + 3C) + 5C + 10 + K.

If A_tot<=L+C, the ring is already bounded by K(L+C). Otherwise choose D as the least dyadic >=A_tot. A_tot itself cannot be dyadic, and A_tot<D<2A_tot<=B_tot. Since the middle interval is excluded, D is in one of two small end ranges.

(i) Near minimum: s=D−A_tot is in [1,C−1]. The only dyadics in [A_tot,B_tot] are D and possibly 2D (if delta>=2s); their offsets are respectively s from the minimum and delta−2s from the maximum. These are nonnegative and <=H0 when the target exists. Choose a new dyadic D' >= L with D' congruent to D modulo h and D'<=2^(K+1) L. Such a power exists: after the 2-adic transient, powers of two are periodic modulo h with period <=h<=K, by the invertible powers modulo the odd part. The old D is sufficiently large to lie on that period. Let A'=D'−s. Then A'−A_* is divisible by h and at least C, so solve for new extra counts t'_i by the semigroup argument. B'=2A'+delta. The only powers in [A',B'] are D' and possibly 2D' with identical low/high offsets; all are excluded by endpoint preservation. No other powers can enter because D'≫H0.

(ii) Near maximum: s=B_tot−D is in [1,C−1] (zero would be an attained dyadic). Set E0=D/2, a dyadic since D large. A_tot=E0+tau where tau=(s−delta)/2 is a positive integer less than C, since D is the *first* dyadic above A_tot. Choose a new dyadic E' >=L congruent to E0 modulo h with E'<=2^(K+1)L, and let A'=E'+tau. Again A'−A_* is a representable nonnegative combination, B'=2A'+delta. The only power in [A',B'] is 2E' with the same upper deficit s. It is excluded by endpoint preservation.

The new counts retain at least H0 of each abundant equality type and use real representative pieces. Construct the actual new connector ring: all internal cycles remain allowed, all new crossing powers are excluded by the above exact menu argument. Its order is at most K A' (since each piece contributes a positive minimum), which is bounded by K(2^(K+1)L_*+C). One conservative single effective bound covering all cases is

    F(K)= K[2^(K+1)L_* + C + T Q0 + 16K^2],
    T=2^K, C=K^2, H0=4C, Q0=4C+K,
    L_*=K(T H0+3C)+5C+10+K.                                     (5)

This is deliberately huge and depends only on K, not on the original ring lengths, multiplicities, or menu identities. It is an effective reduction from a ring of bounded pieces, **not a computation of Mabel's K**. If K is later effectively bounded, (5) is immediately numerical for this graph class.

The same middle-interval argument implies a useful necessary condition for an actual larger circuit containing many bounded two-port pieces and a fixed exterior path price ell, with its actual supports independent. If some type repeats >=Q0, their translated sum has interval [A_tot+ell+C,B_tot+ell−C], so a dyadic-free host must have B_tot−2A_tot<ell+3C. No claim that the global graph necessarily supplies this independent circuit.

Mixed joins: parity/ratio bad-type constructions above may use all identifications to produce a small actual counterexample. For a hypothesized ring with a mixture of joins, its crossing lengths add the number of connector edges to the unshifted passage sum; a future compression would need to track that integer and preserve endpoint offsets. We do NOT claim mixed-join compression in (5).

## 7. Verification, remaining gap, and interpretation for the campaign

The arithmetic controls independently test all nonempty integer menus within [2,K] for K=3..9 (501 menus), 388 primitive interval inclusions, 125 narrow-ratio witnesses, and 391 synthetic endpoint-compression scenarios (including 46 whose endpoint dyadic tests all miss). The latter use actual bounded finite sumset bitsets, small-offset preservation and explicit nonnegative coin representations; they are arithmetic controls with abstract menus, not a claim of realizing every menu by graphs. 547,246 offset bits agree exactly.

The compactness breakthrough matters: if its written inputs stand, a bounded rounded obstruction really must exist in a minimum-degree-three counterexample; for cubic 3-edge-connected hosts, K truly bounds order. It yields an effective ring reduction (5) once the pieces are bounded, and actual minima cannot have a bridge. But Mabel explicitly warns that an auxiliary rounded minimum may have linearly many physical bivalents, and no proof here transfers an arbitrary bounded c<=2 obstruction to a bounded actual min3 one. In the actual cubic non-3-edge-connected case, the existence of a bounded shore does NOT imply all series-class pieces are bounded or belong to one ring. Equation (2) says the small-cut sites or high-degree excess must be plentiful; it does not kill that case. The decisive next task is to control the unbounded pieces in actual small-cut decompositions and arbitrary high-degree bounded cores, or give an effective bound on the general completion of a bounded rounded core. No unrestricted vertex ceiling, solution, or formal certification claimed.
