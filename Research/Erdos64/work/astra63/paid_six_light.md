# Light bin pairs with a signed price of six and two endpoint choices

This is the sparse-pair part of [the paid terminal calculation](paid_six.md). It adapts [variable progressions on parents](SignedTripodSaving.md) and [two thin pairs](TwoThinPairs.md). The turns here can involve two distinct contacts on one passive path. The final output is a power between actual labels. There is no assumption that one can close an arbitrary selected list of contacts.

## Input

Use \(L,\lambda,F,H\) as in [the short reduction](short_crossing_reduction.md#alternatives), with \(F\ge2^{\lambda^8}\), \(L=\lceil\log_2(2M)\rceil\), \(\lambda=\log_2 L\) and \(J_0=\log_2 F\). In this note require
\[
      |H|\le M/2^{J_0^{20}},\qquad
      z=2^{\lceil100000J_0\rceil},\qquad
      z^2\le B\le2^{2J_0^4},\qquad h=B/z ,
\]
with B dyadic. There are \(n=O(M/B)\) disjoint physical bins of at most B sites each, avoiding H. The link supports satisfy the following hypotheses in the same original physical graph.

* A pair record has distinct contacts \(I,J\) on different bins, a genuine length-three link and an arm to H of available prices 2,3 at either end.
* Alternatively a triple record has contacts \(I,J,K'\). The I bin differs from the other two. The J and \(K'\) bins can coincide, but their contacts are always distinct. Pair prices \(p=IJ,\ q=IK',\ r=JK'\) are the three lengths on a bare tripod, at most \(F^{10}\) each. One of \(p+q-r,p+r-q,q+r-p\) is six. Each contact has two available prices \(b,b+1\) to H, \(1\le b\le F^{10}+2\).
* Each link or arm misses all other bin sites and H internally, including the unused third foot. A chosen link has no H endpoint. Different records are disjoint including all contacts except for the final H sites of the arms. No two routes of one record will be used together.
* Each pair of bins in roles \(IJ\) or \(IK'\) occurs at most h times. In the pair case use only \(IJ\). No bound is needed in roles \(JK'\).

Then **fewer than \(M/F^2\) records** are possible for sufficiently large M. The joint hypotheses here are stated for a single type and placement of the bin coincidences. A fixed number of such families can be handled separately.

## A coherent family and parent cycles

Assume the contrary. Keep a common price vector and common low b at I. This costs at most \(O(F^{40})\) classes. In a repeated passive bin retain one common order of J and \(K'\), writing J first by renaming if needed. Color bins independently into the required roles, using one common color for the repeated passive bin. Keep compatible records. Choose one uniform bit independently on each bin and add it to its coordinate parity. Retain only records with I bit zero at their contact, and J bit \(p\bmod2\) there, where in the pair case \(p=3\). The two filters cost only fixed factors in expectation. No constraint is made at \(K'\). We have at least \(M/F^{43}\) records eventually, more than
\[
                         n h z^{.999},
\]
since \(nB=O(M)\). Use only \(IJ\) links for constructing the parent cycles. They and the bin turns respect the coherent parity. In particular every parent is even, and a traversal from one I contact to another by \(IJ\) links and bin turns is even.

Here are the estimates permitting the construction without a bounded-order assertion for signed price six. Put \(T=\lceil z^{.004}\rceil\). Give each \(IJ\) record mass \(1/h\). Pair masses are at most one, and the total mass at any bin is at most z. Build vertex-disjoint cycles of bins until at least \(n z^{-.001}/100\) bins are occupied. Before that stage the remaining mass is at least \(n z^{.999}/2\), counting only the representative pair. At each step take a minimum-order induced system on \(s\ge2\) bins of mass at least
\[
                (z^{.999}/16)(2s-s/\log_2(2s)).
\]
The case \(s=2\) cannot qualify. Every remaining bin has incident mass above \(z^{.999}/16\) by deleting one bin.

For \(x\le s/2\) bins with \(y\le x/2\) exterior neighbors, the two proper induced systems on the closed neighborhood and the complement cover all edges. Thus, writing \(f(s)=s/\log_2(2s)\),
\[
          2y> f(x+y)+f(s-x)-f(s)\ge x/\log_2^2(2s).
\]
The inequality follows because f is nondecreasing on the positive integers and \(x\le s/2\). It also covers one-site systems with zero edges. This gives simple vertex expansion \(\Omega(L^{-2})\), since \(n=O(M)\). After deleting at most \(T+1\) bins the remaining diameter is \(O(L^3)=o(T)\). Indeed sets larger than a sufficiently large constant times \((T+1)L^2\) and of size at most half the remainder retain half the expansion. Smaller sets have this much expansion as well by the minimum number of distinct neighbors \(z^{.999}/16\). Here \(L=z^{o(1)}\). Grow balls from each of two sites until both exceed half the remaining order.

Grow a path of T edges in this subsystem using distinct bins. At each internal bin leave at least \(h z^{.999}/100\) representative contacts strictly between the arrival and exit. The minimum weighted degree supplies this even after excluding previous bins at cost at most \(h(T+1)\). Close the path by a shortest connection after deleting its internal bins. Lift by bin turns. This gives a simple physical parent on at most \(2T\) bins of length between
\[
              D=\lfloor B z^{.002}\rfloor,\qquad
              U=\lceil B z^{.005}\rceil .
\]
The lower bound uses just the wide turns, and the upper follows from at most \(2T\) bin traversals and links of cost at most B each. The construction uses only the representative pair of each chosen record, so unused third feet impose no restriction even in a repeated passive bin.

Record the intervening contacts at the internal **I bins** of the long path used in each parent. Drop records whose J or \(K'\) falls on that same parent. This costs \(O(Th)\) per I bin by the two multiplicity bounds. As the path alternates roles we record \(\Omega(nh z^{.998})\) contacts. Activate the parents independently with probability one half, and keep a record only if its I contact is on an active parent and the bins of all its other contacts are off active parents. Each has probability at least \(1/8\). Fix a choice retaining a constant fraction. No retained record has been used to make an active parent, since such use would put both its I and J contacts on that construction.

The active parents and separate passive bins are now called labels for the chain construction, always distinct from the actual exterior set H. A label has at most U retained contacts. Every active-passive pair occurs at most \(m=4Th\) times. If J and \(K'\) have a common bin, count that bin as one passive label and keep its two contact coordinates separately.

## Peeling simultaneous classes

Divide each oriented active parent into consecutive sectors of at most \(\lfloor D/128\rfloor\) sites. Use one sector on each passive bin, which is short enough. There are \(O(n)\) sectors since the active parent lengths sum to at most \(2Bn\). Put
\[
        W_0=\lceil z^{.014}\rceil,\qquad \tau=\lfloor h z^{.990}\rfloor,
                         \qquad k=\lceil z^{.120}\rceil .
\]
Give each sector threshold \(\tau\). For every modulus \(2\le W\le W_0\) classify incidences there by the coordinate modulo W. On a passive label with both contacts use the ordered **pair** of residues. There are \(O(W_0^3)\) classes per sector over all moduli. Give each such class threshold \(\tau/(10W_0^4)\). Drop deficient sectors and classes, removing all incident records in full. The total cost over the entire procedure, including repeated peeling as other deletions occur, is \(O(n\tau)\), since a removed class stays empty.

When the two passive roles are distinct, at any J class with at most \(10k\) distinct \(K'\) labels among its remaining records, delete records to any of these labels having multiplicity at most \(10k\) there. Charge at most \(100k^2\) over the lifetime of a class after the rule first applies. The aggregate extra loss is \(O(n W_0^3 k^2)=o(n\tau)\). This is the [additional peeling rule](TwoThinPairs.md#1-saving-with-one-unrestricted-pair). No such loss is needed when the passive contacts share a bin.

## The initial progression

Use a chain of k distinct active labels alternating with distinct J labels, starting and ending active. Each transition uses a different record. At each visit stay in the sector of arrival and take the short turn initially. Excluding records to old labels on the opposite side costs at most \(O(m(k+W_0))=o(\tau/W_0^4)\). When using only \(IJ\) it suffices to exclude used I or J labels as appropriate. During an extension starting at I we can also exclude all records whose \(K'\) label has already been used. Unused third contacts impose no physical restriction.

Apply [the variable step construction](SignedTripodSaving.md#3-building-the-variable-progression) on the internal active visits. We recall the precise inputs. At each such visit the more populous side of the arrival gives at least \(\tau/3\) distinct possible coordinate gaps y to exits, \(1\le y\le D/128\). The alternative arc at circumference s gains \(s-2y\). If d is the gcd of all differences of these y, the assigned modulus \(W=2d\) is at most \(W_0\) since \(D/\tau=O(z^{.012})\). The estimate is unaffected by common passive bins because the exits here use only \(IJ\), with multiplicity at most m per active-passive pair. Keep the parameters
\[
     C_0=\lceil z^{.014}\rceil,\quad N_0=\lceil h z^{1.026}\rceil,
                         \qquad L_0=\lceil(N_0-1)/\tau\rceil .
\]

In particular \(C_0 U=o(N_0)\), \(L_0=O(z^{.036})\), and \(\log N_0=z^{o(1)}\). The [signed move and logarithmic progress proof](unit_path_saving.md#3-a-variable-step-construction-on-one-chain) therefore needs at most
\[
             2W(16W C_0 L_0+1)\lceil\log_2(N_0+1)\rceil+1
                       =O(z^{.0781})
\]
actual visits in a single process. The signed move for \(Wf,\ 1\le f\le\tau\), costs \(O(D/\tau+1)<C_0\) signed increments by the difference-set walk there. Only one exit is used at each visit. One of the at most \(W_0\) processes succeeds by \(z^{.100}\) internal active visits. This gives a real progression of step W and span \(W(N_0-1)\). Fill the remaining visits and group all other internal active turns into packets of at most W with total gain zero modulo W, leaving fewer than W unused. Each group can extend the progression by its gain, since \(WU<W(N_0-1)\).

At each end choose a fresh record at the same active sector and in the coordinate residue modulo W of the neighboring chain contact. Take the linear turn to it and the arm to H there. These terminal records are available by the class thresholds, and the choices can avoid all records already used on the chain. For now take their common low b. The resulting progression has even initial residue \(\rho\bmod W\) since between its initial and final I contacts it uses the coherent bin colors, and both end arms add \(2b\) together. These end turns cost zero modulo W, so the end records need not be fixed until after the next step. The temporary last arm can be replaced by another at the same low without changing this residue contribution. Every record used for an arm uses no other C contact.

## Three residue increments, including coincident passive bins

In the pair case a two-link extension from the last active label to a new passive label and on to another new active label adds \(2p=6\bmod W\). Use fresh records with linear turns in the arriving coordinate class. The replaced terminal arm has the same b. In the tripod case one similarly has
\[
                       2p,\qquad 2q,\qquad p+q+r
\]
as separate extension increments, by \(IJI,\ IK'I,\ IJK'I\), respectively. Turn costs are zero modulo W because each turn uses matching coordinate residues, and the price vector is constant.

For distinct passive bins in the last extension, use a fresh \(IJ\) record with both passive labels unused. At J choose a different record in the incoming class whose \(K'\) label is fresh. If there are more than \(10k\) choices of this label there is room to do so. Otherwise the \(K'\) label of the arrival record has more than \(10k\) records in this class by the extra peeling rule. At \(K'\) proceed to a fresh active label using the arriving class there. Every turn avoids the interiors of all unused records. Different arrows use different records.

For coincident passive bins the \(IJK'I\) extension must use **two disjoint turns in that one bin**. Choose the first record i from the appropriate active class, at a fresh passive bin. Write \(b_i<c_i\) for its J and \(K'\) coordinates there. In its paired-residue class there are many other records whose active labels are fresh. There are at least \(\tau/(10W_0^4)-O(m(k+W_0))\) of them. We may enter at \(b_i\) or \(c_i\) before choosing the route. Use the following orders.

* If at least a third of the other records have \(b_j>b_i\), choose two of those with \(b_i<b_j<b_l\). Use the segments from \(b_i\) to \(b_j\) and from \(c_j\) to \(c_l\), joined by the \(JK'\) passage of j. Both latter endpoints exceed \(b_j\).
* If at least a third have \(c_j<c_i\), use the reflected construction entering at \(c_i\).
* Otherwise many have \(b_j<b_i<c_i<c_j\). Choose two with \(c_j<c_l\) and use the first construction again.

In all cases the two segments are disjoint, both cost zero modulo W, the two outer records i and l visit different active labels, and the inner record j uses only the passive pair. The three selected record prices total \(p+q+r\) even in the reflected case. The next active visit has a fresh class at the residue of its arrival.

## An actual power at H

Let g be the gcd of W and all the available increments. W is even, and so are the increments. In the pair case \(g\mid6\). In the triple case the integer combinations include \(p+q-r,p+r-q,q+r-p\), one of which is six. Hence in either case \(g\in\{2,6\}\). At the two end arms we may increase both prices by one. Select \(\rho\) or \(\rho+2\) as the provisional residue so it is even and, when \(g=6\), nonzero modulo three.

Choose a power of two in
\[
                              [kD/8,kD/2]
\]
in that residue modulo g. For \(g=6\) the allowable residues two and four alternate at successive powers, and the interval has ratio four. The increments generate exactly the subgroup of multiples of g modulo W. Nonnegative sums suffice, using fewer than W terms by the shortest partial-sum argument in the finite group. Extend the chain to reach precisely the selected power's residue modulo W, making the final arm choices as prescribed.

The real progression still starts below \(kD/8\) and ends above \(kD/2\). The at most \(z^{.100}\) exceptional active turns cost \(O(z^{.100}U)=o(kD)\). There are \(O(W)\) added steps. All other short turns cost at most \(D/128\) each, the extra passive middle turn counted as well. Each link or arm has cost \(O(B)=o(D)\). At least \(k-2-z^{.100}-W\) grouped active turns provide a high choice of at least \(127D/128\) apiece. Thus the power is realized.

This is one simple path between actual H labels or one genuine cycle at a repeated label. In particular H sites are excluded from the parent rails and record interiors, and two turns in a repeated passive bin were checked explicitly. No other bin or parent label is visited twice in one chain. Each candidate arm uses an untouched record, different from the one at the other end.

Remove all used parent and bin labels and every used record, at a total loss \(O(kU)\) per chain. Repeat the peeling and selection. The initial retained count is \(\Omega(nh z^{.998})\) and the total peeling cost is \(O(nh z^{.990})\). Hence there are
\[
       \Omega(nh z^{.998}/(kU))=\Omega(n z^{-.127})
\]
chains with private open supports. The unweighted bound \(nB\ge M/F^{43}\) and the upper bound on B show that this number is much larger than \(|H|L\), as \(J_0^{20}\) dominates \(J_0^4\) and all fixed multiples of \(J_0\). A repeated label already gives the contradiction. Otherwise this exceeds the [actual power projection budget](simultaneous_apices.md#joint-projection-budget). This proves the light-pair estimate.
