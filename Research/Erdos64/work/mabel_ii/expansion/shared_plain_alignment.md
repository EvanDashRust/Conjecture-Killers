# A positive density of private physical tripods forces local alignment

2 January 2027 UTC. This concerns a compact cycle **without** the increasing-sequence hypothesis of the marked terminal descent. In the mixed span case we keep the short arc to one of the two extra tips during edits. If two different starts use the same outside donor piece, the later local start can sometimes take a third leg toward the earlier start instead of along the original cycle. That test pays exactly twice the short leg even when the local tip itself is aligned.

## 1. Statement

Take the physical and arithmetic inputs of [the single-price arms](shared_plain_donors.md), [two external contacts](shared_plain_tripods.md), [the two-sided price test](shared_plain_cycle.md#2-positive-coverage-by-large-windows-with-many-prices) and [the nonaligned tripod count](radial_extreme_chords.md#1-finite-signed-test). Let C be a simple cycle with \(m\ge n^a\) edges at fixed \(a>0\), of ambient diameter \(n^{o(1)}\). At different starts x on C take genuine tripods with two other contacts on C, with all three tips different, interiors avoiding C and different tripods disjoint off C. The initial leg from x to the center has \(d_x=1\) or 2 edges, and the other two have lengths through \(n^{o(1)}\). Each site of C is used as a later contact at most \(m n^{-\sigma}\) times at fixed \(0<\sigma\le a/10\). A site may be another start.

For every fixed \(c>0\) there exists a fixed \(\gamma>0\) such that, except for at most cm starts, the contacts occur in one of the two cyclic orders
\[
                  x,\ p,\ q,\qquad
              \operatorname{span}(x,p)=d_x,\qquad
              \operatorname{span}(x,q)\le m n^{-\gamma},        \tag{1}
\]
using a single direction and its initial spans from x. In particular almost every such tripod is aligned in the indicated sense up to an arbitrary vanishing error by a slow diagonal. This does not give one fixed exponent uniformly at vanishing errors.

## 2. One local tip and one external donor

First consider the [cycle test with two exits](shared_plain_tripods.md#1-statement), changing the geometry so just one later tip q lands on the external donors. The other tip p is on the cycle, with circular separation from the start x at most \(u=m n^{-\beta}\) for fixed \(\beta>0\). Here m is the initial order; the same absolute u is used throughout the transfers. All old contacts off the cycle, support and price hypotheses still apply at q. Allow arbitrary repetitions of p on the cycle. We claim this too is impossible for a positive fixed fraction of starting positions, choosing the fixed donor-volume margin \(\delta\) small enough also in terms of \(\beta\).

Track for each record the whole short x,p arc. Use the original assignment, density and reserve parameters in [the single-price calculation](shared_plain_donors.md#3-middle-positions-with-fixed-price-arms) and [the two-exit proof](shared_plain_tripods.md#2-through-the-first-stop), with \(c_0=c\). The initial bounded cost need cover just \(d_x\) in the present argument. Take \(g\ge 2000\) and large enough for the middle-position test. For the finer stops use \(G_{20000}\), and in the parameters of the density iteration decrease \(\xi_J\) so that
\[
       154\sum_{j=0}^J\xi_j+110000\max_{0\le j\le J}\xi_j
                           <\beta/2,
                   \qquad\delta=a\xi_0/10 .
\]
Thus at every current order M with scale \(s=M^{\xi_j}\), using s for the panel parameter denoted by p in the cited proofs, we have \((1+u)s^{101002}=o(M)\), decreasing the exponents also as required there for the constant term.

Charge every still tracked arc touching an endpoint of any inserted edge or the bounded reserve, as in [the whole-arc transfer](expander_cycle_tips.md#3-move-to-a-denser-cycle). This costs \(O_g(1+u)\) per site since its starting positions are different. Any remaining arc survives intact or is on just one member of the symmetric-difference decomposition at its first loss. Its two contacts remain distinct. The four relevant orders are the current cyclic order, the first stop and the two continuations. A reversed arc still contains the same p and x with the same displacement up to sign. All added costs from these charges are \(o(M)\) at their respective stages. Continue to clear all open tripod and donor-block hits as in the earlier proof.

At the first stop require density measured in **intact arcs**. Use just the x-to-q arm for the middle tests, which never uses the branch to p. Discard any tracked arc meeting a panel seam at any of the successive levels. These costs total \(O((1+u)s^{101002})\) by the panel counts and distinct starts. At the finer stops discard panels as in [the simultaneous assignment](shared_plain_tripods.md#3-two-simultaneous-label-assignments-per-record), keeping whole panels that still avoid the reserve network. This gives the same lower bound \(M/s^{2003}\) if too many intact records survived. One may assign just the label at q. Keep the same subdivision of assigned donor blocks into short pieces of order at most \(\lceil s^{5000}\rceil\).

In each good-position test now take the full panel graph with **both** tips x,p and the entire tripod to its indicated donor piece. The total and individual price bounds are unchanged because adding the p branch costs only \(s^{o(1)}\) per record and p lies inside that panel. For the gcd check, assume all actual differences at this panel vanish, or have common gcd larger than g. There are at most two records to any one short donor piece.

Indeed if two same-direction records have \(x_i<x_j<p_j\) in the panel order, take the j center with its two legs to \(x_j,p_j\). Its third leg goes by q to the common piece, through the piece to the other q, then via the i center and i spoke to \(x_i\). The donor portion may be trivial. This is a genuine tripod off the panel with \(x_j\) the middle contact. The three individual replacements, taken separately, give twice \(d_{x_j}\) in the subgroup generated by the changes. This contradicts the gcd premise. The reverse direction is identical, so only one per direction survives. In particular no bound is needed on the number of different records having a given local p.

Thus the loss from these bad panels is at most twice the short-piece count. The [two price classes and the common correction](shared_plain_tripods.md#4-enough-different-prices-from-one-chosen-leg-per-record) apply with just the x,q arms for counting prices, retaining the whole menus for their common divisor. At the two finer stops even the old p positions are still on the same intact panel. The first-stop contradiction and the cycle density recursion transfer the entire tracked arcs as above. The original loss of \(\zeta M\) at the first stop is the only fixed-fraction loss besides vanishing costs. This proves the mixed statement.

## 3. Choosing a common span threshold

Write \(r_1\le r_2\) for the two circular distances of the other tips from x. By [the two-external argument](shared_plain_tripods.md#5-long-spans-on-a-compact-cycle), with exception allowance \(cm/4\), we can assume \(r_1<m n^{-\theta}\) for a fixed \(\theta>0\). Decrease \(\theta\) below \(\min(a,\sigma)/10\).

Next use the mixed result of §2 at length exponent \(a/2\), density \(c/100\), landing exponent \(\sigma/4\), and near exponent \(\beta=\theta/2\), giving an allowance \(\delta>0\). Choose
\[
                  0<\gamma<\min(\delta,\theta,\sigma,a)/20 .
\]
Suppose \(cm/4\) starts with the indicated bound on \(r_1\) still have \(r_2>m n^{-\gamma}\). Take a cyclic interval of length between \(m n^{-\gamma}/4\) and \(m n^{-\gamma}/2\) on which at least \(c/8\) of the positions are such starts, omitting the collars of size \(m n^{-\theta}\) at both ends by the same averaging. The near tips are on that interval, the far tips off it.

Close using a shortest connection between its ends of subpower order and split at all its visits as in [the long-span calculation](shared_plain_tripods.md#5-long-spans-on-a-compact-cycle). Pay the extra \(O(m n^{-\theta}+1)\) starts per visit for the near arcs touched. The charges to the open tripods and to the far donor contacts are \(o(m n^{-\gamma})\), as are these collar costs. Discard gaps below \(m n^{-2\gamma}/4\) in length. Some remaining gap closes to an actual cycle of length \(M\ge m n^{-2\gamma}/4\) with at least \(cM/100\) valid starts for §2. The nearer separation still satisfies \(m n^{-\theta}\le M n^{-\theta/2}\); only the far tip lies on the external donor. The donor volume, after removing sites hit by the return, is at most \(m\le M n^\delta\). The multiplicity bound and the subpower count of fragments fit since \(M\ge n^{a/2}\). The contradiction proves \(r_2\le m n^{-\gamma}\) outside at most \(cm/2\) original exceptions.

## 4. Three local contacts

Divide the original cycle into panels of \(\lfloor m n^{-\gamma/2}\rfloor\) edges with one shorter remainder. Trim starts within \(m n^{-\gamma}+1\) positions of a panel end and those on the remainder. This costs \(o(m)\). All three tips of each remaining record are strictly inside the same panel. Suppose at least \(cm/3\) of these records fail (1). Use full panels having at least \(c/10\) times their length in failing starts. They cover a fixed positive fraction of m.

At every such panel of length l, use its whole terminal-price menu with its selected tripods. Its maximum is at most \(l n^{o(1)}\) by the count of starts and the price bound on the legs. Its difference gcd is positive and bounded by a fixed large g depending only on c. Otherwise every signed sum of price differences misses \([1,g]\). A middle start is impossible by the three single substitutions. An extreme start not satisfying (1) has local middle leaf at displacement different from its initial leg, since both later tips lie on the panel within the required short radius. Use [the nonaligned bound](radial_extreme_chords.md#1-finite-signed-test) with the two orientations, which would give at most \(1000(1+l/g)\) such starts. The hypotheses there hold literally. Every new comparison including a reversal uses only the disjoint tripods inside this full panel. Choose \(g>10^6/c\).

The excess cardinality is at least \(l n^{-o(1)}\). In each tripod some pair of legs has price different from its span. Otherwise the two distances through the middle leaf would overcount the extreme pair by twice a positive leg. Use a pair involving the start x if possible. Among these occurrences take one of the two orientations in which x is the left endpoint, at a factor two loss. If neither pair involving x changes the price, both other contacts are within \(n^{o(1)}\) positions of x, so at most \(n^{o(1)}\) starts can have the same left tip of the changing pair. Use the larger class, keeping one per left tip. The resulting ears are private, off the panel except at their two ends and have at most \(n^{o(1)}\) distinct individual prices. The [short-change estimate](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) proves the claimed excess on this subgraph.

Apply [the positive-coverage proof for larger windows](shared_plain_cycle.md#2-positive-coverage-by-large-windows-with-many-prices) at \(\sigma'=\gamma/3\). Its proof permits the weaker excess ratio \(n^{-o(1)}\) here because the difference gcd has already been bounded independently. Indeed at its stop the normalized common class has excess at least \(M^{1-\chi/2} n^{-o(1)}\) if the specified number of covered edges survives. All endpoint inequalities have fixed exponent slack. The unchanged intervals and all alternatives are private across panels, even after maximizing and transfer. This contradiction leaves fewer than cm exceptions overall, proving §1.

[Controls](shared_plain_alignment_check.py) and [receipt](shared_plain_alignment_check.txt) test the two-contact donor prohibition, orientation rule, differing-span alternatives and scale losses. The proof does not assume that an asserted positive density of these private tripods occurs in a minimum.
