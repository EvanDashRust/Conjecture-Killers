# Pass 579 — private long arms and a physical volume bill for narrow power banks

30 December 2026 UTC. Written conditional reduction. [Pass 578](Pass-578.md) produces actual narrow two-contact blocks from a nearly exact marked power metric. A separate gain-sensitive window observation, rechecked here, turns those blocks into private **exact** windows without any square-root restriction on the spread. The new step goes further: deep starts in those windows produce simultaneously private physical arms. A small low-degree defect budget now forces a quadratic-over-spread *order bill* for the entire marked exterior, rather than merely the existence of a bank of narrow blocks.

## 1. Gain-sensitive overlap of actual rooted windows

Let B be a finite simple 2-connected graph with distinct terminals s,t. Let P be a shortest actual s,t path of length d, let the longest simple s,t path have length d+W, and index the vertices of P by their physical unit-edge distance from s.

Take disjoint closed rail windows J_i=[a_i,b_i], each of integer length L>=1. Define H_i as the union of all simple a_i,b_i paths in B with all rail vertices outside J_i deleted. Its minimum root-path length is L and its maximum is L+g_i, where 0<=g_i<=W: every such path extends by the unchanged complementary portions of P. Every offrail vertex of H_i lies on a proper rail ear with both contacts in J_i, by splitting a root path at its rail hits. H_i plus its virtual root edge is 2-connected (for nontrivial H_i it is a union of cycles sharing that edge).

Suppose windows i<j have intersecting hulls. Since their rail sets are disjoint, the intersection is off P. Choose proper ears E,F through a common offrail vertex, with ordered real contacts x<y<z<u, the first two in J_i and the last two in J_j. Keep all of E and the two tails of F from z,u toward their first hits on E. Their union is an actual tree: the tails are disjoint except possibly their common contact on E, and all their contacts on E are strictly off P. Its x-y and z-u paths intersect. The tree's z-u path is a genuine proper ear with contacts inside J_j, even if it uses some of E. Hence the sum of the two within-pair tree path lengths is at most
~~~
             (y-x)+(u-z)+g_i+g_j.
~~~
In a tree with intersecting within-pair paths this sum equals at least one of the two crossed pairing sums (split at the shared segment, including a zero-length segment). Every crossed tree path costs at least its corresponding coordinate difference, by geodesicity of P. Either crossed pairing has coordinate sum (y-x)+(u-z)+2(z-y). Therefore
~~~
     H_i intersects H_j  =>  2(a_j-b_i) <= g_i+g_j.        (1)
~~~
Exact windows have g_i=0, so their hulls are mutually vertex-disjoint. No independence of numerical route choices has been assumed.

## 2. Only O(W) disjoint fixed-length windows can vary

For each *variable* window (g_i>0), expand its coordinate interval by g_i/2 on each side. These closed expanded intervals have length L+g_i. Choose a maximal mutually disjoint subfamily greedily in decreasing length. If two selected hulls met, (1) would force their expanded intervals to touch; hence the actual selected hulls are disjoint. Their longest actual alternatives can be installed simultaneously in P, giving
~~~
       sum_selected g_i <= W,
       sum_selected (L+g_i) <= (L+1) W,                   (2)
~~~
since every selected gain is an integer at least one.

Every unselected expanded interval intersects an earlier selected interval of at least its length. It lies within the concentric triple-length enlargement of that selected interval. The original variable windows have disjoint interiors in the coordinate line and are covered by these triple enlargements. Thus
~~~
            #variable windows * L <= 3(L+1) W.            (3)
~~~
In a sequence with W=o(d), choose L->infinity with L(W+1)=o(d). Windows of length L separated by even a slowly growing gap r=o(L) then cover (1-o(1))d of the physical rail in exact mutually disjoint rooted hulls. No W=o(sqrt(d)) premise is needed.

There is an extra genuine separation fact. For any exact H_i every vertex lies on a global s,t geodesic (extend its exact window path by the unchanged rail). Its BFS distance from s is therefore its position along that geodesic. Every open hull vertex lies at a coordinate strictly between a_i and b_i; all real edges of B change BFS coordinate by at most one. For windows whose rail endpoints are separated by r>=1, their open hulls have coordinate gap at least r+2. In particular they share no neighbor and have disjoint physical neighborhoods of radius floor(r/2) in B. This remains true in a bare host J when B is a genuine block and P is shortest therein, since no off-block excursion can shortcut between distinct vertices of B. It does not assert separation in a restored host with extra shortcuts.

## 3. A private real arm or a genuinely low site at each deep start

Assume B is square-free (as it is in any dyadic-free graph). We need the following physical fact from [Pass 550 §1](Pass-550.md#1-simultaneous-missing-incidence-stems-in-an-exact-rooted-hull). For each internal rail vertex x of a nontrivial exact H_i there exists a stem inside H_i to a distinct nonroot site of degree two in H_i. All stems can be chosen mutually vertex-disjoint, with no other rail vertices along any stem.

For clarity the proof does not require a maximum-degree cap. Every offrail component of H_i has exactly two rail contacts: at least two by rooted 2-connectivity, and three would give a proper tripod whose three exact pair-length equations force its positive middle arm to have length zero. The two-contact component with its real contacts has every edge on an exact path of the contact span. This span is at least three, since span two creates a 4-cycle with the old rail. [Pass 577 §1](Pass-577.md#1-a-linear-bivalent-theorem-for-exact-square-free-through-graphs) gives at least two internal bivalent sites in that through component, which are still bivalent in H_i. Assign every nonbivalent internal rail start to one incident offrail component (there are no rail chords), and each bivalent rail start to itself. Each component receives at most its two contacts, and rooted 2-connectivity plus Menger gives disjoint stems from both to distinct bivalent sites when both are assigned. The virtual contact edge is unused because its ends are the distinct sources. Components are private. This proves the needed simultaneous stem assertion including the trivial stems.

Now take a stem ending at v. If v has degree two in the full B, it is a real low site of B. Otherwise it has a real missing incidence relative to H_i. There is either an edge directly to P outside J_i or a component Q of B minus (H_i together with P outside J_i) adjacent to v. Such a component has **at most one attachment to H_i**. Indeed if it attached to two distinct sites, a proper connector through Q, joined to disjoint root approaches in H_i plus the virtual root edge, would lie on a new simple a_i,b_i path with no rail visit outside J_i, contradicting the definition of H_i. The same argument shows that a real edge joining distinct hull sites belongs to the hull. If Q did not reach a rail vertex outside J_i in the original B, its sole attachment v would cut B, contrary to 2-connectivity. Thus choose a real tail from v through Q to its first rail visit outside J_i. Different stem ends within one window have disjoint exterior Q's; their tails may only share their final outside rail sites. The concatenated arms meet no rail site other than their start and, in the nonlow case, their final outside receiver.

For a positive integer R, call a rail start deep if a_i+R<x<b_i-R. At every such start one of two things happens:
* The stem terminates at a genuine low site of B before traveling R edges.
* There is a real R-edge path prefix starting at x, avoiding every other rail site.

In the nonlow case the entire stem-plus-tail has length >=R+1, since its final rail coordinate is outside J_i and no edge jumps more than one BFS layer. In the low case with stem length >=R, just truncate the stem. Every vertex of either prefix, and of any short low stem, lies at a coordinate strictly inside J_i: it is at distance at most R from its deep start. All these objects are mutually vertex-disjoint across windows and within each window by the physical construction. In particular no long arm is counted by a merely abstract length label or by a shared high-degree hub.

Let z_B count the bivalent nonterminal sites in B. If there are C deep starts in selected exact windows, at most z_B of their objects are short low stems, so
~~~
                |V(B)| >= (R+1) max(0,C-z_B).             (4)
~~~
The count can be restricted to vertices other than the two terminals: all the objects lie strictly inside their rail windows, hence at coordinates strictly between 0 and d. The proof gives the separate physical objects as well as the order bound. It requires no claim that the prefixes continue privately forever or return in the correct dyadic phase.

## 4. A finite width-versus-volume estimate for one actual block

Here require
~~~
               d >= 128(W+1).
~~~
Take
~~~
     L=floor(d/(16(W+1))) >=8,    R=floor(L/4).
~~~
Use m=floor((d+1)/(L+1)) consecutive disjoint L-edge windows with one rail edge between them. By (3) the total exact window length is at least
~~~
     m L - 3(L+1)W
       >= (8/9)d - d/16 - 3d/16 - 3d/128
       > (3/5)d.
~~~
Here mL >= (d+1)L/(L+1)-L, L<=d/16, and W<=d/128. Each exact window has L-2R-1 >=3L/8 deep starts. Consequently there are at least d/5 actual deep starts, and R+1 >= d/(128(W+1)). Equation (4) gives
~~~
   |V(B)-{s,t}| >= [d/(128(W+1))] max(0,d/5-z_B).        (5)
~~~
For z_B<=d/10 this in particular requires at least d^2/(1280(W+1)) open physical vertices. Thus narrow long blocks with few genuine defects cannot have merely linear physical order in their through distance when W=o(d). The bound remains true for W=0 (the very strong exact bivalent theorem generally supersedes it there).

## 5. Transfer to the entire approximate power bank

Return to the actual connected marked exterior J of Pass 578: dyadic-free, strictly below the genuine one-defect minimum N, k>=3 actual marks of degree at least two, all marked pair path spreads <=W, and a power path >=H in each full marked-pair menu. Let Z be the unmarked sites of degree below three in J. In this section W>=1 and impose the explicit stronger separation H>=2048W (which implies the earlier H>48W+8).

Use the at least k-1 distinct pendant chains of Pass 578 §3. The actual two-contact block edges on a pendant have total minimum weight >=H/2-5W and total spread <=W. Write E for its exact-block weight and F for its nonexact two-contact weight; from the exact physical charges C_x in Pass 578 (10),
~~~
               C_x >= E-W-1,
               F >= H/2-6W-1-C_x.                        (6)
~~~
No charge is made to an abstract branching-block spoke. The C_x charges over all pendants are distinct actual sites of Z.

Keep *all* the nonexact two-contact blocks on a pendant with local spread w_B and minimum d_B satisfying
~~~
                       0 < w_B/d_B <= 8W/H.
~~~
The discarded ones have total d_B <= H/8, because their positive spreads sum to at most W. Hence the retained physical through mass on **every** pendant (including those with large C_x) is at least
~~~
                 sum_retained d_B >= H/4-C_x.            (7)
~~~
This uses 3H/8-6W-1 >= H/4 from the present separation; if the right side is negative the assertion is harmless. It differs from selecting only one representative block per low-charge pendant in Pass 578.

Each retained block meets d_B>=H w_B/(8W)>=256 w_B>=128(w_B+1), since w_B is a positive integer. Apply the finite window construction with its *local* spread w_B. It supplies at least d_B/5 deep starts, each paying either a private low site of B or an actual private prefix of at least
~~~
                R_B+1 >= d_B/(128(w_B+1))
                       >= H/(2048W)
~~~
vertices. Prefixes lie in the open physical interiors of their two-contact blocks. Different retained blocks on different pendants are distinct; their open interiors are disjoint even at articulation contacts.

A short-low stem ends at an internal bivalent site of its retained B. It is unmarked and is not an active projection of a mark. If its degree in J is two it is already in Z; otherwise it has an inactive branch at that site. The **one-boundary physical comparison** of Pass 577 applies to that branch inside J, strictly below N, and supplies a real site of Z away from the attachment. These charges are disjoint across gate sites and across retained blocks. They are also disjoint from the earlier C_x charges in exact blocks and bridge interiors: the attachment sites are distinct active nodes and the inactive branches of a block-incidence tree are private. No charge is taken from the marked endpoints of retained blocks.

Put C_tot=sum C_x. By (7) the total number of actual deep starts is at least
~~~
                      (k-1) H/20 - C_tot/5.
~~~
At most |Z|-C_tot of them can pay by short-low stems. In particular the number of private long prefixes is at least
~~~
               max(0,(k-1) H/20 - |Z|).
~~~
Their vertex masses are private in the full J, so we have proved the explicit bank-wide volume inequality
~~~
       |V(J)| >= [H/(2048 W)] max(0,(k-1)H/20-|Z|).      (8)
~~~
For example if |Z|<=(k-1)H/40, then
~~~
                    |V(J)| >= (k-1) H^2/(81920 W).       (9)
~~~
Thus at W=o(H), |Z|=o(kH), the order relative to kH diverges. A matching linear order budget |V(J)|<=Lambda (k-1)H in an actual comparison with the stated low-defect bound would require W/H>=1/(81920 Lambda). Such an order budget is an *additional* hypothesis, not a conclusion of Pass 579. The approximate metric bank cannot be both very narrow and physically cheap; it must pay with real low sites or a large disjoint bank of actual long physical paths.

## 6. Controls and frontier

[check_pass_579.js](check_pass_579.js) and [receipt](check_pass_579.txt) are independently authored reproducible synthetic controls. The graph section builds square-free 2-connected layered graphs with a selected geodesic, enumerates actual simple root paths and rooted hulls, checks the overlap and window count, searches for simultaneous real stems, obtains actual exits and checks truncated physical supports. These are square-free test graphs, not claimed dyadic-free comparison bodies. The arithmetic checks exercise explicit window and whole-pendant budgets; they do not substitute for the physical low-defect proof.

Results: 450 graphs, 1,213 window-pair comparisons including 44 overlaps, 710 exact windows, 362 variable windows, 2,352 distinct-within-window stem constructions, 134 genuine nonlow outward exits, 54 long prefixes and 901 short-low outcomes in central tested windows. All 100,000 finite constant checks, 30,000 low-charge pendant controls and 50,000 whole-bank budget controls passed. A separate preliminary graph audit checked 400 graphs and 2,052 window pairs (five shared hulls), including coordinate-based radius separation of exact hulls, all consistent. No theorem in this pass was inferred solely from a finite sample.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38), Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 were unchanged at the start. The next obstruction is to derive an actual upper volume/price budget for the large exterior under the maximizing comparison, or use the long private arm bank to force genuine dyadic re-entry without requiring unverified same-label restoration. Equation (8) makes that specific volume regime incompatible with very narrow menus; neither the global bound on order nor an unrestricted proof follows here. No new Lean closure or verified counterexample.
