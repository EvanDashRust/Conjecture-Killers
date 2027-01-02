# Rerouting to disjoint opposing supports at one overloaded pair

There are two issues when a cycle visits S more than twice. The ordered cross product can be sparse at any one label pair. Even a full product might use passages that intersect after changing the requested markers. We give a constant-factor reduction for the second issue with **no hypothesis on the degree, number of other contacts, or series classes**. We track the possible increase in price.

## 1. A two-fan can be chosen to meet at most two alternative chambers

Let x,y be distinct vertices, a a third. Let \(\mathcal C\) be disjoint connected vertex sets off \(\{x,y,a\}\), each adjacent to **both** x and y. Suppose there is a simple x,y passage P through a. There is another such passage meeting at most **two** members of \(\mathcal C\). It uses only P and members P meets, including the edges from those members to x,y. In particular any prescribed entire chambers avoided by P remain avoided.

Read the two arms from a toward x and y. If their first visited members are different, finish within these two members to the corresponding ends. A missing first member needs no change. If the first member is the same C, stop both arms just upon entering their first members other than C, or at their respective terminal if there is none. If at least one arm reaches its terminal, finish the other within its second member if needed. Otherwise both prefixes end in members different from C and contain no terminal. Connect x inside \(\{x\}\cup C\) to the two prefixes, stopping at first hit on either. Use that prefix up to the hit for x. Use the other up to its first site in its second member D for y, and finish the latter in D. These arms are disjoint except at a. The two second members may coincide. One may use the same proof for a specified marker edge by subdividing it at a, then restoring it.

If \(|P|\le R\), and \(\lambda\) bounds the price of reaching either terminal from any site in a visited chamber using only its open set and the final edge, the resulting price is at most \(R+2\lambda\). Use shortest approaches and the first-hit rule. Without a price bound one just takes simple approaches. Two chambers can be necessary when the only exits from the part containing a are through two separate single-site chambers both adjacent to x and y, with the two arms of the fan needing different sites.

## 2. Rerouting when the B chamber is avoided

Fix two contacts x,y. Take m different requests \((a,b)\) with a outside all the chambers of §1, b in a chamber \(C_b\). Each request has an x,y passage through b with open part in \(C_b\) and an opposite x,y passage through a avoiding **all** of \(C_b\). The witnesses need not belong to a matching. They may be chosen from a Hall obstruction. The result works for disjoint nonadjacent private networks with the A networks wholly outside the chambers, the B networks open inside their respective chambers, and x,y outside all open supports. Mark a site lying on a good through route in each network. A cycle through that site and a site outside the network must traverse the network, so one can install the prescribed choices.

There are \(a_*\) A markers and \(b_*\) B markers, with
\[
                         \boxed{a_* b_*\ge 4m/27,}                     \tag{1}
\]
admitting x,y passages in two **fixed disjoint open sets**, thus all Cartesian combinations. At least \(4m/27\) original requests are in that rectangle. The terminals are unchanged. The open sets need not individually be connected. If the chambers are components behind a set of labels, the passages on one side are proper relative to those labels. On the other side they may visit additional labels.

For each request separately shorten the list of chambers visited by its A passage by §1. Mark each chamber independently with probability \(1/3\). The probability that \(C_b\) is marked and that none of the at most two chambers visited by the new A passage is marked is at least \(4/27\). Choose a marking attaining at least the expectation in number of requests. Keep every involved A and B marker. For each A marker use one of its surviving passages, avoiding all marked chambers. For each B marker keep its original passage in its marked chamber. This proves (1), even when the A choice formerly depended on b. Actual network substitutions preserve disjointness under the hypotheses above.

At a cap R there are three versions.

* If visiting a chamber can be completed at price \(\lambda\) as in §1, the new price is at most \(2R+2\lambda+O_k(1)\) with k fixed changes on each bounded support, allowing different old witnesses. With no bound on \(\lambda\), one can use the unrestricted scale.
* Without rerouting, if A passages meet at most l chambers, the same proof with probability \(1/(l+1)\) keeps a fraction at least \(1/(e(l+1))\) of requests, for l positive, with a full product at \(2R\). For \(l=0\) keep every request.
* To preserve R itself in the second version, order the surviving requests by their maximum A price and retain the A list of the cheaper half and B list of the dearer half, including the median in both lists for odd size. The sums of the two selected costs are at most R when each original witness supported all independent variants at R. If D requests on a and b distinct markers survived, the new product has size at least \(D^2/(4ab)\). It need not have order D at a sparse incidence graph.

**Caution.** First hits from b ensure that the b portion is proper. They do **not** ensure avoidance by the other arm. The same original chamber can be visited in a second excursion. The next construction secures avoidance on the entire unrestricted product. Its choice of contacts can differ from the supplied first hits.

## 3. A full simultaneous choice at a minimum balanced separator

Let S be a minimum half-balanced separator of order \(h\le n/8\). Take \(A=C_1\) the largest component and \(B=V(H)-(A\cup S)\). These have linear order by [the deletion test](SaturatedPairGeometry.md#1-a-minimum-balanced-cut-cannot-have-only-small-components). Use **only** \(T=N_H(A)\subseteq S\). Each other component C of \(H-T\) has label set \(L_C\subseteq T\) of size at least two, and **every** label of \(L_C\) has a neighbor in A. In \(H-L_C\), the component \(U_C\) containing A and the component C each see the full list \(L_C\).

Take arbitrary lists of a distinct A and b distinct B sites. Each B site lies in one of the disjoint chambers C. For *every* request, the two through-site partitions, on \(L_C\) in C and \(U_C\), share a crossing pair. Choose any such pair. The two proper passages are compatible and the A passage avoids all of C. This is a legal charge in the **broad** list on S, since they form one simple cycle through the two markers and both contacts. The C passage can visit other original S sites when \(T\ne S\). It is proper relative to T. It hits \(L_C\) only at its ends. The same construction applies to private networks in A and B. They stay in their required components by connectedness and their open sets miss S.

Consequently for some pair we obtain a fixed Cartesian family as in (1) of size
\[
                 \boxed{\quad a_* b_*\ \ge\
                         \frac{4ab}{27\binom{|T|}{2}}.\quad}            \tag{2}
\]
More strongly if a fraction \(\eta\) of the requests are confined in the broad Hall problem to r pairs, we get \(4\eta ab/(27r)\) at **one of these r pairs**. There is no claim that the newly crossed requests remain confined, only that the initially selected requests were. With all sites this gives a product \(\Omega(n^2/h^2)\), saving a factor h relative to the elementary largest-plus-second-largest extraction. With the local fixed-k test it holds on lists of linearly many adjustable bodies on each side. This is a *lower* bound on physical service required of an allowed pair. It supplies no upper bound on congestion.

A useful option when first hits on S itself are wanted is to minimize the separator at a fixed balance \(\beta>3/4\) instead of \(1/2\). Its order is at most h, so any lower bound on it still suffices. Restoring one site and deleting the largest component now give \(w_1+2w_2\ge\lfloor\beta n\rfloor\). Thus \(w_1>(1-\beta)n\) for large n, and **every** site of this separator must touch the largest component, since restoring one not touching it could make no component larger than \(\beta n\). Hence \(T=S\) for that choice, with both shores still linear at sublinear separator order. This conclusion makes no change to the order comparison in H.

## 4. What survives on the two fixed sides

Let W be the union of the marked chambers in §2, using just those from §3 adjacent to both x,y. On the B side retain the **entire** components of W with all their actual label incidences to T. On the A side use \(H-W\). Its lost stars are confined to T, independently of the label degrees. Thus one genuine opposite x,y graph has at most \(|T|+1\) exposed sites even when it uses other labels internally. Keep only the component containing the selected A passages if necessary. Each B component has at most the original open defect in its full label test, but omission of labels other than x,y still costs its own affected sites in a two-terminal test. A simple path through any one marked B chamber closes every retained x,y path on the other side. Real passage menus on opposite sides add without qualification. The B list is a **union** over its chambers.

For a single C chosen in §3 and contacts x,y in \(L_C\), keeping all of \(H-C\) on the other side improves the exposure bill to \(|L_C|+1\). A true two-contact component needs no other lost-star terms on the C side. The simultaneous conclusion (2) does not guarantee either bounded \(|L_C|\) or low damage on restricting C to two labels.

When \(T\ne S\), all components in W can include sites of \(S-T\). No request in the construction changes its original classification in A or B. Opposing choices are compatible because they use different ordinary sites, independently of their original classifications. In particular (2) cannot be justified just by saying that a mixed cycle has two x,y arcs.

## 5. A price check on replacing a repeated chamber visit

Suppose the original cycle has price at most R and visits a chamber C of §3 more than once. The portion through b between successive \(L_C\) sites lies in C. The portion through a similarly lies in \(U_C\). The end pairs can differ. On the at most four labels of their union restrict the two partitions to paths constructed as follows on each side. Start with the open part of its indicated portion. Join an ordinary foot of each missing label to this tree by a shortest approach in the open part of that side, truncating at first hit. Adjoin one leaf for each label using its selected foot, keeping the original end edges. This is a tree. At the marked site the partition into incident directions toward the leaves is nontrivial on each side. There is a common crossing pair by the earlier argument. The two tree paths through a and b give a witness avoiding all of C on its opposite passage, with total price at most
\[
                  R+2(\operatorname{diam} C+
                         \operatorname{diam} U_C+2)+O_k(1).
\]
The diameters are intrinsic in the open sides. One can use the actual approach lengths instead of the bound. Contacts repeating on the old cycle have not been identified. There are at most two added labels on either side. The old cycle is simple, so the indicated portions are edge-disjoint. The new fixed-k changes require only the bounded cost of the two selected supports. This accounts for a genuine expense that can be large at short radius.
