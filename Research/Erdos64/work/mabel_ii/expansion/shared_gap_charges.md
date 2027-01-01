# The order price of all mixed contacts at a terminal gap

1 January 2027 UTC. Continue [the first-range test](shared_initial_gap.md). Every mixed contact away from a one-joint part forces a full length charge in a **single** minimum representative of a cycle-space quotient. This avoids a girth logarithm. In the near-minimum case the contact separation does not require the low-price diameter to be small relative to the gap.

## 1. Separation with no cap on the distance

Let G be any connected simple graph with distinct terminals x,y at distance d. Take any attained price a and a positive integer g such that there are no simple terminal prices strictly between a and \(a+g\). Set \(A=a-d\). Let D be the graph of all edges on terminal paths of price at most a, with their incident vertices. All cycles of length at most \(g+1\) are monochromatic for this edge partition by [low-edge propagation](gap_direction.md#2-propagating-the-lower-prices).

Let \(H_i\) be the components on the remaining edges, without isolated sites. Write \(S_i=V(D)\cap V(H_i)\), \(s_i=|S_i|\). Then different sites of each \(S_i\) are at distance in \(H_i\) at least
\[
                 \boxed{R=\max(1,g+2-a,g-2A).}                    \tag{1}
\]
It suffices to test a path Q of length l in the high edges with distinct endpoints \(u,v\in D\) and no other D site. The \(g+2-a\) bound follows because \(\operatorname{diam}(D)\le a\). Indeed routes via x and via y, taking the two parts of a low witness for each site, have summed lengths at most \(2a\). The path Q and a shortest D route between its ends give a mixed cycle.

For the last bound orient Q so \(f(u)\le f(v)\) for distance f from x in G. Use an x-to-u prefix of a low witness through u and a v-to-y suffix of a low witness through v. Their total cost is at most
\[
                      f(u)+A+d-f(v)+A\le d+2A.
\]
If the two are disjoint, inserting Q gives a simple terminal path using a high edge. This forces \(d+2A+l\ge a+g\), so \(l\ge g-A\). If they intersect at z, the x-to-z prefix and z-to-y suffix together cost at least d by loop erasure. Thus the remaining two portions give a walk in D between u and v of length at most \(2A\). Simplify it and use the mixed-cycle test to get \(l\ge g+2-2A\). This proves (1) even for \(d\gg g\).

## 2. A simultaneous length lower bound

Put
\[
                       h=\sum_i(s_i-1)
\]
and let \(\pi\) be the quotient of the binary cycle space of G by the direct sum of the cycle spaces of D and all the \(H_i\). Its dimension is h by [the dimension count](shared_initial_gap.md#4-independent-directions). Let J be **any** subgraph with \(\pi(\mathcal C(J))=\pi(\mathcal C(G))\). Let m count the edges of J on simple J cycles. Then
\[
                          \boxed{m\ge hR/3.}                       \tag{2}
\]
Indeed for each \(s_i\ge2\) and every \(u\in S_i\), parity on the \(H_i\)-edges at u vanishes on the subspaces factored out. It is nonzero on \(\mathcal C(G)\), by taking a Q as in §1 from u to a closest other contact and closing through D. Hence some simple cycle of J has that odd parity, by decomposition of a witness. Starting at u, it uses high edges of \(H_i\) until a different D contact. All edges of this portion are cyclic in J. The first \(\lfloor R/2\rfloor\) edges from different u are disjoint. A common edge would give a path between the contacts of length less than R. Distinct \(H_i\)'s have disjoint edges as well. For \(R\ge2\) this pays at least \(R/3\) per contact. At R one, count one cyclic incidence per u, with at most two per edge. This proves (2). Neither the high-edge portions nor their closing choices were asserted to form one common simple cycle.

Suppose G is a 2-connected simple dyadic-free graph of order \(w\le2N\) with z sites below degree three. For \(p=1/(1-\delta),\ q=1+p,\ b=p/q\) from [the quotient support bound](expander_quotient_support.md#1-the-support-bound), (2) gives for \(h>0\)
\[
                 hR\ll z+w^{1/q}\{h\ln(2+w/h)\}^{b}.
\]
Here \(\delta\) is a permitted [uniform path exponent](radial_uniform_all.md#1-statement-and-order-convention). For \(h>w\) the trivial bound on a rank-h representative, or just \(|E(G)|=O(w)\), gives \(R=O(1)\). Thus when \(z=o(hR)\) and \(R\to\infty\),
\[
                       w\gg h\,R^q/\ln^p(2R).                     \tag{3}
\]
For inversion assume \(w/h<R^q\), since otherwise (3) is automatic. This improves the logarithm in the rank-tail corollary of [the first-range test](shared_initial_gap.md#5-consequences-and-limits). Under its hypotheses and \(z=o(d)\), one has \(h\gg d,\ R\ge15m_0\), where \(m_0\) is the strip parameter called m there. Consequently
\[
                       w\gg d\,m_0^q/\ln^p(2m_0).
\]
Using the trivial path mass in the quotient calculation instead gives the exponents \(p=1,q=2\) under its signed-distance input alone. No path-power exponent enters (1) or (2).

## 3. Punctured tests

The geometry in §§1–2 is also useful on graphs after deleting labels. Suppose X has order \(u\le2N\), delete a set Y of k sites and take one terminal gap in each of some **different components** of \(X-Y\). Let \(h_i,R_i\) be the parameters from §§1–2. Put \(H=\sum_i h_i\) and let z count all original low sites in X. Under the [uniform arbitrary-deletion quotient bound](robust_rank.md#1-supporting-any-quotient), with its own additional signed-distance hypotheses, one has
\[
                   \sum_i h_i R_i\ll z+u^{1-\beta}(H+k)^\beta .    \tag{4}
\]
Indeed the direct sum of the tested quotient maps is one rank-H image. A common representative must pay (2) inside every component. For \(H>u\) use \(|E(X)|=O(u)\) directly. No edge incidence at Y has been charged on the right.

There is a more explicit exception count in the [first-range setting](shared_initial_gap.md#1-finite-statement). Suppose all strip parameters are \(m_0\), and write \(\mathcal D\) for the sum of the corresponding terminal distances. For each low-price graph \(D_i\) count a site if it directly sees Y in X, or if it is the only contact of a remaining high-edge component that sees Y at an open site. Let \(\ell\) count all such sites once each. Then
\[
                      \mathcal D/25\le z+3+2H+\ell.             \tag{5}
\]
Indeed the low-graph deficit is counted **before attributing the cause**. A high component with one contact and no incidence to Y internally pays a different original low site or at least \(N-1\) private sites by strict comparison. There are at most three such oversized components across the tests, not three per test. The other sites are charged in (5) by their actual mixed or deleted-label exits. In particular when \(z+k=o(\mathcal D)\) and \(u=o(\mathcal D\,m_0^{1/(1-\beta)})\), (4) forces \(H=o(\mathcal D)\). Hence a positive fraction of \(\mathcal D\) in distinct sites with those specific Y exits is necessary. Each gives a path to an actual Y label on a distinct private open part, direct or through its one-joint component, disjoint off Y from the other chosen paths. No bound on how many of these sites lie on one low terminal path is implicit.

## 4. A small-minimum series receiver

Use [the ring notation](ring_receivers.md#3-every-large-receiver-has-its-own-order-bill) and a private 2-connected receiver G there, requiring its own order \(w<N\). Its internal low count z is at most three including the ports. The following version is stated for any first cluster ending at a with a next price \(a+g\) and
\[
                         a\le K(d+1),\qquad g\ge2a+2
\]
with K fixed. In particular this holds on the indicated low-minimum branch with the bank much wider than a. Then \(R\ge g/2\). Every terminal path **inside D** has length at most a. Indeed D has radius at most a from x, hence a fundamental cycle basis of lengths at most \(2a+1\). A crossing of the gap inside D would violate [the one-direction test](gap_direction.md#1-finite-statement), since \(a+g\ge3a+2\). If \(a\le(2-\epsilon)d\), [site deficit](../../astra63/site_deficit.md) in D gives \(h\gg_\epsilon d\) at large d by the mixed-site count. Thus (3) costs \(w\gg_\epsilon d\,g^q/\ln^p(2g)\).

At arbitrary fixed K there is a further alternative. D is a chain of blocks from x to y, with no hanging part, since every edge belongs to a terminal route. Write j for its number of nonbridge blocks. Its low sites number at most \(z+2h\). For each nonbridge apply [the fixed-ratio detour at arbitrary terminals](radial_uniform_detour.md) using \(F=8(K+1)\) in the estimate \(d_i\le p_i/F+C_F(1+z_i)\). The sum of \(z_i\) is \(O(z+h+j)\) by charging chain ends separately. At most \(j+1+z+2h\) bridges occur by counting successive bridges. The sum of the maxima on the nonbridges is at most a by independent routing. Therefore
\[
                   d\le a/F+O_K(1+h+j),\qquad
                   1+h+j\gg_K d.                                \tag{6}
\]

Assume now the receiver belongs to a true order minimum as in the ring argument. There is an **ambient series class** of length at least
\[
                            c_K d/(1+h)-C_K .                    \tag{7}
\]
To see this one need only consider \(h\) smaller than a sufficiently small constant times d and d large, since otherwise the right side can be made nonpositive. Then \(j\gg_K d\). Mark the receiver ports, original low sites and all sites incident with a high edge and a low edge. This costs \(O(1+h)\) sites by (3)'s contact count, and hits only \(O(1+h)\) chain blocks of D. The unhit nonbridge blocks have their actual full interiors in the ambient graph. Take consecutive runs of these blocks, including the bridges between them, breaking also at any marked bridge site. There are \(O(1+h)\) runs since two consecutive bridges must share a low site. The sum of all their maxima is \(O_K(d)\), so a positive multiple of d of their nonbridge blocks have maximum bounded by a constant depending only on K and the fixed detour inputs. One run has at least \(c_K d/(1+h)\) such blocks.

That run is an actual private serial chain with both ports bivalent within every block, by strict comparison. No internal site has a neighbor through an omitted high edge, and every high or damaged site used to separate the run has been excluded. By [identification reallocation](radial_uniform_serial.md#1-whose-minimality-is-used) its number of identified internal joins is at most the smallest constituent distance, hence bounded by the price of one of the counted blocks. Every remaining join is a paid bridge. Every simple ambient cycle using one of those bridges must traverse the whole run, since the only exterior contacts of the run are its two ends. Therefore all those bridges belong to one ambient series class, proving (7). When it contains a bridge this is a class different from the outer bank's class, since an edge internal to the 2-connected receiver lies on an internal cycle missing that bank.

The two charges can be read as a trade between the number of independent mixed directions and the size of a second real series class. They do not exclude one large receiver with a very small initial distance.

[Finite geometry controls](shared_signed_service_check.py) and [receipt](shared_signed_service_check.txt) check 4,541 contact pairs in 3,105 low-support instances, including 53 where the near-minimum improvement is strict. [A separate check](shared_gap_checks.py) exercises the opposite-sphere comparison on 435 strips. They do not establish the asymptotic representative bounds.
