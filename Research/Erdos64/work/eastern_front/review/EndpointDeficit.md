# Endpoint losses and regular chains

**Written theorem, 27 December 2026.** If a nonempty graph of minimum degree at least three without a simple dyadic cycle exists, choose one of minimum order $n$ and then minimum size $e$. In the notation of [ZeroChains](ZeroChains.md),
$$
 \boxed{144n-77e\ \ge\ 16\rho+143\varepsilon+x/2+9k'/2,\qquad e/n\le144/77 .}
$$
Choose the auxiliary endpoint assignments maximizing $k'$ as there. This proof sharpens both local estimates of that note. It still uses [EndpointExposure](../incidence/EndpointExposure.md) on groups without zero-layer vertices, including that proof's finite check. No additional enumeration is needed. This result leaves cubic graphs possible.

## 1. Interface

Use the groups, sites, marked packets, legs and projections of [ZeroChains, Sections 1–2](ZeroChains.md#1-inputs-and-exact-accounting), with the same conventions on using a single physical length in each projection. In particular $X$ counts unmarked sites in a group, $d$ counts dual sites up to two, $M$ is the maximum marked packet weight, and $f,g$ are the four- and eight-edge weights. $H=K+u-X-f-g+d$ is the local cost, $C=2-H$ and $D=1+C+2\delta-r$, with $u$ the group's share of $k'$. We suppress group indices until the summation. Write $c=1+w$ for the number of components, $\tau$ for the number meeting the zero layer, $P_1$ for their number of pieces of remainder one and $C_0$ for the number of zeros receiving no original assignment. Thus $L=P_1+2C_0$. Write $I_j$ for the number of internal pieces of remainder $j$. We retain
$$
 N=M-K+X\le C+u .
$$
By ZeroChains equation (3), a marked packing of weight $m$ and $Z$ direct eight-edge routes disjoint from it have
$$
 m-K+X-u+Z\le C. \tag{1}
$$
Subtract one on the right for $d=0$, or for $d=1$ when one of the packets can supply a leg and can also be realized entirely with free terminals.

Here is the local target:
$$
 2a+3X\le26C+14+3d+(34\delta+8)w-20r+20L+11u+6\rho . \tag{2}
$$

## 2. A sharp exposure count

The next argument keeps track of how much is lost when the ends of a piece are reserved. For a piece of order $s=3k+r'$, with $z$ unmarked sites and internal marked packing number $M_P$, put
$$
 n_P=M_P-k+z,\qquad
 \beta_P=3M_P+2-s+2z=3n_P+2-r'-z.
$$
The base packing gives $n_P\ge0$, with $n_P\ge1$ whenever $r'>0$ and $z>0$ by protecting an unmarked site. We also have $\beta_P\ge0$ by [EndpointExposure, equation (4)](../incidence/EndpointExposure.md#2-counting-unused-sites-by-exposing-ends). For paths this follows by repeatedly taking a marked triple with earliest right end, recording that end, and discarding every triple it hits. All intersecting triples contain that end, so at most $M_P$ sites are recorded. Each interval remaining after deleting the recorded sites has no two marked sites at gap two. Each four consecutive sites include at most two marks, so the number of marked sites minus unmarked sites on each such interval is at most two. Adding the deleted sites proves the bound. On a cycle with no eligible triple, translation by two sends marks into unmarked sites. Otherwise remove one eligible triple and apply the path estimate to the rest.

We need two consequences for paths.

* Suppose the piece has remainder zero. Let $b=(z-3n_P)_+\le2$. There is a maximum marked packing leaving at least $b$ **marked ends** unused. Indeed, $s-2z>3M_P$ if $b>0$. Both ends cannot be unmarked, since deleting both would increase $s-2z$ by two. Deleting a marked end cannot lower $M_P$ in this case, since $s-2z-1>3(M_P-1)+2$. If $b=2$, neither end can be unmarked by deletion of just that end. Both marked ends may be deleted simultaneously since $s-2z-2>3(M_P-1)+2$.
* Suppose the mixed piece has positive remainder. Reserve its original assigned end, and also the opposite end on each internal piece of remainder two. Let $l\in\{1,2\}$ count the reserved ends and $e_0$ count the unmarked ones among them. Write $j=M_P-M_{\rm trim}$ for the loss on deleting these ends, where $M_{\rm trim}$ is the marked packing number of the remaining interval, zero if empty. Then
  $$
    \beta_P\ge j+e_0 .
  $$
  Deleting just the unmarked ends does not change the packing number, giving $\beta_P\ge e_0$. Deleting all the reserved ends gives $\beta_P\ge3j-l+2e_0$, which is at least $j+e_0$ for $j\ge1$.

On mixed pieces of remainder zero offer the marked ends just exposed at their links to zeros. Write $\lambda$ for the number offered and $p_0$ for the number of pendant pieces of remainder zero. At most one exposed end per such pendant piece lacks a link. Thus the unmarked count on the mixed pieces of remainder zero is at most $\sum 3n_P+\lambda+p_0$ there. On mixed positive pieces offer just the marked reserved ends. Let $J$ denote the sum of $j+e_0$ on those pieces. With $T=\sum_P n_P$, summing the two estimates and using $\beta_P\ge0$ on clean pieces gives
$$
 X\le3T+\lambda+p_0+P_1-J+2(c-\tau)-r. \tag{3}
$$

Use maximum marked packings on clean pieces, the chosen maximum packings on mixed pieces of remainder zero and the trimmed maximum on the remaining pieces. At each zero receiving $q_0\ge2$ marked offers include their packet of weight $q_0-1$. There were $a+u-C_0$ original assignments and $I_2$ added ends before unmarked reserved ends were removed. Therefore
$$
 T\le N,\qquad T+\lambda+u-C_0+I_2-J\le N .
$$
There are at most $a+2\tau$ pendant pieces in total, of which $a+u-C_0-I_1-I_2$ have positive remainder. This gives $p_0\le2\tau+C_0+I_1+I_2-u$. Substitution in (3), with $I_1\le P_1$, proves
$$
 \boxed{X\le 3N+2c+2P_1+2C_0-2u-r
       \le3C+2c+2P_1+2C_0+u-r.} \tag{4}
$$
If there is one clean component, fully marked and of remainder one, subtract one throughout (4). Its contribution to (3) is zero in place of one.

## 3. Empty zeros

Here we sharpen [ZeroChains, Sections 3–4](ZeroChains.md#3-constructing-simultaneous-packets-and-direct-routes). Suppose $\tau>0$. Use the offers of that argument, independently of Section 2. They comprise the original assignments, the extra ends on internal pieces of remainder two and both ends on internal pieces of remainder zero. They are counted before marks are tested. A zero with no original assignment is empty. Call it active if it receives any of these offers, and write $T_0$ for the number active.

Recall that each internal piece of positive remainder whose assigned zero has just one offer and whose two links meet distinct zeros must have its other link at an empty zero. Otherwise moving the assignment increases $u$. For any empty zero $z$ let $r_z$ count such other links and $t_z$ count all its links to sites. In fact $r_z\le1$. If there were two, their sources would be distinct zeros with single assignments. Moving both assignments to $z$ would increase $u$ by one.

A special case occurs at an active empty zero with $t_z=r_z=1$. The unique piece is internal of remainder two, since the unassigned link of a remainder-one piece gives no offer. The two ends at this piece are both lone offers. Neither zero uses a center packet. Treat this piece at its assigned zero just like a pendant arm in the construction of ZeroChains. If fully marked, keep its first two sites from the assigned zero unused and put the assigned zero into the regular chains. Otherwise take a maximum internal marked packing, with gain at least one by protection. The empty zero stays outside the chains. The arm may touch the opposite empty zero, but this uses no center at either end and requires no path through that opposite zero. No two new arms share a site.

As before, let $\ell=7$ for a single and $\ell=5$ for a double, let $Z$ count whole blocks, and let $n_c$ be the sum of $n_P$ over clean pieces. Write $J_0$ for the count of formerly eligible pendant arms with one or more unmarked sites, called $J$ in ZeroChains, and $W$ for the count of the special cases just described with an unmarked site. In the proof of ZeroChains equation (5) the total before discarding is the number of offers minus the number of zeros receiving any. This latter number is exactly $a-C_0+T_0$. Consequently equation (6) there sharpens to
$$
 Z+I_0+I_2+J_0+n_c+W\le C+T_0 . \tag{5}
$$
Indeed, take the direct paths on the specified blocks simultaneously with the chosen packets. The change in a special case affects only an arm where neither original offer belonged to a packet. If the improvement of (1) applies, subtract one on the right of (5).

In the irregular-zero count of ZeroChains equation (7), an empty zero contributes at most $2\ell-1-(\ell-1)t_z$ by its direct degree $3-t_z$. The earlier bound used $r_z$ in place of $t_z$, so we save $(\ell-1)(t_z-r_z)$. In a fully marked special case we also save $\ell$ since the assigned zero is now regular. In the unmarked special case we have saved $\ell+1$ via $W$ in (5). Thus for **every** active empty zero the total saving is at least $\ell-1$, because $r_z\le1$. More explicitly, the bound before using (5) becomes
$$
 a\le\ell Z+(\ell-1)\tau+(\ell+1)(I_0+I_2)+
       \ell P_1+(2\ell-1)C_0+u+\ell J_0-S
$$
with $S+(\ell+1)W\ge(\ell-1)T_0$. Apply (5) to obtain
$$
 \boxed{a\le(\ell-1)\tau+(\ell+1)(C-n_c)+
       \ell P_1+(2\ell+1)C_0+u.} \tag{6}
$$
If (1) improved by one, subtract $\ell+1$ from (6) too.

We record some direct consequences used in the equality cases. When $u=C_0=\rho=0$ each zero has exactly one assigned positive piece, which must be pendant. In fact an internal piece with distinct links could be reassigned to increase $u$, and a return to the same zero yields positive cycle rank. When also $C=0$, (5) rules out internal pieces of remainder zero, and $N=0$ rules out unmarked sites on positive pieces. Thus each mixed component consists of a path of zeros with one fully marked positive arm each and two other, remainder-zero, pendant pieces. This includes a singleton path. For either of these remaining pieces an unmarked site can occur only at the first position next to the zero. Indeed, if that first site is marked, reserve it and protect any unmarked site in the remaining $3(k-1)+2$ sites. With $z$ unmarked sites we still obtain at least $k-z$ marked triples. Pair the first site with the assigned arm head through the zero to increase $N$, a contradiction. If there were another unmarked site besides an unmarked first site, reserving the first and protecting the other likewise improves the base count. For these arguments the assigned positive arm can always leave its first site unused.

## 4. Singles

For $\tau=1,c=1$, (4) and (6) give
$$
 2a+3X\le25C+18+20P_1+36C_0+5u .
$$
The target (2) follows if $C+3d+4C_0+6u+6\rho\ge4$, or if $d=0$ by the improvement to (6). Hence it remains to check $d=1,C=C_0=u=\rho=0$. Failure of (2) requires equality in the displayed bound. The path of zeros has $a=6+7P_1$ and $X=2+2P_1$. The last paragraph of Section 3 gives $X\le2$, so $P_1=0$. There are six regular zeros and both remaining pendant pieces have their first site unmarked.

The sole dual site lies at a pendant end. Omit the first two sites of each regular arm and the first three of each remaining pendant piece. The packets on the remaining intervals have weight $K-X$. If the dual end is on an arm of order at least five or on a remainder-zero piece of order at least six, one of these packets is a leg with both ends free. Indeed its opposite outer site is marked and cannot meet the owner by square avoidance. The improvement of (1) rules this out. A dual end at depth two on a short arm has a six-edge cubic path to the second site of an arm two zeros away. A dual end at depth three on a short remainder-zero piece has such a path to the second site at the neighboring zero. In both cases the other site is marked and cannot meet the owner. Thus the direct eight-edge route on unused sites contradicts (1). This proves (2) for mixed singles.

## 5. Doubles with a mixed component

Here (4) and (6) give
$$
 2a+3X\le21C+8\tau+12-3r-12n_c+16P_1+28C_0+5u . \tag{7}
$$
The right side in (2) is $26C+22+3d+34\delta-20r+20P_1+40C_0+11u+6\rho$.

For $\tau=2$, $r=0$. The target follows unless $\delta=0,d=1,C=P_1=C_0=u=\rho=0$, using the improvement to (6) for $d=0$. In this case $a\le8$, $X\le4$, with at most four regular zeros in each component since a block of five gives a direct route in (5). Failure of $2a+3X\le25$ requires $X=4$ and $a\ge7$. On a component with four zeros both remaining pendant pieces must have their first site unmarked, by Section 3. As in [ZeroChains, Section 5](ZeroChains.md#the-residual-double), let $s_i,b_i$ be the two omitted arm sites at zero $i$, and $x_1$ the third site on the additional pendant piece at the first zero. Omit its first three sites, at no loss of marked weight relative to $K-X$. The endpoint pairs
$$
 (b_1,b_3),\qquad(b_2,b_4),\qquad(s_3,x_1)
$$
each have a simple six-edge cubic path on unused sites. At least one of the three has free contacts at both ends, because the owner has only two contacts in this component. This contradicts (1).

For $\tau=1$, (7) gives (2) if $r=0$ or $\delta\ge1$, using $r\le2$. Thus assume $\delta=0,r=1$. Both ends of the positive clean path meet the owner and these are its only $L_2$ contacts. If $n_c\ge1$, (7) suffices since $C+d\ge1$. Otherwise the clean path is fully marked, so subtract three in (7) by (4). For $d\le1$ also subtract twelve by (6), starting the clean packing at the dual end when $d=1$. The target follows.

### Both ends dual

It remains to check $d=2$. We have
$$
 2a+3X\le21C+14+16P_1+28C_0+5u,
$$
so (2) holds if $5C+4P_1+12C_0+6u+6\rho\ge6$. Hence $C_0=u=\rho=0$, and $C+P_1\le1$. All positive pieces in the mixed component are pendant.

If $C=1$, then $P_1=0$, $a\le10$ and $X\le5$. Failure of $2a+3X\le34$ requires $a=10$. By (5) and the bound before (6),
$$
 Z+I_0+J_0\le1,\qquad a\le4+5Z+6I_0+5J_0 ,
$$
so $I_0=1$, $J_0=Z=0$. The two zeros at the links of this internal piece are distinct and irregular, with direct degree at most one. Removing them leaves at most two paths of regular zeros, totaling eight zeros. Both paths therefore have length four in vertices. In each path the disjoint endpoint pairs $(b_1,b_3),(b_2,b_4)$ would each need an owner contact to block a direct route. Four contacts in the same component are impossible. Even one direct route suffices here, since adding it to the packing in (5) would force $C\ge2$.

If $P_1=1$ then $C=0$, $a\le9$, $X\le4$. Failure of $2a+3X\le28$ requires $a=9$. The unique remainder-one arm separates two runs of four regular zeros each. The same two pairs in each run again require too many owner contacts.

Finally let $C=P_1=0$. Now $a\le4$, $X\le2$, and we need $2a+3X\le8$. Failure requires $a=4$ with $X>0$, $a=3$ with $X>0$ or $a=2$ with $X=2$. All zeros are regular. The unmarked sites are first sites of the additional pendant pieces by Section 3. Orient the path to put one at the first zero. As above let $x_i$ denote the third site on such a pendant piece at an extreme zero $i$. Omit the first three sites on each piece with an unmarked first site, the first two sites on regular arms, and use the remaining marked packing of weight $K-X$. Consider these pairs:

|Number of zeros|First pair|Second pair|
|---:|---|---|
|4|$b_1,b_3$|$b_2,b_4$|
|3|$b_1,b_3$|$b_2,x_1$|
|2|$b_1,x_2$|$b_2,x_1$|

Each pair has a simple six-edge cubic path on unused sites. If neither gives a direct free-to-free route, the two owner contacts in this component must be on one site of each pair. Those sites are on distinct pendant pieces. They must be in $L_1$, so any such $b_i$ is on an arm of order at least five and any such $x_i$ is on a pendant piece of order at least six. From each owner contact take a triple going two sites farther out its piece. Its final site is marked and cannot meet the owner by square avoidance. These two disjoint legs and the clean leg give $g\ge2$. Separately, the previous packing of weight $K-X$ uses only free terminals because the mixed owner contacts were omitted and both clean ends are dual. Thus $f\ge K-X$, forcing $C\ge2$, a contradiction.

## 6. Clean groups and summation

For $\tau=0$ use [EndpointExposure, equation (2)](../incidence/EndpointExposure.md#1-keeping-the-differences-in-the-counts):
$$
 2(H-1)+(2\delta-4)w+X-d\le4D.
$$
Three times this bound gives (2) unless $w=1,D=0$. In that case $C=0,r=1+2\delta$, so $\delta=0$ or $1$. All positive-remainder pieces are fully marked since $N=0$. In both cases the owner meets both ends of a remainder-one path, and these are its only $L_2$ contacts. For $\delta=0$ this follows from ZeroChains. For $\delta=1,r=3$, both components have positive remainder. Counting the owner's $L_2$ contacts as $j=0,1,2,3,4$ in the charge of WholeComponents gives charge at least two except when $j=2$ and both contacts are on one component. In that case the component cannot have remainder two, which would add the spoke charge. Consequently $d=2$, since the improvement in (1) applies for $d=0$ or for $d=1$ by starting the marked packing at the dual end. At $\delta=0$ the only remaining piece has remainder zero and at most two unmarked sites by the piece bound of Section 2. At $\delta=1$ we have $X=0$. This proves (2).

Rewrite (2) as
$$
 2a+3X-3d+6(H-1)+(6\delta-8)w
 \le20D+20L+11u+6\rho .
$$
Sum over groups and use [ZeroChains, equation (1)](ZeroChains.md#1-inputs-and-exact-accounting) with $2t=a+x+2w-2\rho$ and $x=U+2w+\sum_i(X_i-d_i)$. The result is
$$
\begin{aligned}
 2(144n-77e)&=20\Lambda-6q\\
 &\ge32\rho+34E+23U+26F+26B+x+9k'\\
 &\ge32\rho+286\varepsilon+x+9k' .
\end{aligned}
$$
The cubic case $h=0$ satisfies the theorem directly from $e=3n/2$ and $\rho\le3n/2$.

## Reproduction

The first script exhausts short marked paths to test the endpoint lemmas. The second verifies arithmetic consequences in Lean given graph hypotheses. The proof for all lengths is the argument above.

~~~sh
python3 -B check_endpoints.py | diff -u check_endpoints.txt -
bash check_deficit.sh | diff -u check_deficit.txt -
~~~
