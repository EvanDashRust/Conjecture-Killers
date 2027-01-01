# Pass 729 — recursive receiver labels and isolated-pentagon services

1 January 2027 UTC. **Erdős #64 remains OPEN.** We remove a further high-degree bottleneck by treating the endpoints of a small maximal matching as *actual new projection labels*. A second result identifies the next service layer: an isolated paired P1 mate pair having a common receiver forms a genuine pentagon, and its spare receivers have a real five-edge outward service. Jointly accounting for these restrictions yields
$$
                         \boxed{e_H(U)\ge {1915\over1456}|U|-101|\partial U|.}
$$
The coefficient is approximately 1.315247, up from Pass 728's 235/179. More importantly, we can now constrain entire recursive layers of occupied receiver sites without assuming bounded degree or paying twice for their common support. Arbitrarily dense radial balls and the unrestricted conjecture remain open.

## 1. Retained actual notation

Use precisely the true-order-minimum and secondary edge-minimum hypotheses of [Pass 728](Pass-728.md). U is a nonempty proper induced set, u=|U|, B its actual external boundary, b=|B|≥1. The symbols a=t0, y=|Y|, p=|P|, m=m3, X, s, \(\eta=2e(P_0)\), \(G_0,Z_0,I,J,W_2,N,W,R\), and their orders g,z,i,j,w2,n,w,r have the same meanings. In particular \(r=y-p-g-w\), \(W=W_2\cap N,\ R=N\setminus W,\ N=Y'\setminus G_0,\ Y'=Y\setminus P\). Write k for the number of R receivers having at least one true P neighbor, \(c=e(P,Y'), c_R=e(P,R), f_W=e(I,W), f_R=e(I,R)\), and \(E_G,E_I,E_J,E_R,E_W\) for the actual high-degree excess on these disjoint or nested real sets as in Pass 727. We retain
$$
X-y-s=E_G+E_R+E_W,\quad E_I\ge E_J,\quad s\ge0,\quad
p+y+a\ge u-47b,\quad e_H(U)=u+(X-D)/2,\quad D\le6b.
$$

Also retain F, \(s_A\), and \(i^*\) from Passes 727–728. F counts good both-active isolated sites, A is the real matched P endpoint set from their chosen-pair maximal matching, \(s_A\) is its actual excess, and \(i^*\) counts all mixed inactive sites regardless of whether their active mate's P-neighbor is cubic. In particular
$$
 |A|\le4b,\quad F\le s_A+6b,\quad i^*-g+z+2F\ge-28b,\quad
 i^*\le z.
$$
The count of mixed high-only active recipients is \(H_m=i^*-i\); it uses actual high-P incidences. All services are the true physical paths of the earlier passes: a paired start has own length-two and ordinary length-three services, and an eligible receiver in W2 has a length-three service via its eligible start's own length-two service. We only project equal-power lengths with genuinely private open interiors.

## 2. Refine the matched high-P incidence budget

A high-in-U P vertex spends one ordinary paired T edge. Its other edges cost \(2+(d_U-3)\). Among the high P sites outside A, the number of sites is at most \(s-s_A\); within A it is at most \(|A|\le4b\). Thus their total available incidence beyond the mandatory paired edge is at most
$$
                     s+2(s-s_A+4b)=3s-2s_A+8b.                 \tag{1}
$$
This is a genuine improvement over treating the whole high excess s as freely distributed among degree-four sites.

At least \(H_m\) of these incidences are actually used by mixed high-only active G0 recipients. They cannot occur at R or W2, since W2 by definition has an eligible cubic P-neighbor. Additionally the F both-active pairs can be charged to one actual chosen endpoint in A; at most \(2|A|\le8b\) such charges can land at cubic P sites, so at least \(F-8b\) land at high P sites. These are G0 receiver incidences, disjoint from the mixed high-only contacts and from R. Consequently
$$
 \boxed{e(P_{\rm high},R)\le H_R:=3s-2s_A-F-H_m+16b.}          \tag{2}
$$
Here P_high denotes the true degree≥4 subset of P; this is a bound on actual edges, not on abstract contacts. For the W2 and \(G_0\cup W\) occupancy estimates we may use (1), and for W2 also subtract \(H_m\). Thus the Pass 728 cross occupancy lower bound on \(c_R\) becomes
$$
 c_R-c+2g-2z-w_2+2w+E_G+E_R+E_W+3s-2s_A\ge-90b.             \tag{3}
$$
This retains the actual matched-set excess rather than spending it again elsewhere.

## 3. A small receiver cover gives a boundary-only edge budget

From Pass 728 §2, a maximal matching in \(H[W_2]\) has at most 18b edges by the genuine length-eight mate-repaired projection. Its endpoint set S is a vertex cover of size at most 36b.

Let T be the W2 neighbors of S outside S. For each t∈T choose an adjacent label s∈S. Follow the edge s−t and t's true length-three service through its eligible P start and that start's own T site to B. This is a length-four physical route from S to B. Distinct t have distinct eligible starts and distinct own paired T sites. Their open interiors are private; S and B contain no interior P or T site, and t lies outside S. Therefore projecting onto the actual label set \(S\cup B\) gives
$$
                      |T|\le2(|S|+b).
$$
All W2-W2 edges lie in the induced S∪T region because S covers them. It is a proper subgraph of H, and true minimality makes it 2-degenerate. Hence, irrespective of maximum degree,
$$
                 \boxed{e(W_2)\le2(|S|+|T|)
                                  \le6|S|+4b\le220b.}          \tag{4}
$$
This differs fundamentally from a direct matching degree-sum estimate: we have recursively used a larger physical service to constrain all neighbors of the small cover. Its bound is larger numerically in b but contains **no degree-excess term**.

Insert (4) in the actual W2 outgoing-degree calculation of Pass 728 §4. The P-contact cap now also uses (1) and excludes \(H_m\); non-Y incidence is at most \(w_2-w+62b\), and W2-to-other-G0 incidence remains at most \(24b+E_G+E_W\). Subtract those distinct edge categories and twice (4) from the actual degree sum of W2. Thus
$$
                e(W_2,R)\ge w_2+w-3s+2s_A+H_m
                                             -602b-E_G-E_W.
$$
The R degree sum must also pay \(c_R\) and \(f_R\). Substitution of \(r=y-p-g-w\) gives
$$
 \boxed{3y-3p-3g-4w-w_2+3s-2s_A+i-i^*
                       +E_G+E_W+E_R-c_R-f_R\ge-602b.}           \tag{Q_2}
$$
We may simultaneously retain the sharper small-boundary constant of Pass 728 (Q) after only refining its high-P charge by −2s_A and +8b:
$$
 \boxed{3y-3p-3g-4w-w_2+3s-2s_A+i-i^*
                 +3E_G-2E_I+E_R+3E_W-c_R-f_R\ge-270b.}         \tag{Q_1}
$$
Each inequality is separately valid. The certificate below combines them via fixed nonnegative coefficients, not by adding the same physical capacities on different sides of a route.

## 4. Remove high-I loss in occupied receiver contacts

Choose a maximal matching in the I-to-W actual bipartite graph. Each matched edge gives the true eight-edge route from Pass 725: length-two isolated service at I, two real cross edges through W and its eligible P endpoint, then the true four-edge alternate P service. Matched I sites have distinct isolated anchors, W receivers are distinct, and residual P component / paired T-pair conflicts have degree at most two. An independent third projects onto B. Hence the matching has at most 6b edges; its selected I and W endpoints \(S_I,S_W\) form an actual cover, each of order at most 6b.

For the set of all W receivers adjacent to \(S_I\), choose one adjacent selected I label and use the edge to that receiver and its length-three own eligible service to B. Just as in §3, the open interiors of the resulting length-four routes are private. The receiver set has order at most \(2(|S_I|+b)\le14b\); the actual graph on these receivers and \(S_I\) has at most 20b vertices and is 2-degenerate. Therefore
$$
                             e(S_I,W)\le40b.
$$
A high-in-U I vertex outside \(S_I\) can only meet W at \(S_W\), by maximality of the matching. Every such W neighbor has original degree at most three by secondary edge minimality (it is adjacent to an original high vertex), and uses at least one actual P edge. Thus there are at most \(2|S_W|\le12b\) such edges. All high-I-to-W edges together cost at most 52b, independent of high-I degree.

For cubic I vertices use the original Pass 725 §4 collision count: at most 8b W recipients have such an I-neighbor. This counts true cubic I incidences using the degree bound beyond the mandatory P edge at the receiver, at most \(16b+E_W\). Consequently
$$
                            \boxed{f_W\le68b+E_W.}             \tag{5}
$$
The previous bounds paid \(E_I\), or a multiple of it, for this incidence. The new boundary-cover projection prevents an arbitrarily high inactive vertex from converting its excess into cheap occupied receiver contacts. This proof applies even if the selected high sites are extremely sparse.

## 5. Isolated paired mates with a common receiver

We now identify another actual service layer not covered by nonisolated P2/P3 endpoint arguments.

A receiver in R has at least two cubic-in-U P-neighbors at \(k_2\) receivers, say. The triple-cubic collision theorem of Pass 724 §2 gives at most 14b receivers with three or more cubic P-neighbors, with additional incidence budget at most \(14b+E_R\). Consequently
$$
                  c_R\le k+k_2+14b+E_R+H_R .
$$
Among the \(k_2\) receivers, at most 14b have a nonmated pair of cubic P-neighbors (the true 3+2+3 service bank with conflict degree at most six). Every other such receiver has exactly two cubic P-neighbors which are ordinary service mates. Discard receivers whose chosen mate pair touches the removed set \(F_{\rm del}\) of Pass 722: \(|F_{\rm del}|\le18b\), each chosen cubic start has at most two Y' neighbors beyond its mandatory T site, so this costs at most 36b.

We obtain q distinct actual common receivers \(r_\ell\in R\), each adjacent to a pair of ordinary cubic P0 service mates \(p_\ell,c_\ell\), satisfying
$$
                  q\ge c_R-k-3s+2s_A+F+H_m-E_R-80b.           \tag{6}
$$
The two P mates are each isolated in residual P0. Indeed, a cubic start having a residual P neighbor and an actual R receiver must be an eligible residual P2/P3 endpoint (a residual P3 middle has no such spare incidence). That would put \(r_\ell\) in W2, contrary to \(R\cap W_2=\emptyset\). Since an actual P mate pair cannot share two distinct receivers without a square, the chosen pairs are distinct. Their common receivers were chosen distinct too. With their actual paired T path, each forms the genuine five-cycle
$$
                 p_\ell-r_\ell-c_\ell-T_{c_\ell}-T_{p_\ell}-p_\ell .
$$
We call these disjoint physical structures selected pentagon units. There is no assumption that such units are all of H.

Every cubic paired start in a selected unit has one further internal edge beyond its own ordinary T neighbor and its common receiver. There are 2q such spare incidences. If a spare edge does not end in Y', it must meet the removed P set \(F_{\rm del}\) or belong to the exceptional low/long/defect T budget, since the starts are isolated in P0 and have precisely one ordinary small-T neighbor. Pass 722 bounds actual P-to-F edge loss by 152b, and the other budget by 35b. At most 187b spare incidences fail to reach Y'.

## 6. Bound spare arms to forbidden recipient classes

For brevity call an actual spare Y'-edge from a selected pentagon start a spare arm. Each pentagon unit has at most two arms. We use maximal matching covers again, not maximum degrees.

**Arms to G0.** If c has a spare arm to v∈G0, the genuine route from B via p's length-three paired service, then \(p-r-c-v\), then v's own length-two isolated service has length eight. Choose a maximal matching of actual such arms with labels (selected pentagon unit, isolated T anchor of the G0 recipient). Matching labels make all supports private: units use distinct actual P,T,r sites, and G0 anchors are outside them. Hence M≤2b. At most 2M arms touch matched units. All others meet the at most 2M selected isolated anchors, whose actual G0 recipients form a label set of order at most 4b. Pick one of those arms per remaining unit. The edge from the labeled recipient to its P start and that start's length-three paired service forms a genuine length-four path to B. Open supports for different units are private. Projecting onto these ≤4b recipient labels plus B gives at most 10b units, each with at most two arms. Thus there are at most 24b G0 arms in total, without any E_G loss.

**Arms to \(W_2\setminus G_0\).** At v in this set use its length-three service via its eligible P endpoint's own length-two service. Join through \(p-r-c-v\) using the other pentagon start p's own length-two service, giving an actual length-eight route. Its P service supports are disjoint: the unit's starts are isolated P0 mates of each other, while W2's eligible start is in a nonisolated P0 component. Choose a maximal matching of units and actual receivers. Different matched W2 receivers have distinct eligible starts and distinct own T sites. Hence M≤2b. At most 4b arms touch matched units. For remaining units touching matched receiver labels, use the same length-four projection from a matched receiver via the arm and that P start's length-three service. With ≤2b labels beyond B, at most 6b units are possible, or 12b arms. Total at most 16b.

**Arms to common receivers of other selected units.** Such a recipient has at least three distinct cubic P-neighbors: its own two chosen mates and the spare arm start from a different unit. At most 14b such receivers occur by the triple-cubic collision projection. Use one arm per unit and the same true length-four service to B from these ≤14b labels. At most 30b units and therefore 60b arms occur. An arm cannot end at its own common receiver, since H is simple and that edge has already been used.

**Other multiply-P-occupied R receivers.** Exclude those common receivers. First consider the receivers v with a spare arm from a cubic selected start c and also some other cubic P-neighbor x. Necessarily x≠p,c: the second common receiver of p,c would give a square. Choose one such arm and one other cubic P-neighbor per actual receiver v. There is a genuine length-eight route: p's own length-two service, the real four-edge path \(p-r-c-v-x\), then x's own length-two service. Use a matching with labels the actual T-pair component of the source unit and the T-pair component of x. They are distinct. Different matched label pairs have private P/T supports; source common receivers r are distinct, and none of the distinct selected v is a selected common receiver. Thus the projected matching has M≤2b. Each real pair label can be the source for at most two arm candidates and the target for at most four candidates (at most two cubic P starts, each with at most two Y' neighbors beyond its T edge). Hence the maximal matching covers a multigraph of maximum degree six, giving ≤11M≤22b candidate receivers. Now choose one spare arm per unit reaching these ≤22b labels and project their length-four services, giving at most 46b units and 92b arms. Finally, if a multiply-P-occupied R receiver has no other cubic P-neighbor besides its spare arm, it can have only one such arm and has at least one high P edge. Each distinct receiver of this last type spends an actual high P incidence into R, and thus at most \(H_R\) such arms exist by (2).

All uses of the label sets above allow endpoints to coincide across routes but require the actual open interiors to be disjoint; the chosen unit bank and receiver matchings supply this property. A single same-label route of length four or eight would already be a forbidden actual cycle. The projections are onto strictly smaller graphs.

Summing bad arms in these categories gives at most \(187b+24b+16b+60b+92b+H_R=379b+H_R\). The categories may safely be counted by excluding them in their listed order. All remaining spare arms end at **singly P-served actual R receivers outside every selected common receiver**. These recipients are distinct because each has exactly one actual P edge. Let V be their set, \(\nu=|V|\). From (2), (6),
$$
  \boxed{\nu\ge2c_R-2k-9s+6s_A+3F+3H_m-2E_R-555b.}            \tag{7}
$$
In particular \(k\ge q+\nu\). This is a deeper genuine service generation: each such distinct new V site has actual length-three, -four and -five services to B (the latter uses its pentagon start's actual four-edge alternative through the common receiver and opposite mate). We have not posited these extra services at arbitrary P1 sites without their actual pentagon.

## 7. The next service layer pays for its receiver exits

We need only one further projection from V. For any actual I−V edge, use the I site's length-two isolated service, the edge to V, and V's pentagon-based length-five alternative. This makes a genuine length-eight path. Choose a maximal matching of selected pentagon-unit labels and actual I labels among these edges. Matched units and selected I labels give private interiors: distinct units have distinct P/T and common R sites; V lies outside all selected common receivers; and I lies in G0 with distinct isolated anchors. Therefore M≤2b.

All I−V edges are covered by the matched unit labels or matched I labels. The selected units have at most two V receivers each, and these have one mandatory P edge. The I-incidence cost on their V vertices is at most \(4M+E_{V,\rm selected}\). For the remaining units with a contact to a matched I label, choose one such edge per unit; from the selected I label follow its edge to v∈V and v's length-three ordinary service through its start and its own T. These are actual private length-four routes. There are at most \(2(M+b)\le6b\) distinct units in this test. Their two V receivers can carry at most \(24b+E_{V,\rm other}\) actual I incidences. The two unit sets are disjoint. Thus
$$
                               e(I,V)\le32b+E_V.               \tag{8}
$$
This counts high V sites by true excess only once and does not reuse the I excess as a free budget.

Every V receiver has exactly one P edge, so \(e(P,V)=\nu\). The actual degree capacity on \(R\setminus V\) must accommodate at least \(c_R-\nu\) P incidences and \(f_R-32b-E_V\) I incidences, on distinct edges. Therefore
$$
                            2\nu+c_R+f_R\le3r+E_R+32b .
$$
Together with (7), and \(r=y-p-g-w\), this gives our new recursive receiver-capacity inequality
$$
\boxed{3y-3p-3g-3w+4k+18s-12s_A-6F-6(i^*-i)+5E_R-5c_R-f_R
                                                        \ge-1142b.} \tag{P}
$$
This is stronger conceptually than simply counting how many mates exist: their spare edges must land on actual singly-served receivers, and those receivers cannot absorb arbitrary inactive contacts in order to save outward volume.

## 8. Integer certificate

We use the following joint physical ledger. Rows marked new below are (3), (5), (Q1), (Q2), and (P); the others are the actual retained inequalities of Passes 725–728. In particular:
* \(e(I,R)\le i-j+r+28b+E_I+E_J+2E_R\) is the pre-collapse alternating-five-site inequality of Pass 726 §4, from the deletion and triangle matching there. The certificate retains the individual actual excesses rather than paying a separate global excess at each step.
* \(j+2E_G+f_R+f_W-2i\ge-91b\) accounts for the actual inactive-site remaining edges, as in Pass 727 (17).
* \(g-z-w_2+w-j\ge-16b\) is the triangle active-mate/W2 eight-edge bank.
* \(i-g+z+3s\ge-42b\) and the mixed active count follow from Pass 727 §2 and Pass 728 (1). No additional cubic assumption is made.

All multipliers are nonnegative integers. This discovers a useful density-boundary law while retaining \(\eta\), actual cross edges and matched excess as separate variables throughout.

| Left side | Lower bound | Multiplier |
|---|---:|---:|
| \(X-y-s-E_G-E_R-E_W\) | 0 | 3228 |
| \(E_I-E_J\) | 0 | 288 |
| \(p+y+a\) | \(u-47b\) | 2754 |
| \(g-2a\) | \(-29b\) | 1377 |
| \(i-j\) | 0 | 348 |
| \(3\eta-4m\) | 0 | 120 |
| \(c-2p-s+\eta\) | \(-339b\) | 570 |
| \(3w_2-3\eta+2m+3X-3y\) | \(-375b\) | 310 |
| \(3w-2m+3X-3y+6E_G\) | \(-351b\) | 70 |
| \(y-p-g-w-k\) | 0 | 192 |
| \(c_R-c+2g-2z-w_2+2w+E_G+E_R+E_W+3s-2s_A\) | \(-90b\) | 570 |
| \(g-z-w_2+w-j\) | \(-16b\) | 30 |
| \(i-j+y-p-g-w+E_I+E_J+2E_R-f_R\) | \(-28b\) | 288 |
| \(j+2E_G+f_R+f_W-2i\) | \(-91b\) | 666 |
| \(i-g+z+3s\) | \(-42b\) | 78 |
| \(2w+E_W-f_W\) | 0 | 282 |
| \(z-i^*\) | 0 | 237 |
| \(i^*-g+z+2F\) | \(-28b\) | 855 |
| \(s_A-F\) | \(-6b\) | 2376 |
| \(3y-3p-3g-4w-w_2+3s-2s_A+i-i^*+3E_G-2E_I+E_R+3E_W-c_R-f_R\) | \(-270b\) | 288 |
| \(3y-3p-3g-3w+4k+18s-12s_A-6F-6(i^*-i)+5E_R-5c_R-f_R\) | \(-1142b\) | 48 |
| \(E_W-f_W\) | \(-68b\) | 384 |
| \(3y-3p-3g-4w-w_2+3s-2s_A+i-i^*+E_G+E_W+E_R-c_R-f_R\) | \(-602b\) | 42 |

Add these rows; the exact cancellation leaves
$$
                \boxed{4368X-1512E_R-1086E_W-954F
                                               \ge2754u-849315b.}
$$
All three charged variables are nonnegative. By the true degree identity,
$$
 e_H(U)\ge {1915\over1456}u-
                     \left({849315\over8736}+3\right)b
                 \ge {1915\over1456}u-101b .
$$
This gives fixed-factor expansion \(|N_H[U]|\ge(1+\alpha/101)u\) whenever \(e_H(U)\le(1915/1456-\alpha)u\) for fixed \(\alpha>0\). The important new ingredient for subsequent attempts is reusable: a small maximal matching cover, followed by a new power-length projection from its actual labels, can remove high-degree loss altogether. The selected pentagons then generate a real further four-/five-edge service layer. Neither ingredient assumes that arbitrary balls meet the low-density hypothesis.

[Deterministic controls](check_pass_729.js), [receipt](check_pass_729.txt) check representative pentagon path layouts, recursive label cover budgets, and exact coefficient cancellation. These are synthetic combinatorial/geometry checks, not a census or Lean proof. The given radius floor (at least six), the five remaining p5 arrangements, and the unrestricted vertex/circumference ceiling remain open.
