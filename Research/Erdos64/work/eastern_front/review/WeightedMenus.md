# Reweighting the local prices after the new menu tests

**Written theorem with finite certificates, 27 December 2026.** For the hypothetical unrestricted counterexample minimizing first its order $n$ then its edge count $e$, one has
$$
 \boxed{2(1448n-775e)\ge210\rho+258j+1672\varepsilon+101L+231D_*,
             \qquad 775e+105\le1448n .}                              \tag{1}
$$
Use the assignment and notation of [ShortDeficits](../incidence/ShortDeficits.md). The count $L$ is the number of cost-one acyclic clean singles with $g=2$ in [ShortMenus](ShortMenus.md). The count $D_*$ is defined in Section 1 below. The new coefficient is $1448/775=1.86838709\ldots$, improving $71/38$ by $1/29450$. The cubic case remains open.

The numerical change uses the four-edge capacity gained from virtual centers on five types of paths. A second test changes the price of an exceptional pair of components even when the two assigned paths cannot themselves be protected. The simultaneous forest in ShortMenus is independent of this estimate.

## 1. An exceptional clean double

Consider an acyclic double with
$$
          T=1,\ \delta=0,\ r=1,\ k=0,\ a=0,\ X=1,\ d=2 .
$$
Then $C=0$ by definition. As in [Clean, Section 2](../parity/Clean.md#2-remainders) the two $L_2$ contacts of the owner lie on the path $P$ of remainder one and are dual. Indeed the double charge being zero forces two such contacts, both in the positive-remainder component. The other path $Q$ has zero remainder and two interior contacts to the owner. The single X cannot lie on $P$ because protection there would give $M=K$, contradicting $\nu=M-K+X\le C$. Likewise X is an outer site in the consecutive tiling of $Q$.

If X is an endpoint, designate it by taking $\eta_i=1$ in [ShortDeficits, Section 1](../incidence/ShortDeficits.md#1-protect-an-additional-site). It is an $L_2$ site and no exterior $L_1$ contact can be there. This change simply removes a site from the count of available ineligible contacts. There is no new request and both transfer estimates remain valid. If X is interior, count this group in $D_*$. We claim
$$
                            B\ge2\varepsilon+D_* .                  \tag{2}
$$

Indeed $f+g=K-1$ and $g\le2$ since $M=K-1$ and $f\ge M-2$. Thus $|P|\le20$ by three disjoint direct routes otherwise. Also $|P|=7$ would give an octagon with its owner. There are at most three disjoint marked seven-site intervals on $Q$, as four would give at least two direct intervals and the rest direct routes or legs. Thus $|Q|\le34$ by the two marked runs.

[check_short_double.py](check_short_double.py) checks all the resulting orders and masks. It chooses two internal V sites on $Q$ avoiding owner gaps $2,6,14,30$, and one internal X at a triple end. Use the free-end triple lower bound for $f$ separately on both paths. Use the direct intervals for $g$, and use the disjoint legs in $Q$ together with one leg of $P$. The latter gives one unit when $Q$ contributes one leg, and two units with at least two legs. Combine this test with a disjoint direct interval in $Q$, or with the direct intervals in $P$ when there are three further sites available at an end.

The [receipt](check_short_double.txt) leaves six cases up to reflection, all with $g\le1$. Each admits a triangle of eight-edge choices by the simple-path enumeration printed there. Contacts along a triangle are distinct since equality would close an octagon. The three alternatives give weight two at length eight on the free terminals. Different groups have private interiors including their own owners, so these choices can be made simultaneously with every other original eight-edge choice on the remaining groups. This gives (2) even if the earlier definition of $g$ did not include all such triangles.

## 2. Local and global estimates

The $6\Lambda$ account in [SevenGamma, Section 5](../incidence/SevenGamma.md#5-combining-the-accounts) has local summand
$$
                  Q_i=-a-2X+2d+2w+10C+8\delta+6-6r+6k .
$$
Multiply this account by seven. Add locally
$$
                   R_i=2(C-a-\delta)+d-X-2w .
$$
By [Blend (2)](../parity/Blend.md#1-conventions), $\sum R_i=x+2E-U-2F-2B-4\rho$. Compensating in the global terms gives
$$
       42\Lambda=102\rho+54E+57U+72F+72B+6x+\sum(7Q_i+R_i).          \tag{3}
$$
The new weights of $S,J,Z$ are respectively $30,12,24$, using the table of [Transfer](../parity/Transfer.md#2-the-groups-at-equality). In particular DAAD has $d-X=2$ and the other singles here have $C=1$, giving the same weight on both.

Use [ShortDeficits (2)](../incidence/ShortDeficits.md#1-protect-an-additional-site) with the harmless endpoint designation above. Bound $12J+24Z$ by $24(E+B+\sum_{\mathcal R}\beta)$, and $30S$ by five times the estimate for $6S$. Use $x=E_x+\sum_{\mathcal R}\delta_x$. The local price on exceptional groups becomes
$$
 \begin{aligned}
 Z_i'&=7Q_i+R_i+6\delta_x+24\beta+30p_i+15(\theta+X)\\
     &=7Y_i+2C-2a-2\delta+d-2w+2p_i+\theta-4\beta-\delta_x .
 \end{aligned}
$$
Here $Y_i$ is exactly ShortDeficits (5), with the updated designation. We have
$$
          Z_i'\le41T_i+180\rho_i+42j_i+5\lambda_i+D_{*,i},            \tag{4}
$$
where $\lambda_i,D_{*,i}$ are the indicators for $L,D_*$.

* At zero cost use the same bounds as in ShortDeficits. With positive rank the price is at most 180, and on the remaining $j$ groups it is at most 42.
* At an acyclic clean single of positive cost, use [ShortMenus (4)](ShortMenus.md#3-the-remaining-clean-prices). At cost one, $C=1,\ \theta\le0$ and $Y_i\le2$ if $\lambda_i=0$. Otherwise $Y_i\le6$. At $T\ge2$ use $2C\le T+2,\ d\le2,\ \theta\le4$ and $Y_i\le5T$. For a clean single of positive rank the original $Y_i\le6T$ is used only at the small costs. More directly, the same numerical bound $Y_i\le5T+\lambda_i$ needed here can fail only at $T\le4$ by the proof of [ShortMenus](check_short_bounds.sh), where the positive-rank allowance suffices. For $T\ge5$ the hypotheses specific to costs one and two are vacant, and the six-hole hypothesis at $r=C=2$ is vacant since it implies $T=2+d\le4$.
* At mixed singles use the exact hypotheses of the [ShortDeficits arithmetic](../incidence/ShortDeficits.lean) with $A>X$ since the component contains a zero. At doubles use its hypotheses with $\eta_i+D_{*,i}\ge1$ in the case of Section 1. The [numerical proof](check_weighted_menus.sh) adapts the same splits on $T$, the charge, and the rank, with an extra separation of $C=0,1$ at the uncharged double.

Substitution gives
$$
 42\Lambda\le282\rho+174E_x+378E_y-258j+57U+222F+96B+41\sum T+5L+D_* .
$$
Subtract from $82\Gamma$, using [ShortDeficits](../incidence/ShortDeficits.md) for the identity for $2\Gamma$. The residual coefficients of $E_x,E_y,U,F,B$ are $236,32,230,106,232$. Each quantity is at least $2\varepsilon$, and [ShortMenus (1)](ShortMenus.md) and (2) above add at least $L,D_*$ to the last two lower bounds. This proves (1). If there is a high vertex but no free one then $\rho\ge1$ as in ShortDeficits. Without high vertices $e=3n/2$ and $\rho\le3n/2$ suffice directly, with all group counts set to zero.

## Reproduction

Use the prior checks in ShortMenus and ShortDeficits, then from this directory run

~~~sh
python3 -B check_short_double.py | diff -u check_short_double.txt -
bash check_weighted_menus.sh | diff -u check_weighted_menus.txt -
~~~

The [Lean receipt](check_weighted_menus.txt) concerns seven arithmetic implications with the stated graph and finite-search inputs. The proof of the stronger density bound is written mathematics with the specified computational checks.
