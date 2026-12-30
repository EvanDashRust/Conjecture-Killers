# Pass 592 — Linear hub cleaning, private four-edge arms, and the next forbidden connection lengths

30 December 2026 UTC. Strengthens the bare-cubic subcase of [Pass 591 §4](Pass-591.md#4-quantitative-hubs-when-the-long-private-cycles-are-absent). The initial cleaning lemma was suggested by a parallel review; its constant-order projections are checked below and then extended by a new maximal-arm argument. This works on the **actual physical graph** of the genuine minimum, not on unit-cost edges representing expanded slots.

Mabel has also independently advanced to [exterior parity](https://github.com/EvanDashRust/Conjecture-Killers/blob/2c2731003ca635d2700230266c23c07585b422dc/Research/Erdos64/work/astra63/exterior_parity.md), [star layers](https://github.com/EvanDashRust/Conjecture-Killers/blob/2c2731003ca635d2700230266c23c07585b422dc/Research/Erdos64/work/astra63/star_layers.md), and [packing parity](https://github.com/EvanDashRust/Conjecture-Killers/blob/2c2731003ca635d2700230266c23c07585b422dc/Research/Erdos64/work/astra63/packing_parity.md). The first substantially strengthens the Pass 590 exterior analysis: a true exterior at positive depth has a unit pair, and a late bypass can be priced through the two-mark comparison; the remaining exceptional first slot in a single-root hierarchy has all active slots at one high endpoint. The layer argument forces exponentially large logical degree there for a parity-poor exterior, and the packing argument gives a logarithmic loss \(c\le C k_e\log(2+\min(\Delta_H,q_H/c))\) in the chosen-parity cycle count through each actual edge, with real cycle packing \(q_H\). The arguments are written with cited dependencies, not a completed formal proof. They identify an unbounded high-degree or high-packing regime; neither is an absolute ceiling. The physical bare-hub regime below is separate from the all-active nonbare star, and does not assume it is that star.

## 1. Fixed-power projection rule

Let \(H\) be the dyadic-free genuine minimum of order \(N\). Let \(K\) be a set of actual vertices, and choose genuine simple paths of a common length \(2^j\), \(j\ge1\), between different members of \(K\). Require their open interiors to be disjoint from \(K\) and pairwise vertex-disjoint; endpoints may be repeated between paths. Then there are at most \(2|K|\) such paths.

Indeed two with the same unordered pair form a real dyadic cycle of length \(2^{j+1}\). Otherwise projecting each path to an edge gives a simple graph on \(K\), in which every dyadic cycle would lift to a real dyadic cycle after multiplying by the common power. Provided there is at least one path, its open interior is outside \(K\), so the projection has strictly smaller order than \(N\). The one-defect minimality (or just its minimum-degree-three implication) makes every nonempty subgraph of the projection have a vertex of degree at most two. Thus it has at most \(2|K|\) edges. The empty case is trivial. We use this rule only for private actual equal-power paths; an unequal weight or a projected walk with shared interior would not qualify.

In particular a collection of distinct outside vertices, each adjacent by real physical edges to at least two members of a set of \(h\) hubs, has size at most \(2h\): choose any two of its hub edges as a private length-two link. This immediately replaces the earlier quadratic unordered-pair estimate for multi-hub bare bases.

## 2. A private two-edge frontier with linear losses

Let \(K\) be the actual hub set of size \(h\), and \(B_0\) a bank of \(g\) distinct cubic physical vertices outside it, each adjacent to at least one member of \(K\). No restriction on the maximum degree of \(H\) or the distribution of \(g\) among hubs is assumed. If deriving this bank from Pass 591's bare-contact alternative, the original high-vertex independence first removes bases reached only from low-degree physical hubs, at cost at most \(3h\). Then the remaining bases are cubic in the genuine minimum.

Delete the at most \(2h\) bases with more than one hub neighbor by §1. Call the remaining full bank \(U\), with its unique assigned hub \(h(u)\) at every \(u\in U\).

* The induced graph on \(U\) has maximum degree two. For each original degree-two middle \(w\) there with neighbors \(u,v\) in \(U\), consider \(h(u)-u-w-v-h(v)\). If the two hubs coincide this is a square. Otherwise it is a real power-length-four path. Choose a maximal vertex-disjoint collection of the three-vertex segments \(u,w,v\). Every selected segment meets at most nine candidate segments (each vertex of \(U\) belongs to at most three), so §1 gives at most \(18h\) original degree-two middles. Delete these original middles only. Each surviving base has at least one physical neighbor outside the original \(U\cup K\), since it was not an original degree-two middle and has exactly one edge to \(K\).
* Let \(X\) be the actual vertices outside the original \(K\cup U\) having at least two neighbors in the original \(U\). At every \(x\in X\) choose two of its bases. They have different assigned hubs, else form a square with \(x\). The corresponding length-four paths between hubs are all simple. Their only possible internal conflicts come from shared bases (the \(x\)'s are distinct and outside \(U\)); each base occurs in at most two candidate paths since it has degree three and one hub edge. The conflict graph has maximum degree two (one possible other path per each of the two bases), so one of three colors gives at least \(|X|/3\) private links. Section 1 implies \(|X|\le6h\).
* Remove all original \(U\) bases touching \(X\), not just the bases selected in the preceding test. Each removed base \(u\) has a private two-edge link \(h(u)-u-x\) to a real \(x\in X\); now project onto \(K\cup X\). There are at most \(2(h+|X|)\le14h\) such removed bases. The order remains strictly below \(N\) whenever a link exists, because its intermediate base is omitted.

Every surviving base can select a physical neighbor outside the original \(K\cup U\); by the last deletion that neighbor lies outside \(X\), hence has just one neighbor in the original \(U\). No two target choices coincide. This gives at least
\[
                              f\ge g-34h                         \tag{1}
\]
actual private arms \(h_i-u_i-v_i\) of length two. All intermediate bases \(u_i\) are cubic, the endpoints \(v_i\) are distinct outside \(K\) and all those bases, and in fact each \(v_i\) has exactly one neighbor in the original \(U\). They may lie inside physical nonbare slots; no logical whole-slot assertion about those endpoints follows just from the construction. In particular Pass 591 no longer needs \(k^3=o(m^2)\) to get the large unique-hub bank.

## 3. New extension: a constant fraction reach actual length four

In fact the following extension needs just the length-two private-arm hypotheses, with cubic intermediate bases. It does not need the stronger exactly-one-original-\(U\)-neighbor property of the endpoints.

In the actual graph \(H\) of minimum degree at least three except possibly its single bivalent \(q\), take the \(f\) arms \(h_i-u_i-v_i\) from \(K\), cubic \(u_i\), private apart from the repeated starting hubs. We prove that at least
\[
                   \boxed{\qquad (f-6h-7)/28 \qquad}             \tag{2}
\]
of these arms can be extended by two real edges to a private family of length-four arms, sharing vertices only at their starting hubs. Negative lower bounds are vacuous. Endpoints or interior vertices of an extension may use vertices of *discarded* original arms. They may not use any nonhub vertex of another retained extension.

Choose any maximal collection of such extensions
\[
                          h_i-u_i-v_i-w_i-x_i,
\]
requiring their four nonhub vertices to be mutually disjoint and outside \(K\); forbid the genuine defect \(q\) as an added vertex. Let \(t\) be the number selected and \(Z\) the union of their nonhub vertices, so \(|Z|=4t\). Put
\[
                     K'=K\cup Z\cup\{q\},
\]
omitting the extra singleton when there is no defect. Discard all original arms whose \(u_i\) or \(v_i\) lie in \(K'\setminus K\). Since the original bank is private, at most \(4t+1\) original arms are affected, including all selected arms. Call the others untouched, and let \(U',V'\) be their middle and end sets.

For every untouched arm there is **no** physical two-edge continuation \(v-w-x\) avoiding \(K'\cup\{u\}\), with no repeats, or it would enlarge the selected family. Every \(v\in V'\) and every candidate \(w\notin K'\) has degree at least three. We partition the untouched arms as follows.

**A. A target with at least two \(K'\) neighbors.** Take a private length-two link through \(v\) between two of them. The number in this class is at most \(2|K'|\) by §1.

**B. A next vertex with at least two \(K'\) neighbors.** For an arm not of type A, \(v\) has at most one neighbor in \(K'\), its known predecessor \(u\notin K'\), and degree at least three. Hence there exists a neighbor \(w\notin K'\cup\{u\}\). If \(w\) had ANY neighbor outside \(K'\cup\{u,v\}\), we could finish the extension there. In particular \(w\) can have no other untouched target neighbor. Also \(w\notin U'\cup V'\): if it were a site of another untouched arm, its known corresponding partner would give a new neighbor outside \(K'\cup\{u,v\}\). Thus all chosen next vertices for different untouched arms are distinct and outside the untouched middle/end sets. This applies to any next vertex chosen in the following cases, not just the first one found.

If such a \(w\) has at least two neighbors in \(K'\), take a genuine length-two link through it between two of them. We will also include an alternate-next-vertex situation below in this class. These choices are private at their different next vertices, so there are at most \(2|K'|\) arms of type B by §1.

**C. A triangle with three different \(K'\) contacts.** If \(w\) has at most one \(K'\) neighbor, degree at least three and maximality force its neighbors outside \(K'\) to be exactly \(u,v\), and one further neighbor \(z_w\in K'\). Thus \(u,v,w\) is a triangle, and the cubic base \(u\) now has exactly the neighbors \(h,v,w\). If \(v\) has another neighbor \(w'\notin K'\cup\{u,w\}\), that new candidate obeys the same no-continuation rule, but it cannot be adjacent to \(u\), whose three incidences are already specified. Consequently \(w'\) has at least two \(K'\) neighbors, and this is type B, choosing \(w'\) instead. Distinctness across the B choices still holds by the no-other-untouched-target argument.

Otherwise \(v\) has a neighbor \(z_v\in K'\), by its degree at least three. The three \(K'\) contacts \(h,z_v,z_w\) at the triangle's vertices are distinct: any common contact of two triangle vertices yields a square using the third. Thus
\[
                          h-u-v-w-z_w
\]
is a genuine length-four hub link through the triangle. The interiors from different untouched arms in this case have disjoint \(u,v\), distinct \(w\) outside all untouched \(U',V'\), and no site of \(K'\). By §1 these supply at most \(2|K'|\) paths. This is type C.

The cases cover all untouched arms. They do not require a degree bound on \(v,w\) except the given minimum degree and the cubic property of the original middle \(u\). Therefore the untouched count is at most \(6|K'|\), and
\[
                 f\le 4t+1+6(h+4t+1)
                         =28t+6h+7 .
\]
This proves (2). In each projection \(K'\) may contain the already used extension vertices, but its order is strictly below \(N\) whenever an actual link has been chosen through a residual untouched vertex.

Combining (1) and (2) gives a direct physical consequence of a cubic one-neighbor bank:
\[
                            t\ge(g-40h-7)/28 .                  \tag{3}
\]
This is linear despite potentially unbounded degrees at the original and newly occupied hub set, and is a genuine continuation beyond the parallel review's private two-edge frontier.

For the Pass 591 hub-dominated bare-only alternative, \(h=O(k+1)\) and \(g=\Omega(m^2/k)\) (after removing bases reached only from bounded-degree hubs). Since \(k=o(m)\), (3) retains \(\Omega(m^2/k)\) actual private length-four arms at the same small collection of hubs. The former stronger sparsity hypothesis is unnecessary. This is a local continuation result, not a single long circuit combining the arms. Their new endpoints can be of arbitrary degree or be physical sites inside slots. We have not assumed that those endpoints are surviving skeleton vertices, nor asserted a second extension to length eight.

## 4. Exact next-stage connection obstruction

A general further consequence describes the possible connections around a bank of length \(d=2^j\) private arms, \(j\ge1\), from \(h\) actual hubs to distinct target sites \(T\), disjoint from the hubs and all arm interiors. We can cheaply remove the specific types of connections which would combine two or four power-length units.

First take a maximal family of vertex-disjoint-outside-hubs **clean return links** of length \(d\) from a target \(t\) to any hub, with interior outside all hubs, all original arm interiors and all target sites. Select different initial targets. If the return goes to its own assigned hub it closes a real dyadic of length \(2d\). Otherwise append the target's existing arm to obtain private power links of length \(2d\) between distinct original hubs. Their number is at most \(2h\) by §1. Delete the nonhub vertices of these clean links, paying at most \(2dh\) vertices and at most \(2h\) original arms (via their targets). By maximality there is no such clean return of length \(d\) in the remaining graph.

Next greedily pack pairwise vertex-disjoint clean paths of length \(2d\) between two different remaining targets, their interiors avoiding all original arm interiors, targets, hubs and the first deleted set. Appending the two original arms yields a real dyadic cycle of length \(4d\) if their assigned hubs agree, otherwise a private power link of length \(4d\) between the original hubs. By §1 there are at most \(2h\) such paths. Delete their \(2d+1\) vertices each, paying at most \(2(2d+1)h\) more sites and at most \(4h\) targets; no such clean connection survives.

Thus a vertex set of size at most \((6d+2)h\), disjoint from all original arm interiors and hubs, removes at most \(6h\) targets and ensures that no two remaining targets have a clean exact \(2d\)-edge connecting path, and no target has a clean exact \(d\)-edge return to the original hubs. Here clean includes avoiding that deleted set and all other target sites internally. For the new \(d=4\) bank the obstacle is an exact length-eight connection between targets or a length-four return to the hub set, after excluding at most \(26h\) vertices and \(6h\) arms. Other path lengths are not excluded. This makes the next required physical routing assertion precise; the existence of many such clean connections is not proved.

## 5. Edge-conditioned parity and Mabel's new packing result

There is a complementary transfer from the new [packing parity theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/2c2731003ca635d2700230266c23c07585b422dc/Research/Erdos64/work/astra63/packing_parity.md) and the ordinary parity coverage of Pass 589. Fix a real edge \(e\) of the minimum and count \(k_{e,r}\) different cycle lengths through that edge in one specified parity.

If an actual proper raw body \(P\), or a complete ordinary nonbare slot chain, does not contain \(e\) among its **own physical edges**, any edge of \(P\) and \(e\) lie together on a simple cycle by 2-connectivity of the true host. That cycle has to make a full \(P\) passage between its two anchors, as its outside contains \(e\), and there are no other open contacts. Keeping the outside fixed retains the prescribed edge, so Mabel's ordinary parity theorem gives
\[
                              p_P\le C k_{e,r},                 \tag{4}
\]
where \(p_P\) is the unrestricted through maximum. This argument permits \(e\) to have an endpoint equal to a port; the edge itself must be external. Likewise the summed maxima of compatible independently traversed ordinary bodies outside \(e\) on any one \(e\)-cycle are \(O(k_{e,r})\) by Pass 589. No inference is made that all bodies share one such cycle.

Consequently every ordinary body or slot above a fixed large-price threshold \(C k_{e,r}\) must actually contain \(e\); such raw bodies lie on a single ancestry chain. Two incomparable large bodies of maximum at least \(D\) imply **both** parity counts through **every real edge** are \(\Omega(D)\), without specifying a receiver. In particular if \(e\) is one of the genuine root ring joins rather than an edge of any proper block, every ordinary block/slot meets (4). For an edge-poor sequence \(k_{e,r}=o(c)\), where \(c\) is actual circumference, Mabel's packing theorem forces exponentially many private cycle resources at scale \(c/k_{e,r}\), but all separate ordinary passage networks not containing \(e\) have maximum \(O(k_{e,r})\); any macroscopic ordinary price must be in the ancestry chain containing \(e\). This combines a packing obligation with a price localization; it still permits many separate small ordinary bodies and a very large bare structure. The new bare-hub bank of §3 is not presumed to have such an edge-poor through-cycle menu merely because a deletion menu was sparse.

## 6. Controls and scope

[Independent physical cleaning controls](CheckHubClean592.js) generated 1,000 synthetic bases/hub systems, 34,285 original bases, checked 28,271 actual projection links and 12,159 private survivors. On synthetic systems violating the no-dyadic inputs, repeated pairs and same-terminal loops were checked as real forbidden-length cycles; no dyadic-free premise was assumed there. [Maximal four-arm controls](CheckFourArms592.js) generated 1,500 graphs including targeted blocked/triangle configurations, with 13,004 selected extensions, 9,013 untouched arms classified, 3,948 alternate-next-vertex cases, 3,561 repeated-pair certificates, three same-contact squares, and 1,002 conditional linear-extension budget checks. [Connector controls](CheckCleanConnections592.js) tested 600 synthetic banks, 1,439 selected return links, 308 target links, and 8,610 residual maximality checks. They verify actual path support, maximality classifications, disjointness and the combinatorial bounds under their indicated conditions, not the existence of an eligible minimum or the analytic assumptions of Mabel's new count.

No absolute ceiling or unrestricted resolution is claimed. The next meaningful task is to prove a clean connection or an additional private arm stage in the residual graph despite the small removed set; no arbitrary even-length walk suffices.
