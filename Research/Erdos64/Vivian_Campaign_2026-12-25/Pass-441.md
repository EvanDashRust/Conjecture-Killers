# Pass 441 — Physical long-ear isolation and complete-support price forest

29 December 2026 UTC. **Written direct physical reduction.** This uses Mabel's [terminal-omission estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/terminal_omission.md) and the finite [physical exact-cell dichotomy](https://github.com/EvanDashRust/Conjecture-Killers/blob/3e241647dea74c71babf09233eca74a5c65f6d7a/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-440.md). In a maximum **vertex-disjoint packing** of cycles, the graph outside the packing has bounded circumference. This observation gives a particularly simple inter-path separator and, unlike a single longest-rim argument, a direct contradiction in the exact-cell branch by adjoining internal cycles. No V or W assumption is used. Independent changing supports in the remaining branch and an upper order bound remain open.

In this pass use the maximum packing \(\mathcal C\) of vertex-disjoint physical cycles of length at least \(L\), of **either parity**. Write \(A=\bigcup V(C)\), \(m=|A|>0\), \(q=|\mathcal C|\). Thus \(q\le m/L\). Work in an actual one-defect minimum \(G\), with at most one deficient vertex of degree two. The graph \(X=G-A\) has no simple cycle of length at least L: such a cycle could be added disjointly. In particular its circumference is less than L, even for odd cycles. Each individual C is a longest physical cycle in G with all other packing rims removed, since replacing it by a longer cycle (of any parity) would improve the packing. The maximum circumference of G is at most m.

## 1. Price the whole support, including its damage

Let \(U\) be an actual connected proper two-contact support from distinct tips \(s,t\in A\), with no other A site, and all its open physical sites outside A. Do not use rim edges. Let p be its true maximum through length. Write z for the number of nonterminal sites of degree below three in the retained support, **plus** the number of incidences at the two terminals (an upper bound for the number of additional sites damaged on deleting them).

Fix the first and last edges of a longest \(s,t\) passage and remove the terminals. The remaining component is off A and has circumference less than L; all further degree deficits are counted in z. Its true longest path between the selected inner ends is \(p-2\), by substitution with the two fixed edges. The auxiliary connected estimate (2) of terminal omission and restoration of those two edges gives an actual interval \(I=[a,b]\) of passage prices with
\[
                 b-2a\ge c p-C(L\log(2L)+z+1) .                 \tag{1}
\]
Here c,C are absolute positive constants, incorporating the harmless fixed shift; take p sufficiently large that the inner ends are distinct. For a complete physical two-contact component with full interior (no original defect), degree at either terminal is at most two by the smaller one-defect comparison: a larger terminal degree, restoring both contacts and pruning a possible other leaf, gives a smaller witness. The two contacts may be high elsewhere, hence degrees must be taken in the support. In this complete case z≤4. The strict order comparison is allowed since all other rim sites are omitted. The positive price interval in (1) is available at *the original two tips*, not a path in a contracted graph.

**Forest test.** Consider any bank of such supports, with private open interiors and no intersections except possibly common rim tips; edge sharing is excluded. If every p is at least T, and every \(C(L\log(2L)+z+1)\le c p/2\), there are at most
\[
                              O(m/T+q)                          \tag{2}
\]
members. There is no upper price bound and no need to sort p into dyadic classes.

Indeed divide each rim into vertex-disjoint consecutive bins of at most \(\lfloor cT/8\rfloor\) sites, so the number of bins is \(O(m/T+q)\). If a support has both tips in one bin, close its interval with the bin arc; its positive excess \(cp/2\) pays the arc, producing a dyadic cycle. So no loop is possible in the multigraph on bins. Any simple multigraph circuit, a parallel pair included, lifts by choosing a genuine through price in every support interval and the actual bin subpaths joining the respective tips. Those bin paths are disjoint in distinct bins, with a trivial turn permitted at a common tip. Each selected support is private off A. Thus the real cycle interval has excess at least the sum of its support excesses minus the total bin turn length. This is positive since every support has excess at least cT/2 and each bin turn costs at most cT/8. Its minimum is at least three because every choice is an actual simple physical cycle (a bare double edge is not allowed). Hence it hits a dyadic. The projected multigraph is a forest, proving (2).

In particular the number of long complete two-contact components of \(G-A\) with-through maximum \(\ge C_1 L\log(2L)\) is \(O(m/T+q)\) at any cutoff \(T\ge C_1 L\log(2L)\), discarding a possible component containing the original defect. This is an unrestricted physical long-ear estimate for **complete sides**, not for arbitrary selected paths. More generally in a large bank of chosen private long supports not falling under (2), the remaining supports must have damage \(z=\Omega(p)\). No upper bound on the largest through prices is needed for this diagnosis.

## 2. An inter-path vertex cut from small physical circumference

Here is a purely topological lemma, valid for any finite graph X of circumference less than L, \(L\ge3\). Take k disjoint physical paths \(P_1,\ldots,P_k\) in X. A link has tips on two **different** \(P_i\)'s, open interior avoiding every \(P_i\), and no designated path edge. In any family of vertex-disjoint such links (including tips) there are at most \(Lk\) links.

Project the family to a loopless multigraph with paths as its k vertices and one edge per link. Every simple multigraph circuit of distinct vertices, including a parallel pair, lifts to one genuine physical cycle in X: along a visited path use the unique segment between its two selected link tips. The private links avoid all designated path interiors, the path segments are on distinct paths, and all tips of the original family were distinct.

In each nonbridge block of the projected graph, any two incident edges at one vertex are on a common simple circuit of that block, since deleting the vertex leaves its other neighbors connected; two parallel edges already form a digon. Therefore **any two corresponding tips in this block on the same physical path have distance less than L** along that path. Otherwise the lifted physical cycle would contain that segment of length at least L. Distinct tips give degree at most L at that block vertex. Bridges satisfy the same bound. The sum of the vertex counts of nontrivial blocks is at most twice k (the block forest has \(\sum(|V(B)|-1)=k-\#\text{components}\)). Consequently the total number of edges is at most Lk. We used the circumference of X, not the lengths of the paths or an assumed degree of their joints.

Apply the vertex nonzero-path theorem [Chudnovsky, Geelen, Gerards, Goddyn, Lohman and Seymour](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf#page=2), as in [Pass 440](Pass-440.md#6-starting-from-an-arbitrary-physical-longest-cycle). In X delete the path edges, take all designated path sites as terminals, colored by their path index, with oriented potential differences as labels. A nonzero terminal path between unlike colors is exactly a proper inter-path link (if other terminal visits are allowed, trim at consecutive different hits). The lemma bounds the disjoint packing, so there is a set \(Z_0\) of at most \(2Lk\) vertices hitting **all** such links. This is a vertex separator, not a count of incidences. It works with arbitrarily high degrees in X.

If a vertex of \(Z_0\) lies on a designated path, add to it all sites of that same path within L steps on either side; do the same for an exceptional vertex on a path whose original degree is below three. The padded separation set Z costs \(O(kL^2+L)\) when there is at most one original exception. Any surviving pieces of the same P separated by this gap cannot be joined by a proper path in \(X-Z\) missing the retained pieces internally. Such a path plus its segment on the **original** P (regardless of the deleted sites) would be a simple cycle of length at least L inside the original X. Links between pieces of different P's were already hit by \(Z_0\). The remaining linear pieces, ignoring empties, have total order at least the original total minus \(O(kL^2+L)\), and their number is \(O(kL+1)\). A singleton may be treated as a label, at the same order of extra cost.

Every proper return off the retained line pieces now has both tips on the same piece. Its span there is less than L by the same physical-cycle test. Thus we have achieved a **bounded return decomposition of a union of very long physical paths** in the small-circumference complement of a packing, with a cut controlled by the number of paths rather than their total length. This step requires no patch theorem, raw interval, arm-price estimate, or high-degree threshold.

## 3. Apply the cut to a bank of long ears

Return to G and the maximum cycle packing. Suppose there is a bank of k vertex-disjoint A-ears, with distinct tips included in disjointness and each having length at least D. Choose such a bank of **k** ears maximizing their total length while keeping the lower length condition. They have mutually disjoint interiors in X and no other A contacts. Call their interior paths the original \(P_i\). Each has at least \(D-1\) sites. Let R be the total order of the pieces remaining after Section 2, and f the number of pieces. Put all A, cut sites and original exception, if any, into the label set H. Then
\[
          R\ge k(D-1)-O(kL^2+L),\quad f=O(kL+1),
               \quad h=|H|\le m+O(kL^2+L).                       \tag{3}
\]
Labels include every original path site that was removed.

For a proper return between sites of a retained piece, its open interior avoids all original path sites and A (because it avoids all retained pieces and H). Its length cannot exceed the span on that piece: a longer replacement would preserve the original ear's two fixed A tips and its disjointness from the others, increasing the maximizing total. By Section 2 every span is less than L. These are exactly the hypotheses needed in the bounded-return argument of Pass 440, with the original longest-cycle maximality replaced by this simultaneous path maximality. For its exact-cell decomposition, a longer replacement is forbidden by the same condition; the strict order comparisons omit real A labels and all other retained regions. Full stars are restored off H, with no degree cap. The proof of the terminal service count uses intervals on the paths and not any closing cycle of their own, so applies to this family of f line pieces, with the image count capacity term \(O(fK)\) rather than the closed-rim count. Private regions of the line pieces have their open interiors outside A.

Take \(B=L\), \(S_B=(B+1)2^B\), a power cutoff K satisfying \(S_B=o(K)\) and \(K/(B+1)\to\infty\), and let \(J=1+\lceil\log_2(2m^2)\rceil\) bound the power exponents. Fix a sufficiently small absolute \(c'>0\) from Pass 440 and require \(g=\lfloor c'K/\log(2K)\rfloor\ge L\). We use the following asymptotic scale conditions:
\[
 \begin{split}
   &D/L^2\to\infty,\\
   &(m+kL^2+L)\left(B^2J+BK\log(2K)\right)=o(kD),\\
   &B fK=o(R).
 \end{split}                                                     \tag{4}
\]
The last follows from the preceding two if we use the artifact upper bound on f in (3), but is stated explicitly for the image test. We use actual power prices of the host bounded by its longest physical path (at most the square of its circumference, hence at most \(m^2\)). If K exceeds that physical cap the same image estimate still holds but the scale conditions are stronger.

**Conclusion A.** Under (4), it is impossible that all the proper returns of the surviving pieces are exact (price equals physical span along the reference path). Indeed the finite exact-cell theorem gives \(\Omega(R/(B+1))\) private power arms from bases on those pieces with selected price exceeding K. Exactly as in that proof, prescribing their real final exits gives a long maximum; a complete arm has bounded end damage, and an unused-branch spare arm has at most \(2S_B+3\) damaged sites after terminal omission. Every such region's interior is off A, so its circumference is **already less than L**. Consequently the price estimate of that theorem applies with internal-cycle cutoff g, because \(g\ge L\). The long supports give real intervals of signed cost at most \(-cK/2\) for an absolute c after changing constants, and pairing successive starts in \(O(R/K+f)\) disjoint rail bins of size \(cK/4\) yields private power openings (or an old dyadic if the labels coincide). The fixed-power projection on at most h labels bounds these pairings. Its total error \(O(R/K+f+hJ)\) is \(o(R/(B+1))\) by (4) and our cutoff choices. This contradicts the service count. Equivalently the internal-cycle alternative of Pass 440 would add a cycle of length at least L away from A, which is impossible in the maximum packing.

**Conclusion B.** There is a quantitative supply of independent bounded shortenings. In the bounded-return decomposition of Section 2, use the nonexact resource spans of Pass 440 Section 5 (now on the retained line pieces). Choose a maximal family of disjoint closed spans of nonexact resources with count u. Each contains a genuinely shorter proper return, giving an independent choice between the real return and the physical interval. The difference is a positive integer at most B=L, and the open supports are private, since the resources are distinct components or actual chords. Put into H all closed spans enlarged by B along their own pieces. This adds \(O(Bu)\) labels and loses the same number of sites, increases the number of linear pieces by \(O(u)\), and kills every nonexact contact. The surviving components still have their contacts within one retained piece (a padded cut cannot be straddled by a return of span <L); no new path through a deleted label is allowed. We can apply the exact-case contradiction again if
\[
                         u=o\left(\frac{R}{B^3J+B^2K\log(2K)}\right).
\]
Thus in any growing regime satisfying (4) the surviving path bank necessarily supplies, along a subsequence excluding this smallness,
\[
                    u=\Omega\left(\frac{R}{B^3J+B^2K\log(2K)}\right)
\tag{5}
\]
independent bounded shortenings. In fact the explicit error inequalities in Pass 440 give an analogous fixed small constant threshold after their constants are fixed. Distinct shortenings on different original ears cannot share the removed label set, by construction. Each alternative can be made independently on its own original ear, and its length change is measured in actual edges. This is a physical no-raw replacement for an unconditional "adjustable patches along every long ear" assertion: it yields many disjoint varying sections in a dense large bank of long paths in the packing complement, but does not yet place one on every long ear, nor give the required compatible complete power arms between successive changes.

For context, one may choose L growing sufficiently slowly, with K a power much larger than \((L+1)2^L\) but still subpolynomial in m, and attempt to use (4) on very long dense ear banks. The bank length D and count k must really satisfy (4); a bank of merely long-span short chords need not do so. The earlier physical tile inequality produces nonlocal *edge-disjoint* crossings, and the Pass 440 bin cut makes vertex-crossing alternatives, but neither alone supplies the long paths required here.

## 4. Verification boundary

The finite control enumerates cycles on small physical path/link projections and tests the block-degree charging, gap padding, and positive-surplus bin forest arithmetic. It does not prove the nonzero-path theorem, the damaged margin, any effective order cap or the conjecture itself. The exact branch above is eliminated because of **maximal packing and the absence of internal cycles of length at least L**, not because a general ambient-order-to-packing ratio or absolute cutoff has already been found. The next tasks are to pay for changes using genuine arms or independent menus on enough full ears, and to treat short physical crossings across a long span.

## 5. Reassemble isolated segments to diagnose the damage budget

The same separator gives another alternative that does not assume exact pieces. For each retained segment S of an original ear, take its induced physical region consisting of S and all components outside the retained segments and H having contacts in S. Every such component has contacts in at most one retained segment, by the inter-path cut and the padded-gap test of Section 2. Include all its incidences to S. Ignore components having no surviving segment contact. Include every edge between sites of S. Call the connected regions \(W_S\); they are vertex-disjoint and avoid H. In particular they contain no discarded portions of any original ear, and no A vertices. Their only missing original incidences are to H. Put \(z_S=\#\{\text{sites of degree below three in }W_S\}\). Every such site has an actual missing incidence to H, since the old possible defect was moved into H. The same result below would hold with the number of all stars losing incidences, which only increases the charge.

Let \(l_S\) be the length of the retained segment. It is exactly the terminal maximum of \(W_S\), for a longer actual replacement could improve the original maximizing ear bank. The circumference of \(W_S\) is below L since it is in X. For nontrivial segments apply the auxiliary connected version of terminal omission directly, not a comparison on folded label menus. It gives an actual terminal interval with signed cost at most
\[
                        C(L\log(2L)+z_S)-c l_S .
\tag{6}
\]
A singleton contributes no path cost and can be omitted from the list. This use of the connected estimate imposes no two-port degree restriction on the ends of \(W_S\); the loss is charged by the actual degree deficits in that graph.

For original ear i, let \(\ell_i\ge D\) be its length including the two edges at its A tips. Let \(f_i\) count its retained segments, \(Z_i=\sum_{S\text{ on }i}z_S\), and \(g_i=\ell_i-\sum_{S\text{ on }i}l_S\) count the original unit edges between the retained stretches and the two A tips. The original gap paths are kept, including actual cut sites; no folded label paths are imported into these routes. Every combination of segment prices is physically realizable with those unit gaps. Indeed the \(W_S\)'s are disjoint outside H, meet the original retained segments only in their own, and contain no discarded path sites in H. The original unit gaps of different ears are private, since the originally chosen ears are vertex-disjoint. Thus an interval between the **original A tips** of ear i has excess at least
\[
                c\ell_i-C'\big(f_i L\log(2L)+Z_i+g_i+1\big)
\tag{7}
\]
after increasing the absolute constant. This is an exact simultaneous serial sum of the real segment intervals and the original gaps, not a path in the graph with H folded.

The aggregate overhead apart from degree damage is
\[
       \sum_i \big(f_i L\log(2L)+g_i+1\big)
                    =O(k L^2\log(2L)+L\log(2L)).
\]
Here \(f=O(kL+1)\) by (3), and \(\sum_i g_i\) is at most a constant times the total removed path sites plus number of retained segments plus k, hence \(O(kL^2+L)\). In a regime \(D/(L^2\log(2L))\to\infty\), if \(\sum_i Z_i=o(kD)\), at least half the k ears have error term in (7) at most \(cD/2\). Each supplies an actual interval of excess at least \(cD/2\). Project those whole independent ear supports onto bins of size \(\lfloor cD/8\rfloor\) on A, and apply the same forest calculation as Section 1. This bounds their count by \(O(m/D+q)\). Therefore in a regime with
\[
             D/(L^2\log(2L))\to\infty,\qquad k/(m/D+q)\to\infty,
\]
the long-ear bank after the inter-path cut must satisfy
\[
                            \sum_S z_S=\Omega(kD).
\tag{8}
\]
In particular there are \(\Omega(kD)\) **distinct actual damaged physical sites adjacent to the label set H** in these private regions (each counted once). This is a genuine supply of boundary contacts, complementary to (5). It is not a guarantee that those sites are on the reference paths: some can be in components hanging at a joint. The next transfer must move them onto useful private arms or independently adjustable sections without using the same component twice. Merely counting the number of label vertices instead of the actual damaged sites in (6) would be invalid.
