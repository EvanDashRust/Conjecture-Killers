# Pass 727 — joint physical service-budget certificate, threshold \(1879/1432\)

1 January 2027 UTC. **Erdős #64 remains OPEN.** We replace several previously independent worst-case estimates with a single incidence ledger on the actual vertex sets. The main new point is that both-active isolated pairs and mixed pairs with high-only active neighbors consume the *same* high-P adjacency budget. A second new projection controls inactive-to-paired-receiver edges using the number of high sites, rather than treating their entire high excess as freely reusable. Combining these with the genuine service and occupation theorems of [Pass 726](Pass-726.md) gives
$$
                         \boxed{e_H(U)\ge {1879\over1432}|U|-76|\partial U|.}
$$
The coefficient \(1879/1432\approx1.312151\) substantially improves the previous \(957/736\approx1.300272\). The certificate is a finite exact linear combination of physical inequalities, not a numerical optimization assertion. It gives fixed one-step expansion below that internal density, not an unrestricted exponential radius law.

## 1. Actual notation

As in Passes 722–726, H is a true order minimum, edge-minimized secondarily, in the full or one-defect class. Let U be nonempty and proper, u=|U|, B its external vertex boundary, b=|B|≥1. Every edge of H has an endpoint of original degree at most three, since otherwise deleting it preserves the admissible degree constraints and dyadic avoidance.

Use a=t0 for the number of isolated T sites, y=|Y| the order of the internal high-degree set, p=|P| for the paired-served high set, and \(m=m_3\) for the total number of vertices in the three-vertex paths of residual P0. Define
$$
 X=\sum_Y(d_U-2),\quad s=\sum_P(d_U-3),\quad
 \eta=2e_H(P_0),\quad E'=X-y-s.
$$
Let \(G_0,Z_0,I,J\) be the actual isolated-service recipient sets of Pass 726 (good, inactive, mixed inactive with cubic P-neighbor at its active mate, and direct-mate triangle subset of I), with orders g,z,i,j.

Let \(Y'=Y\setminus P,\ N=Y'\setminus G_0,\ W=W_2\cap N,\ R=N\setminus W\), where W2 denotes all eligible residual P2/P3 receivers, and write w2=|W2| and w=|W|. Hence \(|R|=y-p-g-w\). All excess symbols \(E_G,E_I,E_J,E_R,E_W\) denote the sums of \(d_U(v)-3\) over the corresponding actual high-site sets. In particular
$$
             E_G+E_R+E_W=E',\qquad E_G\ge E_I\ge E_J.
$$
Finally write \(c=e_H(P,Y'),\ c_R=e_H(P,R),\ f_W=e_H(I,W),\ f_R=e_H(I,R)\). Every incidence and route in the argument is actual. All these variables are nonnegative. We retain the exact identity \(e_H(U)=u+(X-D)/2,\ D\le6b\).

## 2. A joint high-P budget, rather than two independent exclusions

Consider the good ordinary isolated T sites with two G0 recipients. Call a site both-active when both recipients have P-neighbors. At each such site choose one P-neighbor at either recipient. The two chosen P sites must be distinct, since otherwise their two edges to the recipients plus the isolated-T through path form a square. Let F denote the number of both-active sites.

Choose a maximal matching in the actual multigraph whose edges are the two chosen P endpoints of each both-active site. Its M matched edges have the genuine private length-eight services of Pass 725 §2, so \(M\le2b\). Write A⊂P for its matched endpoint set and \(s_A=\sum_A(d_U-3)\). Each ordinary P vertex spends one mandatory edge on its paired T site; a matched P vertex has at most \(2+(d_U-3)\) other incidences. Every both-active candidate hits the matched endpoint set, and its matching edges are counted twice in this capacity. Thus
$$
                              F\le3M+s_A.                       \tag{1}
$$

Now also count the good mixed isolated T sites whose sole active recipient has **no cubic-in-U P-neighbor**, and denote their number by Hm. At each such site choose a genuine high P-neighbor for that active recipient. Its chosen adjacency is distinct from all chosen both-active recipient adjacencies because the G0 recipients have unique isolated-T anchors.

Charge each both-active edge to one of its actual chosen P endpoints lying in A, and each high-only mixed site to its chosen high P vertex. At P vertices in A, the joint adjacency budget is at most \(2|A|+s_A=4M+s_A\), regardless of degree. At high P vertices outside A, only high-only mixed charges can occur, with total at most \(3(s-s_A)\), since \(d_U-1\le3(d_U-3)\) at every high P site. Consequently
$$
                      F+H_m\le4M+3s-2s_A .
$$
Combining with (1) gives
$$
                       2F+H_m\le7M+3s-s_A
                                      \le14b+3s-s_A.            \tag{2}
$$
This is strictly better than separately paying a full s budget for both-active matching and another 3s budget for mixed high-only contacts: the same high adjacencies cannot be spent twice.

There are g−z active G0 recipients. At most 28b of these occur on bad isolated T sites, since each bad site has at most one good recipient (Pass 721 §4). The both-active sites consume 2F active recipients and the high-only mixed sites consume Hm. Each remaining active recipient licenses one distinct mixed inactive I site. Thus
$$
                      i\ge g-z-3s+s_A-42b .                    \tag{3}
$$
Also \(z\ge a-28b-F\ge a-s_A-34b\), because every remaining good isolated site has an inactive recipient, and distinct sites have distinct G0 recipients. Combining these without dropping the common budget yields two useful simultaneous inequalities
$$
 \boxed{i-g+z+3s\ge-42b,\qquad
        i-g-a+2z+3s\ge-76b .}                                  \tag{4}
$$
The second retains the information that the matched high-P excess required to pay many both-active sites cannot simultaneously pay mixed high-only sites. No maximum-degree assumption was made.

## 3. A triangle-specific occupied receiver bound

We already know from Pass 726 §3 that
$$
                            f_W\le24b+2E_I+E_W .                \tag{5}
$$
We now provide a second independent bound on the same actual edges fW. The W receivers each have an eligible P2/P3 endpoint as an actual P-neighbor.

First consider J-to-W edges. At each w∈W choose one eligible P endpoint as its genuine P-neighbor. Each actual triangle site z∈J touching w supplies a power-eight path: the length-three triangle service from B to z, z-w, the edge from w to its chosen P endpoint, and that endpoint's ordinary paired length-three service out to B. Use actual labels (J site, receiver w, paired T component of chosen P endpoint) and choose a maximal disjoint triple matching. Matched routes have private open interiors: distinct J sites have distinct triangles; W receivers are outside G0; disjoint T-pair components separate the chosen P starts and their services. So the number M of triples in the matching is at most 2b.

The matched J labels have a total incidence budget of \(M+E_J\), because both triangle edges are already mandatory. The matched W labels have a budget of \(2M+E_W\), because at least one edge at each leads to P. The matched T-pair labels may each carry at most two W receivers: there are two possible eligible starts, each with a unique receiver. Hence their candidate count is at most \(4M+E_W\), with each receiver assigned to one pair and therefore its excess used once. Every candidate meets some matched label. Subtract the 2M matched candidates counted twice extra, obtaining
$$
                       e(J,W)\le5M+E_J+2E_W
                                  \le10b+E_J+2E_W.             \tag{6}
$$

Next let S be the set of internal-high sites of \(I\setminus J\), of order h. By edge minimality, every W receiver adjacent to S has original degree at most three, hence exactly three both in H and within U. It must have at least one P-neighbor. Therefore it has at most two S-neighbors.

Partition these actual receivers according to whether they have exactly one or two S-neighbors. If a receiver w has exactly one such neighbor v, choose its eligible P endpoint a and form the length-four path \(v,w,a,T_a,B\), using a's own length-two paired service. Different w have different eligible endpoints and their own T sites, because eligible sites have unique receivers. The interiors of these paths are entirely private, though actual endpoint labels in S and B may be shared. Project power four onto the label set \(S\cup B\), giving at most \(2(h+b)\) such receivers. This label set is strictly smaller than H whenever there are candidate paths, since their actual interior sites are excluded. If a receiver has two S-neighbors, use the actual length-two path through that w with its distinct endpoints in S. Those interiors are private, giving at most 2h such receivers by the power-two projection on S. Thus
$$
                         e(S,W)\le6h+2b. 
$$
The other vertices of \(I\setminus J\) are cubic in U, with at most two W contacts beyond their mandatory isolated T edge. Summing their budget and the preceding high-site projection results gives
$$
                         e(I\setminus J,W)\le6(i-j)+2b .
$$
Together with (6) this proves the second promised bound:
$$
                      \boxed{f_W\le6(i-j)+E_J+2E_W+12b .}      \tag{7}
$$
The crucial distinction is between true high sites and their total excess: a large high-degree concentration on a few inactive sites cannot purchase an arbitrarily large number of private occupied-receiver contacts.

## 4. Keep the original intermediate incidence variables

We now retain the actual internal variables \(\eta,c,c_R,f_W,f_R\), rather than replace them prematurely by their weakest separate bounds. All inequalities below are already proved by the cited passes or by §§2–3 above. We list them precisely because they form the exact new certificate.

The all-degree excess identity and inclusions give
$$
 X-y-s-E_G-E_R-E_W=0,\quad E_G-E_I\ge0,\quad E_I-E_J\ge0.        \tag{8}
$$
The actual paired count and isolated-service count give
$$
 p+y+a\ge u-47b,\qquad g-2a\ge-29b,\qquad i-j\ge0.             \tag{9}
$$
The residual P3 components contribute four edge incidences each, so \(3\eta-4m\ge0\). The exact P degree identity, the mandatory and exceptional P-to-low-site budget, and the true P deletion cost give
$$
                       c-2p-s+\eta\ge-339b.                    \tag{10}
$$
Indeed \(2e(P)\le\eta+304b\) by Pass 722 and \(e(P,Y')\ge2p+s-35b-2e(P)\). These upper and lower inequalities concern the same physical core. There is no new deletion or assumption that the residual components have small degree in H outside P.

The exact endpoint census in Pass 723 before estimating z gives
$$
                 3w_2-3\eta+2m+3X-3y\ge-375b.                \tag{11}
$$
Specifically \(w_2\ge m_2+2m/3-(X-y)-125b=\eta-2m/3-(X-y)-125b\). From the productive P3 receiver bound of Pass 726 (2), with \(W_3\setminus G_0\subseteq W\), we have
$$
                    3w-2m+3X-3y+6E_G\ge-351b.               \tag{12}
$$

The true W2/Z0 paired-degree occupancy bound in Pass 725 §3 gives
$$
         2y-2p-2z-w_2+E_G+E_R+E_W+3s-c\ge-82b.               \tag{13}
$$
Its restriction to \(G_0\cup W\), as in Pass 725 §6, gives
$$
       c_R-c+2g-2z-w_2+2w+E_G+E_R+E_W+3s\ge-82b.            \tag{14}
$$
The triangle active-mate-to-W2 projection, Pass 725 (9), gives
$$
                           g-z-w_2+w-j\ge-16b.                \tag{15}
$$
Equations (5) and (7) now control fW in two different ways. The plain degree budget at W also gives \(f_W\le2w+E_W\), since each W receiver has an actual P edge. Likewise at R,
$$
                  3y-3p-3g-3w+E_R-c_R-f_R\ge0.              \tag{16}
$$
This is the actual degree sum \(3|R|+E_R\) with the incidences into P and I subtracted; these are distinct sets.

Finally, the actual inactive-site degree payment of Pass 726 (3) is
$$
                    j+2E_G+f_R+f_W-2i\ge-91b.                \tag{17}
$$
This is the simultaneous need for two internal edges past each site's ordinary isolated T neighbor, paying at most j direct own-mate incidences, at most \(56b+2E_G\) cross-anchor G0 incidences, at most 35b other exceptional low/T incidences, and exactly fR+fW physical edges into N. It is not an independent second usage of the same degree budget.

## 5. Exact integer certificate

Here is the full coefficient certificate. In every row multiply the displayed left-hand side and right-hand side by the positive integer shown; the two actual excess identities are used only in the displayed direction. Rows whose right side is zero have no boundary cost.

| Left side (at least the right side) | RHS | Multiplier |
|---|---:|---:|
| \(X-y-s-E_G-E_R-E_W\) | 0 | 1614 |
| \(E_G-E_I\) | 0 | 489 |
| \(E_I-E_J\) | 0 | 27 |
| \(p+y+a\) | \(u-47b\) | 1341 |
| \(g-2a\) | \(-29b\) | 534 |
| \(3\eta-4m\) | 0 | 33 |
| \(c-2p-s+\eta\) | \(-339b\) | 267 |
| \(3w_2-3\eta+2m+3X-3y\) | \(-375b\) | 122 |
| \(3w-2m+3X-3y+6E_G\) | \(-351b\) | 56 |
| \(2y-2p-2z-w_2+E_G+E_R+E_W+3s-c\) | \(-82b\) | 12 |
| \(c_R-c+2g-2z-w_2+2w+E_G+E_R+E_W+3s\) | \(-82b\) | 255 |
| \(g-z-w_2+w-j\) | \(-16b\) | 99 |
| \(2E_I+E_W-f_W\) | \(-24b\) | 231 |
| \(3y-3p-3g-3w+E_R-c_R-f_R\) | 0 | 261 |
| \(j+2E_G+f_R+f_W-2i\) | \(-91b\) | 261 |
| \(i-g+z+3s\) | \(-42b\) | 87 |
| \(i-g-a+2z+3s\) | \(-76b\) | 273 |
| \(2w+E_W-f_W\) | 0 | 3 |
| \(6i-6j+E_J+2E_W-f_W\) | \(-12b\) | 27 |

Notice that this list does not require prematurely substituting p, z, i, residual P3 count, or the actual cross-edge counts separately. Adding all lines yields
$$
          \boxed{2148 X-6c_R-1086E_R-1059E_W
                                             \ge1341u-311931b.} \tag{18}
$$
All three extra terms on the left are nonpositive; in particular \(2148X\ge1341u-311931b\). The explicit negative coefficients quantify additional required volume when excess degree is concentrated at non-G0 receivers. This final cancellation is verified by the integer checker, independently of the floating optimization used to discover the multipliers.

Using the degree identity gives
$$
 e_H(U)\ge\frac{1879}{1432}u-\left(\frac{311931}{4296}+3\right)b
                 \ge\frac{1879}{1432}u-76b .
$$
Consequently if \(e_H(U)\le(1879/1432-\alpha)u\) for a fixed positive \(\alpha\),
$$
                         |N_H[U]|\ge(1+\alpha/76)u.
$$
At density 1.30 the previous pass gave an increment of at least 1/235520 times the ball's order; now the guaranteed increment is at least \(87/544160\) times the ball's order. This is more than a factor of 37 improvement at that fixed test density. This is a theorem about every proper induced region meeting the density condition, including actual root balls; it does not require bounded degree. It still cannot be iterated through arbitrarily dense balls without additional structural work.

The exact ledger also distinguishes the most serious remaining region: when the boundary is truly sparse, equation (18) demands not only substantial density but an additional degree-excess payment for occupied non-G0 receivers. Rather than merely increase one numerical coefficient, the next step is to use the retained actual variables to classify the remaining patterns of high-density growth, including common paired-core occupancy and the high-degree excess they must carry.

[Deterministic controls](check_pass_727.js), [receipt](check_pass_727.txt) check the joint matching degree budget, actual eight- and four-edge layouts, and the full exact integer certificate. These are geometry/algebra controls, not a census of the minima or a Lean proof. The radius-six frontier and five p5 arrangements are unchanged; no unrestricted order/circumference ceiling or solution.
