# An extremal gap cannot have a sharp interval of repeated exits

29 December 2026 UTC. This extends [the limiting one-third argument](strict_third_gap.md) to a positive extremal gap with arbitrary slack above the witnessing path, provided the same local geometry occurs. In particular the proof here does not require the upper endpoint of the gap to be nearly the longest price.

## Extremal normalization

Use all sequences of finite simple 2-connected dyadic-free graphs of order at most N, with two specified terminals, maximum terminal length \(p\to\infty\) and \(o(p)\) bivalents. Let \(\rho\) be the supremum of the limit superiors of a gap divided by p in these sequences. Assume \(\rho>0\), and take an extremizing sequence with gap \(g=b-a\) between actual successive lengths, \(g/p\to\rho\). The initial price is negligible by [physical detour divergence](physical_detour_diverges.md), and diagonalization gives such a sequence.

If a connected physical subgraph of the same hosts has \(o(p)\) sites of degree below three and terminal maximum \(p'\le p\), every internal gap of its genuine terminal spectrum is at most
\[
                                \rho p'+o(p).                   \tag{1}
\]
Indeed, on the chain of blocks between the terminals, every internal gap is at most the largest local gap. Increase the component prices one at a time through consecutive choices, reaching the full maximum from the full minimum. Each hanging part off the chain costs a deficient site by the [usual one-defect comparison](general_signed_distance.md#the-chain). Thus each nonbridge block has \(o(p)\) bivalents, counting also its two chain ports. A violation of (1) would be witnessed by one block with its own maximum at least a fixed positive fraction of p, contradicting the definition of \(\rho\). This is uniform over the possible subgraphs by subselection.

## Forbidden geometry

Take P of length b. Suppose a fixed interval of normalized positions \(t_*+u,\ 0<u<d\), oriented along P after reflection if necessary and using g as the unit, has the following properties.

* A single actual site H outside this interval is the only target of all sufficiently short shortcuts from each closed positive-length subinterval. As in [the one-target statement](gap_shoulder.md#statement), the threshold may be any respective fixed positive fraction of g.
* The direct test from \(t_*+u\) to H, or the reversal with one fixed auxiliary P-ear E of length \(o(p)\), has base saving \((1+u)g+o(p)\), from which one subtracts the chosen arm price. In the direct case H is earlier. In the reversal case the order is \(L<t_*+u<M<H\) with L,M the E tips in normalized coordinates. Positions of H and the auxiliary tips stay outside every tested closed subinterval by positive normalized margins. Such a test uses the part of P to the right of the variable tip throughout the interval, possibly in reverse. Every tested arm must be internally off P and E.

We prove that this geometry is impossible. By [gap isolation](gap_isolation.md) choose one shortcut to H at \(u=o(1)\) in this interval of price \(o(p)\), starting sufficiently slowly toward zero. In the reversal case the shortcuts have disjoint open interiors. To justify this last assertion without an assumption on the price of any connector, fix the starting parameter \(u>0\) first. An interior hit on E would supply short P-ears to its two tips. Both have positive normalized separation from this start, hence both are shortcuts to sites other than H, impossible. Now use a diagonal choice.

Write \(E_0\) for this new ear. The direct substitution or the two-ear reversal gives a terminal path of length \(a+o(p)\) retaining every fixed closed subinterval eventually. The open parts of \(E,E_0\) are to be protected throughout.

## Disjoint sections with just one exceptional outside site

Choose any fixed k disjoint closed positive-length subintervals of \(0<u<\min(d,1/2)\), separated by positive distances, and let \(I_1,\ldots,I_k\) be their rounded P intervals. There are vertex-disjoint connected graphs \(U_j\) containing the \(I_j\) with their edges such that

1. each \(U_j\) meets P only in \(I_j\) and misses the protected open parts;
2. with the original edges from \(U_j\) to H counted, at most \(o(p)\) sites in all the \(U_j\) have degree below three.

Here and in the rest of this proof k is fixed before tending to infinity in p.

For each pair j,l take a minimum separator \(Z_{jl}\) between \(I_j,I_l\) on those rails and all off-P vertices excluding the protected open parts, allowing hits at the rails. It has bounded order by the [bounded rail rank proof](gap_rank.md#2-bounded-rank-when-the-targets-are-distinct). Indeed trimmed crossings are proper P-ears of length at least the linear rail separation since the spans are below g. In the proof of the bound, use the components off both rails in the original graph G, ignoring at most three exceptional components containing other P sites when applying the two-contact argument. The bound therefore applies even before forbidding protected sites. Use **the same** separator for l,j. For each of its sites x off P there is a reserved portion from x to \(I_l\) missing the separator elsewhere, off P up to its last tip, and disjoint after x from everything reachable from \(I_j-Z_{jl}\) without the separator in that pair graph. Indeed use a maximum disjoint linkage of the two rails trimmed at both ends. Each member uses just one different separator site.

Fix j, take \(Z_j=\bigcup_{l\ne j}Z_{jl}\), and put
\[
         Y=(V(P)-V(I_j))\cup \operatorname{int}E
              \cup\operatorname{int}E_0\cup Z_j,\qquad T=I_j-Z_j.
\]
Omit E if absent. In \(G-Y\) keep all components meeting T. These retained sets for different j are disjoint. A common vertex would give a connection off P between the corresponding intervals missing their common separator, by following paths out to first P contacts.

The rank of accesses from T to \(Y-\{H\}\) is \(o(p)\), allowing repeated last sites but disjointness otherwise. Suppose instead there is a linear family. Omit small fixed fractional endpoint strips, retaining a linear family. Use [the simultaneous shortening proof](gap_rank.md#3-simultaneously-shortening-the-arms) with T in place of I. We detail each difference.

* There are boundedly many distinct targets in any family. For \(Z_j\) and H this is automatic. For each remaining exterior P interval or open E or \(E_0\), a sufficiently short arm would be a forbidden shortcut, directly or by continuing on the indicated ear up to a P tip other than H. Each such tip is linearly far from all starts. Hence the bounded rank argument of [the earlier separation](strict_third_gap.md#separating-the-unwanted-exterior-including-e) applies, allowing boundedly many additional missing rail sites. In that argument count as exceptional the bounded number of components meeting the unused portions of P or the protected paths. If the set of possible starts has missing sites, take its bounded number of component intervals separately.
* In the marked-path transversal proof, the rails with the last edges omitted meet T once each. The resulting long ears meet P just at their two tips. Use the original P for simultaneous substitutions on disjoint spans and for the ladder comparison. Thin each stabbed class further by the two component intervals of T holding its respective tips, and by the third-end class, which is one of the P tails, the open E or \(E_0\), or a single member of \(Z_j\). These classes are bounded in number and the third-end connector misses the two rails, even for a fixed \(Z_j\) site on \(I_j\) since the two rail segments stay in T. That connector also misses all open rungs. This gives the same bounded transversal for each fixed prefix threshold.
* Use the same single-joint test and bounded-target matching argument on the retained components after this transversal. All exterior contacts are included, including to H, since the retained sets were whole components. Thus the same fold only loses \(O(\log p)\) failures after \(o(p)\) exception costs. All surviving folds are tested with the last incidence fixed.
* The maximum price to an exterior target is at most p. For a P target this follows by substitution. For a protected interior site extend via its protected path as before. For a target \(x\in Z_{jl}\) off P, use its reserved portion to \(I_l\). That portion avoids the retained components, since each was reachable from T without \(Z_{jl}\) in the pair graph. Only one such continuation is used in a price bound. For the paired signed-interval test at a common target in \(Z_j\cap I_j\), keep starts in one component interval of T so that the connecting P arc misses the target. The thinning loss is bounded.

Consequently one may simultaneously obtain \(o(p)\)-price arms on a linear subfamily. The ordinary tail and protected targets other than H are impossible at such prices. A target in \(Z_j\cap I_j\) admits only \(o(p)\) distinct starts, since each such ear has price at least the P separation for spans below g. A target in \(Z_j\) off P also admits only \(o(p)\) distinct starts, since two of them at linear separation would have a shortening below g via that common site. This proves the rank assertion.

Now take a vertex cut of size \(o(p)\) from T to the sites in the retained graph with a neighbor in \(Y-\{H\}\). This is the same Menger use as in [the linear rank proof](gap_rank.md#1-a-short-pair-forces-linear-rank). Keep the components meeting the surviving T sites. Restore the cut with induced edges and restore the sites of \(I_j\cap Z_j\) with just their interval edges. Take the component of \(I_j\), obtaining \(U_j\). The only new losses besides H are at the cut or restored sites, since the omitted neighbors of \(I_j\cap Z_j\) were included in the separation. The sets remain disjoint. This completes the simultaneous construction.

## One narrow interval

Take fixed \(k>2/\rho\). Use intervals \([u_0,u_1]\) as above with \(u_0/(u_1-u_0)<10^{-5}\) on each, possible by taking successively smaller disjoint intervals approaching zero. Every \(I_j\) is shortest in its section by the gap. Its alternative lengths give nonnegative gains over the straight price. They can be taken independently on P, and also on the path of length \(a+o(p)\) via the protected test.

The sum of the maximum gains is at most p. In particular at least one interval has maximum gain below \(g/2\) eventually. On this interval the maximum gain must be \(o(p)\), by the gap applied to the second path with just that substitution. Fix this j on a subsequence and use its interval coordinates \(u_0,u_1\).

Apply [narrow power service](narrow_power_service.md) to \(U_j\) with the one real outside site H. Replace \(I_j\) with the resulting passage R. It has length
\[
                          n=(u_1-u_0)g+o(p).
\]
All but \(o(p)\) of its positions have power offers \(c_i\) with distinct \(i-c_i\) and with only matching conflicts. The comparison price is now \(b+o(p)\). Each offered price q at i gives a genuine new terminal path of length
\[
                            a-u_0g-i+q+o(p).                   \tag{2}
\]
The verification is exactly the [replacement-path calculation](strict_third_gap.md#the-power-test-on-the-replacement-path). It uses the direct test or E with that single offer, never \(E_0\). The error is uniform.

## Using all the choices in a single offer

Every offer in [the service proof](narrow_power_service.md#induction-invariant) may use its **whole** support, and these supports are private off the chosen passage and H except possibly for matched pairs. A direct edge is a singleton. The other cases are the unmarked hanging part with its joint and H, or an unmarked parallel branch with H and the opposite leaf omitted. In each case the designated starting site and H together with at most one additional vertex cover all sites of degree below three. No vertex with a lost incidence is included as an unmarked internal site. Keeping the entire support in the parallel case may use the same discarded branch in both offers of one matched pair, but the construction never uses any part of it in other offers or in R. All simple terminal passages in each support separately satisfy (2).

By (2) all these maxima are at most
\[
                 p-b+(1+u_1)g+o(p)\le p-g
\]
eventually, since \(b\ge3g-o(p)\) by [the contact bound](gap_contact.md). At every fixed \(\delta>0\), only boundedly many of the offers have support minimum exceeding \(\delta p\). Indeed each such support gives a genuine signed excess of at least \(c_\delta p\) for some fixed \(c_\delta>0\) by [the connected estimate](general_signed_distance.md). At three such starts within \(c_\delta p\) two offers are compatible. Their interval choices close with the intervening R segment to a simple dyadic cycle, impossible. Thus after dropping \(o(p)\) more positions the minima are uniformly \(o(p)\) by diagonalization.

Each remaining support has a choice below \(u_0g+i+o(p)\). Its prices cannot reach the upper branch of (2), namely the choices giving terminal lengths at least b. Otherwise it has a genuine internal gap at least g, since the translate in (2) for any one offer is fixed independently of its price. This contradicts (1) on that support at maximum at most \(p-g\). Hence
\[
                            c_i\le i+u_0g+o(p)
\]
at the remaining \(n-o(n)\) positions. The final [two-image test](strict_third_gap.md#counting-the-images) is now unchanged. This proves the exclusion.

The argument rules out the stated sharp geometry in an extremizing sequence. It does not establish such geometry for every positive extremal gap. All uses of complementary transits in narrowed sections depend on actual disjoint sections and on the early low route retaining those sections.
