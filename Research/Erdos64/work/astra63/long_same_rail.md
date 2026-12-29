# Long returns to one rail followed by a passage to the opposite rail

29 December 2026 UTC. This is a placement estimate for paths from a collection of marked start positions to a second rail. The selected long step begins and ends on **the same** rail. A short suffix may touch that rail several times before leaving it. Its final site on the opposite rail may be common to arbitrarily many records.

## Data and conclusion

Use the two rails A,B and the [order test](guided_activations.md#a-weighted-selection-on-guided-rungs). Their combined length is below the terminal gap g, and their orientations are opposite on P. Use the [two separate layouts](finite_strips.md#the-two-real-templates-on-an-isolated-paired-region). Each is one terminal path or one cycle retaining the whole designated rail and missing the opposite one. A family of disjoint replacements for disjoint closed portions of that rail costs \(O(p)\) in sum when their interiors avoid the remaining layout. The constant in this statement is fixed, and all records below avoid the fixed exterior portions of both layouts. We work with \(p\to\infty\).

A record i consists of these physical data.

* A proper P-ear \(R_i\) from \(x_i\) to \(v_i\) on A of length \(D_i\ge T\), with \(T\to\infty\).
* A path \(S_i\) from \(v_i\) to a site \(z_i\) on B. It meets \(R_i\) only at \(v_i\). Its only P sites besides \(z_i\) are at most K sites of A, including \(v_i\), all within \(\eta D_i\) of \(v_i\), for \(\eta\to0\). Its final part from its last A site \(w_i\) to \(z_i\) is a proper rung of price at most \(CD_i\). In particular a suffix of length \(o(D_i)\) with boundedly many P sites as specified suffices.
* The record sets \(R_i\cup S_i\) are vertex-disjoint except at the final B sites.
* Each \(x_i\) has a reference rung with A tip \(a_i\) satisfying \(|a_i-x_i|\le CD_i\), and of price at most \(CD_i\). On the list of **different** references any B coordinate occurs at most twice, as for a simple short traversal. A different fixed multiplicity bound also works. One reference may be used for many records. The two fictitious boundary pairs are also allowed as references with the obvious distance convention. References need not be disjoint from our records.

The constants C and K are fixed, at least one. The number of records is \(o(p)\). More explicitly, for every fixed \(0<\delta<1\), after requiring \(\eta<\delta/100\), the number is at most
\[
                       O(\delta p+p/T)+O_{\delta,C,K}(p/T^{1/5}) .       \tag{1}
\]
The support hypothesis is literal. For example a suffix that goes through another record's start would need a separate selection argument first.

## 1. Short spans, then separated bins

Set aside records with \(|x_i-v_i|<\delta D_i\). Use their closed spans greedily by decreasing \(D_i\), discarding those intersecting the selected span at each step. A selected span of price \(D_i\) accounts for at most \(4\delta D_i+1\) distinct starts. The selected ears can be used at once on P, so their prices sum to at most p. This gives the first term of (1), without summing over scales.

On the other records fix a scale \(D\le D_i<2D\), where \(D=2^j T\). By the same-rail test \(|x_i-v_i|\le D_i\). Reflect both coordinate orders as needed so \(x_i<v_i\) in a subfamily. Divide A into bins of \(\max(1,\lfloor\delta D/10\rfloor)\) sites. Group by the two bins X,Y containing \(x_i,v_i\) respectively. Within a group the whole X bin is strictly to the left of all \(S_i\) contacts on A, since the within-bin widths and \(\eta\) are small relative to the required separation. Every site on A used by the group is within \(4D\) of X.

There are \(O_{\delta}(p/D)\) groups at this scale. Indeed Y has \(O_\delta(1)\) possibilities at each X, and \(D\le p\) on a nonempty scale. Groups with fewer than \(D^{4/5}\) members therefore cost \(O_\delta(pD^{-1/5})\) in total.

Partition the remaining groups into \(O_{\delta,C}(1)\) classes so the following hold within each class.

1. In order of X, the X bins are separated by more than \(100(C+1)D\). First group by bin-index difference and then by a sufficiently large fixed residue on the X indices.
2. The sets of B sites \(z_i\) are **strictly ordered between groups**. To obtain this, note that the final proper rungs already enforce weak order by the [inversion test](guided_activations.md), since \(|w_i-x_i|\le 3D\). A single z cannot occur in five separated groups. Otherwise take one record at z in each. Among the middle three the reference rungs are different by the X separation, and are real since their A tips lie strictly between the exterior records' final A tips. One of the three has B coordinate different from z. This makes a strict inversion with the first or last record's final rung, impossible by their A separation and prices \(O(CD)\). Thus keeping each fourth group in order in a separate class suffices, since every intervening group between two equal B tips has those same tips.

## 2. Many different B tips

In a large group with at least \(D^{2/5}\) distinct B tips take one record per tip. In increasing x order select at least \(D^{1/5}\) with monotone B tips by Erdős–Szekeres. Pair consecutively, setting aside at most one. On the B-only layout replace the interval between the two B sites in each pair. Go backward through one entire record, travel on X between the two x sites and then through the other entire record. The X connector misses every suffix in that group by separation. The connecting intervals on X are disjoint, as are those on B by monotonicity. No other A sites are needed outside the records.

All such replacements across one class coexist. Distinct groups have strictly separated B ranges and disjoint regions of A. The crossing supports meet none of the fixed exterior portions. Thus each of these groups contributes \(\Omega(D^{6/5})\) to the same price bound \(O(p)\), using just the R lengths.

## 3. Many suffixes to one B site

Otherwise there are at least \(D^{2/5}\) records at one actual z. Again in increasing x order take a monotone list in the other tips v of at least \(D^{1/5}\) members. Here we use the A-only layout.

For increasing v take an odd number of them, losing at most one. Enter the first x and take its R to the first v. Follow A between v sites 1 and 2, cross back to x site 2, and continue between x sites 2 and 3, and so on. End at the last v, then take A onward. This is one simple replacement and uses no suffix.

For decreasing v write the list as \(0,\ldots,h\), so the first v is largest and the last x is largest. We include details about the exit because returning from the last v along A in the original direction could repeat a previously used portion.

Let \(m_i\) be the largest A coordinate met by \(S_i\), for \(i=0,h\). In particular \(m_0\ge v_0\). The two maxima are distinct. Mark all A sites of these two suffixes in the region of the v's. Among the open gaps left by at most \(2K\) marked sites, one holds \(\Omega_K(h)\) of the intermediate v tips, as none is itself marked. Include the two end gaps in this count. Retain a largest even number \(2l\) of these intermediate records in that gap in list order. Append record h, for a total odd number. Use their R passages in that order as before, going **backward** on each v-to-v turn. All the turns on the v side use only the chosen open gap, since the last R arrives at \(v_h\) from the x side. On X all turns are forward.

* If \(m_h>m_0\), follow \(S_h\) up to \(m_h\) and take A onward.
* If \(m_h<m_0\), follow \(S_h\) to z and then \(S_0\) in reverse up to \(m_0\), and take A onward.

The chosen suffix portions miss all v turns by the marked-gap choice and all x turns by the bin separation. They are disjoint from every selected R except at the intended join at \(v_h\). They never meet B except at z if used, and meet one another then only at z. At exit every earlier A site used has strictly smaller coordinate than the exit. This gives a simple replacement on A, even when the suffixes have extra A contacts.

Each such group again contributes \(\Omega_K(D^{6/5})\), and all the replacements in one class install simultaneously. They use disjoint closed A spans, and any z sites used are different by the ordering of groups. Together with Section 2 this bounds the number of large groups by \(O_{\delta,C,K}(p D^{-6/5})\). Each has \(O(D)\) members by distinctness on X. This proves the count on this scale. The dyadic series gives (1).

## 4. Selecting the last substantial step of a path

As an application suppose a linear family of paths from distinct \(x^0_i\) on A to B, disjoint except at their B ends, uses A at most K times per path and meets P only at these A visits and its last B end. Suppose each has price at least \(c L_i\), for some fixed \(c>0\) and sizes \(L_i\to\infty\) uniformly. The start \(x_i^0\) has a reference as above but with both price and distance bounded by \(C L_i\). Use the same exterior support condition. For every fixed \(\epsilon>0\) there is a fixed \(c_\epsilon>0\) such that, apart from at most \(\epsilon p\) paths, their **last** A-to-B step costs at least \(c_\epsilon\) times the whole path price.

Otherwise there would be a linear subfamily on a sequence with final-step fraction tending uniformly to zero. Pass to a common number of A visits. Choose the last step index j whose fraction of total price is bounded below by some fixed positive constant on a further linear subfamily. There is such an index since there are at most K steps and their costs sum to the total. By further thinning, all later step fractions tend uniformly to zero, by the maximal index choice and diagonalization. Step j has both ends on A, and its price \(D_i\) tends uniformly to infinity. Its suffix is \(o(D_i)\). By the same-rail test the total displacement to the start of step j is bounded by the full price, hence \(O(D_i)\). So the old reference still has both required bounds. Applying (1) contradicts linearity.

In this application any ordinary A edge counts as a step. The selected step j of diverging length is therefore a genuine P-ear. The conclusion concerns only the final rungs, allowing repeated targets. It is not itself an upper bound for the number of long rungs to a common target.

The [order controls](check_long_same_rail.py) trace the nested exits in 188,556 small systems and 12,400 longer seeded systems, with extra rail contacts on both end suffixes. The [receipt](check_long_same_rail.txt) records both exit cases. These tests use synthetic private paths and do not establish the asymptotic claim.
