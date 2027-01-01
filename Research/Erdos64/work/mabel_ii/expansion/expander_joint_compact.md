# The supercubic price adds for adjacent compact expanders

1 January 2027 UTC. This removes the disjoint-neighborhood condition of [the compact area test](expander_cubic_arms.md). The expanding sets themselves are vertex-disjoint. They can be adjacent and may send arbitrarily many approaches into the same outside component. A vertex already forbidden for one of the tests need not be available as a pass-through label for that test. The last step deals with these different forbidden lists.

## 1. Statement

Use the host, constants and all uniform inputs of [the single test](expander_cubic_arms.md#1-the-lower-bound). Thus G is 2-connected, simple and dyadic-free of order \(n\le2N\) with at most one site of degree below three. Fix \(\epsilon_0>0\). Suppose \(t\ge1\) vertex-disjoint physical subgraphs \(X_i\) of orders between h and \(C_0 h\), each of expansion at least \(\epsilon_0\), are present. Require \(h\to\infty\), \(\ln n\le C_0\ln h\), with fixed \(C_0\). Use
\[
 \begin{split}
          &L=\lceil\log_2(2h)\rceil,\quad
                r=\lfloor h/L^{200}\rfloor,\quad R=\lfloor r/L^3\rfloor,\\
          &Q=1/(1-\beta)>2,\qquad q=1+1/(1-\delta)>Q .
 \end{split}
\]
Then
\[
                 \boxed{ n\gtrsim_{\epsilon_0,C_0}
                         t h R^Q\ \asymp\ t h^{1+Q}/L^{203Q}.}   \tag{1}
\]
A subgraph can first be replaced by the induced graph on its sites. Its actual low-site count can be a fixed positive fraction of its order. No restriction on degree or on the number of sites in an outside component is imposed.

Work toward a contradiction on \(n=o(thR^Q)\). We use both [the two passage rules](expander_compact_offers.md#1-statement) of the compact test. All group and physical choices for different \(X_i\) are individual contradiction tests. The argument never installs their activations simultaneously. The only joint choices are actual subgraphs and paths as specified below.

## 2. Avoiding the other tests' forbidden sites

In the [second stabilization](expander_compact_offers.md#2-two-nested-stabilizations) on each \(X_i\) allow \(f_i=\lfloor h_i/L_i^9\rfloor\) new internal explicit losses but only \(f_i^-=\lfloor h_i/L_i^{90}\rfloor\) new exterior forbidden sites per trial, where \(h_i=|X_i|\) and \(L_i=\lceil\log_2(2h_i)\rceil\). This is enough because the **actual** previous exterior reservations are \(O(h_i/L_i^{120})=o(f_i^-)\). The monotonicity and stabilization arguments are unchanged. Call the resulting stable compact graph \(J_i\), with exterior list \(F_i\) outside its first stabilized graph \(E_i\). Thus
\[
                 \sum_i |F_i|=O(th/L^{90}).
\]
Discard an entire compact test if \(J_i\) has more than \(h/L^{15}\) sites in other \(F_j\). There are \(o(t)\) discarded tests since the \(J_i\) are disjoint. In every retained trial explicitly omit these other lists' sites in \(J_i\) and cumulatively prune before choosing its initial four trees. This still uses \(o(f_i)\) sites and the same expansion floor. The candidate offers of its stable subgroup and the shorter ordinary integer remain available under every subsequent allowed choice. For the physical proof start all the trees and later fresh restrictions in this further graph. They have the same expansion lower bound and order \(h_i-o(h_i)\). No new exterior restrictions are needed on those individual activations.

Now obtain the initial \(P_i\), local forbidden list \(Z_i=(V(X_i)-V(P_i))\cup F_i\), and modulus \(s_i\) of [the compact passage test](expander_compact_offers.md#3-contacts-and-costs-at-the-compact-scale) after these choices. We have
\[
    Z=\bigcup_i Z_i,\qquad |Z|=O(th/L^7),\qquad
     |Z_i|=O(h/L^7),\qquad Z\cap\bigcup_i V(P_i)=\varnothing.   \tag{2}
\]
Here and below only retained tests need be included. The crucial permission is that a comparison in test i may use as many sites of \(Z-Z_i\) as fit its length limit, since they lie outside \(X_i\). It is required to avoid just \(Z_i\) for rule 1 or to meet it in at most one site for rule 2.

As in [the opening argument](expander_outside_arms.md#2-the-long-paths-and-the-remaining-openings), remove the first groups hanging at anchors from each reference set \(P_i\), writing \(P_i^*\) for the remaining connected subgraph. It has diameter \(O(L)\): a simple path between its sites never needs an attached first group. The link openings \(O_f\) include the first groups at internal joints, and the combined order of any two openings is bounded by an absolute constant at fixed \(\epsilon_0\). Let
\[
                         S=Z\cup\bigcup_i V(P_i^*).
\]
Use components W of \(G-S\). For the incidence tests we must allow a **direct edge** between different \(P_i^*\) as well. Treat each as a distinct connection of length one with no open vertices. Within one \(P_i\) all direct edges are already present in the induced graph there.

## 3. Nonprivate incidences

Fix a link f at test i with poles a,b. For a component W touching \(O_f\), call it private at f if all its contacts with the various \(P_j^*\) lie in \(O_f\cup\{a,b\}\). Its Z contacts are unrestricted. It cannot be private at two links. A component meeting only Z and poles, but no opening, need not be used. If W is private at f then all of its P sites are in the first groups at a,b of its own test, since such groups are connected to their respective anchors. Treat a direct connection to another \(P_j^*\) as nonprivate.

At an incidence from \(O_f\) to a nonprivate W consider the following two tests.

* **Near any other contact.** There is a passage of length at most R through W starting with that incidence and ending at some \(P_j^*\) site outside \(O_f\cup\{a,b\}\). The index j can equal i.
* **Near its own other contact.** There is a simple path of length at most \(r/2\) starting with that incidence, ending at some site of \(P_i^*\) outside \(O_f\cup\{a,b\}\), and with open part outside \(P_i^*\cup Z\). It may use other \(P_j^*\). In the use of this test we will require the path to avoid all private components at f. Direct connections use the same convention.

We prove that all but \(o(th)\) links pass the second test at every nonprivate incidence. The few excluded links are paid at both their poles.

First choose one failed first test per failing link. For these designations use [the simultaneous exit argument](expander_cubic_arms.md#5-accounting-for-the-simultaneous-tests) directly in the current graph. Here the simplification is that the W are already common components off S. Keep all selected incidences, adding one qualifying outside target incidence in each W that received just one selection. All mutual distances in W from a designated W end to any other retained W end there are at least \(R-2\), by failure of the first test. This is true also between designated ends from different compact tests. Keep the \(P_i^*\) connected, delete unneeded edges at S and leave all other edges off S in place. The incidence multigraph between the t compact names and these components has only \(O(t)\) bridges by the [same forest count](expander_cubic_arms.md#5-accounting-for-the-simultaneous-tests). Every other designated incidence gives a nonzero edge functional. On a witness it requires \(\lfloor R/3\rfloor\) steps inside its component paid in disjoint parts even if two such witnesses share other edges. By [covered support](expander_covered_exits.md#1-robust-support-after-a-covered-edge-deletion) the number a of such nonbridge selections satisfies
\[
                     aR\ll 1+n^{1-\beta}(th)^\beta=o(thR).
\]
The image rank is at most n here by the disjoint required charges, or one can start with a fixed fraction of the selections. This proves the first exclusion.

From every remaining link with a failure of the second test, choose one such incidence and a witnessing passage of the first test. It must lead to a **different test j** since the passage itself avoids private components. These passages have a distinct start in each chosen opening, with at most one selected per link. We claim their number is \(O(t)\).

Use [the disjoint ball selection](expander_growing_cycle.md#4-few-nonlocal-contacts) on their interiors in the nonprivate components with radius step R, treating direct connections as their own groups and choosing one orientation of any repeated direct edge. The count loses only a constant factor, retaining passages in disjoint groups off all \(P_j^*\) and Z, with the property that any two of their indicated contacts can be joined through their group at cost \(O(RL)\). Indeed choose one interior root per nondirect witness, keep those in the smaller ball, and remove all meeting the middle ball at a radius where the larger count is at most twice the smaller. This works within \(O(\log n)=O(L)\) steps. No private component of any participating link can occur in such a group: the W in question sees two compact tests.

A group cannot have two retained starts from the same test i. Their joining path would pass the second test for the first start, since the other is in a different opening. For this conclusion the group path must begin with the prescribed incidence, which is possible by using the two indicated entrance edges and the connected middle ball. Now for the groups receiving at least two retained starts, take the bipartite graph on compact tests and groups, one edge per indicated start. If there were an incidence cycle of length at most \(40\lceil\log_2(2n)\rceil\), at one test i join its two different starts by going around that cycle, through private group turns and ordinary paths in each of the **other** compact graphs \(P_j^*\). Use a trivial turn at repeated contacts if necessary. The resulting path starts with the designated incidence and costs \(O(R L^2+L^2)=o(r)\). Its open part misses \(P_i^*\cup Z\) and all private components. This contradicts the second failure. Thus the number of edges is \(O(t)\) by the same girth estimate, since each group node has degree at least two.

For each group with just one retained start use its original different compact target. Keep a bipartite selection of at least a quarter of the directed edges running from one color of starting tests to the other color of targets. A cycle in the multigraph, including a parallel pair, again supplies the forbidden short route from a starting test to a different one of its own openings, traversing only the other compact graphs internally. At each intermediate test use any connecting path in its \(P_j^*\). Different groups have private open parts. In the parallel case with identical target sites the turn there is trivial. This time the girth argument directly gives \(O(t)\) edges. This proves the claim.

In applying the second test at f, stop at the **first** entry to a first group at a third anchor of test i if this occurs, continuing to that anchor at bounded price. The earlier portion may visit first groups at a,b, but their total size is bounded. The resulting approach remains disjoint from all private regions used inside the opening at f. This is the same price and simplicity convention as in [the flag proof](expander_outside_arms.md#3-which-vertices-can-see-a-different-opening).

## 4. Private distance, folds and records

Adjoin to each remaining P opening all its private components, as in \(J_f\) of [the single proof](expander_cubic_arms.md#2-the-reference-opening-and-all-simultaneous-costs). This time the enlargements are automatically private across the entire family except for shared poles, even if the ambient neighborhoods overlap. Use [the covered private comparison](expander_covered_exits.md#3-a-private-opening-at-large-contact-diameter) to discard \(o(th)\) links with an enlarged component having two incidences to S at W-distance at least R. Take one such component per link, retain only those two incidences, and use as names the t different connected \(P_i^*\) together with every site in Z. At most \(t+|Z|=o(th)\) selections are bridges. The other long-distance pairs are paid at the covered S cost as in §3.

Put \(q'=(q+Q)/2\). Discard also enlargements with order above \(h^{q'}\) or at least \(N/4\), or containing an actual G-low site off their two poles. This costs \(o(th)\) by the same private-volume calculation and \(Q<q'\). Counting both poles of each discarded edge is allowed. For all other f perform the [full fold](expander_cubic_arms.md#3-fold-every-private-region-before-asking-for-a-short-price), onto one vertex for **all** contacts with the common Z, omitting the pole incidences. In a matching of failed links across all the skeletons, the openings of the power paths are private even at poles. There are only \(O(|Z|\ln(2n))=o(th)\) failures in such a matching since the projection at a fixed power is simple and sparse. Use the [absolute linear estimate](robust_rank.md#2-long-basis-members-after-deletion) even if the tested order of the projection reaches the one-defect threshold. In fact \(|Z|=o(th)\le o(n)<N\) here.

For each remaining link of test i the [cheap fixed-residue calculation](expander_cheap_residues.md#1-statement) gives the following two possibilities, using exactly the argument of [the single fold §§3–4](expander_cubic_arms.md#3-fold-every-private-region-before-asking-for-a-short-price).

* **A rich approach.** From a fixed pole to one actual \(z\in Z\) there are all residues modulo \(s_i\) on true approaches, with open part in that enlarged opening. The same z can be approached from the other pole as well. The price of every required approach is \(O(R)\), by (4) there since \(q'<q\). A rich list between the two poles instead would directly violate rule 1 at i.
* **A power approach.** From an internal site of a bounded through passage there is a spoke to some \(z\in Z\) of power length w with \(2^{\nu_2(s_i)}\mid2w\), otherwise disjoint from the passage. Its position u and the two initial poles give corrected positions \(z_0=\phi_i(a)+u\) and \(-z_0\bmod s_i\). We require here also
  \[
                                    2z_0\ne0\bmod s_i.           \tag{3}
  \]
  Indeed [the zero-position proof](expander_zero_spoke.md#3-one-permitted-gap-among-positions) assigns spokes **only** at positions not divisible by \(g_i=s_i/\gcd(2,s_i)\), and finds its qualified spoke among those. This extra feature matters at different compact tests. Every nonprivate approach used in verifying the flag rule is now from §3 and costs at most \(r/2+O(1)\). All ordinary passage and hanging-arm estimates still apply. Thus both pole signs of the power approach are available at bounded cost.

In both cases only the last site is in Z. The open part is disjoint from all other enlarged regions, and misses each other reference set \(P_j^*\). A first group inside it belongs to the same test. With a second approach in a different link of the same test, any allowed choice of starts gives one actual passage after connecting the two final contacts suitably outside the test. In particular if the two final contacts coincide, the one-site rule at test i applies. It applies whether or not that site belongs to \(Z_i\), by (2).

For each fixed i and z at most a bounded number of its links can have these records. Indeed two rich approaches would permit a fixed rich first start with some compatible second start, contradicting the one-site rule by their residue coverage. For powers, a repeated pair of residues \((w,z_0)\bmod s_i\) gives the same contradiction by opposite signs. These constants are uniform. Throw away all records with \(z\in Z_i\), at cost \(O(\sum |Z_i|)=o(th)\), and keep just one record at each remaining pair \((i,z)\). This last step loses at most a constant factor.

There must still be at least \(c th\) records, for some \(c>0\) along a contrary sequence. To see this, a vertex cover in each skeleton must have order \(\Omega(h)\) by its bag size. The lists explicitly discarded so far, including the ends of the failed matching, cost only \(o(th)\) in total. Every other edge supplied a record, and each such edge would cost at most two more covering vertices. This proves the claim.

## 5. Finding a short return avoiding the specified local list

We give the finite graph calculation. For each z pair the retained starts incident with z arbitrarily, losing one leftover if needed. Since \(|Z|=o(th)\), this gives a multigraph of at least \(c' th\) edges on the compact test indices. Each edge carries its real name z as color. The edges with any given color are a matching. No color at i is in the local forbidden list \(Z_i\).

There is a test i and two different incident colors whose other endpoints are joined **off i**, avoiding the colors \(Z_i\), by a path of \(O(L^2)\) edges, allowing a trivial path. In the case of a parallel pair at i the conclusion is immediate. Otherwise the multigraph is simple. To prove the claim use the subgraph induced on a nonempty set maximizing
\[
                           e(U)/|U|^{1+\kappa},\qquad
                     \kappa=1/\lceil\log_2(2n)\rceil.
\]
Write m for its order and \(d=e(U)/m\), so \(d\gtrsim h\) since \(t^\kappa\le2\). Deletion of any one site shows minimum degree at least d. For any subset A of order \(x\le m/2\), maximality gives at most \(d x(x/m)^\kappa\) edges internally and at most \(d(m-x)((m-x)/m)^\kappa\) on the other side. There are therefore at least
\[
                           d x(1-2^{-\kappa})\gtrsim d x/L
\]
crossing edges. Choose any vertex i in this dense graph. Delete i and all edges of colors in \(Z_i\). This costs at most \(1+|Z_i|=o(d/L)\) edges incident per remaining vertex by simplicity and the coloring. The remaining graph still has at least \(c_1 d x/L\) edges leaving every such set, with a fixed \(c_1>0\). Its diameter is \(O(L^2)\). Indeed an induced ball on x vertices contains at most \(dx\) edges by maximality. Passing to the next ball gains all the cut edges, increasing one plus the internal edge count by a factor \(1+\Omega(1/L)\) until more than \(m/2\) vertices have been covered. There are at most \(n^2\) edges. Any two such large balls meet. Choosing two different neighbors of i proves the claim. This does not require an upper bound on maximum degree.

For each of the edges of the resulting cycle of test indices use its two genuine approaches at the common named z. For every visited index other than i join the indicated two starting poles internally in its connected \(P_j^*\) at price \(O(L)\). This gives a walk **between the two different exterior names incident at i**, avoiding \(P_i\) and \(Z_i\). Its length is \(O((R+L)L^2)=o(r)\). To check avoidance of \(P_i\) including its first groups, a private W of a different test cannot contain any such first-group site since the latter reaches its own anchor and so makes W nonprivate at that other test. The intermediate names were chosen outside \(Z_i\) and outside every \(P_j\). Thus the walk also misses both of the indicated opening interiors at i. Erase loops to obtain one simple path between the two different names. A color used again on the multigraph walk causes no problem. We have not made any installation using a repeated physical vertex.

Finally attach the two approaches at i. These lie in distinct openings and remain disjoint off their own poles. Unless an inadmissible pair of starts is used, the resulting path is simple, open in P only at the allowed sites, and of length \(o(r)\), missing \(Z_i\) throughout. In the rich case take the designated rich start and an allowed partner. The correction varies over all residues modulo \(s_i\), contrary to rule 1 of [compact offers](expander_compact_offers.md#1-statement). If neither approach is rich, keep one partner fixed while changing the sign of the other start. Three of the four sign choices are allowed, and the change in corrected price is \(2z_0\ne0\bmod s_i\) by (3). This also contradicts rule 1. This proves (1).

Every activated path in this proof belongs to the ambient physical graph G and is short on the budget of **one** compact test. No dyadic inference is made from the order or parity of a circuit in the colored multigraph.

## 6. One sparse real set meeting every compact expander in many sites

For a fixed scale h and fixed \(\epsilon_0,C_0\), there exists a set S of **actual vertices of G**, independent of the selection of the expanding subgraph, with
\[
           |S|\ll n L^{203Q}/h^Q, \qquad
        |S\cap X|\gtrsim_{\epsilon_0} |X|                        \tag{4}
\]
for every subgraph X of order in \([h,C_0h]\) and expansion at least \(\epsilon_0\). To see this, take a maximal vertex-disjoint collection of subgraphs of orders in \([h/2,C_0h]\) and expansion at least \(\epsilon_0/4\). Use the union of their actual vertex sets as S. The size bound follows from (1) at this larger class. If a tested X met S in fewer than \(c_{\epsilon_0}|X|\) vertices for sufficiently small \(c_{\epsilon_0}\), [fresh quarter-rate pruning](expander_finite.md#3-a-budget-depending-on-the-modulus) off the intersection would leave a connected subgraph of more than half its order and expansion at least \(\epsilon_0/4\). This contradicts maximality. In particular any nonnegative weighting of the tests satisfies
\[
       \sum_i \lambda_i |X_i|
            \ll (nL^{203Q}/h^Q)
                         \max_v\sum_{i:v\in X_i}\lambda_i .
\]
The same statement for all subgraphs of order **at least** h holds by taking the union over dyadically increasing scales, since the size estimates sum geometrically. One maintains the hypothesis \(\ln n=O(\ln h)\).

For the [low-count width criterion](expander_cubic_arms.md#6-consequence-for-a-physical-width-witness) the same S, with suitably changed constants, must meet each width-h test in \(\Omega(h)\) distinct sites. Indeed the compact extraction gives a genuine expanding subgraph of order between two constant multiples of h within that very test. The conclusion applies even with degree losses of order h in the initial test.

For example, let the open sites \(U_i\) of a family of t such tests be disjoint and let their remaining sites be actual exterior labels \(A_i\). Assume \(|A_i|\le C h\), and \(t\gtrsim n/h^3\), at growing polynomial scales in n. Then
\[
                    |S|=o(t h).
\]
Hence all but \(o(t)\) tests contain order h different sites of \(S\cap A_i\), by disjointness of the interiors. At any fixed \(0<\epsilon<Q-2\), the same holds after discarding all S sites used in at most \(h^\epsilon\) label lists. Their total cost is at most \(h^\epsilon |S|=o(th)\). If every such label actually neighbors its own open part, the retained sites have ambient degree above \(h^\epsilon\). This is a **cubic** packing threshold where the [earlier common bag test](shared_tree_contacts.md#1-removing-the-harmless-part-of-the-boundary) used a near-quadratic threshold. It does not exclude a high-degree label appearing on many short supports. A bound on the total degree carried by these sites, or a way to use the different approaches to them on one physical cycle, would be additional information.

## 7. Controls

Run `python -B expander_joint_checks.py` with NetworkX. The [script](expander_joint_checks.py) checks 4,165 physical returns, including 1,581 cases with a repeated name on the proposed intermediate walk, 15,233 exact cut tests and 140 two-color selections. [Receipt](expander_joint_checks.txt). The controls test the short-return geometry and arithmetic of the density bound separately.
