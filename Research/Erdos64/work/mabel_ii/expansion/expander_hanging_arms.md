# When the aggregate high-degree bill is small, compact fan activations must hang

2 January 2027 UTC. The obstruction below is local to one compact terminal support. It uses [simultaneous long distances](expander_long_turns.md), without an upper bound on the order of that support's exterior components. Long and short prices in the resulting decorations are separate issues.

## 1. Parameters and conclusion

Use the compact support construction and numerical conditions of [two moving ends](expander_double_renewal.md), including the ambient X, the matching hypothesis, the full rank, bisection and activation inputs and those of [the long turn calculation](expander_long_turns.md). Suppose \(n^\beta\le h\le n\) at fixed \(\beta>0\), and fix
\[
           0<\omega<\lambda<\mu<1/2,\qquad
           0<\tau<\mu,\qquad
                          \mu+\tau<e<1/2 .
\]
The matching price cap is \(d\le h^\omega\), and we use this e in the two-ended construction. In particular \(r=\lceil h^e\rceil\), \(L=\lceil\log_2(2h)\rceil\). Assume a fixed power saving
\[
             \sum_{\deg_X v\ge h^\tau}\deg_X v
                   \le h^{1+\mu-\eta}\qquad (\eta>0).             \tag{1}
\]
This includes \(\omega=\tau<1/4\) with suitable \(\lambda,\mu,e\).

Let P be the stabilized cleaned graph, B its central block and Z the fixed explicit exclusions. In a matching of old links in B choose one old through passage \(C_i\) per link, with disjoint poles. Write \(T=\bigcup_i V(C_i)\). The X-diameter of the whole matching is \(o(h^\lambda)\) since the physical support U has diameter \(O(dL^3)\). In \(X-Z\) form the return core C on T, the union of T and all paths joining two different T sites.
Take the [activated arms from nonzero stations](radial_terminal_fan.md#2-confinement-at-the-original-block) on these transits. Each goes from such a station to its first Z hit, costs \(R=n^{o(1)}\) including its options, and crosses a bounded private network with a unit increase. Its open support misses T and Z. Some fixed \(\delta>0\) exists such that **at most \(h^{1-\delta}\) different links** admit even one such arm whose private open network has a site in C. This holds for every fixed subpower bound on R used in the fan construction. Below we also apply it with a fixed number of simultaneous unit changes on each individual arm.

## 2. A costly deletion at one active start

Otherwise take a sequence with \(h^{1-o(1)}\) such links, passing to a sublist if necessary. On each choose one offending arm at \(x_i\in C_i\). This is a nonzero position for the [two sign test](width_residue.md#3-a-common-exit-with-two-genuine-starts). By confinement, any path in \(X-Z\) from \(x_i\) of cost through \(20r\), avoiding \(C_i\) after its start, cannot meet B outside the open link of \(C_i\). An activated connection otherwise off T between two different \(C_i\) sites is likewise prohibited at these costs, when starting at a nonzero position. The extended connection used below can also have other starting coordinates: it suffices that it is a genuine replacement on \(C_i\), keeping all visits to B inside that one link. Then two choices differing by one contradict the same congruence at the two poles.

Let \(W_i\) be the chosen private open network, with contacts \(a_i,b_i\) in this order. Let \(F_i\) denote the prefix from \(x_i\) to \(a_i\), possibly trivial. A path joining two different T sites through one open site must traverse \(W_i\) between its two contacts, since all its open stars are full. Both contacts are off Z. In fact \(a_i\) can be \(x_i\), and otherwise neither contact meets T.

Put \(D=\lfloor r/(100(R+1))\rfloor\). By [the local two-approach argument](angle_restart.md#2-a-second-deletion-inside-an-active-approach), some \(u_i\in V(F_i)\) satisfies, in \(G_i=X-(Z\cup W_i\cup\{u_i\})\),
\[
                D<d_{G_i}(\{a_i,b_i\}-\{u_i\},T-\{u_i\})<\infty. \tag{2}
\]
Indeed after each such deletion at least one of the two approaches on the original T path survives, possibly of length zero. If a connection of cost through D always survived, keep one per deletion with \(F_i\). No one site of this union blocks all the connections. By Menger there are two disjoint paths joining the two contacts to two distinct T sites with total cost at most \(R+(R+1)D\). Stop them at first hits. Their union with the chosen network options gives a proper T connection with a unit change. Every internal site of this connection can be reached from \(x_i\) in \(X-Z\) through \(20r\) edges, otherwise off T, by the original prefix, the small network and a connecting path as needed. To see the endpoint case, the only possible T site in the prefix or either network option is \(x_i\), and if it is itself a contact its path is trivial. Thus neither T endpoint can belong to another chosen transit, and all B visits must be within the closed link of \(C_i\), by confinement. This is the forbidden replacement. This proves (2).
## 3. Disjoint balls in the original graph

Take as center \(v_i\) a surviving contact realizing (2), with the corresponding geodesic in \(G_i\). Its closed radius-\(\lfloor D/4\rfloor\) ball there misses T. Any one of its sites can be reached in \(X-Z\) from \(x_i\) within \(O(R)+D/4\) steps, internally off T. Indeed use the prefix and the bounded network as needed, then take the path inside this ball. The separate extra deletion at \(u_i\) is not imposed on the approach from the station.

These balls are disjoint as sets of actual vertices. An intersection gives a path between different chosen transits in \(X-Z\), internally off T by trimming at a meeting point, of length below \(20r\), contradicting confinement. Each ball also misses \(W_j\cup\{u_j\}\) for \(j\ne i\): such a hit could reach \(x_j\) along its short approach or network, with the same contradiction. Take S to contain T and all the \(W_i\), contacts and prefixes. This has X-diameter at most \(h^\lambda\) eventually, and contains all the additional deletion sites and both ends of each tested geodesic. The sum of the sizes of the extra lists is \(O(h)\); we took at most h witnesses. The common \(|Z|=O(h/L^7)\).

Use [the simultaneous long-distance test](expander_long_turns.md#2-many-private-balls-at-a-common-deletion) with any \(\epsilon\) strictly between \(\mu+\tau\) and e. The lower bound \(D\ge h^\epsilon\) holds, and its conclusion contradicts (1). Thus §1 follows.
## 4. Actual last pieces with no affordable residue interval

Apply §1 at the matching of \(\gtrsim h/L^2\) old links used in [the fan calculation](expander_wired_fan.md#4-congruences-and-actual-activation), with a served station on each. For example use the matching selected in a stopped trial, taking the corresponding one old transit per current matching link. Take one actual arm per such link, with any prescribed fixed k changes. Apart from \(o(h/L^2)\) exceptional links all the selected open networks miss C.

In the component of \(X-Z\) containing T, each component off C has just one attachment to C by the [return-core property](../transversal.md#2-connecting-a-set-of-sites-to-itself). For each remaining i take the component \(V_i\) containing its private network and call its attachment \(p_i\). The arm must go from \(x_i\) to \(p_i\) through C, then enter \(V_i\) and reach an actual last label \(y_i\in Z\) without leaving \(V_i\) before that final step. Leaving any other hanging piece on the way would require repeating its joint. The different \(p_i\) and the different \(V_i\) are private across the list, by the disjointness of the selected arms off Z. The prefixes miss all other such components.

Delete components containing an original low site or of order at least \(N-3\), costing \(O(1)\) terms. For each remaining component retain all its incidences to its joint and its actual final labels in Z. The individual fold identifying those last labels succeeds except on \(O(|Z|\ln(2n))=o(h/L^2)\) components. This is [the individual fold test](angle_restart.md#5-where-the-activated-material-is-and-the-true-endpoint-tests): a duplicate or new dyadic cycle gives a power path (possibly of length two) between two different Z labels, with disjoint open supports across components including the possible joint visits. At a fixed power their label graph is simple and dyadic-free and has strict order below N, giving at most \(2|Z|\) edges. In every successful fold each pole has degree at most two by strict comparison, so at most two actual last labels occur.

For a final label y of such a component let \(A_i(y)\) denote the genuine proper \(p_i,y\) prices through \(V_i\) with the indicated true end. Apart from at most \(|Z|\) additional components one has
\[
  \boxed{\quad
   A_i(y)\cap[1,r/100]\text{ contains no interval of width }s
                         \quad\text{for every final label y}.\quad} \tag{3}
\]
Indeed delete from consideration any sole supplier of a price through \(r/100\) at any label, keeping these suppliers available as partners on the original list. If (3) failed, choose one affordable arm at the same y from a different component of the original list. Join at y using the station prefixes. Each route uses just its own final open component and its private prefix. All B visits stay within the two old openings by confinement, since each route from its nonzero site misses Z until y and otherwise avoids its own transit. Join to eligible anchor ends by taking a permitted pair of flanks. The passage is simple, has price at most \(2(r+1)+2R+2r/100<r L^2\) and has the same external connections for every change of the indicated price. By [the stabilized initial query](expander_terminal_congruence.md#1-result) its corrected prices cannot cover every residue modulo s. This proves (3).

Thus a large list of genuine hanging components is forced. It retains the prescribed adjustable networks even though its affordable prices at each **separate** label cannot contain that many consecutive prices. The proof in fact forbids a complete set of residues modulo s in each clipped menu.
## 5. If the divisor is subpower

Suppose additionally that \(s=n^{o(1)}\), with the inputs of [the two-color arm proof](shared_rank_colors.md#1-physical-statement). For every fixed \(\rho\) with
\[
                          \max(\tau,\mu-\eta)<\rho<e
\]
at most \(h^{1-\delta_\rho}\) of the retained components can have even one true proper price through their own joint to their own label at least \(h^\rho\), for some fixed \(\delta_\rho>0\).

Otherwise take \(h^{1-o(1)}\) such components along a subsequence. Apply the two-color proof in each at \(D=h^\rho\), with prohibited interval width s, using (3). The joint has an incidence outside the component, since it belongs to the return core and the selected transits lie there. The individual fold has already succeeded, and every open site has all X incidences in the test. Each produces one receiver of degree at least \(h^{\rho-o(1)}\) **inside that component**, distinct among the components. Thus the total degree above \(h^\tau\) reaches at least \(h^{1+\rho-o(1)}\), contradicting (1). This proves the claim.

The obstruction left by §5 is genuine. A bounded network behind a single joint can coexist with a forbidden interval width growing with s. The argument does not yet force the last pieces to have large price and does not exclude the compact support.
