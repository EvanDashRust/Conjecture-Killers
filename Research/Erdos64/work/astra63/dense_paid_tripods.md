# Paid tripods and varying menus on arbitrary dense path systems

29 December 2026 UTC. This is the no-girth extension of [the paid incidence argument](finite_paid_tree.md) using the [occupation measure on pairs](dense_paid_pairs.md). The main change is to prescribe a periodic sequence of actual crossing and cluster choices before the walks are drawn. This allows signed cancellations involving the third arm, even though a walk traverses any individual record only once.

## Statement

Use disjoint oriented physical paths called bins of orders at most B. Each bin has a designated role. Each record in a homogeneous family has one primary tip at a bin of each available role, either 0 and 1 or 0, 1 and 2. In the two-bin case a record can instead carry a cluster, a second tip of type 2 in its bin of role i, where \(i=0\) or 1 is fixed. In that case fix h the distance between the two tips and fix their order. The closed cluster intervals in that bin are disjoint. All tips in a bin are distinct.

Use the physical data of [linear packing](linear_packing.md#3-physical-pricing-of-the-prefix). More precisely, keep fixed positive integer arm prices \(b_0,b_1\) and \(b_2\) when relevant, allowing \(b_1=0\) for a pair. A record supports a simple path for each chosen pair of tips at price the sum of the corresponding arms. Its role 0 arm admits a finite menu U containing \(b_0\) for these tests. As an alternative to crossing, at either primary tip the record admits a payment to a label in H of price \(a_0\) or \(a_1\). The prices obey
\[
       a_0+a_1=2c+b_0+b_1,\qquad c\text{ a power of two}.
\]
For varying U require \(2^{\nu_2(\gcd(U-U))}\mid 2c\). For constant U require \(2^{\nu_2(b_0)}\mid c\). No simultaneous use of two routes in a record is assumed.

Through routes miss all bins internally. A payment may additionally pass through the **other primary tip** of its record. All supports of different records are disjoint off H and the bins. H misses all bins and all through routes. Payments avoid H except at the last vertex. The number of records incident to any two bins together, counting every bin pair of a triple, is \(o(B)\) uniformly.

**Theorem.** Fix \(\delta>0\), let \(B\to\infty\), and suppose there are at least \(\delta Bn\) records on n bins. Then there are \(\Omega(n)\) disjoint-off-H simple paid paths at one common power price in \([B,C B]\), allowing a simple cycle when the two endpoint labels agree. Constants depend only on the given fixed data. Hence \(|H|=\Omega(n)\) under the fixed-power comparison in a dyadic-free graph of order at most N. In particular there is no need to assume that the projected system has large girth or that uses on different path sections require different parent cycles.

## 1. Role schedules with specified total residue

Apply Section 1 of the pair argument to the **primary** coordinates of the incidences, preserving all choices within retained records. Use a separately reserved full cluster interval whenever a tip belongs to one. Each bin still has its original role after splitting. The potential proof uses only the number of records deleted and at most \(B/t+1\) tips per split bin. It applies verbatim to three roles, since a discarded record is lost just once. We obtain the bounded integer t, \(\lambda,\epsilon_0\), and an arbitrarily small fixed bad-incidence proportion \(\tau\) depending only on \(\lambda\), as there. Badness is measured by the same normalized-coordinate residue concentrations.

Fix the desired power residue R modulo t equal to \(2c\) on its odd part and zero on its two-part. Consider a bin-role word from 0 to 1 with no adjacent repeats. It will be traversed using its consecutive transitions through different records. The baseline charge on a transition \(i,j\) is \(b_i+b_j\). Every bin turn contributes a multiple of t by our splitting. If there are \(n_i\) occurrences of role i, the baseline including the terminal payments is
\[
                             2c+2\sum_i n_i b_i\pmod t.             \tag{1}
\]

Use either of two kinds of correction, depending on the type.

1. For varying U, on any transition involving role 0 add \(u-b_0\) by taking \(u\in U\). All other arm costs are unchanged. We do not need cluster corrections in this case.
2. With constant U and a cluster at i, permit a correction when visiting an **internal** bin of role i. Suppose the incoming and outgoing contacts have at least one other cluster strictly between their two intervals, with both contacts primary at baseline. The following corrections are available:
\[
                    b_2-b_i+h,\qquad b_2-b_i-h,\qquad
                    b_i+b_2-h .                                  \tag{2}
\]
For the first two, switch the contact to the other tip in exactly one of the two records. Switching the earlier or later contact in physical order gives the two possible signs, regardless of traversal direction. In the third, bypass an intermediate cluster by its local passage. The charge in (2) is attached to the **bin turn**, including when it changes the incoming record's spoke. It requires no change at the other end of that record. A record has its cluster at only one bin, so different turns never ask for competing changes.

For varying U let \(g=\gcd(t,U-U)\). For a cluster with constant U take g the gcd of t and (2), so \(g\mid2b_i\). Otherwise use \(g=t\). The corrections generate every multiple of g modulo t. Any one correction sum in that subgroup requires at most t uses, by shortest paths in the finite residue group with the listed increments. The nonnegative sums give the subgroup since the group is finite.

Construct the word as follows, taking \(m=8t\).

* For varying U or a cluster at role 0, \(2^{\nu_2(g)}\mid2c\). Use \((0,1)^m\).
* Otherwise choose \(0\le k<g\) with \((g/2^{\nu_2(g)})\mid k\) and \(2^{\nu_2(g)}\mid2c+2kb_0\). The choice is licensed by \(2^{\nu_2(b_0)}\mid c\). With two bin roles we have \(g\mid 2b_1\), so use \((0,1)^{m+k}\). With three bin roles take \((0,2,0,1)^k(0,2,1)^{m-k}\), giving \(m+k\) occurrences of 0 and m of each other role.

In all cases (1) is R modulo g. Use the corrections on separate internal steps to obtain R modulo t. The choices of m provide more than t available steps when corrections are needed, even when leaving unchanged the first and last transitions, and the first two and last bin turns.

Write the word as \(r_0,\ldots,r_j\), and \(p_0\) for the fixed baseline crossing price from \(r_0=0\) to \(r_1\). Extend it to a circle of phases by returning from \(r_j=1\) directly to 0 and repeating the circle t times. The sum of all prescribed crossing costs and turn corrections in a whole period is zero modulo t. The period length is denoted by m' below. A crossing carrying a menu correction may be traversed in either direction, using its one fixed chosen price. A bin carrying (2) can likewise be traversed in either direction, using the appropriate local choice.

## 2. Two directed processes

Choose a central record, using its primary contact of role 0 and its contact of role \(r_1\). These may be two of three roles. The two half-walks are independent conditionally on this record.

* The left process starts at phase 0, at the central record in the role 0 bin, and runs through the schedule backwards. It may stop on any turn in phase 0.
* The right process starts at phase 1, at the central record in its bin of role \(r_1\), and runs forwards. It may stop on any turn in phase j.

At phase l the state e is an incoming record at its designated bin of role \(r_l\). Uniform states at a given phase mean a uniform record from the whole remaining system. At that bin order the m contacts by their primary positions. Choose a uniformly random outgoing record excluding the incoming one and its two cyclic neighbors, and take it to its next prescribed role. The conditional matrix at the bin is doubly stochastic and each probability is \(1/(m-3)\) when allowed. In particular an intermediate cluster is always available. The next state is uniform if the previous state was, phase by phase. The reversed transition also has the same exclusion and uniformity.

For a transition \(e,f\) at phase l use the formal price
\[
                        w(e,f)=g(e,f)+d_l,\qquad
       g(e,f)=\text{physical distance between the primary tips}.
\]
Here \(d_l\) adds the outgoing prescribed crossing cost and any correction (2) at this bin. Thus it depends only on the phase and direction. Even when \(d_l\) is negative, \(w(e,f)>0\): the primary distance at a cluster switch exceeds h by disjointness and ordering of the intervals. It is at most \(2B\) for large B. These formal prices are only used to total a full route. At a stopping phase the payment replaces the crossing, the bin turn is uncorrected, and we count just the primary distance at that last choice for the occupation measure.

For either process put \(S_i=\sum_{\ell=1}^i w(e_{\ell-1},e_\ell)\) counting transitions in process order, \(S_0=0\). Define
\[
              U_e(x)=B\sum_{i\ge1}\Pr_e
           \big( e_{i-1}\text{ has stopping phase},\
                       S_{i-1}+g(e_{i-1},e_i)=x\big).
\]
Each e includes its phase. For \(x>2B\) the recursion \(U_e(x)=\mathbb E_f U_f(x-w(e,f))\) holds. All prices and cumulative variables in these formulas represent integer lengths. Claims of physical simplicity use only the final short trajectories.

The gap and point-mass bounds of [Section 2 on pairs](dense_paid_pairs.md#2-a-bounded-occupation-measure) hold uniformly in the initial phase. At most two exits have any specified gap. The probability of a transition of cost at least \(\lambda B/16\) is at least one half for B large by the previous argument, because \(d_l\) is uniformly bounded and at most three choices were excluded. The laws for past increments given a terminal state have the same bounds, using the transpose kernel at each previous phase. In particular expected visits of \(S_i\) to any length-A interval are at most \(C_0(1+A/B)\) for \(C_0=C_0(\lambda)\). The uniform \(U_e\le C_1(\lambda,t)\) and total discrepancy (3) there follow by the same proofs, averaging over uniform states and **uniform phase** for (3). The two processes have separate identical bounds.

## 3. Residues, smoothing and the target

Take a power D of the prescribed residue R and put
\[
             2s=D-a_0-a_1-p_0,\qquad J=32m',\qquad
                           I=[s-JB,s+JB].
\]
A first stopping opportunity from each of the two initial phases has a deterministic residue of \(S_{i-1}\) modulo t, left zero and right the sum of prescribed charges after the central step through first arrival at phase j. The primary terminal gap also vanishes modulo t. Every later stopping opportunity has the same respective residue because the total period charge vanishes. Thus these two residues add to \(2s\) modulo t, by construction of the word. Choose lifts \(\rho_L,\rho_R\) modulo \(2t\) adding to \(2s\). The center s is allowed to be half-integral.

We record why both required estimates of the pair proof still apply.

1. For \(s>(J+4m')B\) the stopping indices in a given process form one residue class modulo m'. There are at least ten such opportunities with \(S_{i-1}\) in I trimmed by \(3B\), on every trajectory. Averaging at the fixed starting phase over the uniform central record, the expected number of these at bad bins is at most
\[
                        3\tau(1+C_0(1+2J)/m').
\]
Indeed the proportion of records at a bad bin in the stopping phase is at most \(3\tau\) by the incidence bound. Reverse from that phase for each permissible \(i-1\). The process of past increments is the same for all these indices, since the phase is the same. For each fixed reversed starting state compare the count of visits to I in one index class to one plus the total divided by m'. This is the reverse argument used in [Section 3 on pairs](dense_paid_pairs.md#3-mass-at-a-prescribed-residue). Taking \(\tau\) small before t, the loss is below \(1/20\). On each visit to a good bin the final gap has either normalized parity with probability at least \(\epsilon_0/2\). Hence for all but \(1/20\) of the starts in the specified phase,
\[
                      \sum_{x\in I_{\rho}}U_e(x)\ge\epsilon_0 B
\]
at the prescribed residue for that half, where \(I_{\rho}\) is the corresponding residue class in I.
2. For each process the variations in successor cost at a fixed phase due to the primary coordinates are exactly variations of the primary distance, because \(d_l\) is fixed. Thus the common-left-exit and common-right-exit differences in [Section 4 on pairs](dense_paid_pairs.md#4-smoothing-at-a-dyadic-scale) are unchanged. Each comparison may lose another four candidate exits, harmless since the eligible sets have size tending to infinity. At each of these fixed starting phases, (3) there can be used with the right side multiplied by m'. Choose a sufficiently long fixed list of the same admissible scales for both processes and sum the two discrepancies. We may require \(D\le C_2 B\) with fixed \(C_2\) because the residue has bounded exponent gaps. This produces one common scale with arbitrarily small error in (6) there for all but \(1/10\) of the starting records in each of the specified phases. Use the same \(J=32m'\) in both the signed-shift generation and the shell enlargement.

Choose a central record satisfying both mass and accuracy requirements for both processes. The reflection \(x\mapsto2s-x\) interchanges the selected classes. Their size is \(O_{m'}(B)\). Choose the error in the variance estimate sufficiently small in terms of \(\epsilon_0,m'\). The product sum of the two occupations under reflection is then \(\Omega(B)\), by the same mean and Cauchy–Schwarz bound. By (2) and the uniform binomial tail as in [Section 5 on pairs](dense_paid_pairs.md#5-a-positive-probability-at-one-exact-price), there is a constant \(K_0\) such that even after restricting both stopping indices to at most \(K_0\), the sum of the joint probabilities of hitting the reflected total is \(\Omega(1/B)\).

## 4. Disjoint physical choices

For two fixed stopping indices reveal all but their last choices. Require each visited original bin to occur only once in the two paths together, including the bins at the ends of the central crossing. The probability of any unwanted repeat before the final choices is \(o(1)\), since any pair of original bins supports \(o(B)\) records and at every choice there are \(\Omega(B)\) options. Given the revealed history, the probability of the specified total is still \(O(1/B)\) by a last choice on one side, after revealing the other. At either last choice forbid every record incident with a previously visited bin apart from the current one, testing **all** its tips. This costs \(o(1)\) and we still have the other independent last choice to bound the exact probability. The total loss over the boundedly many index pairs is \(o(1/B)\).

We spell out what this guarantees for a surviving pair of trajectories.

* Two nonconsecutive through visits cannot need the same record. Both use two of its at most three distinct bins, so some bin would have been repeated. The immediate reverse through the same record was disallowed by the transition itself. The last records cannot be through records or equal to each other, by the test on their other bins. The other **primary** bins at the two payments have opposite roles and are not visited anywhere, so even a payment passing its other primary tip causes no interference.
* At a cluster switch to the other tip the earlier or later primary contact is chosen exactly as in (2). The changed meeting site is on the same side of the other cluster in that traversal, and the changed record spoke and the new bin interval agree at the new site. Each through record is affected on at most its own cluster side.
* An intermediate bypass uses a fresh record. Indeed the two-bin records with a cluster always use their cluster bin in any through crossing, so they cannot cross elsewhere on the walk. The bypass record differs from both records of this visit. Its two cluster tips are internal to the traversed bin interval. The link between them avoids its unused tip, even if that tip belongs to a visited bin. A payment cannot use this bypass record by the last-choice exclusion. Different bypasses use different original cluster bins.
* Each bin traversal therefore uses a simple path, meeting the two actual incident records exactly at their selected tips. All paid and through routes on different records are private off the bins and H. There is a single resulting path of price
\[
                      a_0+a_1+p_0+2s=D.
\]
The two endpoint labels can coincide, giving a simple cycle.

Finally repeat the one-opening construction after discarding all records touching the original bins incident to any used record, including all payment and bypass records. Each step costs \(O(B)\) records and keeps the old disjointness for the next step. Apply the proof at half the original density until \(\Omega(n)\) openings have been selected. Pigeonhole the common length from the bounded range of powers. This proves the theorem.

The [finite checker](check_dense_paid.py) exercises modular schedules, both cluster orientations, doubly stochastic transitions and the harmonic occupation identity. See its [receipt](check_dense_paid.txt). The argument is written, without formal verification. It makes no claim for unbounded price types or a positive fraction of the contacts in a bin belonging to each single bin pair.
