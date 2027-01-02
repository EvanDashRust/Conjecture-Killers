# All light stars at a terminal angle

2 January 2027 UTC. A single triconnected skeleton vertex near an opening pole can be tested on all three of its light edges by pricing the cost of one additional site loss. If that test costs too much, a dual choice of an ordinary geodesic gives a child for the angle restart. The endpoints of the costly request may differ from the original poles.
# All light stars at a terminal angle

2 January 2027 UTC. A single triconnected skeleton vertex near an opening pole can be tested on all three of its light edges by pricing the cost of one additional site loss. If that test costs too much, a dual choice of an ordinary geodesic gives a child for the angle restart. The endpoints of the costly request may differ from the original poles.

## 1. The additional test

Work under the inputs of [the support restart](radial_angle_support.md#1-conclusion), making the choices of §5 here. Take the same selection of true two-contact parts V at its clean starts. Use x and b for the poles of one such V, F for its ordinary graph off Y and C for the union of its true x,b passages, as in [the compact calculation](radial_angle_compact.md#3-routing-inside-a-genuine-two-contact-part). Consider a representation of C by actual expansions of a simple 3-connected skeleton T opened at its marker xb, with the meaning in [§8 there](radial_angle_compact.md#8-the-literal-core-and-an-expanded-rigid-skeleton). A link is light when its true minimum price is at most \(g/2\). There is no price requirement at a free end or on the largest price represented in T.

We can impose the following further condition at a terminal rail. For every such selection, in fewer than \(m^\rho\) different parts V can there be **one** nonterminal skeleton site within F distance \(A/2\) of x with at least three incident light links. Equivalently on all the other parts
\[
       \boxed{\text{each nonterminal T vertex at that distance
                         has a nonlight incidence}.}             \tag{1}
\]
More precisely we obtain at most two light incidences even at unbounded degree. This includes incidences to either pole. No requirement of lying on a terminal path through A is needed. In (1) x and b are the terminals. In particular a hidden third light link toward an invisible site cannot escape the test.

The ordinary graph distances here are inside V with x,b restored, not after using the marker. They equal the T distances measured at link minima on skeleton vertices. All tests will be individual inside one V. To see why a failure at many parts gives disjoint children we close the argument at §5.

## 2. Identifying the expensive pair

Start with a witness p and three of its light links. Take S to consist of p, the three other ends and the two terminals x,b, using each site only once. Use a connected K in F consisting of the three minimum lifts, a shortest F route from p to x and the initial x,b transit of length at most \(A+1\). We can choose the lifts consistently wherever they occur already on one of those paths. Only the size and edge-incidence statements will matter. In particular
\[
                            |K|\le 3A
\]
at large order, and K can be chosen wholly in C. For the shortest access to p this holds because no hanging component can be visited between two core sites.

Strengthen the compact assertion to
\[
                     L=\lfloor B/(10^8 A^8)\rfloor .            \tag{2}
\]
Its argument with these parameters is checked in §5. Thus [the small support](radial_angle_compact.md#4-coupling-short-tests-at-a-component) of cost \(O(A^2L)\) suffices to connect all S survivors after any two losses **in K** using the marker. Indeed connectivity in the full capped C holds under those two losses by the mixed vertex and edge projection to T. Here we have no claim that a component of \(C-K\) will remain connected after an additional arbitrary loss.

Give the marker price one in this section and put
\[
                h=\lfloor B/(10^8 A^2)\rfloor,\qquad
                      d_0=\lfloor h/A^3\rfloor .
\]
For each single site c of K and each pair of different surviving S sites a,d consider the capped physical \(C-c\). They remain connected after any one further loss outside their ends by the same mixed-loss test. If they are adjacent, retain that edge. Otherwise there are two internally disjoint paths between them.

For some c,a,d **every** such pair of internally disjoint paths has total price greater than \(20h\), and the sites are nonadjacent. Suppose the contrary. To the small support and K add one such cheap pair per request or the edge in the adjacent case. With two losses in K use the original support. With one in K and another elsewhere the corresponding pairs work. With no K loss use K itself. Thus the union protects S against any two losses and costs at most
\[
                     O(A^2L)+45 A^2\cdot20h+O(A^{3/2})\le o(B)+
                                     900B/10^8<B/8 .
\]
This allowance also covers \(|S|\le A^{1/4}\) below. Here \(|S|\le6\), and the term denoted \(o(B)\) includes the initial K edges. We may discard portions outside C. Use the [weighted torso construction](radial_angle_compact.md#8-the-literal-core-and-an-expanded-rigid-skeleton) on this support including the marker, preserving the three chosen links at their minima. Every simple terminal path in that torso opens to a genuine F price through \(B/8\). At a nonterminal vertex the ordered bands allow at most two light edges **including those to the two terminals**, by [the band count](radial_light_blocks.md#2-a-small-block-with-no-specified-pair-of-entrances). This contradicts the three at p, proving the claim.

## 3. The extra marker and the compact ordinary approaches

For the expensive request let J be a shortest a,d path in the capped \(C-c\), of price t. If \(t\ge d_0\) keep the long geodesic outcome below. Otherwise apply [the interval dual](radial_fan_dual.md#2-an-interval-dual-and-one-usable-sublist) to this pair. For clarity use its proof with d itself as sink, without adding any extra edge. The internal J sites must be avoided one at a time by the actual two-linkage. A union avoiding every one of them separately supplies two internally disjoint paths by Menger, since a,d are nonadjacent. The cost of an optimum cover by bypasses of price less than h is therefore greater than \(20h-t\). The same tight intervals prove that after deleting one further site of J a finite price at least h is attained as the distance, or after deleting some set D' of internal J sites the new distance lies in
\[
                           [h,2h+t].                            \tag{3}
\]

Any subarc avoiding the marker of any of these shortest paths is geodesic in X after deleting Y, c and the specified additional losses. A shorter physical route could be projected to the capped C at no greater cost. Indeed off Y a departure from the part must use x or b, and between different poles the marker costs only one. If an old pole was itself deleted there is no such transit. A departure from C inside the part has just one joint. Simplifying after projection preserves the contradiction to the shortest path. Every path here has at most one marker edge. When splitting there, both remaining portions have their **two** end sites in K, since the poles and a,d are in K.

Use the following order of references for ambient distances. The K sites are within \(O_t(A+T_0+1)\) in X of Y, using here \(O_t\) for a constant depending on the **fixed iteration depth**, and \(T_0\) for ambient bisection. Join Y to the connected K by the short connection from x. Each marker-free J portion is within \(O(T_0+1)\) of this connected set by the [centered-subarc argument](radial_angle_support.md#6-labels-prices-and-disjoint-physical-volume-in-the-iteration), since the set contains the original losses and both ends. One further deleted site can therefore be joined to the set at this short extra cost. For (3) one may instead add all J sites to the set for this ambient-distance test. The resulting set is connected even if J used the marker, because each real portion has both ends in K. Every new shortest-path portion in (3) is again within \(O(T_0+1)\) of this set. Thus all such sites have the required \(O_t(A+T_0+1)\) ambient distance to the original Y. We never need to bound the intrinsic diameter of J for this use.

For either long geodesic outcome, namely \(t\ge d_0\) or one additional loss forcing distance at least h, take the longer real portion. Its length is at least \((d_0-1)/2\). Use a conventional first-kind child, adding to Y the connected K and the short connector, and the one further loss with its own short connection when needed. Cut the first \(\lfloor d_0/1000\rfloor\) edges at the enlarged labels and take a surviving segment, then the two last sites on short connections to those labels and a shortest path between them as in [the support restart](radial_angle_support.md#6-labels-prices-and-disjoint-physical-volume-in-the-iteration). At most \(O_t(A+T_0+1)\) hits are charged. The joined path has length at least a fixed multiple of \(d_0/A\) at large D and at most \(d_0/100\). Its new neighborhood remains inside V because the poles were included and every old geodesic site other than the poles is in V. Hitting a label through some path outside V still requires a first visit to a pole or Y, so the shortened connections before their final edge remain inside V.

## 4. A designated subinterval of a longer protected rail

In case (3), let R be the longer real portion of the new shortest path, or the whole path if it misses the marker. Its price is between \(h/3\) and \(3h\). Make a real support \(L_0\) inside C containing K, 2-connected with the marker, of order and edge count \(O(A^3L)\). Include the K edges as well. To see the cost take a true x,b route through each edge of the chosen K. The [compact placement](radial_angle_compact.md#3-routing-inside-a-genuine-two-contact-part) has price \(O(A^2L)\) per edge. Each K edge has an end within A of x by the choice of K. The route uses the specified edge, and thus their union with the marker is 2-connected.

We record the ambient location of this extra support. The short avoidances for an individual placement can use the cheapest internal route between its prescribed feet on each excursion outside its compact support in the proof of (4) there. That support is the union of the \(A+1\) initial passage and a path from x of at most \(A+1\) steps. Thus its sites are within \(O_t(A+T_0+1)\) of Y. Each chosen off-support portion is geodesic after deleting that compact set and Y, with both ends seeing the compact set, since its entire component is retained. Joining the set to Y through x and using the centered-subarc argument gives the same order of ambient distance for every site of each portion. This location survives the union and Menger selections. These checks do not place an arbitrary cheap path near Y solely on the basis of its price.

Add all real portions of J and R to \(L_0\), obtaining a support \(\mathcal L\) which is 2-connected with the marker. Indeed the portions have their two different ends in K, and we can insert the sections between successive hits of a current 2-connected graph separately. We have
\[
       |E(\mathcal L)|\le 4h,\qquad
       |V(\mathcal L)-V(R)|\ll A^3L+d_0
                          = O(h/A^3) .                          \tag{4}
\]
The newly deleted ordinary sites c and D' are included off R. The full R is geodesic off the original Y and \(V(\mathcal L)-V(R)\). The argument does not require R to lie on a single terminal path.

There **is** a subarc of R of length at least \(c_1 h/A\), for a fixed \(c_1>0\), lying on one genuine x,b path inside \(\mathcal L\). Split R at its K hits, retaining a longest portion between successive hits. Its price is at least \(h/(9A)\). Its two K ends are also joined in K, so this portion is on a single cycle with the remaining arc in K. From x,b take two disjoint approaches to the cycle using the 2-connected graph with the marker, ending at first hits. The marker cannot be used since both of its ends are starts. The two hit sites split the indicated portion into at most three subarcs. A longest subarc is kept by taking the corresponding side of the cycle between the hits. This yields the required path \(\bar P\) with its two fixed ends. Only one full cycle and one resulting path are used.

Trim a further bounded fraction and both endpoints of such a subarc, obtaining the next working rail P of length
\[
                       c_2 h/A\le m'\le3h .
\]
Its extra ordinary deleted set for [the second-kind proof](radial_angle_support.md#2-the-two-kinds-of-working-rails) is \(Z=V(\mathcal L)-V(P)\). Both poles lie in Z. There is now a larger discarded portion of R, potentially of order h. We explain how to use this second-kind state without ever charging that entire portion as lost labels.

## 5. The activation and recursion checks

Keep the deletion \(Y\cup Z\) for the new P and for disjoint neighborhoods. In the [active wave](radial_angle_support.md#3-the-original-labels-still-receive-the-arms) use the **whole** R as the initial rail, its middle test starts chosen only in the middle half of P. Mark only the ordinary list \(Z_0=V(\mathcal L)-V(R)\) off that initial rail in addition to the original Y. Its charge is \(O(h/A^3)=o(m')\). The set of tested paths from the starts to Y internally off \(\mathcal L\) is unchanged: the terminal set for internal avoidance is exactly \(V(R)\cup Z_0\cup Y\).

In the [localized first-hit count](angle_cluster.md#1-hypotheses-and-the-first-hit-test) the extra R sites outside the middle test starts that can be reached by short ears are confined to the previously blocked starts and the end margins of width \(R_{\rm wave}=n^{o(1)}\). This follows from geodesicity of the full R off \(Y\cup Z_0\). The subscript distinguishes the wave price from the new rail here. This argument permits the extra \(o(m')\) stops in the transversal proof. An immediate adjustment at a test start would still be on \(\bar P\), since the bounded network would stay within the designated P subarc on R at that hit. For precision, both ends of an immediate adjustment are on the subarc by the connected private interior and the absence of R endpoints there. Its open sites cannot meet the rest of \(\bar P\) since that is a simple path through the same two contacts. Any other active path ending on R, or ending in \(Z_0\), is excluded by the very same 2-connected support test. Thus the activation count still gives \(\gtrsim m'/R_{\rm wave}\) genuine disjoint approaches to Y off the whole support.

Use \(B'=\lfloor m'/100\rfloor\) for the new state. The terminal tests in [§§3–4 of the support proof](radial_angle_support.md#3-the-original-labels-still-receive-the-arms) still use the entire \(\mathcal L\) as a target, including all of Z. They do not charge the order of Z. Their exclusion of a short active return uses \(|E(\mathcal L)|+B'/20+O_k(1)\) inside the old \(B/8\). The interior fan may extend to \(\bar P\) through \(\mathcal L\) at cost at most \(4h\), and its signed test has the same bound \(10h+B'< B/8\) for the resulting terminal routes. Every new selected part touches this support only at its own designated starting position. The [last-label conclusion](radial_angle_support.md#7-actual-last-labels-and-the-remaining-question) uses actual Y and the sum of the support prices through the successive levels. The first ordinary angle has \(B=o(m)\); each later support costs at most the immediately preceding B per step and there are only a fixed number of steps. In particular no estimate using \(|Z|=o(m')\) at an actual Y join is needed.

Now run the first-kind and enlarged second-kind tests, using the stronger compact threshold (2) at all levels. At a list of at least \(m^\rho\) different approved parts witnessing failure in §1, take a child per part as in §§3–4. The child neighborhoods are disjoint: the different parts have disjoint interiors, and all the exits of such an interior lie in the new labels, including the two poles. They lie in the assigned parent neighborhood. For §3 use the initial real portion starting at a K site and its first \(d_0/1000\) edges. For §4 the whole R is at cost at most \(3h+O(A)\) in the parent deletion from its designated parent position by the K access. Adding the child radius of at most \(3h\) still costs less than m. These are distances to the old position, not a claim that those access paths themselves avoid the new deletions.

Use the same fixed \(t_*=\lceil4/(a\rho)\rceil\) and take \(0<\theta<\min(\rho/100,\epsilon/(100t_*),1/(1000t_*))\). The connected Y grows by \(O_{t_*}(A+T_0+1)\) per level and is always below \(D^{3\theta}\). The support distance bound in §3 persists also in the new states by the explicit check for \(L_0\). Thus \(B\ge mD^{-4\theta}\) at every node. The strengthened compact threshold is at least \(mD^{-13\theta}\). The other jobs have \(h\ge mD^{-7\theta}\) and \(d_0\ge mD^{-11\theta}\). All successor lengths are therefore at least \(mD^{-18\theta}\), including the segment and access charges. They are at most m. Through the fixed number of stages the lengths remain at least \(D^{9/10}\) and \(D^{1-\epsilon}\). As before each nonterminal node supplies at least \(D^{\rho/2}\) separate children, impossible at depth \(t_*\). This proves §1.

## 6. Result on a minimum rail

In [the rail alternatives](radial_angle_rail.md#4-consequence-at-a-surviving-angular-part) for the retained parts we may now use **any** minimum-price T path of length \(l\ge n^\lambda\) at a fixed positive exponent, provided all its skeleton sites are within F distance \(A/2\) of x. There is no short terminal visibility condition. Alternative 4 there can be omitted, since every internal path station with light links on both sides and different from x,b has an extra nonlight link by §1. For the individual affordable expansion tests at these sites, an open expansion edge is available within \(A/2+1\) and thus has the [same compact extension](radial_angle_compact.md#3-routing-inside-a-genuine-two-contact-part). Incidences to x,b are permitted. Exception counts for the two actual poles fit as before. The result yields either the many genuine large private last menus or the stated incidence or minimum-price concentration on too-large expansions.

These are assertions about specific interior-contact parts, not about a minimally selected global graph automatically having sufficiently many such parts. The last two concentration cases are still real possibilities.

## 7. Other compact edge tests

We may also impose the following condition at the same termination, at a further cost of fewer than \(m^\rho\) positions or as part of the same exclusion. Let K consist of a connected union of at most \(3A\) genuine C sites containing x,b, every site within K-distance A of x except possibly b at distance \(A+1\). Let S contain x,b and consist of at most \(A^{1/4}\) T sites on K. Then one can protect the surviving S against two losses by a genuine support with marker costing less than \(B/10\), retaining any prescribed T links between S sites represented at their minima in K.

Indeed repeat §2 with these K,S. There are at most \(3A^{3/2}\) expensive-pair tests, and the price bound still holds. When one fails §§3–5 remain valid. Every K edge is within the access range for the construction of \(L_0\). To retain the prescribed links during compression, replace their entire expansions by the weighted links after projecting connections, exactly as in [the weighted support proof](radial_angle_compact.md#8-the-literal-core-and-an-expanded-rigid-skeleton). No internal site of a prescribed link belongs to S. In particular the prescribed links between distinct S sites are still separate edges of the final torso. At each trial we need only **one** failing triple K,S and one expensive pair at a given position. This simultaneous version does not cost the number of possible choices.

[Finite controls](radial_light_star_check.py) and [receipt](radial_light_star_check.txt) check mixed physical losses, retaining a subarc on an actual cycle and the recursion scales. The [dual checks](radial_fan_dual_check.txt) test the price bracket separately.
