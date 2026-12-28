# Normalized savings for private tripods of arbitrary prices

**Finite written theorem.** Let P be a longest simple path for its specified ends. Take t pairwise vertex-disjoint subdivided tripods. Each has exactly three leaves on P and otherwise misses P, with arbitrary positive arm lengths. Suppose each of its three leaf-to-leaf routes is **strictly shorter** than its span on P. Use P plus these trees. Write K for the full set of actual end-to-end savings from P, \(M=\max K\) and \(g=\gcd K\). If \(t>0\) then
\[
                              t\le 10^7 M/g .                    \tag{1}
\]
No cycle exclusion, degree constraint, bound on the graph order or uniformity of prices is needed. The proof uses an auxiliary chain to connect two nested returns. This is a single-path comparison with both original ends kept.

## Middle sites and a measure

Identify P with increasing integer positions. A tripod has tips \(a<b<c\) and arm lengths \(x,y,z\) respectively. Its savings on \(ab,bc,ac\) are denoted \(u,v,w\). Each is positive, belongs to K and
\[
                        w=u+v+2y .
\]
In particular \(y\ge g/2\). Each of the two adjacent gaps is greater than g. For interlacing routes from distinct tripods on \(p<q<r<s\), joining \(p,r\) and \(q,s\) with savings \(u',v'\), the reversal saving
\[
                        u'+v'-2(r-q)
\]
belongs to K. Follow P to p, traverse the first route, go backwards to q and take the second to s. Thus \(2(r-q)\le u'+v'\) and \(g\mid2(r-q)\). In particular any two middles b are separated by at least \(g/2\). For a smaller distance the left route of the later middle and right route of the earlier middle would interlace at those two sites, contradicting divisibility.

Let B be the set of t middles and \(n(I)=|I\cap B|\) for a closed interval I. There is a nonnegative integer measure \(\mu\) on the sites of P with \(\mu(P)\le M/g\) and
\[
                 \mu(I)\ge s(I)/g
\]
for every one of the three spans I of every tripod with its indicated saving \(s(I)\). Indeed take as the cumulative value through site i the maximum total normalized saving of disjoint **closed** spans in the prefix through i, with initial value zero. The increment over a span is at least its normalized saving by appending that span to an optimum strictly before it. A disjoint family uses each tripod at most once and its forward substitutions are simultaneous on P, proving the total bound.

Fix \(\epsilon=10^{-6}\), \(D_0=2^{18}\). Call b good if
\[
               \mu(I)\le\epsilon n(I)
               \quad\text{on every closed interval containing b}.
\]
At most \(2M/(g\epsilon)\) middles fail this test. Take one violating interval per bad point and thin to a minimal subcover of the bad points. Its depth at any site is at most two since three intervals there have union covered by two of them. Sum the strict inequalities.

For each good middle put \(L=n([a,b])\), \(R=n([b,c])\). Each count is at least \(1/\epsilon\) by the positive savings. We shall bound the number of good middles by \(t/2\). By reflection count just \(L\le R\), with ties on either side if desired. Put D equal to the dyadic floor of R. In particular \(D_0\le D\le t\). In statements about *rank*, rank is on the entire list B in order, keeping even the bad points. The estimates at b include
\[
          u/g,\ v/g,\ w/g\le\epsilon(L+R)\le4\epsilon D .
\]

## A chain through two nested returns

The following observation is the main switch. Suppose two right spans with \(b_i<b_j<c_j<c_i\) can be joined by a chain of shorter spans in the following precise sense. Take a family of auxiliary spans with endpoints all distinct, from distinct tripods other than i,j. Their union contains the interval \([b_i,b_j]\) in **one connected component**, treating spans as real intervals. Suppose a shortest subchain joining the two middles has last right end below \(c_j\).

In such a shortest chain the left and right ends increase, adjacent spans overlap strictly and nonconsecutive ones are disjoint. Indeed follow a shortest path of intersecting intervals between one containing each end, choosing as few intervals as possible. Containment permits omission, and after the first step each successive interval must extend to the right. Only the first can contain \(b_i\) and only the last \(b_j\). Endpoints are distinct from the two tested tripods. Write its spans \([l_s,r_s]\) for \(1\le s\le k\). For one span the order is \(l_1,b_i,b_j,r_1,c_j,c_i\). In general the ordered tips have indices
\[
 l_s:2s-1,\quad r_s:2s+2,\quad b_i:2,\quad b_j:2k+1,\quad
 c_j:2k+3,\quad c_i:2k+4 .
\]
Omit the P sections between tips \(1,2\), then \(3,4\), and so on. Insert the k auxiliary routes and the two right routes. This gives **one** simple end-to-end path. From the first tip use the odd-numbered auxiliary routes forward in increasing order, separated by the retained turns. Use the j route, backwards if k is odd and forwards if k is even, then follow the even-numbered auxiliary routes backwards in decreasing order. Finish through \(b_i,c_i\). Every retained turn and every added route is used once.

The omitted length equals
\[
                 b_i-l_1+\sum_{s<k}(r_s-l_{s+1})
                      +r_k-b_j+c_i-c_j .
\]
Subtract it from the sum of the inserted spans less their savings. By longestness this proves
\[
            2(c_j-b_i)\le v_i+v_j+\sum_{s=1}^k s([l_s,r_s]).     \tag{2}
\]
No intermediate interval of the chain is required to be short in physical length. In particular arbitrary empty gaps in the list of middles cancel.

## A test within one rank bin

At scale D divide B into consecutive bins of \(D/256\) sites and a possible last shorter bin. Consider two good middles i,j of this scale and orientation in one bin, \(b_i<b_j\). Their right endpoints must satisfy \(c_i>c_j\). Indeed if \(c_i<c_j\), the two right spans interlace with overlap containing at least \(D-D/256\) middles. Twice its length is at least \((D-D/256-1)g\), more than \(v_i+v_j\).

If both left counts are at least \(D/64\), then \(a_j<b_i\). If \(a_i<a_j\), the left spans give an interlacing overlap containing at least \(D/64-D/256\) middles, again too long. But \(a_j<a_i\) makes the two outer spans interlace at overlap \([a_i,c_j]\), impossible by the same calculation. Thus at most one such middle occurs per bin. These are the balanced cases.

For **any** two such middles, take auxiliary spans as in (2), each containing at most \(D/32\) middles. Then \(b_i,b_j\) cannot be in one component of their union. In fact the last right end of a shortest joining chain is below \(c_j\) since \(R_j\ge D\). The whole chain lies inside an interval containing at most \(D/32+D/256+D/32<D\) middles, using the first span, the bin gap and the last span. This interval contains \(b_i\). Thus its measure is at most \(\epsilon D\). The chain has depth at most two, so the right side of (2) is at most \(10\epsilon Dg\). But the left side is at least \((D-1)g\), a contradiction.

## Charging mergers over all scales

The remaining candidates have \(L<D/64\). Group them for now by the dyadic floor E of L, with \(E\ge D_0\). Among candidates with the same E discard one if it has no **later** such candidate within \(E/2\) ranks on B. This is a simultaneous test on the original group. The discarded positions at E are separated by more than \(E/2\), so there are at most \(1+2t/E\le3t/E\). For each survivor i fix one such later candidate j, possibly itself discarded. Its left span contains \(b_i\) strictly, and has count \(L_j<2E\le D/32\), where D is i's right scale.

Color tripods independently blue or red with equal probability. Select a coloring for which at least one quarter of the survivors are red with their indicated later candidate blue. Count only these red owners. Their auxiliary cover will have two types of spans, blue left spans and **previously counted** red right spans.

Run six separate sweeps, one for each residue of \(\log_2 D\) modulo six, in increasing D within that residue. Start each sweep with an empty union of intervals. Each step uses three operations.

1. Adjoin all as yet unused left spans of blue candidates with count at most \(D/32\), including any discarded candidates of the indicated color. Keep all earlier intervals.
2. Each red middle counted at this scale lies inside that union by its blue witness. Every previously inserted red span has count less than \(2D/64=D/32\). These spans use distinct tripods, with none of the current red owners present. Thus the preceding chain test applies. In a single bin the current red middles are all in **different components** of the union.
3. Adjoin all the right spans of these current red middles. In each occupied bin the earliest such right span reaches past all the other tested middles in the bin, since it contains at least D middles. Hence if the bin contains q of them, at least \(q-1\) old component gaps close. These gaps can be counted simultaneously over bins. Indeed the old components are disjoint intervals in order. Between consecutive tested middles of a bin choose one separating gap. The gaps so chosen in disjoint rank intervals are different.

The number of mergers per sweep is at most the number of component births. Each birth, when inserting a span disjoint from the current union, covers at least \(D_0\) previously uncovered middles. The union only grows, so there are at most \(t/D_0\) births. This counts new components even if created and merged during one step.

The number of bins over all D is at most \(\sum_D257t/D\le514t/D_0\). Thus there are at most \(514t/D_0\) balanced positions, \(6t/D_0\) discarded unbalanced positions and \(4(514+6)t/D_0\) surviving unbalanced positions, in this orientation. Doubling gives fewer than \(t/2\) good middles. Combining with the estimate for bad middles proves (1).
