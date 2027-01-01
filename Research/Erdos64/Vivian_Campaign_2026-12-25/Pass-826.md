# Pass 826 — Broken Chain: exact finite replacement of all cheap return bodies

**Status: structural advance on the physical gap receiver.** This removes not only bounded-price two-contact bodies but *all* bounded-price local return components, allowing arbitrarily complicated contact multiplicity and high degrees. The exact comparison is by simultaneous boundary linkages, not merely separate terminal menus. A large shortest gap cycle must have a positive fraction of sites incident to genuinely expensive return bodies or to long fixed strips. The constants are independent of the unknown one-defect minimum order. No unrestricted series-class ceiling follows yet.

## 1. Finite boundary types, with exact simultaneous linkages

Let H be the true vertex-minimal one-defect dyadic-free graph of order N, all sites of degree at least three except at most one bivalent q. Let B be a specified set of b distinct actual vertices and Z a nonempty set of open private vertices whose entire external neighbor set is contained in B. Consider the body on Z union B containing all edges incident to Z, **no edges between two boundary vertices** (those edges are left in the exterior). Every original interior site is full, except possibly q. We permit a disjoint union of several components of Z each attached to the same set B, as will be needed below.

A *clean passage* goes from one boundary site to a different boundary site with all open vertices in Z. Fix an integer K≥2 and suppose every such passage has length at most K. Define the **joint signature** to be the set of all multisets of labeled triples (u,v,ell), representing collections of actual clean passages with pairwise disjoint open interiors and using each boundary site as an endpoint at most twice. Each triple records its two distinct boundary labels and exact real edge length. Paths in a collection may share a boundary endpoint; parallel triples are allowed when physically realized by disjoint paths. There are at most b paths in a record because the total endpoint incidence is at most 2b. A record need not itself be a single cycle or a matching. The signature includes the empty collection and all singleton records.

Keep also a flag e in {0,1} regulating whether one bivalent interior site is permitted, and for each boundary site the required minimum interior degree t_i in {1,2,3}, chosen as the maximum of one and the difference between the original required full degree (three, or two at the original q) and its exterior degree. Original boundary sites in B below are actual contacts and have at least one interior neighbor, so these thresholds are valid. In the case of an interior defect use e=1; otherwise e=0. The class of representative bodies has no boundary-boundary edges, all interior degrees at least three except for at most e bivalent interior sites, satisfactory boundary minima and no dyadic internal cycles. We may require every interior component to use precisely B when the original body has that form; this imposes no additional numerical parameter. Keep only representatives of the given exact joint signature.

**Finite-type theorem.** For fixed b,K there is an absolute finite W(b,K) such that every such body in the true minimum with this comparison scope has at most W(b,K) interior vertices.

There are finitely many possible joint signatures: each record contains at most b triples from a finite set of labeled pairs and prices at most K, with bounded multiplicities. There are finitely many threshold vectors and defect flags. For each physically realizable type choose the minimum number of interior vertices among representatives of the above class; these are finite natural numbers. Take the maximum over realized types (zero if no type exists). This is an existence bound depending on b,K only, not on N, maximum degree, unknown price slopes, or the order of H. It is not an effective enumeration of representatives.

If the actual body had more vertices than its type minimum, substitute a smaller representative, leaving B and all exterior vertices and edges unchanged. New interior sites are full except for the one permitted original-defect allowance. Every boundary site remains full to its required threshold after exterior edges are restored. The graph is simple because the replacement introduces no edge with both endpoints in B. No internal or external dyadic cycle exists. If a simple cycle mixes interior and exterior edges, split it at its boundary visits. Its constituent interior passages are clean, have disjoint open interiors, and each boundary label is used at most twice as an endpoint. The exact simultaneous signature realizes their entire multiset in the old body. Restore the same exterior sections in their original order, matching the labeled segments (including duplicate records if any). The result is one simple actual cycle of exactly the same length in H: boundary visits follow precisely the original cyclic ordering and no open body or exterior site is repeated. Thus no new dyadic cycle occurs. The substituted graph would be a smaller admissible witness, contradiction.

The distinction from individual terminal menus is essential at more than two contacts. Two bodies with identical single-passage menus can differ on whether two passages coexist with disjoint interiors. The control checks this difference directly. Nor are we requiring a candidate to preserve an entire internal cycle spectrum: the absence of any dyadic internal cycle is a condition of its type class.

## 2. Cheap bodies touching a relatively isometric cycle are locally grouped

Return to the actual physical receiver G in a maximal series ring of H. Its only exterior incidences are at terminals s,t. Use Pass 824's minimum-size gap exchange C with active ends x,y, actual cycle length M and common fixed-strip set F (excluding x,y). Thus C is isometric in J=G-F, and chordless in H (G itself is a series component and no exterior edge joins two of its sites).

Consider the actual connected components Z of H-V(C). Each has at least two distinct C contacts B_Z: if it had only one, deleting that contact would disconnect H, contrary to its 2-connectivity. All clean passages in its body are actual paths with distinct boundary sites and open interior inside Z. Call a component cheap at cutoff K if its maximum clean passage price is at most K. Call it compatible if Z is contained in V(G)-F; equivalently it does not use the fixed strips or leave this physical receiver.

For every compatible cheap component and any two of its C contacts u,v, there is a simple clean u-v path through its connected open component. Hence

\[
                  d_C(u,v)=d_J(u,v)\le K.
\]

Assume M>3K. A set of points on an M-cycle with all pairwise circular distances ≤K fits on a circular arc of length at most K. To prove this, use one point as origin, place the others in its unique signed interval [-K,K]. If the extreme coordinate difference exceeded K, that difference is ≤2K, while the complementary distance exceeds K since M>3K; this contradicts the pairwise bound. In particular each contact set has at most K+1 vertices and the number of possible such nonempty local contact sets is at most M times 2^K (choose the first point of a containing arc and then its next K sites).

Group **all** compatible cheap components with identical contact set B. The joint signature of their union still has every clean passage price ≤K: a path with open vertices outside C can traverse only one component of H-V(C). Removing the entire grouped interior and substituting a smaller same-type body preserves the original graph just as in §1. In each group use the one-defect flag only if q actually lies in that interior, and use the exterior-degree thresholds computed for the group as a whole. There is no charge per original component and no assumption bounding multiplicity or the degrees of their contacts.

Let W_K be the maximum of W(b,K) for 2≤b≤K+1. The total interior size of a group is at most W_K by §1, even if many individual components share that contact set. Let Y be the induced graph on C and the interiors of all compatible cheap groups. It contains the real C, and its order obeys the **uniform linear** bound

\[
                 |Y|\le L_K M,\qquad L_K=1+2^K W_K.          \tag{1}
\]

This replaces the earlier individual two-pole type observation of Pass 819 by a simultaneous, multi-terminal comparison. In particular no bound on the number of off-cycle components or their number of contacts was assumed in advance; locality of their contact sets follows from actual relative isometry and bounded actual passage maximum.

## 3. Linear actual exposure to noncheap or incompatible components

Let B_bad consist of the real C vertices with a neighbor in an unselected component of H-V(C). Every interior site in Y belonging to a selected component keeps its complete H-degree; the only low sites in Y occur at the actual original defect or exposed cycle vertices. Thus its low count z is at most 1+|B_bad|. In Y the path opening C visits M real sites inside a single actual nonbridge block. Apply the qualitative Pass 806 weak block-path inequality, with its **separately named finite-test no_lines dependency**, not the disputed quantitative Pass 804 power estimates. Here |Y|/N≤1, and for gamma=1/(2L_K) it yields

\[
 \begin{split}
  M&\le\gamma|Y|+C_\gamma(1+z+1+|Y|/N)\\
   &\le M/2+C_\gamma(4+|B_{\rm bad}|).
 \end{split}
\]

Therefore for every fixed K with M>3K,

\[
                   \boxed{|B_{\rm bad}|\ge M/(2C_\gamma)-4.} \tag{2}
\]

In particular for M≥16C_gamma it is at least epsilon_K M where epsilon_K=1/(4C_gamma)>0. No N-dependent finite absorption is used. The coefficient depends only on the fixed type cutoff K through the finite existence bound and the prescribed finite-test parameter.

This conclusion does not merely force some expensive attachment. It says a fixed positive proportion of the physical long cycle's sites must touch unselected components. Many cheap components sharing arbitrarily high-degree boundary hubs cannot hide a failure of expansion, and many different cheap multi-contact types cannot do so either.

## 4. Cheap incompatible components must pay for the fixed strips

There is a further exact restriction that converts (2) to a long-strip-or-long-passage alternative. We first establish a useful fan fact in actual H.

**Fan fact.** For a component Z of H-V(C) with contact set B of at least two sites, any prescribed contact u∈B and any prescribed interior vertex f∈Z lie together on a clean passage from u to another contact v∈B.

Proof: form the auxiliary graph on Z and two boundary sites u,v*, identifying all the other contacts of B to v* and ignoring duplicate boundary-interior edges; add the edge uv*. This auxiliary graph is 2-connected. Deleting either boundary leaves the connected interior with its nonempty other contact. Upon deleting an interior vertex, every remaining interior component attaches to at least one of the two boundary labels, since otherwise deleting that actual vertex would disconnect H. The added edge connects the two labels. By the two-fan property of a 2-connected graph there is a simple u-v* path through f (or use two internally disjoint paths from f to the two boundary sites). Since f is an interior site it does not use the added edge. Lift its last edge to the actual chosen contact v≠u. Its open vertices stay inside Z, as required. This proof uses no degree cap or cyclic ordering of contacts.

Suppose a cheap unselected component Z meets the fixed-strip vertex set F. For any of its C contacts u choose f in Z∩F, and use the fan fact. The resulting clean u-v passage contains f and has length at most K. Its initial subpath from u to its first F contact z is an ear avoiding all other C and F sites. If u is s or t on C, then u is respectively x or y and the desired distance bound is automatic. Otherwise the subpath lies in G: it cannot first leave G without passing through one of s,t, which lies on C or on F. Pass 824 inequality (1) gives

\[
             d_C(u,x)\le h_*+K
             \quad\hbox{or}\quad
             d_C(u,y)\le h_*+K ,
\]

where h_* is the larger fixed strip length. The union of these two circular metric balls has at most 4(h_*+K)+2 sites, without any bound on the number of components meeting F. If an unselected component goes outside G but misses F, it has no interior in G: it could not cross the series boundary without s or t on C or F. Its C contact set is then contained in {s,t}∩C. All such components together touch at most two additional cycle sites.

Consequently let B_long be the C contacts of actual components of H-V(C) with *some* clean passage price >K (not necessarily an adjacent terminal gap). The full exception bill is

\[
    |B_{\rm bad}|\le |B_{\rm long}|+4(h_*+K)+4.
\]
From (2), for every fixed K,
\[
 \boxed{|B_{\rm long}|+4h_*
          \ge M/(2C_\gamma)-4K-8.}                            \tag{3}
\]

This is a structural alternative independent of the unknown witness order: either the common fixed strips of the shortest physical gap exchange have length comparable to its cycle size, or linearly many real cycle sites touch off-cycle components with an actual clean passage price exceeding the prescribed constant K. In particular if h_* is bounded and every such return body has bounded clean passage maximum, M is bounded, and so is g≤M-2. If h_*=o(M) along a family, for every fixed K a positive fraction of its cycle sites must touch truly long-price components. Multiplicity at a few shared contacts does not pay this exposure bill.

The constants in (2),(3) are existence constants, not a numerical lower density. The high-price option does not itself imply many distinct such components: one connected high-contact body can serve many cycle vertices, and that must be handled separately. Nor are clean passage maxima automatically gaps. The present step removes the entire uniformly cheap return class even for arbitrarily many contacts, without declaring it to settle the expensive-return alternative.

## 5. Application to Broken Chain and the next target

Passes 815,816,819 force some actual 2-connected receiver with a terminal gap Omega_A(R) whenever fixed-A thin corridors have unbounded radius R. By Pass 824 its shortest gap exchange has an induced C of size M≥g+2 tending to infinity. Thus (3) applies to these very receivers, not to abstract charged menus. If the fixed strips are short, the counterexample is obliged to supply positive actual cycle exposure to components with arbitrarily large prescribed clean passage maxima. If strips themselves are long, Pass 825's geodesic-strip descent and disjoint cycle bill apply; one must account for the original strip contacts rather than discarding them from the degree count.

The new target is the high-price exposure case: group these actual components by boundary patterns, show that either the costly bodies have many distant independent contacts which yield a shorter crossing swap or their price spectra admit a cheaper same-boundary replacement. Also distinguish one large many-contact receiver from a bank of separate two-contact receivers. The finite type comparison here is available for *any fixed number of contact sites and bounded clean prices*, including actual multiple simultaneous returns. It is a safe tool for that next descent.

This does not bound the unrestricted series class, remove all Pass 815 corridors, or restore the disputed uniform numerical power estimates. No proof of Erdős #64 or independent counterexample is claimed.

## Controls

[Deterministic checker](check_pass826.js) enumerates exact joint signatures of small synthetic multi-contact return bodies, tests crossing-cycle lengths under same-signature replacement, and finds cases in which individual path menus are identical but joint signatures differ. It exhausts the indicated small circular contact sets and checks the prescribed-vertex clean-passage fan on synthetic 2-connected hosts. [Receipt](check_pass826.txt). These are geometry and bookkeeping controls, not a census of dyadic-free minima or a Lean verification of the finite-test theorem.
