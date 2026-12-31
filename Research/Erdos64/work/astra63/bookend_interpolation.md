# Interpolation with two dense ends and many different signed summands

31 December 2026 UTC. This is an integer statement. Its signed differences enter only a covering argument. Every integer delivered uses each interior menu once and positively. No repetition of identical physical parts is assumed.

## 1. Local growth

Fix \(K\ge1,\ \gamma>0,\ h\ge1\) with h integral. Take a large integer D. Let \(C\subset[0,KD]\) have at least \(\gamma D\) elements, and let
\[
         0\in A_i\subseteq[0,KD],\qquad
         \gcd A_i=1,\qquad |h(A_i-A_i)|\ge\gamma D
\]
for a list of arbitrary finite integer sets. Here h-fold sums allow repetitions. Then for any fixed \(L\ge1,\eta>0\), after a bounded number t of these different summands there is an integer interval of length \(LD\) up to rounding in which \(C+A_1+\cdots + A_t\) misses at most \(\eta D\) integers. The number t needed depends only on the fixed parameters. This holds for every order of the summands and is uniform for sufficiently large D.

First, there is a constant M such that for each i
\[
                       [-2LD,2LD]\subseteq M(A_i-A_i)               \tag{1}
\]
on integers. Put \(d=\max A_i\). Thus \(d\ge\gamma D/(4h)\) for large D, and the set \(h(A_i-A_i)\) projected modulo d has size at least \(\gamma D/(2h+1)\). It generates the cyclic group and contains zero. A bounded sum of its copies covers the group. Indeed if a sum is proper, divide by its stabilizer. In the quotient its summand has size at least two, of density at least \(\gamma/(K(2h+1))\), so [Kneser's inequality](https://arxiv.org/abs/1303.3539) bounds the number of copies by twice the reciprocal of that density. Consequently every integer of (1) is represented modulo d before using a bounded number of copies of \(\pm d\in A_i-A_i\). The lift requires only boundedly many such copies by the size and the lower bound on d. We may increase L before this argument; take it integral and greater than \(3K+2\) henceforth, as it suffices to prove the conclusion for this larger length.


Choose a small fixed \(\nu>0\) later. Work on an integer window \([0,ND)\) with N a sufficiently large fixed integer. By the above lower bound on the maxima, the first \(O_{N,h,\gamma}(1)\) summands, using either zero or a maximum, include a sequence from zero past ND in steps at most KD. Translating by C ensures that **every** subinterval of length LD in this window has at least \(\gamma D\) occupied integers, and this persists on all later additions since zero is available. Within the next \(1+\lceil N/\nu\rceil\) summands there is a step from S to \(S+A\) adding at most \(\nu D\) occupied sites in \([0,ND)\), by monotonicity. Here S is the whole current sumset, not its clipped subset.

Find an interval \(I=[u,v)\subset [0,ND)\) of length at least \((4MK+2L)D\) such that
\[
   \big|\,|S\cap[u-a,u)|-|S\cap[v-a,v)|\,\big|\le 4\nu D
                                \qquad (0\le a\le KD).            \tag{2}
\]
To do so, sample boundaries separated by \(\lceil(4MK+2L)D\rceil\), starting after KD. At each compare the vector of counts in the intervals ending there with integer lengths up to KD sampled at spacings at most \(\nu D\). Record each count rounded down in units \(\lfloor\nu D\rfloor\). There are boundedly many possible vectors independently of D, so by choosing N large two agree. This gives (2) by moving each left end through at most \(\nu D\) further sites. The same choice works for the boundary profile to the right if that orientation is used instead.

For each \(a\in A\), the set \((S+a)\setminus S\) inside I has size at most \(\nu D\). The difference of the two total counts inside I is at most \(4\nu D\) by (2). Thus in I at most \(6\nu D\) integers p have different memberships of \(p-a\) and p in S.

Take a central subinterval J of I of length LD, at distance at least \(2MKD\) from the two ends. For any fixed integer t with \(|t|\le LD\), write t using at most \(2M\) summands from \(A\cup(-A)\) by (1). Starting at a point of J, all partial sums stay in I. Summing the last membership bound along these translations, for at most \(12M\nu D\) starting points p of J can \(p\in S\) and \(p+t\notin S\). This is a bound for each individual t. Count all pairs of one occupied and one missing site of J by their differences. We obtain
\[
                   \gamma D\,|J\setminus S|
                                \le (2LD+1)\,12M\nu D .
\]
Take \(\nu<\gamma\eta/(48M(L+1))\). This proves §1 by the resulting bound on the number of summands.

## 2. Full central interval

With the same assumptions let \(C'\subset[0,KD]\) be another set with at least \(\gamma D\) elements. There is a constant B depending only on the fixed parameters such that
\[
 \left[BD,\ \sum_{i=1}^n\max A_i-BD\right]\cap\mathbb Z
          \subseteq C+C'+\sum_{i=1}^n A_i .                      \tag{3}
\]
Indeed take \(L>4K+2\), \(\eta=\gamma/2\) in §1. Adding \(C'\) fills the entire interval from the left edge of J plus \(\lceil KD\rceil\) through its last integer: for each target all the corresponding translates of \(C'\) fit in J and there are more than the omitted count. The resulting interval has width above KD, so adding every remaining set using its two extrema produces a full interval of width increased by that maximum. The bounded initial number of summands costs \(O(D)\) at each end, as does the original placement of J. Increase B to make (3) vacuous if n is too small for §1.

If the interior difference gcd's all equal a fixed g instead, translate each set down to start at zero, choose dense individual residue classes in the two bookends, and divide by g. This gives (3) inside the resulting residue class with the sum of the original minima restored. The target residue chosen at the two bookends is important; existence of one dense residue alone does not permit a change to a different prescribed residue.
