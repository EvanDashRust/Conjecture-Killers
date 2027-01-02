# Summable interval widths across all lower scales at the common hub

2 January 2027 UTC. Use the actual station menus of [the common-power test](shared_same_power.md). The sum below has no factor for the number of scales. The geometric observation is that a long interval at one station excludes a whole interval of **other starts** whenever those starts have a sufficiently short real option to the same hub. A single gap in the set of starts pays a convergent series of claims.

## 1. A finite bound without graph order

Take integer sites \(S\subseteq[0,m]\), with actual positive integer menus \(A_i\) at each site containing a price \(d_i\le D\). Assume that for any two different stations \(i,j\)
\[
                   (A_i+A_j+|j-i|)\cap\{4,8,16,\ldots\}
                                      =\varnothing .
\]
No common power at a station is required. For dyadic \(1\le T\le 2m\) let \(w_i(T)\) be the largest number of consecutive integers in \(A_i\cap[1,T]\), zero if empty. For any \(\alpha>0\),
\[
 \boxed{\quad
  \sum_{i\in S}\sum_{T}
       \left(\frac{(w_i(T)-D)_+}{T}\right)^{1+\alpha}
                                          \ll_\alpha m .\quad} \tag{1}
\]
There is also a weak bound \(O(m/\eta)\) on the number of terms with \((w_i(T)-D)/T\ge\eta>0\), for \(0<\eta\le1\).

For a positive term use an interval \([a,b]\) realizing its width. Take \(T\ge2\), since the other case gives zero. Every integer t between \(2T-b-1\) and \(2T-a-D\) is a forbidden positive displacement to another station: \(2T-t-d_j\in[a,b]\) for every \(d_j\in[1,D]\). The lower endpoint is at least \(T-1\ge1\) and the number of such positions is \(w_i(T)-D+1\). Thus to the right of i there is an interval of at least \(w_i(T)-D\) missing sites within distance \(2T\).

Use maximal runs of missing integers of S in \([0,5m]\). Charge the displayed interval to its containing run of size g. At a fixed T only \(O(T)\) stations can charge this run, since each is to its left within \(2T\) of its first site. The total payment to this run in (1) is at most
\[
                      C\sum_T T\min(1,g/T)^{1+\alpha}
                                      \ll_\alpha g .
\]
For the weak bound sum \(C T\) over \(T\le g/\eta\). Summing run lengths gives both assertions.

## 2. The parity form

Let \(k=2^a\) be fixed, and take first a sublist of the stations having a common site residue modulo k and a common \(d_i\) residue \(b\bmod k\). At station i measure the longest k-step run in \(A_i\cap[1,T]\) whose residue is \(-b\bmod k\). Use its diameter v in the ordinary integer coordinates. Then (1) and the weak bound hold for this sublist with numerator \((v-D-2k)_+\), with constants allowed to depend on k. To check it take a larger dyadic multiple of k if necessary. A positive numerator already implies \(T>2k\), so \(2T\) suffices. Test just displacements t divisible by k in \([2T-\max J-1,2T-\min J-D]\), where J is the k-step run. The required price automatically lies in the right residue. In the lattice of station positions with the chosen residue this gives a missing interval of at least \((v-D-2k)/k\) sites at distance at most \(2T/k\). Apply the same count there. Summing over the \(k^2\) lists handles all stations, at each i taking its own required residue. For \(k=2\) this is its chosen small price's parity.

## 3. A common stretch with only narrow intervals

Take the linear station list at one actual hub, satisfying (1)–(3) of [the common-power result](shared_same_power.md#1-statement). Use \(D=\max_i\min A_i=o(m)\) by the signed argument there. The logarithm \(J=\log_2(m/D)\) tends to infinity. Among the dyadic scales
\[
                  2^{J/3}D\le T\le 2^{2J/3}D
\]
there is a sequence of consecutive runs of scales of increasing length on which **all but \(o(m)\) of the same stations** have \(w_i(T)=o(T)\) uniformly at every one of those scales. The assertion holds also for k-step diameters at any fixed set of the above moduli in the specified residues.

Indeed by the weak bound the total number of station-scale pairs exceeding relative threshold \(J^{-1/4}\), beyond their stated D and rounding allowance, is \(O(m J^{1/4})\). Cut into runs of \(\lfloor J^{1/4}\rfloor\) successive scales, omitting the possible shorter last one. The average number of exceptional pairs per run is \(O(m J^{-1/2})\). Pick one run and omit every station with an exception there. The terms \(D/T\) and the rounding errors tend uniformly to zero. No choice at two different prices in the same menu was used on one cycle.

In particular a uniform assertion that a positive fraction of these arms have an interval of fixed relative width at every dyadic scale between the displayed endpoints would exclude the original fixed-relative top gap. A linear **cardinality** bound on a complete arm and any fixed number of consecutive options do not assert this. The small initial prices and the final occurrences at P are both preserved in this reduction.

The selected scales can also be forced near the top on the logarithmic axis. For example take
\[
               2^{-\sqrt J}m\le T\le2^{-\sqrt J/2}m .
\]
There are \(\Omega(\sqrt J)\) scales and \(D/T\to0\). Repeat the previous argument with \(J^{1/8}\) in place of \(J^{1/4}\). Thus T can satisfy simultaneously \(T=m^{1-o(1)},\ T=o(m)\) and \(D=o(T)\).

## 4. A constraint on every low-cost traversal simultaneously

Fix \(\lambda>0\) and a sufficiently large power of two \(C=C(\lambda)\). Shorten the chosen run by its last \(\log_2 C\) scales, retaining a diverging number of consecutive scales. At each remaining T put \(w=w_i(CT)=o(T)\). On **any** realization at the chosen station of cost at most T, use independent section menus \(M_j\) keeping this one real label and the remaining exterior fixed. Assume a unit change and cardinality minus one at least \(\lambda p_j\), \(p_j=\max M_j\), for each. Then
\[
                       \sum_{j:p_j\le2T}\min(p_j,w)
                                            \ll_\lambda w .     \tag{2}
\]
No bound on the number of alternative realizations tested is needed, since w measures the entire actual menu through the stated cap.

We specify the cap in adapting [the width list test](../../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent). Necessarily \(w\ge1\). Among terms through \(4w\), if the sum of maxima exceeds \(C_1 w\) use a first sublist reaching this sum, at most \((C_1+4)w\). All its choices cost at most \(2T\) eventually. Their summed width is at least \(\lambda C_1 w\), and [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) loses \(O_\lambda(w)\) independently of \(C_1\). Choose \(C_1\) large to contradict the definition of w.

Among the remaining terms of maximum in \((4w,2T]\), take \(2r\) terms if possible, for r a sufficiently large fixed integer in terms of \(\lambda\). In each pair use from one menu a most populated window of w positions, and from the second only a unit pair. The former contains at least \(\lambda w/2\) distinct prices by averaging, and after adding the unit pair the result has diameter at most w, excess cardinality at least \(\lambda w/2\) and gcd one after translation. Thus these r independent sums supply an interval of width at least \(r\lambda w/2-O_\lambda(w)\). Choose r to make this larger than w and take \(C\ge4r+1\) so even the most expensive shifted choices fit the price cap. This proves (2). In particular a list with maximum \(o(T)\) has summed maxima \(o(T)\). There is no corresponding claim for terms far above the cap.

[Finite checks](shared_density_check.py) and [receipt](shared_density_check.txt) cover 33,464 simultaneous shortcut substitutions, 939 station exclusions and 616 restorations of scaled subset sums. They test the indicated finite calculations only.
