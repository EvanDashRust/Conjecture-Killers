# A simultaneous comparison for all negative single groups

**Written proof with finite checks.** Use the unrestricted minimum with at least one high vertex, the assignment and prices of [Blend](../parity/Blend.md), including its original eight-edge binary convention. This comparison does not establish the targeted density unconditionally.

## 1. The direct deficit identity

Write $P_i=K_i+u_i$ and define
$$
 A_i=1+w_i+2C_i+2k_i+4\delta_i-2r_i.
$$
Then
$$
 28n-15e=4(E_x+E_y)+2(U+F+B)+3\rho+\sum_i A_i.            \tag{1}
$$
Indeed subtract the two identities for $2\Gamma$ and $2\Lambda$ in [Blend (2)](../parity/Blend.md#1-conventions) and use its third identity for $\sum(C-a-\delta)$. Equivalently $\sum C=2(h-p)+x+y-U-F-B$ for $p$ cubic components and $y=2h-\sum P$. Substitute in [FourteenPoints (4)](../incidence/FourteenPoints.md#2-components-assignments-and-remainders), using $E_x+E_y=x+y-\sum\delta$.

At doubles $r\le1+2\delta$, so $A_i\ge0$. At singles $C\ge0$, $r\le 1+C$. Hence the **only** negative terms have $A_i=-1$ and are clean singles with $C=r-1$. A cycle of this type costs one of the three available units per cubic cycle rank. An acyclic single of this type has, in the notation of [Clean](../parity/Clean.md), $T=d-X-2$ when $r=1$ or $T=d-X$ when $r=2$. Thus $T\in\{0,1,2\}$ by nonnegativity. Clean and [ShortMenus](../review/ShortMenus.md) give the lists at zero and one. The following test handles all remaining cases.

## 2. Two dual ends and no holes

Suppose $T=2$ and $A_i=-1$ in a single path. Then $r=2$, $C=1$, $d=2$, $X=0$. Thus both ends are dual, the path has $s=3K+2$ sites, $M=K$, and $f+g=K+1$, forcing $g\le3$. Orient the word as in Clean. One of the following alternatives applies.

* **Source.** The word is DD, DAAAD, DAAVD or DAAVVAAD up to reversal. The respective $(f,g)$ are $(1,0),(2,0),(2,0),(2,1)$. After deleting the owner from the all-high four-edge comparison, these keep at least $K$ units using free contacts, and the first three keep $K+1$.
* **Star.** A subinterval admits a real star centered at the owner using only free leaves. Together with disjoint free triples on the prefix and suffix it gives $K+1$ units, so adds one both in the all-high comparison and in the free comparison after promoting its owner. Here $f=K-2$.
* **Eight-edge gain.** There is a configuration of order four on free contacts, gaining at least one over $g$ at length eight. This gain does not require changing the original prices.

The star and eight-edge alternatives can be assigned to disjoint classes. An eight-edge gain may further rule out some listed star cases by other tests.

For the size cutoff, at $s\ge35$ take intervals of seven sites at both ends, and three more disjoint seven-site intervals between. Both end intervals give direct routes, since the site six places from a dual cannot meet the owner by octagon avoidance. Every remaining interval gives a direct route, or a four-edge leg from its owner end to a free contact two places away, by square avoidance. Three intervals yield two additional units, using two direct routes, one direct route and two legs, or the three pair choices on three legs. The last two constructions use the owner only once. This contradicts $g\le3$.

The [checker](check_full_duals.py) uses the owner masks and binary certificate verification of ShortMenus. For $s=2,5,\ldots,32$ it forces both ends, forbids owner distances $2,6,14,30$ and identifies reversal. It starts with the lower bound
$$
 f_0=\max(K-2, M(\mathrm{AD}),1+M(\mathrm{A})),
$$
where $M$ here packs disjoint triples ending in the indicated letters. The last option joins the two duals' free contacts via the owner. At five sites the triangle on positions $1,3,5$ gives two as in [WholeComponents](../WholeComponents.md). Against $g_0=K+1-f_0$ it tests disjoint direct routes, up to three disjoint legs, and combinations of legs with one direct interval or the two end intervals. A separate test adds interior direct routes to the two end intervals. All end-interval tests use $s\ge14$. A set of $l$ disjoint legs gives $\min(2,(l-1)_+)$ units through the owner.

At $g_0<3$ test the binary order $g_0+1$ as in ShortMenus, and check order $g_0$ on survivors, which forces the four listed source prices. At $g_0=3$ test two certificates of order four.

1. Five free sites admit all ten individual eight-edge pairs and every four-site subset has one disjoint pairing. All even patterns therefore have realizations, sufficient by [Configurations](../parity/Configurations.md). A simultaneous pairing can vary with its subset.
2. Two fixed disjoint eight-edge routes can coexist with any of the three choices of a triangle of routes. The latter routes may overlap one another.

The test works on site coordinates. Chosen contacts can agree across unrelated pairs, while any proposed eight-edge pair has distinct ends by octagon avoidance. In either certificate path interiors stay within the group's sites and owner. Configurations in different groups are thus independent. Each remaining word is verified to have binary order at least three, forcing $f=K-2$. The [receipt](FullDuals.log) specifies a real-star interval, leaves and number of outside triples for each such word. Each leaf has a contact to the owner two positions away within the interval. Any pair $i<j$ has $j-i=6$ or owner positions $a<b$ inside the star interval with
$$
 \max(i,a)<\min(j,b),\qquad |i-a|+|j-b|=4.
$$
These are exactly the length-four and length-eight tests of [RealStars](../review/RealStars.md). The outside triples use no owner contact and remain disjoint from the star. This proves all alternatives.

## 3. Simultaneous gains and the remaining loss

Among the acyclic negative singles use the following disjoint classes.

* $Z_8$ uses the eight-edge alternative in Section 2.
* $Z_*$ uses the star alternative in Section 2, and every word in the star table of [RealStars, Section 2](../review/RealStars.md#2-the-simultaneous-substitution).
* $Z_5$ consists of negative five-site singles of cost zero.
* $Z_D$ consists of the remaining negative singles. They are DAAD, VAAVVAAV, DAXVVAAV, the cost-one words of ShortMenus with $g\le1$, and the four sources of Section 2.

Use the same symbols for cardinalities. Let $R$ contain all other groups, excluding all four classes. For $i\in R$ put
$$
 l_i=\begin{cases}
 X_i-\nu_i=P_i-M_i & \text{single},\\
 X_i-\eta_i+p_i & \text{double}
 \end{cases}
$$
with the double deletion, blocker and designation choices of [ActiveOwners](../review/ActiveOwners.md). For a double with no four-edge owner deletion one may also take $P_i-M_i$. The single formula may be replaced by $\max(0,P_i-M_i)$ to keep all allowances nonnegative. Let $G$ consist of the gains in RealStars (1), with multiplicities, and one per star from Section 2, so $G\ge Z_*$. Let $j$ be the extra deletions used in ActiveOwners. Then
$$
 B\ge 2\varepsilon+Z_8,\qquad
 E_y\ge 2\varepsilon+j+G,\qquad
 E_y\ge 2\varepsilon+j+Z_D-\sum_R l_i,                              \tag{2}
$$
$$
 E_x+E_y\ge 4\varepsilon+j+G+Z_5-\sum_{\rm doubles}\min(p_i,\beta_i). \tag{3}
$$

For the second inequality of (2) the new stars use no foreign owners and may be added to all existing stars. For the third, apply the directed graph deletion of ActiveOwners to $Z_D$. Its only heads are exactly the four types of that note. The four new sources have no incoming requirements. At the original star locations use the choices of ActiveOwners, which may drop X spokes and still keep at least the base count. Keep every new star with its owner present. At $Z_8$ or a retained single in $R$ keep the owner as a terminal and take the full marked packing of weight $M$ using only free terminals and the owner. There is no loss at $Z_8$ since $X=0$. This argument can also be applied at undeleted doubles, with the stated change to $l_i$. In the clean cost-zero doubles omitted from the exceptional set in ActiveOwners no X or blocker is needed in this comparison. For the doubles changed by that proof, use its original choice. At $Z_5$ its marked triple still works. This proves (2), including all sites lost outside the directed graph.

For (3) apply [TwoLayers (4)](../menus/TwoLayers.md#4-adding-the-active-star-gains) to the selected five-site singles only, with the existing and new stars. Their gains use the hypotheses of TwoLayers since the new stars need no X site. Use the double blockers of TwoLayers for (3) if a different choice is made in (2). In particular
$$
 28n-15e\ \ge\ 3E_x+2E_y+2U+2F+B+2\rho+8\varepsilon+2j+
   \sum_R(A_i^+-l_i)-\sum_{\rm doubles}\min(p_i,\beta_i),              \tag{4}
$$
where $A_i^+=\max(A_i,0)$. To see this, bound $Z_8$ and $Z_D$ by (2), and $Z_*+Z_5$ by (3). The remaining negative terms cost at most $\rho$. The inequalities do not prove that the residual sum is nonnegative. In particular, $X-\nu$ can exceed the positive local reserve when many sites have only exterior contacts.

### Reproduction

From this directory, alongside the original review and parity directories, run

~~~sh
python3 -B check_full_duals.py | diff -u FullDuals.log -
~~~

This is a written graph argument with finite checks. No graph-level formal verification of (1)–(4) is claimed.
