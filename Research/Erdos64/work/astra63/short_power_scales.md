# Short fixed-residue prices with a power saving at polynomial physical order

31 December 2026 UTC. Written consequences of [the geodesic growth argument](geodesic_power_growth.md) and the [polynomial-order marker construction](polynomial_marker.md). All comparisons below are on actual physical graphs at order strictly below the one-defect minimum. The exponents are very small and independent of the numerical cutoff on the terminal residues.

## 1. A multiplicative gap bound

Fix \(D\ge1\). Use a connected finite simple dyadic-free graph of order at most \(p^D\) and below N with at most \(p^{.001}\) sites of degree below three. Require its circumference and the maximum at the chosen distinct terminals to be at most p. For fixed \(0<\nu\le10^{-5}\) there is a number \(K_D\), independent of \(\nu\), such that there cannot be two consecutive terminal prices
\[
                  a\le p^{1-\nu},\qquad b\ge p^{1-\nu/K_D}           \tag{1}
\]
for sufficiently large p. This concerns internal gaps and does not include the first distance.

First note that the cycle conclusion of [geodesic growth](geodesic_power_growth.md#1-statement) allows the additive error \(p^{1-\nu/2}\) in place of the one there if the lower length is changed to \(p^{1-\nu/(2K_D)}\). Indeed take \(k=\lceil1000(D+1)\rceil\), \(K_D=10^4 100^k\), and start the induction at \(r=\nu/(2K_D)\). Each \(a_j=100^j r\) is at most \(10^{-6}\) and \(8a_j<\nu/2\). These are the only comparisons with the starting exponent and the error. In applying this observation below we can increase the \(K_D\) in (1) by a factor four.

Let W be the union of terminal paths of length at most a. For any two distinct W sites, simultaneous vertex-disjoint accesses inside W from the terminals to those sites, in some pairing, have combined length at most a by the [half-flow argument](short_route_coverage.md#two-elementary-facts-about-the-union-of-short-paths). In particular a missing edge between W sites is impossible, as it would give another path of price at most \(a+1<b\). A path of price b cannot lie wholly in W. To check this last point, index such a path Q from 0 to b. Any proper Q-ear which strictly shortens its span must save at least \(b-a\), by substitution in Q. Both its tips are therefore within a of a path end. On any short terminal path through a middle vertex of Q, read successive visits to Q. Its passages either cost at least their span or end within a of an end. After the last shortening, or from the initial end if there was none, cost at most a can reach only within \(2a\) of an end. This contradicts the middle visit for \(b>4a+2\).

So some component outside W has at least two distinct W contacts. In it take a shortest proper W-ear R of length m. By the two accesses \(m\ge b-a\), since otherwise its insertion would make another short path with new sites. Close R by a W path of length \(q\le2a\), using that every W site occurs on a short path. This gives a simple cycle C of length \(m+q\). It is isometric up to additive q:

* From a site of R at index i measured from the first end, every path to W costs at least \(\min(i,m-i)\). Otherwise stop at its first W hit and use the segment to a different end, erasing loops to contradict minimality of R.
* A path between interior sites of R avoiding W cannot shorten their R segment, since the resulting walk simplifies to a shorter W-ear through this same component. A path hitting W pays at least the sum of the two end distances just established. The shorter circular arc has length at most that sum plus q.
* If one site is on the W closing segment the same distance-to-W inequality suffices, and two sites there cost at most q on C.

Thus C contradicts the cycle conclusion with the adjusted parameters, since \(q\le2p^{1-\nu}\) and \(m\ge b-a\). This proves (1) after the indicated enlargement of \(K_D\). If the actual maximum is larger than the threshold on b and the minimum is below the one on a, there is a path at a price **between** those thresholds.

## 2. A fixed-modulus application

Assume in addition the graph G is 2-connected, has at most a fixed number of low sites and
\[
                    E(A)\le p^{1-\mu}
\]
on the terminal menu, for fixed \(\mu>0\). For every fixed h and sufficiently large p there is \(\sigma>0\) depending only on D and \(\mu\), such that if the terminal maximum is at least \(p^{1-\sigma/2}\), all residues modulo h occur at prices at most \(p^{1-\sigma}\). In fact these prices come by changing one bounded full piece on a common route. The cost cutoff in the conclusion is below the assumed maximum. We describe the exponent choices and third-contact issue.

Take green edges as in [short terminal activation](cheap_terminal_marker.md#1-the-statement), choosing J at the fixed h so a bounded candidate offers every residue. Their existence and initial traversal follow by the support matching theorem and 2-connectivity. Use \(b_0=\lceil 1000(D+1)\rceil\) levels of [the polynomial-order proof](polynomial_marker.md#1-statement-and-induction-test). Let \(r_*\) be the exponent in the signed conclusion of geodesic growth, and take
\[
 \nu_0=\min(\mu,r_*,10^{-7})/4,\quad
       \nu_{j+1}=\nu_j/(4K_D),\quad
       T_j=p^{1-\nu_j/K_D},\qquad
       \sigma=\nu_{b_0}/(4K_D).
\]
Suppose every green terminal path costs at least \(p^{1-\sigma}/2\). At level j each current test X has through maximum at most p and the same circumference cap, at most a bounded number of low sites, and one green path. We maintain a green lower bound \(p^{1-\sigma}/2-O_{b_0}(T_{j-1})\), together with
\[
                            E(X)\le p^{1-2\nu_j},                  \tag{2}
\]
where E is at the specified current pair. At the root omit the \(T_{j-1}\) error. The scale p is unchanged throughout. The signed theorem forces the minimum below \(p^{1-\nu_j}\). By Section 1 a path P at a price between \(p^{1-\nu_j}\) and \(T_j\) exists. This is the new short base in place of the fixed fraction used in the polynomial-order proof.

Every proper green P-ear costs at least \(p^{1-\sigma}/4\) for large p. Run [the many-return case](polynomial_marker.md#2-many-disjoint-expensive-returns) at threshold \(p^{1/4}\) disjoint ears. Stabbing and like-ordered sublists each cost \(O(p^\sigma)\). The index displacement bound is \(O(p^\sigma)\), since the ambient circumference is at most p. Drop every isolated component offering a same-rail proper return of cost at least \(T_j\), costing \(O(p/T_j)\) such components by simultaneous substitution. The spacing and shared-component losses are \(O(p^{2\sigma})\) up to fixed factors. The two contact cores and central green piece give at least \(p^{1/10}\) private children as there. Their terminal paths lift to X paying a **fixed** extra cost at most \(3T_j\) apiece. Consequently the maximum and the green lower bound transfer. Also \(E({\rm child})\le E(X)+3T_j\), giving (2) at the next level.

In [the other case](polynomial_marker.md#4-fewer-expensive-returns-with-uniform-growth-away-from-the-colored-joints) use the transversal of size \(O(p^{1/4})\). The approach proof is unchanged since P has length at least \(p^{1-\nu_j}\), whereas \(O(\sqrt{p}\log p)\) forbidden sites remain negligible. Thus we obtain \(\gtrsim p^{1/4}\) candidates at one common label z, each giving a connected child with at most three new losses and some green passage. If z is on P, the same fixed-cost lift works immediately. If z is off P, any two different children can be used together with fixed exterior cost at most \(2T_j\) in the current terminal path. Denote their individual excesses by \(E_i,E_l\). Each pair of their attaining intervals lifts, so
\[
                         E_i+E_l\le E(X)+2T_j .
\]
All but at most one child therefore have \(E_i\le p^{1-2\nu_j}+2T_j\), which gives (2) for them. The maximum bound for each is automatic by taking any partner. The signed theorem now gives minimum below \(p^{1-\nu_{j+1}}\) in every retained child. To keep the green threshold errors as stated one may sharpen this: \(E_i=O(T_j)\) implies minimum \(O(T_j)\) since \(T_j\ge p^{1-r_*}\). Choose such a minimum on another child as the fixed partner. The omitted cost is \(O(T_j)\), and the green threshold is preserved. A direct green child at this stage would contradict that threshold, as in the original proof. Keep at least \(p^{1/10}\) children with only the one label z in common.

The resulting \(b_0\) levels require order greater than \(p^D\) by the same disjoint-leaf count. Hence a green path costs less than \(p^{1-\sigma}/2\). Varying the bounded support proves the claim. The order bound on that support can depend on h, so this proof **alone** does not allow a growing h.

## 3. All true two-contact minimum prices in polynomial volume

There is also a useful consequence that does not require a small signed menu in advance. Let a 2-connected simple dyadic-free G of order at most N have circumference c tending to infinity, order at most \(c^D\) for fixed D, and at most \(c^{.0005}\) low sites. Let W be any proper connected region with contacts x,y and all internal G stars, traversable between its contacts and with a true exterior x,y passage. Its minimum x,y passage cost is at most
\[
                               c^{1-\rho_D}
\]
for fixed \(\rho_D>0\), simultaneously for all such W. More generally the same estimate holds after deleting at most \(c^{.0005}\) other physical edges if the region and its exterior passage survive, with connectedness only needed for their component.

Use [the physical split](gap_isolation.md#1-distances-inside-a-region-with-boundedly-many-exits). Split x into two vertices according to the inside and outside edges. Since y separates the copies, no simple cycle contains both. All simple cycles therefore project simply to G. Every terminal passage between the copies identifies to a simple cycle of G and so has length at most c and is not dyadic. It contains a full x,y passage of W. In the split graph the excess of the available price interval is nonpositive. There are at most \(3c^{.0005}+2\) low sites and the order is at most \(c^{D+1}\) for c large. The split costs one site, permissible on a growing sequence since the order comparison then has \(N=\infty\). Apply the first conclusion of [signed growth](geodesic_power_growth.md#1-statement) at scale c. Taking \(\rho_D\) smaller than its exponent proves the bound. For a version normalized by an upper scale P rather than c, use directly \(c\le P,\ |G|\le P^D\) and the degree hypothesis at P.

In particular all slots of an ordinary opening at a common logical scale M have true minima at most \(M^{1-\rho}\) if the enclosing physical raw graphs have polynomial order in M. The two poles of a slot have a genuine exterior on a circuit, and the [true circuit price bound](nearly_linear_prices.md) allows \(P=M\log^{O(1)}(2M)\), with an exponent decrease absorbing the logarithm. Each proper raw contained in one of these slots also has minimum bounded by the slot minimum. This does not charge a sum along an arbitrary long ordered list, nor an unenclosed root with no real exterior.

[Finite controls](check_geodesic_power_growth.py) and [receipt](check_geodesic_power_growth.txt) test the short-ear metric, original versus re-cut label coordinates and exponent accounting. The [earlier local controls](check_cheap_terminal_marker.py) address the associated two-core and ladder geometry. They do not certify the recursive proof or its comparison inputs.
