# Every scale of the reflected arm menu and an explicit prefix saving

2 January 2027 UTC. This continues [the common power selection](shared_same_power.md). A positive proportion of the selected physical arms cannot have a long progression of forbidden offsets **at any scale**, including an intermediate scale tending to infinity arbitrarily slowly. This gives a power saving on the physical prefix with no rate on terminal gaps.

## 1. A simultaneous packing in one dimension

Take distinct integer stations \(i\in S\subseteq[0,m]\), \(|S|\ge c m\). Let \(Z_i\subseteq\{1,\ldots,m\}\) be any sets with
\[
                    j\in S,\ j\ne i
                          \quad\Longrightarrow\quad |j-i|\notin Z_i.
\]
There is a subset of at least half the stations on which, simultaneously for **all** positive integers \(k,a,b\) with \(a\le b\),
\[
            \{ka,k(a+1),\ldots,kb\}\subseteq Z_i
                \quad\Longrightarrow\quad
                         b/a\le C_c\,k\ln^2(2k).               \tag{1}
\]
For one k and proposed ratio R choose a witnessing interval at every violating site. Within each residue modulo k divide station spacings by k. Choose a largest b, remove stations of the violating list within that radius and repeat on the remainder. Each removed group has at most \(2a-1\le2b/R\) sites by the forbidden distances. Intervals of radius \(b/2\) around the chosen centers are disjoint since the earlier radius b dominates each later one. The sum of b in this residue is at most \(2m/k\) since the centers have span at most \(m/k\) and the largest b is at most \(m/k\). Thus at most \(4m/R\) stations fail across the k residues. Sum at \(R=C_c k\ln^2(2k)\) with \(C_c\) sufficiently large. The kept list uses the prior **full** set S in the exclusion.

For the independent same-label list at a common actual power P in [the power argument §4](shared_min_power.md#4-the-least-powers), let \(A_i^*\) be **all** prices of the original independent source at that fixed true label q. Use
\[
              Z_i=\{D-P-b: D\in\{4,8,16,\ldots\},\
                                  b\in A_i^*\}\cap[1,m].
\]
The hypothesis holds by the real price P at j, any indicated choice at i, and the intervening rail. In particular \(P-b\) is forbidden whenever \(0<P-b\le m\), taking \(D=2P\). Other destinations, folded cycles and walks play no role here.

## 2. An arithmetic bound on independent decrements

At each surviving station suppose some list of **different positive** integers at most T gives genuine independent decrements from its price P at q. This means all subset sums d give \(P-d\in A_i^*\). Then the list has
\[
                                O_c(T^{9/10})                     \tag{2}
\]
members. We give the quantitative version of the small-start progression argument. We may take T large, and suppose there are at least \(T^{9/10}\) distinct entries. In particular no singleton or sum exceeds m.

* Put the entries in increasing order, grouping consecutive pairs disjointly. A positive fraction of these pairs have difference at most \(8T^{1/10}\), since their gaps sum to at most T. Some difference \(k\le8T^{1/10}\) occurs at least \(c_0 T^{8/10}\) times with \(c_0\) absolute. Keep one common residue of the lower entries modulo k, leaving \(\gtrsim T^{7/10}\) pairs. Choose a multiple of k of their number between \(2T^{13/20}\) and \(2T^{13/20}+k\). Taking one entry from each chosen pair gives a k-step interval beginning at a multiple of k of order \(O(T^{33/20})\), of width at least \(2k T^{13/20}\).
* Among the unused entries, divide into bins of \(\lfloor T^{13/20}\rfloor\) consecutive integers. There are \(O(T^{7/20})\) bins, so \(\Omega(T^{9/10})\) entries lie in bins with at least \(c_1 T^{11/20}\) entries each, taking \(c_1>0\) sufficiently small. In each such bin use one largest residue class modulo k. It contains \(\gtrsim T^{9/20}\) entries. Pair its bottom and top quarters. Each difference is a multiple of k between \(c_2 T^{9/20}\) and \(T^{13/20}\), using distinctness, at absolute \(c_2>0\). Altogether there are \(\gtrsim T^{8/10}\) pairs. Restricting to a common lower residue across bins still gives \(\gtrsim T^{7/10}\).
* Choose a multiple of k of order \(O(T^{13/20})\) of the latter pairs, sufficiently many to add width \(kT\), since \(13/20+9/20=11/10\). Their gaps extend the first interval by overlap. The new bottom is still a multiple of k of order \(O(T^{33/20})\). Group the remaining unused entries by residue into k-tuples, losing fewer than \(k^2\) leftovers. Each tuple offers an optional multiple of k at most \(kT\). Their total sum is \(\Omega(T^{9/5})\) by distinctness, since \(\Omega(T^{9/10})\) entries remain.

All these choices are subset sums of the original list. They give a positive k-grid interval with endpoint ratio \(\gtrsim T^{3/20}\), contradicting (1) because \(k\ln^2(2k)=O(T^{1/10}\ln^2(2T))\). This proves (2). Multiplicity of one decrement is a different matter. For a fixed d its number in any independent list is at most \(C_c d\ln^2(2d)\), by (1) at step d and first index one.

## 3. Back to the physical price-P arms

In the proof of [the true common menu](shared_same_power.md#4-undoing-reversals-on-the-path-of-price-p), use (1) **before** selecting any short prefixes. The independent source list at P already has the required common q and size \(\Omega_\epsilon(m)\). By the [large-split count](shared_same_power.md#3-the-physical-prefixes-and-the-large-split-count), all but at most \(O_\epsilon(m/C_0^2)\) stations use splits of bare through length \(l\le C_0\sqrt m\), or have no prefix. Take \(C_0\) sufficiently large so a linear list remains, dropping also the exceptional nonskeleton sites.

The removable pairs of actual reversals are distinct decrements at most \(2l\), so their number is \(O_\epsilon(l^{9/10})\) by (2). The actual initial path has length at most l times one plus the number of reversals. Thus the real menus in (1) of the common-power proof can be chosen with
\[
                             \boxed{u_i\ll_\epsilon m^{19/20}.}
\]
All prior actual endpoint, order and certification tests persist. This strengthening discards a fixed fraction of the original selection, which is enough for its linear conclusion. It does not imply a uniform absolute bound on these prefixes.

[Finite controls](shared_power_check.py) and [receipt](shared_power_check.txt) check 9,497 simultaneous reversal omissions in actual nested graphs, 17,844 signed collisions and 9,198 residue covers. The asymptotic subset-sum and service estimates are separate written arguments.
