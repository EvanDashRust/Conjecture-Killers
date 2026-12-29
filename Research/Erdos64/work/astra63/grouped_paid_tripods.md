# A dense paid triple with a repeated pair of rails

29 December 2026 UTC. This is the remaining sparse case of [dense paid tripods](dense_paid_tripods.md). In a three-bin record only two of its three bin pairs need to be sparse. The two pairs meet at one bin. The construction below uses that bin for the smoothing step and gives an actual path even when the other two bins always occur together.

Use the three-bin version of the cited statement, with primary tips 0 and 1, third tip 2, and fixed menu and payment data. Take \(m\ge\delta Bn\) records on n bins, \(B\to\infty\). Suppose that the pairs from one role X to each other role have multiplicity \(o(B)\) uniformly. No assumption is made on the multiplicity between the other two roles Y and Z.

**Conclusion.** There are \(\Omega(n)\) simple openings of a common power price in \([B,CB]\), disjoint off H, or a genuine dyadic cycle at equal labels. Thus under the physical comparison one must have \(|H|=\Omega(n)\).

It is enough to argue on subsequences as in the other density tests. Either a positive fraction of the records have Y,Z pair multiplicity \(o(B)\) after restriction, already covered by the cited proof, or there are \(\Omega(Bn)\) records at pairs of multiplicity at least \(\epsilon B\) for a fixed \(\epsilon>0\). Indeed if for every fixed \(\epsilon\) fewer than half were at such pairs eventually, take a slowly decreasing sequence. In the latter case greedily choose disjoint Y,Z pairs retaining \(\Omega(Bn)\) records. Each choice costs at most \(2B\) records and keeps \(\epsilon B\). Regard each such pair as one passive group of two distinct physical bins. Each role X bin and group have multiplicity \(o(B)\) together.

## 1. Coordinate splitting

As in [the pair proof](dense_paid_pairs.md#1-removing-common-lattice-factors), split the X bins by a common bounded modulus t. There is no need for a regularity condition at the passive groups. Use only the X bins in the potential, with \(\lambda,\epsilon_0,P\) as in that proof at the retained density. After discards the X degrees are at least \(\lambda W,\ W=B/t\), all but a fixed arbitrarily small fraction of incidences have good X bins, and \(\Omega(Bn)\) records remain.

Further split each passive group by the **ordered pair** of coordinate residues modulo \(2t\), keeping the full original identity of the group. Peel passive classes of degree below \(\kappa B\) and X classes of degree below \(\lambda W/2\), deleting all incident records. Here \(\kappa>0\) is a sufficiently small fixed constant chosen **after** t. The loss due to passive classes is at most \(4t^2 n\kappa B\). The loss due to X classes is at most that much again since every discarded X class lost at least half its initial degree to passive deletions.

Declare X classes losing more than \(\epsilon_0/4\) of their contacts bad, together with all originally bad classes. The additionally bad incidences are at most \(16t^2 n\kappa B/\epsilon_0\) by the preceding loss estimate. Thus after adjusting the initial tolerance and taking \(\kappa\) small the bad fraction is at most any prescribed fixed \(\tau\) depending just on \(\lambda\). Other X classes retain the goodness condition with \(\epsilon_0/2\) instead. The elementary coordinate gcd argument still applies, since \(P>8/\lambda\).

## 2. Costs of a step and of paying

At a current X bin entered by a record e choose uniformly a **different** outgoing record f in that X class. From the passive class of f choose uniformly a different record g, returning via g to its X bin. The next state is g. A step has the primary X gap between e and f and one of the following passive passages.

* Enter Y by f, follow the Y interval to g, and return by g. The fixed charge is \(D_Y=2(b_X+b_Y)\), with the gap in addition.
* Likewise using Z, with charge \(D_Z=2(b_X+b_Z)\).
* Enter Y by f, use a fresh record h in that same passive class to pass from Y to Z, and return by g. The charge is \(D_*=2(b_X+b_Y+b_Z)\), plus the two rail gaps. Choose h uniformly excluding f and g. The unused X contact of h is not entered.

The third kind has disjoint Y and Z passages regardless of their orders. Every passive gap in these formulas is zero modulo \(2t\). All crossings use the baseline prices unless varying one occurrence of role 0 by \(u-b_0,\ u\in U\), in a move visiting that role. Let \(\mathcal D\) be the set of resulting fixed charges. Then
\[
                d_*=\gcd(t,\mathcal D)
                    =\gcd(t,2b_0,2b_1,2b_2,U-U)
\]
since \(D_Y+D_Z-D_*=2b_X\), \(D_*-D_Z=2b_Y\), \(D_*-D_Y=2b_Z\). These are identities on fixed charges, with the rail distances accounted for in their actual congruence classes.

Fix a central crossing between two distinct records of one passive class using the first kind. It does not have an X gap. Write \(p_0\) for its actual total, so \(p_0\equiv D_Y\pmod {2t}\). Choose the ordered pair by a uniform first record and a uniform different second record of its passive class. Each member is marginally uniform.

At the two terminal X turns pay to H via primary roles 0 and 1 respectively. For a terminal designated role i the payment price has a fixed part \(A_i\), the X gap from the incoming record to a different f as above, and possibly a passive gap. If \(i=X\) use the payment on f with \(A_i=a_i\). Otherwise we enter the i bin by f, follow that passive bin to a uniformly chosen different record h of the passive class and use its role i payment. This gives
\[
                           A_i=b_X+b_i+a_i .
\]
The passive gap is again divisible by \(2t\). Thus
\[
               A_0+A_1 = 2c+2b_0+2b_1+2b_2\,{\bf1}_{X=2}.
\]
The two-part of \(d_*\) divides \(2c\) by the hypotheses, using the difference gcd when U varies. Choose powers D congruent to \(2c\) modulo the odd part of t and divisible by its two-part. The required charge
\[
                      D-A_0-A_1-D_Y\pmod t
\]
is a multiple of \(d_*\). Program a finite list of charges in \(\mathcal D\) adding to that residue. At most t suffice by shortestness modulo t. Use the empty list on the other side. Extend each list to a cyclic phase schedule by appending one ordinary Y move, then repeating the resulting list t times. Each half-process starts at phase zero and can stop at the phase immediately after its programmed list. Every full schedule costs zero modulo t. The actual gap at a final X turn and any passive payment gap are counted in the occupation variable, while \(A_i\) is added separately. In particular the two resulting stopping residues modulo t add to \(D-A_0-A_1-p_0\) modulo t. Choose lifts modulo \(2t\) giving this same identity modulo \(2t\), possible **before** choosing the central pair because \(p_0\equiv D_Y\pmod{2t}\).

## 3. Applying the occupation argument

We specify the changes to [Sections 2 and 3 of the periodic proof](dense_paid_tripods.md#2-two-directed-processes). Start the two halves independently from the two central records in their respective X classes. A state is an incoming record e at X with the current phase. Steps e to g choose f and then g as in Section 2. A middle h if prescribed is an auxiliary choice. The kernel on records is doubly stochastic since it composes two uniform distinct-neighbor transitions on respective classes. Thus each starting phase with uniform records retains uniform records. In reverse time choose f from the passive class and then the preceding record from its X class.

For fixed starting state e let \(S_k\) be the sum of k step prices to X states, including all prescribed gaps. Put \(U_e(x)\) equal to B times the sum over eligible stopping times k of the probability of \(S_k\) plus the terminal gaps equaling x. A terminal choice uses the same independent sampling of f and possibly h each time. The following checks give precisely the required bounds.

* Every step costs at most \(4B\) for B large enough, and the X gap alone exceeds \(\lambda B/16\) with conditional probability at least one half, both forwards and backwards. Thus (2) in [the pair proof](dense_paid_pairs.md#2-a-bounded-occupation-measure) holds with constant depending only on \(\lambda\). The reverse-time bad-bin estimate applies at the fixed stopping phase, with the same dependence. No lower speed from a passive class is needed.
* A terminal total has point mass \(O(1/B)\) conditionally on the current state. This uses the X exit f for a direct payment. For a payment with a passive gap use the extra uniform record h, even with f fixed. Thus the occupation variables are bounded by a fixed constant depending on \(\lambda,t,\kappa\). Beyond \(4B\) the same harmonic identity and squared-discrepancy estimate apply, with the expectation over the complete step including f, g and any h.
* At a good terminal X bin one can obtain either normalized gap parity with conditional probability at least \(\epsilon_0/4\). The passive gap is already divisible by \(2t\). Thus the mass estimate applies with \(J=100\) times a common multiple of the two schedule lengths. For the reverse count test a smaller inner interval of half-width 100 times the corresponding period times B for each half. The expected bad visits are bounded by \(\tau(1+201 C_0)\) on each of these smaller intervals, independently of t. For any central price \(p_0\), center the common reflection interval at \(s=(D-A_0-A_1-p_0)/2\). Before sampling the central pair test the smaller intervals at \(D/2\), trimmed by \(6B\) for the terminal choices. The actual center differs from \(D/2\) by at most \(2B\) for large B. The smaller tests therefore lower-bound the desired mass for every possible center.
* Average the squared discrepancies over the choice of f before the other transition choices. Call an exit f accurate for incoming e when its conditional mean squared error, summed on the enlarged integer interval, is at most \(\sigma B\). For a common accurate exit from two incoming tips, **all choices after f have identical law** and the step prices differ pointwise by the difference of the two X gaps. The translation comparison follows by the triangle inequality in the product norm (price variable and the common remaining choices), or by Jensen. The two flanking exits still give opposite translations of the desired magnitude. Hence the proof of [smoothing](dense_paid_pairs.md#4-smoothing-at-a-dyadic-scale) is unchanged. Enlarge the original test interval at \(D/2\) by an additional \(4B\) to cover the possible centers. The schedule periods and all smoothing tolerances are fixed before the list of scales.

Thus for all but a small fixed fraction of central pairs both halves pass the residue mass and variance estimates. We can also require different original X bins at their two tips, since the multiplicity from a particular original X bin to the passive group is \(o(B)\), whereas each passive class has at least \(\kappa B\) records. For one such pair use reflection about its actual s, and take D in the bounded range \([B,CB]\) selected by the discrepancy argument. As in [the exact probability test](dense_paid_pairs.md#5-a-positive-probability-at-one-exact-price), the two terminal occupations give a total probability \(\Omega(1/B)\), summed over a bounded number of stopping indices, of achieving
\[
            D-A_0-A_1-p_0
\]
as the sum of the two step totals and the terminal gaps.

## 4. Keeping the passages disjoint

Before the two final choices expose both histories up to the specified stopping states. Any repetition among original X bins or original passive groups costs \(o(1)\) in probability. This follows from the \(o(B)\) multiplicity per X bin and group, the two minimum class degrees and the bounded number of steps. The same bound times \(O(1/B)\) holds at the prescribed total, leaving one independent terminal point mass. A middle h in a Y-to-Z move does not use its X bin. It belongs to that move's own passive group.

At either terminal choice forbid f from using any previously used original group. In a terminal with a passive payment also forbid h from having its X contact at any previously used X bin, if that contact could be visited by the payment. Each restriction costs \(o(1)\) at that terminal and we retain the other terminal's point mass bound. At most one terminal payment can traverse an additional X contact. This requires X to be a primary role and the payment to be from the other primary role. When \(X=2\), the possible extra contacts are in the other bins of the respective terminal groups instead.

We must also avoid equality of the two terminal groups. At least one terminal is reached through a passive gap. Expose the opposite terminal completely, then the record f of this last passive terminal. The probability of the same group is \(o(1)\), and with f fixed the final choice of h still has the \(O(1/B)\) bound at the prescribed gap. This proves that all failures together cost \(o(1/B)\) after summing over the bounded number of index pairs.

In the surviving trajectories every visited passive group is new, each X visit is new, and any extra tip on a payment is unused elsewhere. A move within a group uses different records for entrance, exit and any middle switch. Its two passive rail pieces in a switched move are on distinct bins. The resulting simple path or cycle has exactly the stated dyadic price. Delete all records meeting any original bins of the used records and repeat, as in the pair argument. The number deleted each time is \(O(B)\). A positive fraction of the \(\Omega(n)\) resulting openings have one common price. This proves the conclusion.

This result concerns the physical record model and still assumes fixed prices and positive density. It does not require each of the two passive bins to be ordered in the same way. No formal verification is claimed.
