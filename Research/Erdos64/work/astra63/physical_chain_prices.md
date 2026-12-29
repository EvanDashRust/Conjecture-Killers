# Arbitrary long paths in the complement of a cycle packing

29 December 2026 UTC. Written argument using the earlier price and comparison inputs. This treats the damage branch in [Vivian 441](https://github.com/EvanDashRust/Conjecture-Killers/blob/39845d65/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-441.md#5-reassemble-isolated-segments-to-diagnose-the-damage-budget). We do not estimate the number of all missing incidences. A whole part hanging from one joint will cost at most one marked test there.

## Statement on actual paths

Let G be finite simple dyadic-free of order at most the one-defect minimum N, and J at least two bound the number of positive power-of-two lengths of simple paths in G, including one. Let H be a set of h actual vertices including every site of degree below three. Let every cycle of \(G-H\) have length below \(L\), where L is an integer at least four. Put
\[
                 T(L)=2^{C L\log_2^2(2L)}
\]
with a sufficiently large absolute C. Use f different connected components of \(G-H\), specifying two different terminals and a longest path between them in each, of length \(r_i\ge1\). Let \(R=\sum r_i\). Use **actual** simple terminal paths in the respective components.

For some absolute \(\eta>0\), each such path has a through interval \([a_i,b_i]\) of true alternative lengths such that
\[
              \sum_i (\,2a_i-b_i+\eta r_i\,)_+
                                    \le T(L)(hJ^2+f).             \tag{1}
\]
No price interval is assumed on any hanging piece, even with high-degree labels and single incidences at both ends. Component sizes and the number of internal sites seeing H are unrestricted. This statement concerns one prescribed terminal pair per component. We give the application to disjoint packing ears below.

One can restrict to components of terminal length at least ten, treating shorter ones at their original lengths with a cost of \(O(f)\). For invoking the strict one-defect test on a single block, also charge any single-component case in which that entire component is a single block and there are no other sites to omit. Its longest path has length at most \(L^2\), by the elementary path bound for a 2-connected graph. More generally we can set aside every component with \(r_i\le 10L^2\), at total error \(O(fL^2)\).

## At a block of a prescribed chain

Keep, in each of the remaining components, the chain of blocks and bridges between its chosen terminals. Call its successive segments links. Each nonbridge link is a 2-connected graph B with specified entrance and exit. The chosen path uses a maximizing transit at every link. Every nonbridge transit has at most \(L^2\) edges. All hanging components outside the chain meet it at just one joint and see H, since otherwise restoring the joint and pruning a possible leaf would violate the one-defect comparison. Count a direction from a chain site to H through such a group, or a direct H incidence, as an attachment. Attachments at distinct sites are private off H and restore the full stars of the attached interior sites.

Separate the nonbridge links as follows.

1. **Ordinary.** All nonterminal vertices already have degree at least three in B. Extra attachments may be ignored. The two ports are bivalent in B by the one-defect comparison. It has a unit step and its true extrema \(d_i,p_i\) satisfy
\[
                      p_i-2d_i\ge1+\gamma(p_i+1)                \tag{2}
\]
for a fixed absolute \(\gamma>0\), which we take at most one. These are [unit passage](unit_passage.md) and [the charged margin](general_pole_geometry.md#physical-bodies-and-decomposition). B itself is strictly below N by the order provision above.
2. **Marked variable.** Some internal vertex is bivalent in B and the through price takes at least two values.
3. **Exact.** All prices agree. This case has internal bivalents by the unit theorem.

At every internal bivalent of a link in class 2 retain one full attachment. Identify the label ends used by the chosen attachments in this link to one new z and retain B. All sites in the attachment interiors are full and all tests fit strictly below N. A duplicate or dyadic gives a real opening of power length at least two at different original labels. This includes failures inside the individual attachments. Thus \(O(hJ)\) links fail, using the power projection and the fact that only consecutive links can share a site (split by parity in each chain). Here and below a family of disjoint openings off H costs \(O(hJ)\), by the [actual projection](two_direction.md#two-local-comparisons).

At a success take a positive difference a of minimum 2-adic valuation among the through lengths. One can take
\[
                               1\le a\le L .                    \tag{3}
\]
Indeed two simple terminal paths can be changed one into the other by successive segment replacements bounded by L. Follow the target path along the common prefix, then from divergence to its first subsequent hit of the current path. Replace the corresponding segment, keeping the common prefix and the suffix beyond the hit. The inserted interior misses the old path, and the two segments form a simple cycle. The common prefix increases and no part of either terminal is lost. Some change therefore has the minimum valuation since otherwise so would no sum of changes.

By [the varying-slot test](nonbare_path.md#what-a-varying-slot-must-offer) there is a through route, not necessarily one giving this difference, with a power arm c meeting the route just at its start, with
\[
                              2^{\nu_2(a)}\mid 2c.              \tag{4}
\]
For clarity, each retained bivalent's decoration offers a power price by identifying its contacts or taking one or two directly. It needs only one incidence at each end by the one-incidence qualification there. If the two-part is four, absence of such a price on every route forces unit arms only, contrary to [the zero-exception theorem](clean_strands.md). For larger two-parts use the [armed-slot proof](armed_slots.md) with the modulus-eight check in the varying-slot test. Its auxiliary contacts and mergers are inside the successful comparison, and an unused alternative producing an arm is disjoint from the other route chosen for that test. This supplies (4) with true physical prices. On unfolding, the particular arm ends in H, through the last actual edge of one of the attachments. The arm may begin at a block port, but misses the other port and all other links off its base.

## A counting estimate on the chains

Enlarge \(A=C_0 L\) with \(C_0\) a sufficiently large fixed integer. Put \(K=A^{20}\) and \(W=\lceil2^{C_1 L\log_2^2 A}\rceil\), with \(C_1\) chosen sufficiently large after \(C_0\). Constants in the estimates below are absolute. We use the following payment twice.

Consider one power offer per chosen nonbridge link, at a site on a prescribed route through it, or on an internal joint between bridges. At the latter site allow a full private decoration instead. The arm price c comes from its final attachment, possibly preceded by part of one link, missing the indicated route except at the start. Open supports of the indicated links and attachments are private off H across different chains. Retain only one of two colors when neighboring links could interfere.

**Large prices.** Among these offers at most
\[
                              O(R/K+f+hJ)                         \tag{5}
\]
can have \(c>K\). The portion in one link has length at most \(L^2\). The last attachment's prescribed exit therefore has maximum at least \(K-L^2\). On the successful fold its two terminal degrees are at most two by the one-defect comparison on the attachment alone. Its open interior lies in \(G-H\), of circumference below L. By the [fixed-exit omission theorem](terminal_omission.md#recovering-the-arm-and-prescribing-a-label) the actual arm interval has signed cost at most \(-c_2 K\) for some absolute \(c_2>0\), after keeping the indicated initial portion. The original power need no longer be the chosen price. Put the indicated routes together on one line per chain, using the original path elsewhere. Their total length is at most R. In disjoint bins of length at most \(c_2K/2\) pair consecutive offers, skipping at most one per bin. Each pair gives a true power opening, since the two intervals pay for the intervening rail. The disjoint spans give (5). Simultaneously chosen arms never need two routes in their own link.

**Small prices and intervening changes.** Cut the original chains into windows of W edges (a last shorter window is allowed) using the original maximizing coordinates. Use disjoint site intervals, discarding a tested link unless both poles lie inside one site interval, at total cost \(O(R/W+f)\). There are two applications.

* First use successful class 2 links with \(c\le K\), and the specified changes (3) on these same links.
* Second use disjoint groups of exact links and bridges, taking one offer in each group, with an ordinary link between each successive pair of groups. At a class 2 link we may simply take a fixed passage. Every intervening ordinary link has a unit change. We will discard at most one group per string separated by class 2 links, **without splitting the windows there**.

In the second application the part needing protection is the actual offered link, or one internal joint. For a test in one window we need only the complete offered links and the material strictly between them. Dropping intervening offers never invalidates the requisite changes.

If a window has at least \(W/A^{10}\) offers it has a real power opening. In the first case retain a common a by (3), then use odd occurrences for arms and even occurrences for changes. The even occurrences use the lower of their two prices for the reference. In the second case use the selected routes at the offers and set \(a=1\), taking a lower price on one intervening ordinary link per gap. In either case fix remaining choices arbitrarily. The positions now have range at most W by maximality, and are distinct since there is at least one whole adjustable link per gap. Even for an arm starting at a pole, the adjacent whole adjustable link still lies between the respective starts, missing the open arm.

Retain one class of position modulo a and one **exact** arm power c. There are at most \(1+\log_2 K\) possible powers. At least \(W/A^{15}\) ordered positions remain, taking \(C_0\) large. Subtract the first coordinate and write the positions as \(0=F_1<\cdots<F_n=U\le W\), so \(\rho=n/(U+1)\ge A^{-16}\). Every pair \(i<j\) gives all the lengths
\[
                      F_j-F_i+2c+a[0,j-i]
\]
between the corresponding labels. Each test uses only the two arm choices and the intermediate independent changes. By (4), powers equal to \(2c\bmod a\) occur at least once per a consecutive exponents starting at the exponent of \(2c\), by periodicity on the odd part of a. This includes \(a=1\).

Apply [Vivian 439's variable-correction estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/e57e174c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md#1-a-variable-correction-integer-selection-lemma) with correction \(2c\). Above \(2^{14}(2K+1)/\rho\) and through U the number of eligible exponents is at least
\[
              \frac{\log_2 W-O(\log A)}{L}-O(1).
\]
The exception allowance is \(O(\log^2 A)\). The choice of \(C_1\) suffices. Thus some pair attains a power. An equal final label would give a real dyadic, impossible. Use just one pair per such window. These openings are private off H across the windows, since for an interior joint the offer leaves the chain there, and for an offered link the whole link was in the window. Hence there are \(O(hJ)\) such windows. The preceding argument can also use the [older discrete lemma](discrete_scales.md#integer-selection-lemma) at a larger exponential cutoff.

In both applications, windows with fewer offers cost \(O(R/A^{10}+fW)\) offers. The windows giving hits have at most \(O(W)\) offers each, since individual links have positive length and there is at most one offer per link or joint. Combining with (5), the first application bounds the count m of marked variable links by
\[
                   m=O\left(R/A^{10}+ W(f+hJ)\right).         \tag{6}
\]
This includes the failed folds by projection.

## Exact runs between ordinary links

Split each chain at its class 2 links for **bookkeeping only**. In each resulting string consider maximal runs comprising bridges and exact links. A run consisting of a single bridge will be paid separately. Every other nonempty run has an offer, subject to the projection payment:

* In a nonbridge exact link take a genuine internal bivalent. Choose a through route there using it. All routes have the same price. Its attached decoration can be tested alone.
* In two successive bridges take their joint, which is bivalent on the bare chain and therefore has an attachment.

Select one per indicated run. A failed attachment gives a private H-to-H power opening, so \(O(hJ)\) failures suffice. At success the folded decoration has a power price, allowing one or two, by the single-contact test. Discard the last selected run of each string at cost at most \(m+f\). Each remaining run with an offer has an ordinary link **after** its offer and before the next selected run of that string. Thus even across a string boundary it has an adjustable ordinary passage before the next retained offer. No window loss proportional to \(mW\) is needed. Apply (5) and the second small-price estimate. The number n of runs other than isolated bridges is
\[
                         O\left(R/A^{10}+W(f+hJ)\right).       \tag{7}
\]

Now bound the **total length** E of these n runs. For each, keep the whole bare run and every hanging part at any of its sites other than the two end sites. Restore all incidences to H at these interior sites and hanging parts, retaining the actual label sites without any other edges. Different runs use separate sites off H: distinct maximal runs are separated by at least one link of positive length, even between different strings of the same chain. Thus this union is a subgraph with full degrees off H except possibly the \(2n\) ends.

Take the original maximizing transit through each run as its rail. Any proper return off a rail within this union after removing H stays in its own run. Substitution into the full run forces its length to equal its rail span because the run has constant price. In particular there is no extra rail chord. Any off-rail component in the union has at most two rail contacts, by the three-leaf tree test (with a middle contact the two adjacent tree distances would sum to strictly more than the third). Exact span two is impossible by the square, and span one by simplicity. Thus [two-direction service](two_direction.md#data-and-conclusion) applies directly to this union, with at most \(2n\) exceptional rail sites, J the original power allowance and exterior circumference below L. Small orders are absorbed in the n term. By (1) there with \(K_0\) comparable to a sufficiently large constant times \(L^2\),
\[
                       E=O\big((n+h)L^2\log(2L)+hJ^2\big).    \tag{8}
\]
The cutoff \(K_0\) here is separate from the much larger K in the angular tests. No need arises to charge the orders of the hanging parts or to compare a path on two different runs as one physical interval.

## A signed bill on the original terminal menus

Within each original chain let \(P_i\) be the sum of ordinary maxima, \(u_i\) their count and \(m_i\) the count of class 2 links. Let \(D_i\) be the length of all class 2 links on the original path plus the length of its n-type runs in (7). From (6)–(8)
\[
               \sum_i (D_i+m_i)\le
                   O\left(R L^2\log(2L)/A^{10}
                    +L^2\log(2L) W(f+hJ)+hJ^2\right).          \tag{9}
\]
A single-bridge run can occur at most \(u_i+m_i+1\) times. In particular \(r_i\le2P_i+D_i+m_i+1\).

Take the full sum of the actual ordinary-link spectra, keeping the other transits at their original prices. Each ordinary link has a unit change and maximum at most \(L^2\). Reserve at most \(L^2\) unit changes, giving width \(L^2\) if any further term remains. Then add all remaining terms at both extrema, extending the interval fully. The reserved terms cost \(O(L^4)\) total endpoint loss, including the cases of too few ordinary links or none. Thus (2) yields a true interval with signed cost
\[
            s_i\le D_i+m_i+1-\gamma P_i+O(L^4).
\]
Here the one spare unit per ordinary body pays all but at most \(m_i+1\) isolated bridges. The changes are simultaneous inside the original physical through chain. No private arm or price taken outside it is used in this final interval.

By the inequality on \(r_i\),
\[
      s_i\le -\gamma r_i/2 + O_\gamma(D_i+m_i+1+L^4).
\]
Estimates (5)–(9) hold on **any** subcollection of the components using the same set H, without contact losses on the other components. Choose intervals minimizing signed cost on each component and apply the summed inequality only to those with \(s_i>-\gamma r_i/4\). Increasing \(C_0\) makes the coefficient of R in the error at most \(\gamma/4\), since the constants outside W are absolute. Absorb all remaining factors into \(T(L)\). This proves (1) with \(\eta=\gamma/4\).

## A long-ear bound without a raw assumption

Take an actual one-defect minimum, or an ordinary body of order below N, and maximize the **total length** m over all cardinalities in a vertex-disjoint packing of physical cycles each of length at least \(L\ge4\). Write q for the resulting number of cycles. Use either parity. Suppose the packing is nonempty. Use \(A_0\) for the union of its sites. Then \(X=G-A_0\) has circumference below L. Also \(J=O(\log(2m))\) suffices since G is 2-connected with circumference at most m.

For any D at least three let k be the cardinality of a family of vertex-disjoint \(A_0\)-ears of length at least D, including distinct tips, with no other \(A_0\) sites and no edge of the packing. We obtain
\[
                    \boxed{ k \le O\left(q+
                        m J^2\,2^{O(L\log^2(2L))}/D\right). }   \tag{10}
\]
Neither endpoints on the same primary rim nor a price variation on a nominated ear is required. This is a statement on the cardinality of a simultaneous family.

Use [the physical inter-path separator](https://github.com/EvanDashRust/Conjecture-Killers/blob/39845d65/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-441.md#2-an-inter-path-vertex-cut-from-small-physical-circumference). Replace the family by a k-member family maximizing total length at the same lower threshold. Its interiors form k disjoint paths in X. A collection of disjoint links between different paths has size at most kL, by projecting onto the paths and counting over nonbridge blocks. Two edges incident to one vertex of such a block lie on a common circuit, so their distinct tips on its actual path lie less than L apart. The projection uses only turns between two tips on the same path. The cited nonzero-path theorem yields a cut of at most \(2kL\) sites meeting all these links. Include the at most two original deficient sites outside the packing. At each deleted path site remove an additional L sites in both directions on its path.

Put all removed sites and \(A_0\) into H. There are \(f=O(kL+1)\) retained nonempty path pieces. No component of \(G-H\) meets two pieces. To see this, cut any such connection at successive visits to the retained paths. A passage crossing between original paths was hit by the cut. One crossing the gap between different pieces of the same original path would close a cycle of length at least L in X with the old gap. Every removed path site was put into H, so it cannot be internal to that passage. A one-site piece can be transferred to H instead. We have
\[
      h\le m+O(kL^2+L),\qquad \sum_i g_i=O(kL^2+L),
\]
where \(g_i\) counts original edges on ear i outside the retained stretches. These include the two outer edges and all gap edges. Each retained stretch maximizes its terminal price in its component, since a longer passage would improve the original ear with the same ends and no new intersection.

Apply (1) to these components, then reassemble along the original gaps. Denote the actual original ear lengths by \(d_i\ge D\). On one true interval at its original tips, ear i has signed cost at most
\[
                      -\eta d_i+e_i,\qquad
       e_i\ge0,\qquad \sum_i e_i\le 2^{O(L\log^2(2L))}mJ^2,
\]
using \(2k\le m\). The marked comparisons and changes used to prove (1) do not enter these routes. The surviving components and all their prices are private, and the gap edges on different ears have no common sites. This proves the **simultaneous** interval assertion, including the contributions of unretained short stretches.

At most \(O(\sum e_i/D)\) ears have error greater than \(\eta D/2\). For all others divide the primary rims into disjoint bins of at most \(\lfloor\eta D/8\rfloor\) consecutive sites, assuming D sufficiently large, since (10) is trivial for smaller D. Their projected multigraph on bins is a forest by the [price-forest test](https://github.com/EvanDashRust/Conjecture-Killers/blob/39845d65/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-441.md#1-price-the-whole-support-including-its-damage). Any loop or simple circuit including a parallel pair pays the short turns from its negative signed costs and gives a dyadic interval on one physical cycle. Hence at most \(O(q+m/D)\) such ears remain, proving (10).

The estimate remains conditional on all stated earlier written and computer-assisted inputs. It is significant for L small relative to the logarithm of D. No growth bound on the order divided by m has been proved. In particular a primary packing can include very many rims of length close to L, and k may be below the right side of (10) even when the bank has many distinct long-span contacts. These conclusions are not the unrestricted conjecture.

[Independent arithmetic controls](check_physical_chain.py) cover the residue windows, the last-group discard and the serial interval accounting. See the [receipt](check_physical_chain.txt). This control does not claim verification of the graph realizations.
