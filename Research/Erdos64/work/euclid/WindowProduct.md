# A common owner, cut and pair in the first high window

2 January 2027 UTC. Use the actual adjusted-price window of [Vivian 952](https://github.com/EvanDashRust/Conjecture-Killers/blob/dec8ba84d4f46a76a85c6adb33e7e12b10f3eaa3/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-952.md) with [OwnerRank](OwnerRank.md). This gives a bound on how widely the window can be dispersed, and a genuine alternative between more inside prices and a wider exterior at **the same pair**. The bound retains the short-cycle codimension. It is not an absolute bound on dispersion.

## 1. Window and hypotheses

Use an actual two-class test on a connected ordinary region in a simple dyadic-free X. Each opposite pair has one or more specified actual exterior intervals \([l+e,u+e]\), common \(W=u-l\) and integer \(L\le e\le U\), avoiding the ordinary region internally. Use the adjusted prices \(\pi=p+e\) over these choices and actual proper crossings. All closed lengths here are genuine cycles. At a fixed dyadic T write
\[
           a=T-u-1-L,\qquad b=T-l+1-U.
\]
Assume there are low and high adjusted offers, separated by T as in V952. Assume \(b>\max(2a,3a-4)\). A low physical price is through a, a high one at least b, and the two classifications agree for every available shift. The hull F on all low crossings and labels contains no high crossing by [SharpHull](SharpHull.md).

Let \(\mu\) be the minimum high adjusted price. Fix an integer \(\Delta\ge0\) satisfying
\[
              \mu+\Delta-L < 2D,\qquad D=\mu-U-a .             \tag{1}
\]
Write J for \([\mu,\mu+\Delta]\) and M for the number of distinct parent adjusted offers in J. In each component Z outside F treat each fresh ordinary contact as one category and the original labels of each color there as one category. Every proper price between different categories is at least D. Indeed the opposite-color disjoint approaches in F have total price through a, and the lift must be high since it visits a site outside F. Each crossing in J has exactly one such outside excursion by (1), since every excursion in a crossing has ends of different categories. All ordinary boundary contacts are retained.

Let z count the root ordinary vertices missing an X incidence, possibly zero. Choose \(s\ge0\) with \((1+z)s<D\), and put \(r=\tau_s(X)\), the codimension of cycles through length s. A smaller charge \(z_Z\) suffices separately at each Z. Then the contributing owners all together have
\[
                           \sum_Z (r_Z-1)\le r,                \tag{2}
\]
where \(r_Z\ge2\) counts their categories. Use the one-level case of OwnerRank, taking just the owners supporting a window offer. In particular \(r\ge1\).

## 2. Products on physical pairs

For each contributing owner Z and each physical pair \(c,d\) of different categories let A be all proper inside prices at this pair. Let S be all shifts \(e+f\) obtained by taking **two vertex-disjoint flanks in F** from c,d to opposite true original labels, stopping at their first labels, with total price f, then using a specified exterior at those labels of shift e. At a contact that is already a label the flank must be trivial. These lists are nonempty by the low-witness approach rule.

Every element of the entire Cartesian sum \(A+S\) is a high adjusted price. The interior misses all flank vertices except the two designated ends. The true parent exterior can visit unused original labels but no open parent sites; the two flanks visit their own original labels only. Thus any combination is legal. In particular \(a_*=\min A,\ e_*=\min S\) satisfy \(a_*+e_*\ge\mu\).

Conversely each price in J comes from one such sum by its unique excursion. We have exact equality with the union over owners and physical pairs after intersecting with J. For any such pair with a contribution, let \(d_*=\mu+\Delta-a_*-e_*\). Both summands are individually confined:
\[
                0\le x-a_*\le d_*,\qquad
                0\le v-e_*\le d_* \quad(x+v\in J).
\]
In fact every price in \(A_0=A\cap[a_*,a_*+d_*]\) occurs with the **same** exterior shift \(e_*\) in J. Every price in \(S_0=S\cap[e_*,e_*+d_*]\) occurs with the **same** inside minimum \(a_*\). We only used \(0\le d_*\le\Delta\). These are separate realizations, and an arbitrary pair of the restricted sets may give a sum above J.

If \(\Delta\le W+1\), the outside options at that pair yield an actual interval
\[
                  [l+e_*,\ u+\max S_0]
\]
of width \(W+\max S_0-e_*\ge W+|S_0|-1\). Its prices do not depend on the inside path used. The increase costs no ordinary incidence and is not an assumed increase at any other pair.

## 3. A single simultaneous selection

1. There are at most r contributing owners by (2). Fix one owner carrying at least \(\lceil M/r\rceil\) different prices of J. For each such price choose one pair witnessing it. Keep old colors on the original labels, and color each fresh contact independently by a fair binary choice. Every chosen pair is separated with probability at least one half. Hence some **one** legal nontrivial cut inherits at least \(\lceil M/(2r)\rceil\) different adjusted offers. All other crossing pairs can use their own generic disjoint approaches and the parent banks, preserving every contact and the full old widths.

2. Let \(A_{\rm old},B_{\rm old}\) count the original labels of the two colors. The number m of eligible physical pairs over these owners satisfies
\[
              m\le A_{\rm old}B_{\rm old}
                        \sum_Z \binom{r_Z}{2}
                \le A_{\rm old}B_{\rm old}\binom{r+1}{2}.       \tag{3}
\]
Each category pair costs at most the displayed product of label counts; two nonsingleton categories must be of opposite old colors. For the last step use superadditivity of \(x(x+1)/2\) in \(x=r_Z-1\). At an original two-pole receiver the first factor is one.

3. Independently of the preceding owner's selection, one **physical pair** satisfies
\[
                      |A_0|\,|S_0|\ge \lceil M/m\rceil .         \tag{4}
\]
Indeed its contribution is at most the product and all contributions cover the window. At \(\Delta\le W+1\) either at least \(\lceil\sqrt{M/m}\rceil\) distinct inside prices occur in the window with one exterior, or the same pair has an exterior width at least \(W+\lceil\sqrt{M/m}\rceil-1\). Given an upper bound H on every such width, one even gets \(|A_0|\ge M/(m(H-W+1))\). These are consequences of one selection at (4). The cut of part 1 need not separate it, but there is always a cut doing so. For a simultaneous weaker count within the cut of part 1, run the product argument only on its inherited prices, paying at most m pairs.

At one fixed pair the entire adjusted-price list is therefore not interchangeable with a list of actual passage lengths through the open region. In particular a large list of shifts giving many prices is itself a measurable physical reserve.

## 4. Additional check on every indispensable exterior option

For an actual minimizer at any contributing pair, all cycle intervals of the previous paragraph start above T, by the definition of high adjusted price. If their leftmost start \(l+e_*+a_*\) is below \(2T\), then
\[
                   |S_0|-1\le 2T-1-(u+e_*+a_*)               \tag{5}
\]
under the same overlap condition. This is because the enlarged interval on that **one fixed inside path** is connected and dyadic-free. Equation (5) need not be strong when the next dyadic is remote. The same argument applies with the next dyadic above the actual start. No bound on the codimension independent of X, or on the number of original labels in a prescribed cut, has been used or proved.
