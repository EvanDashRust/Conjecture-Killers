# The total gap bill suffices for a flexible pair of rails

29 December 2026 UTC. Written synthesis. The proof uses [relative adjustment from regular visits](relative_trail_radius.md), [sparse occupied price bins](ScaledAggregate.md) and the [charge on short residual tours](external_trail_charge.md). The last two results play complementary roles: one controls where to cut and the other controls the weight of the components that remain. This treats arbitrary order **inside** a matching of flexible sites, without any individual upper bound on the intersite gaps.

## Theorem

Take two ordered systems of n common sites as in [the relative-radius reduction](relative_trail_radius.md#inputs-and-extraction). Each intervening gap has positive integral price and the sum of all gap prices on both rails is at most \(nW\), where \(W\ge\max(2,100b)\). Here b is the local price parameter, with the individual alternatives bounded by \(21b\). Require the actual independent choices for the two passages of **each** pairing, the single-passage property, compatibility of the basic port colors and gap parities, and genuine simple realizations of the closed trails under all those choices. Assume their prices avoid \(4,8,16,\ldots\).

Then
\[
                          \log_2 n=O((\log_2 W)^{34}).              \tag{1}
\]
The extreme sites need not agree before the reduction, and the gap prices, their positions and the two orders are arbitrary. This statement uses a **sum** upper bound. We make no claim that the prescribed orders have a common-endpoint rectangle with a uniform bound on every gap.

### Passing to relative accuracy

Suppose that the ratio in (1) is unbounded. Pass to a sequence with that ratio tending to infinity. Enlarge W slowly if necessary to make it tend to infinity while preserving this condition, for instance by taking its maximum with \(\log_2(2n)\). Choose \(U\) the least power of two at least \(8b\), and \(G=128U\). Apply the [regular-site extraction](relative_trail_radius.md). Its size test holds. We obtain a compressed graph H of \(N\ge n/(1000G)\) sites on two spanning paths with common endpoints. Gap identities, including those of parallel edges, are retained. H is connected and even. Every nonempty proper site set missing the two common ends has at least four edges leaving it, two from each spanning path.

Keep original price units. The fixed gap reference is now the sum through the omissions, each using its own straight turn charge. All gaps cost at least \(100b\), the total bill is at most \(2nW\), and the remaining turns still have independent charges at most \(21b\). No shared visit through an omitted site is forced to use the other path's alternative. Set \(W_1=10^6 G W\), \(\lambda=\log_2 W_1\). Then the gap total is at most \(NW_1\), and
\[
                 \log_2 N/\lambda^{34}\longrightarrow\infty.
\]
Every closed trail of reference F realizes all even prices within \(F/K\), where we take \(K=W_1^2\) (and can increase its fixed exponent). This follows from the old visit count in the regular-site calculation, **independently** of the number of retained sites on this trail. The gap prices here are reference prices and may be half-integral. Neither the scaled projection nor the short-tour argument rounds them to integral physical lengths.

## A nested family of stopping points

Put
\[
    V=2^{\lceil\lambda^{32}\rceil},\qquad
    J=\lceil\lambda^{3/2}\rceil,\qquad
    R_j=2V^{2j+1}\quad (0\le j\le J).
\]
In particular \(R_J=N^{o(1)}\). Use the following single decreasing process. At a stage take a component with gap bill \(B\) at least the current threshold. Let P be the largest power of two at most B. Remove the edges of a closed trail of minimum reference at least P in this component. Its Euler tour is one candidate. Every step leaves an even graph, and all comparisons along the removed trail concern edges available at this step. The removed reference is at least \(B/2\), and its gap bill is at least \(B/3\), since turn charges cost at most \(21/100\) of the gap prices. Count only components with edges.

Start with threshold \(R_J\), and exhaust in turn \(R_J,R_{J-1},\ldots,R_0\). Let \(H_j\) be the graph when the step at threshold \(R_j\) is exhausted, and \(A_j\) its total remaining **gap bill**. In particular \(A_0\le A_1\le\cdots\le A_J\le NW_1\). Even the final removal has reference at least V.

The [occupied-bin bound](ScaledAggregate.md#statement) applied to the whole sequence at \(s=1\) shows that only \(o(N)\) edges have been removed. Indeed every visit of a removed trail lies in its own unit bin since its gaps cost at least \(100b\). Thus \(A_0\ge N\) for large enough N. We do **not** infer that the removed bill is negligible. Since
\[
                  \sum_{j<J}\log(A_{j+1}/A_j)\le\log W_1,
\]
some \(j<J\) has \(A_{j+1}-A_j=o(A_{j+1})\). Write \(R=R_j\), \(B_*=A_{j+1}\).

Look back at \(H_{j+1}\), choosing one Euler tour on each remaining component. If a component has gap bill at least R, it must undergo a first removal in the next phase. That removal costs at least a third of its bill. Consequently the sum of bills of all these components is at most \(3(A_{j+1}-A_j)=o(B_*)\). With \(r=2R\), call a remaining tour small if its reference is at most r and medium otherwise. Then their total references S and M respectively satisfy
\[
                        S\ge(1-o(1)) B_*,\qquad M=o(B_*).
\]
Here M denotes only a price sum local to this proof. It has no connection to a global logical circumference.

## Retain only occupied fragments on removed trails

Apply the occupied-bin theorem again, now to the **prefix** of removals ending at \(H_{j+1}\), at scale \(s=r\). Each of these removals had reference at least \(R_{j+1}/2=RV^2/2\ge rV\). For each removed trail split its cyclic list of visits into consecutive price bins of width r in cumulative reference, with the last bin possibly short. Use only nonempty bins. Keep the list of their actual visits and their intervening edges within each bin. Across the entire prefix their count t and total internal price X satisfy for every fixed a
\[
                       t=o(N/(rW_1^a)),\qquad X\le tr .
\]
Counting a bounded end charge per portion instead gives \(X=O(tr)\), which suffices. All omitted edges of these trails are the gaps between successive lists, including their closure. In particular one huge gap can pass through arbitrarily many **empty** bins for free. At most t edges are omitted. Every omitted incidence is at a list end.

Use these lists as the external axes of the [residual charge argument](external_trail_charge.md). Singletons are allowed. No site repeats within one list by the local minimum comparison with margin exceeding r. The two common end sites cost at most two extra splits or marks. At any other site visited by a list, H originally has degree four. The other visit either lies in another list or in exactly one residual component. In the second case the residual visit is a single occurrence on its Euler tour. The original graph is connected, so every residual component meets a removed trail. Indeed at least one original trail was removed since \(R_J=o(N)\). The four-edge test is always used back in H, with cut-end marks, not assumed for the residual graph after deletions. The reference and all the disjointness conditions are precisely those for actual closed trails in the original compression.

Apply that argument to H minus the omitted between-list edges. Take its exception set to be the common ends and all the list endpoints, covering all omitted incidences with \(O(t+1)\) sites. A one-position list can just be marked there. The price threshold \(r\ge100b\) and the lower gap bound hold in original units. We obtain
\[
                           S\le C\big(Kr(t+1)+X+M\big)
\]
with an absolute constant C. It matters that the multiplier on **M** is absolute. The stopping point gives just \(M=o(B_*)\); an extra factor K on this term could not be absorbed. On the other hand \(Kr(t+1)+X=o(N)\) since K is a fixed power of \(W_1\) and \(r=N^{o(1)}\). As \(B_*\ge N\) this contradicts the lower bound on S. This proves (1).

This proof applies to the independent-turn model only. Existence of many short connections in an opening does not by itself give that model. In particular it does not permit an extra route to use an internal site occupied by a simultaneously selected alternative, and it does not put arbitrary interior path vertices into the port list. The constants in (1) are not evaluated. The arithmetic here is a written deduction from the stated results and does not constitute a proof-assistant certification.
