# Random deletions pay for all clean singles

**Written comparison with finite checks.** Work with the unrestricted minimum, assignment, original prices and four classes of [FullDuals](FullDuals.md). For $h>0$ put $R_m$ equal to the set of mixed singles and $R_d$ equal to the set of doubles. With $A_i=1+w_i+2C_i+2k_i+4\delta_i-2r_i$ and the losses $l_i$ defined below,
$$
\begin{aligned}
 28n-15e\ \ge {}&3E_x+2U+2F+B+2\rho+12\varepsilon+4j\\
 &+\sum_{R_m\cup R_d}(A_i-3l_i)
   -\sum_{R_d}\min(p_i,\beta_i).                                \tag{1}
\end{aligned}
$$
Thus **all acyclic clean singles have been paid for**, and the cyclic clean singles need at most one unit per cycle rank. In (1), $p_i,\beta_i$ refer only to the comparison of [TwoLayers](../menus/TwoLayers.md), independent of the random selection. Equation (1) leaves the mixed and double losses to be controlled.

## 1. Selection of owners

Use the $Z_D$ owners of FullDuals. Draw an arc $u\to v$ for each exterior contact from such an owner $u$ to one of the following receiving positions of a **different** such owner $v$. Reflect the positions with the word.

|Word|Positions|
|---|---|
|VAAVVAAV|1,8|
|DAXVVAAV|3,8|
|DAAVVAAV|8|
|DAAVVXAD|6|

Use multiplicities. Each tail has at most two outgoing arcs. Each arc consumes one distinct exterior contact of that tail. No assertion about forests or the absence of cycles in this directed graph is needed.

For any subset $D$ of the $Z_D$ owners, delete those terminals in the all-high four-edge projection, together with the double deletions used in [ActiveOwners](../review/ActiveOwners.md). On every deleted head use the two triples $1,2,3$ and $6,7,8$ choosing free contacts wherever possible. They give two units before losing at most one unit per arc inside $D$. A double cannot supply any of these sites since it has no exterior contacts. Every retained head may use $2,3,4$ and $5,6,7$ with free contacts and its own owner, irrespective of the selected subset. At the other deleted members of $Z_D$, the source choices in FullDuals preserve $K$ using free terminals only. At the other retained members use the marked packing of $K$. This is automatic when there is no X, and on DAXVD one uses $2,3,4$. Each choice uses private interiors and a deleted owner can occur internally only in its own group.

Keep all owners at $Z_*,Z_5,Z_8$. At $Z_*$ the real stars retain at least the original $K$ even with every X spoke discarded. At $Z_5$ a triple on marked ends exists, and at $Z_8$ there are no X sites. At every other group use any valid choices on the remaining terminals. The baseline weight on a double is $K+u+\delta_y+j_i-2b_i$, where $b_i$ indicates that the owner was deleted here and $j_i$ is the local extra saving. The baseline at all singles is $K+u$. If any further own terminal changes are used, count their two-unit costs or savings and include exterior effects in the losses. Write $l_i$ for an upper bound for the expected loss at group $i$. Keep the free terminals.

For a random $D$ write $e(D)$ for the number of arcs with both ends in $D$. We require

1. $\mathbb E[2|D|-e(D)]\ge Z_D/3$.
2. At each clean single outside the four classes fix one foreign contact per X site. The probability of deleting its supplying owner is at most $3/16$, and at most $1/6$ if the owner supplies two such chosen sites of that group. For a positive remainder require mutual independence of the deletion indicators for **different** suppliers in this group. Suppliers that are never deleted count as constants.

For example, delete the $Z_D$ owners independently with probabilities $1/6,3/16,17/80$ according as their outdegrees are $0,1,2$. A tail with outdegree $a$ contributes at least its probability times $2-17a/80$, at least $1/3$ in all three cases. A contact at a clean single outside the four classes consumes an exterior slot unavailable for an arc, so the second condition follows as well. In this example the same marginal bounds hold at all groups outside the four classes.

Apply the projection bound with the double deletions and the $j$ savings of ActiveOwners. Every omitted $Z_D$ terminal saves two. The preceding choices therefore give
$$
 Z_D\le 3(E_y-2\varepsilon-j)+3\sum_R l_i ,                          \tag{2}
$$
where $R$ consists of the groups outside the four classes. The estimate holds when the terminal set can be empty since $\varepsilon$ is the indicator of a nonempty free set.

## 2. A clean single outside the four classes

Write $C,k,r,X,d,\nu,A,l$ locally. Here $k=0$ and $A=1+2C-2r$. We claim
$$
                    3l\le A+\rho_i.                              \tag{3}
$$
No deleted owner is needed as a terminal at the marked sites. Keep the subject owner. Each X site has one chosen foreign contact, and we may disregard any other. If $L$ chosen sites disappear, use $K$ disjoint triples and discard those hit at an end, losing at most $L$ units. When $r>0$, one prescribed site can be kept from being a triple end. For a cycle omit it by rotation. On a path of order $3K+1$ leave it out if it is one modulo three, otherwise omit the first or the last site to put it in a middle position. At $3K+2$ omit the last site first. Apply this after learning the deletions. Thus loss is at most $(L-1)_+$ when $r>0$.

In particular $l\le3X/16$. With $r>0$ a stronger bound is
$$
 l\le H(X)=3X/16-1+(13/16)^{\lceil X/2\rceil}.                      \tag{4}
$$
Indeed the loss bound is nondecreasing in each deletion. Raise all probabilities at this one group to $3/16$ independently by supplier. Each supplier has at most two exterior contacts, so there are at least $\lceil X/2\rceil$ trials. Use $\mathbb E[(L-1)_+]=\mathbb E L-\Pr(L>0)$ after the increase.

We use $X\le 3\nu+2-r$, $0\le\nu\le C$, and $\nu\le C-1$ at $d=0$ from [Blend](../parity/Blend.md). Equality $X=3\nu+2-r$ on a path forces $X$ even. Here is a proof for arbitrary $\nu$. Take a maximum packing of $M$ triples with marked ends by repeatedly choosing the earliest finishing triple and using its final site as a hit. Every eligible triple intersects the hit set since each discarded interval contains the current hit. At each nonhit site the number of nonhit marked neighbors is at most one. At hits this number is at most two, and each hit mark has degree at most two. Thus with $s=3K+r$,
$$
              2(s-X)-2\le\sum_{v\ \mathrm{marked}}\deg(v)
                         \le s+3M.
$$
The displayed equality condition makes these bounds equal since $M=K-X+\nu$. Both ends are then marked, all hits marked with two nonhit marked neighbors, and each nonhit has exactly one nonhit marked neighbor. An X therefore has no hit neighbor and exactly one X neighbor. The X sites come in adjacent pairs.

For a cycle, $d=0$. The only possible negative case is $r=2,C=1$, with $X=0$ by exposure and $A=-1$. Its loss is zero, paid in (3) by its cycle rank. All other cases have $C\ge r$. For a path the inequality $C\ge r$ follows from exclusion of the four classes. Here are the arithmetic details for both.

* At $r=0,C\ge1$, the estimate $9(3C+2)/16\le1+2C$ suffices. At $C=0$ only $X=2$ requires another argument.
* At $r=1,C=1$, $H(3)<1/3$, leaving $X=4$. For $C=2$, $H(7)<1$. Each increase of $C$ raises $H(3C+1)$ by at most $9/16$, less than the increase $2/3$ of $A/3$.
* At $r=2,C=2$, $H(3)<1/3$, leaving $4\le X\le6$. At $C=3$, the parity result on a path and the improved bound on a cycle give $X\le8$, and $H(8)<1$. At $C=4$, $H(12)<5/3$. The same increment argument now suffices.

The function $H$ is nondecreasing since each new power of $13/16$ reduces the last term by at most $3/16$. All remaining cases have $d\ge1$ and $\nu=C=r$, by exposure and the improvement at $d=0$. Thus they are paths. We handle them in Section 3.

## 3. The finite check

Use the original free four- and eight-edge weights of FullDuals. In these cases
$$
 M=K-X+r,\qquad f+g=M+d-2,\qquad 0\le g\le d.
$$
By [ZeroLayer](../ZeroLayer.md) any family of disjoint seven-site intervals with marked ends has size at most $g+2$, by promoting the owner. Of the $s-6$ starts at most $2X$ are disallowed by their ends when $s\ge6$. Greedily taking the earliest allowed start each time discards at most seven starts per interval including itself. Hence $s\le 6+2X+7(d+2)\le46$.

The [mask checker](check_random_masks.cpp) enumerates $s=3K+r$ in this range and the following $(r,X)$ pairs for $d=1,2$:
$$
               (0,2), (1,4), (2,4), (2,5), (2,6).
$$
Here $K=0$ is impossible since $M\ge0$. Orient from a dual. With two duals the right end is forced as well, and only the lexicographically first word up to reflection is kept. With one dual the right end can be A, V or X. At least two owner contacts are necessary. The checker chooses the X sites, pruning when a prefix already exceeds $M$ or $d+2$ on the two interval packings above. It tests $M$ exactly using the earliest finishing triple rule. It then enumerates owner contacts avoiding distances $2,6,14,30$, each a forbidden cycle with the owner. Other marked sites have free contacts. The four-edge lower bound $f_0$ is the maximum of $M-2$ and the number of disjoint triples with free ends. At two duals also test one plus the number of disjoint triples with free ends avoiding both duals, using the route through the owner.

Against $g_0=M+d-2-f_0$ test disjoint direct seven-site intervals on free ends and disjoint three-site legs with a free end and an owner end. Also test one or two direct intervals together with disjoint legs avoiding these intervals. The leg contribution is $\min(2,(b-1)_+)$ for $b$ chosen legs. A prefix with fixed free contacts and known owner contacts can also be pruned if these lower bounds exceed $d$. Every test uses the simple label choices of FullDuals. The C++ search uses unsigned 64-bit masks, with $s\le46$. At every nonempty interval start the shift in the greedy packing is at most $s$.

For each surviving word [the probability checker](check_random_loss.py) lists every partition of the X positions by their chosen suppliers into singletons and pairs, with two exclusions. In a pair $i<j$, a direct segment of forbidden length $2+j-i$ rules out a common supplier. So does a length $4+|i-a|+|j-b|$ through two owner contacts $a<b$ with $\max(i,a)<\min(j,b)$. These use two disjoint intervals in the second case. Every supplier is distinct from the subject owner. Other coincidences are allowed regardless of whether they can occur physically.

For each partition take independent probabilities $3/16$ on singletons and $1/6$ on pairs. For the exact expected loss take $K$ minus the number of disjoint triples available on surviving outer contacts in each outcome. It is enough to test these upper probabilities by monotonicity. At $r=0$ every candidate is instead excluded by a binary certificate, so this argument imposes no independence condition there. Whenever the maximum expectation exceeds $1/3$, certify a free eight-edge binary configuration of order $g_0+1\le3$, using the checker of [ShortMenus](../review/check_short_singles.py). Its existence contradicts $g\le g_0$ under the original binary convention. The [receipt](RandomLoss.log) accounts for all 2,874 candidates. The survivors satisfy (3), since $A=1$ in every case here.

## 4. Summation

Use [FullDuals (1)](FullDuals.md#1-the-direct-deficit-identity) and its estimates for $Z_8$ and $Z_*+Z_5$, and subtract the bound (2) for $Z_D$. This leaves
$$
 3E_x+2U+2F+B+3\rho+12\varepsilon+4j+
 \sum_R(A_i-3l_i)-\sum_{R_d}\min(p_i,\beta_i)
$$
as a lower bound. Apply (3) to obtain (1).

For a mixed single the basic choice gives $l_i\le3X_i/16$ under the independent sampling scheme. Exposure gives $X_i\le3C_i+2+k_i$. Since $A_i=1+2C_i+2k_i$, only $C_i=k_i=0,X_i=2$ can escape $3l_i\le A_i$. At a double use the choices of ActiveOwners. Each possible lost incidence at an unprotected X or a blocker can be charged to a selected supplier and has probability at most $3/16$. These elementary bounds can be replaced by any stronger estimates compatible with Section 1.

### Reproduction

From the directory of this note, with Python 3.10 or later and a C++20 compiler, run

~~~sh
set -o pipefail
g++ -std=c++20 -O3 -Wall -Wextra -pedantic check_random_masks.cpp -o /tmp/random_masks
/tmp/random_masks | python3 -B check_random_loss.py | diff -u RandomLoss.log -
~~~

The graph argument is a written proof and the finite tests are executable checks. No graph-level formalization is claimed.
