# Pass 900 — Leviathan: absolute modular-zone decomposition of arbitrary mixed ordinary band strips

Passes 898–899 exclude long homogeneous band runs, and even arbitrarily sparse repetition of a single unit-difference through signature. They leave mixed signatures with odd difference modulus. We now show that it is impossible for several types to keep mixing in a way that destroys their common divisor: an arbitrarily long qualifying bounded-order strip can have only a bounded number of contiguous modular zones, after a bounded number of genuine exceptions, with an actual common odd divisor on all remaining through choices in each zone. This is an absolute restriction on the mixture, not merely on each homogeneous run.

## 1. The actual input and the seed lemma for several signatures

Use a genuine ordered strip of ordinary bands with matching original two-edge interfaces and physical order at most K each, under the opposite-parity/full-fusion and spacing conditions of Pass 898 (or its exact trimming transfer, Pass 899). The following abstracted input suffices:
* Each actual band has two genuine same-side return tickets A_i,B_i, powers of two (one allowed after normalization), and a nonempty actual normalized two-disjoint-through menu M_i contained in [1,K].
* The difference gcd of each M_i is a positive odd integer. This follows in the proved band branch from the two physical closures (and survives trimming).
* For any actual left and right endpoint band i<j, independent real through-linkages of each intermediate band, with the respective true right and left returns at i,j, yield a physical old cycle of normalized price
$$A_i+B_j+\sum_{i<k<j}m_k.$$
Hence no such normalized price can be a power of two at least two.

No use is made of an exterior bank, or of the original receiver's order, detour ratio or distance from the thin ball. There are at most 2^K possible normalized menus. Call these finite signatures; endpoint return tickets need not be the same in two occurrences of a signature, only actually available and bounded by K. For a signature M write
$$a(M)=\min M,\quad \Delta(M)=M-a(M),\quad d(M)=\gcd\Delta(M).$$
This is the gcd of differences, not the gcd of values.

For a nonempty family of signatures F with gcd of their d(M) equal to one, the union of positive differences generates a cofinite semigroup of nonnegative integers. The elementary residue proof of Pass 898 applies. There is a finite C and, for every integer x in [C,C+2K], a representation as a sum of differences from that union. Fix all those 2K+1 representations and assign each difference to one genuine signature supplying it. Choose Q_F so that none of these representations uses more than Q_F differences of any one type. Pad with zeros. Then exactly Q_F occurrences of each signature of F have a genuine normalized sum-menu containing
$$\sum_{M\in F}Q_F a(M)+[C,C+2K].$$
The same statement holds for any larger equal occurrence count (add more minima). It is crucial that the M choices are actual two-path linkages in disjoint bands. We never combine the two legs of a linkage independently.

Since the set of all signatures in [1,K] is finite, fix a single integer Q=Q(K) at least every Q_F over all gcd-one families (if none exist, take Q=1). This is an effective finite constant computable by elementary residue search; no ambient order appears. It can be extremely large.

## 2. Absolute bound on disjoint complete clusters

Call an interval of the actual ordered strip a *complete cluster* if it contains at least Q occurrences of each signature of some gcd-one family. The above construction then supplies an actual consecutive normalized sum interval of width 2K by using Q occurrences of those signatures and fixing every other intermediate band at one attained minimum. The required seed can be supported entirely in that cluster, independent of its unusually large or small physical distances.

There cannot be R+2 pairwise disjoint complete clusters, with R=8K+5. If there were, order them along the strip and leave the first and last as reserves. Among the R internal clusters select one of least span L (number of consecutive actual band positions in the interval). Use it as the middle of a genuine spanning cycle construction with immediately preceding and following bands as endpoints. The seed remains on its actual chosen physical bands. The normalized lower price B_0 of the attainable seed interval is at most K(L+2), because every selected value and both endpoint tickets are actual bounded prices. At least floor((R−1)/2) other internal clusters lie to one side, each spanning at least L bands. Extend the cycle's end in that direction, keeping the opposite end and every seed occurrence fixed. Each new intermediate band can be taken at its actual minimum increment in [1,K]; each new endpoint has an actual return ticket in [1,K]. At each step the interval width still equals 2K, its lower endpoint changes by at most 2K in absolute value, and after v steps the lower endpoint has increased by at least v−K (all newly intermediate increments positive, endpoint shift bounded by K).

Let P be the first binary power at least B_0. If P=B_0 the contradiction is immediate. Otherwise P<2B_0. The disjoint clusters on the extending side provide at least floor((R−1)/2)L−1 steps, which is at least K(L+2)+K for K≥2,L≥1 under the chosen R. Hence within those steps the interval lower endpoint first exceeds P. The previous lower endpoint was ≤P and less than 2K below P. That actual complete interval contains P. By the actual through-linkage identity it gives an old dyadic cycle. Contradiction.

This is an absolute multi-signature recurrence exclusion and does not require a single type to have unit difference gcd. It also allows very sparse occurrences: only sufficiently many disjoint complete clusters are prohibited, with no density assumption.

## 3. The modular zones

Greedily scan the actual strip from left to right, closing a cluster at the first index where the current interval becomes complete. There are at most R+1 such completed clusters by §2. Remove the last band (pivot) of each completed cluster as a separate exceptional band. The remaining consecutive intervals, including the final remainder, form at most R+2 zones. Each is incomplete, because any complete prefix or subinterval would have caused an earlier greedy stopping point.

In any zone, let F be its signatures occurring at least Q times. If F is nonempty then gcd_{M∈F} d(M)>1 (otherwise the zone would be complete). Thus there is one common odd integer g>1, bounded by K, which divides the difference gcd of every such frequent signature. All its actual normalized prices lie in a singleton residue modulo g, with a possibly different residue for each signature. Mark as exceptional every occurrence of signatures appearing fewer than Q times in that zone. At most 2^K(Q−1) bands per zone are marked. A zone with no frequent signature is entirely bounded exceptional. Including the pivots, we obtain
$$\boxed{\begin{gathered}
\text{At most }8K+7\text{ contiguous zones, each with a common odd modulus}\
g\in[3,K]\text{ for all its nonexceptional through menus},\\
\text{at most }(8K+7)2^K(Q-1)+(8K+6)\text{ exceptional bands in total}.
\end{gathered}}$$
One may choose a common prime divisor instead of the full gcd, but preserving the latter retains more information about actual prices. The theorem excludes a word with indefinitely recurring mixed gcd-one clusters, including alternate types whose individual gcds are large but collectively coprime. It does not bound the individual lengths of the surviving zones.

The modular escape is therefore quite constrained at fixed physical band-size K: after finite exceptions and changes of modulus, a very long strip must live in at least one actual long zone where every nonexceptional band's genuine disjoint through-linkage prices agree modulo the same odd g. This is a necessary physical statement on the linkages, not just a congruence of artificially assigned extrema. It also sharpens the question left by the alternating mod-5 arithmetic countercontrol in Pass 898, which has a common modulus and so is not eliminated solely by this result.

## 4. What is and is not closed

A bounded ordinary opposite-parity strip containing an unbounded number of gcd-breaking clusters is now forbidden, even with different signatures and arbitrarily separated repeated types. The only unresolved bounded-size mixing branch is the explicit common-odd-modulus zone (plus bounded exceptions). Bands lacking the physical powered return inputs, or whose actual size is unbounded, are separate obstructions. No assumption that a long receiver has such a strip is made. The result is independent of the unknown order N and uses actual compatible path systems, but is not BC-WEAK, BC-STRONG or the desired absolute series-class ceiling. Erdős #64 remains open.

[Controls](check_pass900.js), [receipt](check_pass900.txt) verify multitype finite seeds, the greedy modular-zone decomposition and the numerical extension budget. These are combinatorial controls for the physical input, not a graph census.
