# Coordinated owner deletions give the 28/15 bound

**Written theorem with finite certificates, 28 December 2026 UTC.** Suppose a nonempty finite simple graph of minimum degree at least three with no simple cycle of power-of-two length exists. Choose one minimizing order $n$, then edge count $e$. Then
$$
                     \boxed{15e\le 28n .}
$$
More precisely, for nonempty high set and the assignment and prices of [FullDuals](FullDuals.md),
$$
            28n-15e\ge 3E_x+2U+2F+B+12\varepsilon+\rho+2j.           \tag{1}
$$
Here $\rho$ is the cycle rank of the cubic subgraph. These bounds still permit cubic graphs. They do not prove the unrestricted conjecture.

The main issue is to gain a third of a unit per selected class member in expectation while pricing each lost contact on a mixed single or double at most a sixth. A conditional choice along supplier arcs does this while preserving independence on the clean paths that need it. A second choice allows a double owner to absorb a loss even on a path of order divisible by three.

## 1. Inputs

If there are no high vertices then $e=3n/2$. Otherwise use [Blend, Section 1](../parity/Blend.md#1-conventions), [FullDuals](FullDuals.md) and [RandomLoss](RandomLoss.md). The original prices stay fixed.

* The high vertices have degree at least four, and all others are cubic. A group is one or two cubic components assigned to a common high owner. Each owner has at most two contacts outside its group. A double has exactly two contacts per component and none outside. High vertices without groups are free. A zero has no high neighbor. A site has one or two, in layers $L_1,L_2$. A clean component has no zeros. A piece is a connected component on sites.
* Locally $X$ counts sites meeting neither the owner nor a free terminal. The other sites are marked. The number meeting both kinds, capped at two, is $d$. The base four-edge weight is $P=K+u$, using triples on pieces and extra weight at zeros. Let $M$ denote the maximum marked packet weight. Write $\nu=M-P+X$. Clean component remainders modulo three sum to $r$. Write $k=u+L$ for the mixed-component cost of Blend.
* For $w$ the double indicator put $A=1+w+2C+2k+4\delta-2r$ with the local cost $C$ and double charge $\delta=\delta_x+\delta_y$ of Blend. We use $0\le\nu\le C$, strengthened to $\nu<C$ at $d=0$, and
$$
             X\le 3\nu+2+2w-r+k .                                \tag{2}
$$
See [ForestChains, Sections 1–2](../projection/ForestChains.md#2-an-unmarked-site-bound-from-zero-vertex-deletions). The estimate with $\nu$ also holds component by component, with constant two per component. The component values of $\nu$ are nonnegative by restricting the base packets to marked sites.
* In the four-edge projection keep all free vertices. Measure loss at a double against the net baseline $P+\delta_y+j_i$, adding two to actual weight if its owner is removed. Here $j_i$ indicates an extra deletion in [Transfer](../parity/Transfer.md#2-the-groups-at-equality), $\sum j_i=j$. The term $m_i=\min(p_i,\beta_i)$ is the independent charge in [TwoLayers](../menus/TwoLayers.md#2-keeping-the-double-owner-savings), zero at singles. The two tests may use different choices.

Let $l_i$ bound the expected four-edge loss. Given the two sampling hypotheses of RandomLoss, its equation (1) reduces (1) here to proving, at the mixed singles and all doubles,
$$
                       3l_i+m_i\le A_i+\rho_i+2j_i.                 \tag{3}
$$
Indeed at most $\rho$ of the $2\rho$ remaining in that equation and at most $2j$ of the $4j$ are then spent.

## 2. Selection with one-sixth marginals

Use the directed graph on $Z_D$ in [RandomLoss, Section 1](RandomLoss.md#1-selection-of-owners). Each arc accounts for a distinct exterior contact at its tail. Call a vertex special if it has one outgoing arc and a contact to a mixed single or a double. It has **no** contact to a clean single outside the four negative classes.

Select ordinary vertices independently with probabilities $1/6,3/16,17/80$ for outdegrees $0,1,2$ respectively. Process the special vertices in any order. For the current vertex let $q$ be the probability that no previously processed neighbor in either direction is selected, counting ordinary vertices as already processed. There are at most three such neighbors, since each head has at most two receiving sites. By induction and the union bound $q\ge1-3(17/80)>1/6$. Select this vertex only on that event and then with fresh probability $1/(6q)$. Its marginal is exactly $1/6$.

Let $D$ be the selected set. Each special tail contributes $2/6$ to the expectation of $2|D|-e(D)$ since no arc incident to it can have both ends selected. Each ordinary vertex of outdegree $b$ contributes at least its marginal times $2-17b/80$, at least $1/3$ in all three cases. Indeed any arc between ordinary vertices has distinct endpoints with independent selections.

The suppliers at a clean single outside the four classes are ordinary or never selected, so they have precisely the independence and upper bounds required in RandomLoss. A contact into a mixed single or double, if supplied by a selectable owner, has tail of outdegree zero or a special tail. Thus its probability of removal is at most $1/6$. This applies to blockers as well as X sites. No independence on these groups is needed.

## 3. Initial allowances

At each X fix one of its foreign contacts. At a mixed single each lost chosen contact costs at most one unit of a restricted ordinary label. Thus $3l_i\le X/2\le(3C+2+k)/2\le A_i$, proving (3).

At a double put $b=|N(v)\cap L_2|$ for its owner $v$, $\beta=(b-2)_+$, and $\delta_x=(2-b)_+$. The charge at length four is
$$
          \delta_y=(b+\alpha-2)_++\sigma,
$$
where $\alpha$ counts positive-remainder clean components with an $L_1$ owner contact, and $\sigma$ indicates $b=2$ with both contacts on a single clean path of remainder two. We have $\delta\le2$ and $r\le\min(4,1+2\delta)$. Let $p$ count the used $L_2$ sites on the four-edge baseline meeting the deleted double owner and a nonfree other high. Use the same initial choices in the two tests, so $m=\min(p,\beta)$. The baseline choices of [SupplierShift, Section 3](../projection/SupplierShift.md#3-which-contacts-can-obstruct-a-deletion) and [SevenGamma, Section 3](../incidence/SevenGamma.md#3-protecting-outer-sites-on-a-double) give
$$
\begin{gathered}
 p\le b\le 2+\delta,\qquad \delta=0\ \Longrightarrow\ p=0,\\
 r\ge2\ \Longrightarrow\ p\le2,\qquad
 r=4,\ \beta>0\ \Longrightarrow\ p=0 .
\end{gathered}
$$
Only used sites need be counted. In particular additional deletions $j_i=1$ have only dual owner contacts in $L_2$. A fixed choice of foreign terminal at each blocker and X suffices for
$$
       3l_i+m_i\le (X+p)/2+\min(p,\beta).
$$
A loss of one per lost incidence also covers the extra spoke when present. The following upper bound for twice the excess over $A$ follows from (2).
$$
     X+p+2\min(p,\beta)-2A
           \le 3r-C-3k-8\delta+p+2\min(p,\beta).                  \tag{4}
$$
At $\delta=2$ the right side is nonpositive. For $r\le3$ use $p+2\min(p,\beta)\le8$, improved to 6 if $r\ge2$. At $r=4$ that expression is at most two. At $\delta=1,r\le1$ use $p+2\min(p,\beta)\le5$. At $\delta=0$ only $r=1,k=0,C\le2$ can fail. For positive rank in this last case $T=8C+d-a-X\ge0$ at $r=1,k=0,\delta=0$, with $a$ the number of zeros. Thus $C=0$ gives $X\le2$, and $C\ge1$ gives an excess at most two in (4). One unit of $\rho_i$ suffices. The same reasoning covers $j_i=1$.

## 4. Charge one

Suppose $\delta=1,r=2$. With $b\le2$ use $p\le2,\beta=0$ in (4). Otherwise $b=3$ and $\alpha=0$. Thus there is just one positive clean component, a path of remainder two with both ends meeting the owner. Omit both ends in its triple packing. At most one blocker remains, in the other component. This gives $p\le1$ for the original test, hence $m\le1$. In the random test add a link through the two omitted sites and the deleted owner, whenever the two other high contacts survive. The link is a simple four-edge path since equality of its contacts would give a square. Its interiors are unused. It succeeds with probability at least $1-2/6$ by Section 2. Thus subtract at least four from the right of (4) when bounding $2(3l_i+m_i-A_i)$. Before subtraction it was at most one.

Suppose $\delta=1,r=3$. Both components are clean with remainders one and two. Necessarily $b=2$ with both contacts on the first path. Indeed $b=0$ costs two, at $b=1,3$ at least $2,1$ components respectively count toward $\alpha$, and $b=4$ costs two. Splitting two contacts gives $\alpha=2$, and putting both on the second path gives $\alpha=\sigma=1$.

If $d\ge1$, omit the possibly nondual end of the first path and retain a dual end. On the second component protect one of the two owner contacts from being an outer site, which is possible at positive remainder. Removing the owner costs at most one incidence, gaining the required $\delta_y=1$, with no blocker. This settles $C\ge1$ by (4). For $C=0$, both positive components have $\nu=0$ and thus $X=0$, since one X could always be protected. If $d=0$, then $C\ge1$ and (2) improves by three, enough even with $p=2$ in (4).

## 5. Uncharged doubles

It remains to treat acyclic doubles with $\delta=0,r=1,k=0,j_i=0,C\le2$. There is a clean path $R$ of remainder one whose two ends meet the owner, since $b=2,\alpha=0$. The other component $Q$ has two $L_1$ owner contacts. It is either a path of remainder zero or mixed. We require $3l_i\le2C$. It suffices to set aside $X-4C$ designated X sites if positive, with the following guarantee. Whatever happens to those sites, the net weight is at least $P$ less one per remaining X whose chosen contact disappears. Any change of double terminal affects only this group since the owner has no exterior contacts.

**One site on the second component.** When $d\ge1$, one X on $Q$, if present, can always be set aside. On $R$ skip the possibly nondual end, keeping its full count regardless of an owner deletion, subject to losses at other X sites.

For a path $Q$ of order $3s$ the following packing fact is useful. Two prescribed distinct sites can both be kept from being ends of $s-1$ disjoint triples unless they are the pair $3i,3i+1$. A site in position two modulo three needs no change to the original tiling, and two sites on one triple cost just one triple. Otherwise use the two-hole argument of [Clean, Section 3](../parity/Clean.md#charge-zero). For the earlier site omit it at residue one and make it a middle at residue zero. For the later site omit it at residue zero and make it a middle at residue one. The prescribed blocks are disjoint except for the stated pair. Filling the other intervals greedily gives $s-1$ triples. Given an X, at most one of the two owner contacts can be its exceptional partner. Use the other one. Now remove the double owner, losing at most one further triple at its remaining contact. The two units saved on removal cover both losses.

For mixed $Q$, at $k=0$ each zero has exactly one assigned end, from a remainder-two pendant. An internal remainder-two piece would have two different zeros by acyclicity and moving its assignment would increase $u$. All other pieces have remainder zero. There are two additional pendant pieces by the leaf count. As in [ShortDeficits, Section 1](../incidence/ShortDeficits.md#1-protect-an-additional-site), any site except possibly the first on either additional pendant can be protected with no loss, keeping the double owner. On a remainder-two arm use positive remainder. On a remainder-zero piece reserve its first site at a zero and make a triple with that zero and its assigned arm head. The remainder-two suffix protects the requested site, and the extra triple restores the original weight. For an internal piece choose which end to reserve.

Thus if protection is needed and all X sites on $Q$ are exceptional first sites, choose one such pendant and omit its first site. This loses one triple. We need to protect one owner contact while losing at most one further triple when removing the owner. If an owner contact lies on this pendant protect it in the suffix. Otherwise at most one of the two contacts is the other exceptional first site, so protect the other by the construction just given on the unaffected pieces. The omitted pendant was not an assigned arm. This again proves the guarantee.

**Using the guarantee.** If $C=0$, then $d\ge1$ and $X\le d-a\le2$ by $T\ge0$. At $X=2$ the double would be acyclic, clean and tight, hence counted by $j$ by [Clean](../parity/Clean.md#3-double-groups). At $X=1$ the X must be on $Q$ since $\nu_R=0$. Apply the one-site guarantee.

For $C=1,2$ the case $d=0$ already follows by strengthening (2) by three. At $d\ge1$ we have $X\le 3C+3$. Whenever one designation suffices, protect any X on $R$ by positive remainder with the owner kept, or use the guarantee on $Q$.

Two designations are needed only at $C=1,X=6$. Equality holds in both component bounds of (2), with $\nu_R+\nu_Q=1$. We cannot have $\nu_R=0$, since $X_R=0$ would then follow by protection, contradicting equality $X_R=1$. Thus
$$
                    \nu_R=1,\quad X_R=4,\quad \nu_Q=0,\quad X_Q=2 .
$$
Orient $R$ starting at a dual. At equality in the path exposure count of [RandomLoss, Section 2](RandomLoss.md#2-a-clean-single-outside-the-four-classes), each hit has two marked nonhit neighbors. Every other vertex has exactly one marked nonhit neighbor. Both ends are marked. In the final marked run after the last X, the first and last sites cannot be hits. Consecutive nonhit marks occur in pairs, since each has exactly one such neighbor. These pairs are separated by individual hits. Hence the final run has order two modulo three. The last X has index two modulo three, so skipping the last endpoint of $R$ puts this X in a middle position and leaves the initial dual available. This is precisely the packing compatible with the guarantee on $Q$. We may designate this last X and one X on $Q$ together.

All changes use private packet interiors and at most the owner of their own double internally. In every outcome the surviving labels belong to a single valid four-edge comparison. This finishes (3) and hence (1).

## Scope of the checks

The [arithmetic replay](check_density.py) checks the sampling bounds, case splits and path packings for small orders. The arguments for arbitrary orders above are written proofs. The two finite searches in [FullDuals](FullDuals.md#reproduction) and [RandomLoss](RandomLoss.md#reproduction) and their cited earlier results are dependencies. There is no graph-level Lean proof of the new theorem.
