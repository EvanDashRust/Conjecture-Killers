# A product obstruction on a positive fraction of the actual runs

31 December 2026 UTC. This strengthens the [rectangular cost test](square_root_runs.md#3-the-middle-gap-forced-by-corrections-on-both-sides) when the two parameters can be anticorrelated. The improvement uses a different witness for each *side* of the middle gap and a genuine interval count for each of the primary image sets.

## 1. Statement

Take a putative [nearly plain segment](half_linear_prices.md#5-a-single-nearly-uninterrupted-segment), with all hypotheses of [square root runs §1](square_root_runs.md#1-setting-and-conclusions). Let n be the number of plain sites, h the size in sites of the uninterrupted run at i (including the unserved positions), and \(A_i\) its opposing price set. On the retained nonunit sites write \(d_i\) for the minimum of the two parity minima. Both parities exist by the fresh tests. For genuine caps, use [linear consecutive starts](linear_consecutive.md) at length three. Alternatively, in the [two-menu and fixed odd step situation](power_chains.md#1-the-obstruction), this last input is unnecessary.

For an absolute \(c>0\), at \(\Omega(n)\) sites,
\[
                         h_i d_i\ \ge c n,                    \tag{1}
\]
In particular there are linearly many sites with \(h_i d_i\) arbitrarily large relative to the opposing maximum \(b_i=o(n)\). This is a claim of positive density. It does not give (1) outside a vanishing exceptional fraction.

## 2. The sides of a middle gap

Use the **second** frame of square root runs. Every interruption is evaluated at the larger of its two fixed options. Thus the reference can be reduced by any even amount up to \(2\lfloor r/2\rfloor\) on a segment containing r interruptions, independently of the choices at the two plain endpoints. Write x for its coordinate. Keep the \(n-o(n)\) retained plain powers \(P_i\), forming
\[
                        F=\{x_i+P_i\},\qquad G=\{x_i-P_i\}.
\]
Both have \(n-o(n)\) entries, by the like-sign dyadic test. Both sets have count \(l/2+o(n)\) on every interval of length l inside the frame, since the origins have spacings at least two, total span \(2n+o(n)\), and displacements by their powers at most \(H=o(n)\).

For use with the odd step, one has
\[
             |F\triangle(F+1)|+|G\triangle(G+1)|=o(n)           \tag{2}
\]
in this second frame as well. Indeed (3) and the half-density window conclusion in [power chains §2](power_chains.md#2-a-menu-and-its-neighbor-almost-agree) concern the **whole** macro menu and its shift by a fixed odd d. Every F in the second frame lies in a single translate of that macro menu, by fixing this actual vector of intermediate moves. The same argument as in [§3 there](power_chains.md#3-finding-the-two-maps) gives near invariance of F under d. To obtain the shift by two, take a power \(S'=o(n)\) more than ten times H plus ten times the largest **two** actual run lengths and all interruption costs combined. Such a choice exists since every run lies in a parity block of the first frame, whose maximum size is sublinear. Then F misses each of
\(G+S',G+2S',G+S'+2\),
the last by a reduction by two since the segment crosses at least two interruptions. These three translates agree up to \(o(n)\) sites by their sizes. It follows that F and G are approximately complementary inside the frame, both nearly invariant under two. This gives (2) by combination with the fixed odd shift for F.

Fix a sufficiently small absolute \(\delta>0\), and take a dyadic \(S\in[\delta n,2\delta n]\). On the coordinate interval \([0,X]\) of origins, \(X=2n+o(n)\), the sets F and \(G+2S\) leave only \(o(n)\) holes on \([2S,X]\), by the separate counts and their disjointness. Restrict to \(x_i\in[2S,X-2S]\).

For every such i and \(\sigma=0,1\), write \(z=x_i+\sigma\). The following tests can fail at only \(o(n)\) pairs \((i,\sigma)\) in total.

* If \(z\in F\), an actual price a at i of parity \(\sigma\) requires fewer than \(a+2\) interruptions in the right half-window \((x_i,x_i+S/2)\).
* If \(z\in G\), the same assertion holds for the left half-window \((x_i-S/2,x_i)\).

Here one may count just those interruptions whose advances lie wholly in the indicated window. For the first test, \(z+S\notin G+2S\), by \(F\cap(G+S)=\varnothing\). If \(z+S\in F\), its representing origin j lies to the right of \(x_i+S/2\), since \(H=o(S)\). The cost of its power and the stated a with their intervening moves is \(S+a+\sigma\). A supply of \(a+2\) interruptions corrects to S. In the second test \(z+S\notin F\), and membership in \(G+2S\) would give cost \(S+a-\sigma\) using a power to the left. Thus a failed test uses a hole in the interior overlap. All tested \(z+S\) are distinct. The use of membership of z to exclude one side needs only a separate ordinary pair test, with no requirement of coexistence with the test for the other side.

## 3. A product count with arbitrary correlation

Divide the interior interval into a bounded number J of bins of coordinate length less than \(S/3\). In a bin meeting m nonempty runs, take the first \(\lfloor m/2\rfloor\) runs as the first part, and the others as the second part. Each part is a single subinterval after adjusting its ends to bin boundaries. The adjustment can split a run at a bin boundary only, and h always denotes the size of the *whole* run. Bins with bounded m cost \(o(n)\) sites, by the maximum run bound. We can ignore in particular \(m<32\). On the first part the right half-window has at least \(m/2-2\) interruptions. On the second the left has at least \(m/2-2\). Indeed complete transitions between successive distinct runs in the bin supply such interruptions.

On the first part at least half of the sites up to \(o(n)\) errors have \(\{x_i,x_i+1\}\) meeting F. On the second at least half have their pairs meeting G. This is the interval count above, since the two-point sets are disjoint and cover all but \(o(n)\) coordinates, and a pair can cost at most two members of the counted set. The absolute errors sum to \(o(n)\) over the bounded collection of parts. With (2), we may discard all pairs having only one coordinate in the indicated set. We obtain \(d_i\ge m/4\) by §2, using the parity of an actual minimum in the selected two-point set.

Without the odd-step condition, still a fixed **positive fraction** of sites have the indicated full pair in every part of length comparable to n. Here are details, also proving the assertion for any interval of length comparable to n. All prices at the retained sites have maxima \(b_i\le H=o(n)\), and the minima tend to infinity after discarding \(o(n)\) more sites by [the cheap price test](square_root_runs.md#3-the-middle-gap-forced-by-corrections-on-both-sides) using the maximum run size \(o(n)\) and an arbitrarily slowly growing threshold. Put
\[
                         F^*=\bigcup_i(x_i+A_i).
\]
This enlarged set still misses \(G+S'\) for a dyadic \(10H<S'\le 20H\), by the physical two-cap test. It therefore adds only \(o(n)\) points to F. The reflected statement holds for G. Consider the intervals \([x_i,x_i+b_i]\) contained in the part, discarding origins near either end at a cost of \(o(n)\). Each interval has \(\Omega(b_i)\) starts of three consecutive entries in \(F^*\) by the genuine run theorem. Greedily choose disjoint such intervals by decreasing length. Their threefold enlargements cover the original origins. Thus they pay together for a fixed positive fraction of the part in distinct starts. Deleting the \(o(n)\) extra entries can only cost \(o(n)\) starts. Apart from \(o(n)\) losses each surviving triple in F contains a whole two-point set of a retained origin, by the same two-point covering. A two-point set pays for at most two such triples. Using the leftward intervals proves the same result for G. On these selected sites §2 again gives \(d_i\ge m/4\) apart from \(o(n)\) exceptions. For the bounded list of parts one may pass to subsequences so every part has length comparable to n or costs only \(o(n)\).

At most \(\alpha n/J\) sites in the bin can lie in runs of size below \(\alpha n/(Jm)\), for any fixed \(\alpha>0\), by counting their sizes over the m runs. With small fixed \(\alpha,\delta\) there remain \(\Omega(n)\) selected sites, giving (1) with \(c=\alpha/(4J)\), or with a uniform constant by taking an absolute upper bound for J. In particular the conclusion allows the distribution of h among the logarithmic scales to have no large atom.
