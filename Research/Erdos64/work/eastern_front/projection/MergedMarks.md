# A linear bound after witness merging

**Written theorem with finite local checks, 27 December 2026.** Take an unrestricted minimum, first by order $n$ then by size $e$. Write $h>0$ for the number of high vertices, $p$ for the number of components of the cubic subgraph, $\rho$ for its cycle rank, $x=2h-|L_2|$, and $q=2n-e$. Put $f=h-p$. If $f\ge1$, then
$$
                \boxed{13n-7e=7q-n\ge x-5f+3\rho+16.}               \tag{1}
$$
In particular a violation of $e\le28n/15$ requires
$$
                  \boxed{9f>h+2x+7\rho+44.}                       \tag{2}
$$
This last condition holds without a sign assumption on $f$, using [WitnessMerging](../incidence/WitnessMerging.md) when $f\le0$. Since $2f=a+x-2\rho$ for $a=|L_0|$, (2) says $9a+5x>2h+32\rho+88$. It eliminates a linear range of near-saturation of the two-edge projection when there are few zeros. Neither the cubic case nor larger $f$ is excluded.

The proof uses the merged blocks of WitnessMerging. A block may contain arbitrarily many cubic components. The important local test concerns the *same* free contact admitting owner paths of lengths four and five. A three-edge owner path then turns two compatible occurrences into a triangle of eight-edge choices. This is a use of different prices before applying the uniform projection.

## 1. Marks and owner paths

Use [WitnessMerging, Section 1](../incidence/WitnessMerging.md#1-the-merging-rule). At $f\ge1$ there are $z$ final blocks, $r=p-z$ set-aside vertices of degree four, one distinct owner per block with at most two exterior contacts, and $f$ free high vertices. This is the **final** assignment, irrespective of the original ownership. All interiors in a block below lie in its cubic components and possibly its own owner. Thus they avoid the free vertices and are disjoint between blocks.

Work within one block, suppressing its index. Let $s$ be its cubic order, $b$ its number of $L_2$ vertices, $A$ its number of contacts to the owner or to free high vertices. A marked vertex has at least one such contact. Write $m$ for the number of vertices having two free contacts and $d$ for the number having a free contact and an owner contact. Here $d$ is **uncapped**. At each marked vertex of free type choose one free contact, using that choice in the arm argument. The two-edge projection still uses both contacts at a site with two free contacts. The owner-only type has an owner contact but no free contact.

Let $\lambda(y)$ count marked cubic neighbors of a cubic vertex $y$. Put
$$
      P=\sum_y (\lambda(y)-1)_+,\qquad Z=|\{y:\lambda(y)=0\}|.
$$
Every marked vertex outside $L_2$ has two cubic neighbors. Each marked $L_2$ vertex has one. Thus
$$
                   2A\le s+b+2m+2d+P-Z.                            \tag{3}
$$
Indeed $\sum\lambda=s+P-Z$ counts the marked sites twice less the number of marked $L_2$ sites, and $A$ adds $m+d$ to the number of marked sites.

We will define nonnegative integral projection weights $I,B,H$ at lengths two, four and eight. For each scale separately they obey
$$
                     \sum I,\ \sum B,\ \sum H\ \le 2f-2 .         \tag{4}
$$
We use the binary endpoint configurations of [Configurations](../parity/Configurations.md). A pair of terminals admitting a path contributes one, and three distinct terminals with all pair choices contribute two. Different such labels in a realization have disjoint interiors. An owner can be promoted to an additional terminal at cost two in that projection, with the chosen paths then avoiding it internally. The total number of used terminals is at most $h\le n/3$. This proves (4) by the configuration bound, once the stated choices have been given. No claim of simultaneous use of the three scales is needed.

At length two take
$$
                         I=m+(d-2)_+ .
$$
Use the $m$ private two-edge links and, for $d>2$, promote the owner and use its $d$ two-edge links to free vertices. A repeated free terminal on two owner links would give a square.

An **arm** of length $l$ is a route from the owner to a free vertex having $l$ edges, all its internal vertices cubic in this block. Disjoint arms below means disjoint sets of internal vertices. Two disjoint four-edge arms give an eight-edge free pair via the owner. Three give a triangle of choices. The terminals must differ in each tested pair, as otherwise the route closes an octagon. At length eight set $H$ to two if three free terminals admit all pair choices with internal vertices in the block including its owner, or two free pairs have routes with disjoint interiors, to one if only a pair is available, and to zero otherwise. In particular $H\le1$ precludes three disjoint four-edge arms, and $H=0$ precludes two.

## 2. Three packings

Every center $y$ with $\lambda(y)\ge2$ gives a label of weight $\lambda(y)-1$ at length four. Its support consists of $y$ and all its marked cubic neighbors. At each such neighbor select the free terminal if present and otherwise the owner. These terminals are pairwise distinct, since equal choices at two neighbors give a square. Any pair of them has a four-edge path through the center. There is at most one owner-only neighbor, again by square avoidance.

Split the labels into three packings with disjoint supports in each, with a possible omission on a marked cycle as treated in Section 5.

* First color the **unmarked centers** by three colors. Two conflict exactly when they share a marked neighbor. A shared neighbor has cubic degree two and gives a private two-edge link between these centers. Two such links between the same centers would give a square. Every dyadic cycle doubles in the physical graph. This graph is on fewer than $n$ vertices, so it is 2-degenerate by unrestricted order minimality. Color in reverse removal order.
* The marked subgraph has maximum degree two. On a marked path the centers are precisely the internal vertices. Give them periodic colors of period three. Only the first and last centers can conflict with already colored labels, via the respective endpoints. Each boundary conflict rules out at most two of the six permutations of colors, so a choice exists even with just one center.
* Each marked cycle is a whole cubic component. For order $3k+j$, $0\le j<3$, retain $3k$ consecutive centers and color them periodically in order. The omitted weight is $j$.

For a packing of weight $P_j$, let $l_j$ count the labels with an owner-only neighbor. Promoting the owner gives net weight $P_j-2$. Without promotion, delete just the owner option in each label, retaining any free pair left by a three-terminal label. This gives $P_j-l_j$. Also add one extra free pair through two of the $d$ dual sites and the owner if at least two such sites avoid every support of the packing. Write $u_j=1$ if this addition is possible by that rule and $u_j=0$ otherwise. Set $B$ to the maximum of zero and these two alternatives over the three packings. Allow any separate disjoint packing of free-terminal triples as another option for $B$. Here a triple means three consecutive cubic vertices with both ends of free type. This completes the choices for (4) and gives
$$
                    P_j-B\le\min(2,l_j-u_j).                     \tag{5}
$$

Each of the $l_j$ labels supplies a four-edge arm. A dual site in a support supplies another four-edge arm, using its **owner** contact and a free contact at another marked neighbor of the center. Indeed a dual has just one cubic neighbor and cannot itself be a center. Any other marked neighbor of that center has to be free and cannot be dual, by square avoidance. Thus these extra arms come from different labels from each other and from those counted by $l_j$. If $H\le1$, there can be at most $H+1$ arms in this packing.

## 3. The block estimate

We claim
$$
          2A-s-b\le4+2I+3B+3H .                            \tag{6}
$$
First assume there is no marked cycle. For $H=2$ the claim follows from (3), $P=\sum_j P_j$ and (5). Suppose $H\le1$.

If $d\ge2$, then $P_j-B\le H$ in each packing. This follows directly when $l_j\le H$. Otherwise $l_j=H+1$, no dual is in the supports by the extra arm test, and $u_j=1$. This proves (6) for $d\ge2$. If $d=0$ then $P_j-B\le H+1$, which also suffices.

It remains that $d=1$ and $H\le1$. The bounds just given suffice unless $Z=0$ and $l_j=H+1$ in **every** packing. In this case no packing support uses the unique dual $x_0$. Its cubic neighbor $y_0$ must be marked, since $Z=0$. This neighbor cannot have a second marked neighbor. Otherwise it is a center in a marked path and its support includes $x_0$. Thus $x_0,y_0$ give a three-edge arm to some free vertex $u_0$, using the owner contact of one and a free contact of the other.

Choose one four-edge arm in each of the $3(H+1)$ labels counted by the $l_j$. Keep its triple of internal vertices, with its center. The vertex $x_0$ occurs in none of these triples. The vertex $y_0$ could occur, but only as an outer site next to an unmarked center, since it has no other marked neighbor. In that case it is a leaf in the union of the triples. We explicitly exclude it from the five-edge arms used next.

Call a chosen triple useful if its free outer site also admits a five-edge arm, to the same free contact, with interior avoiding $x_0,y_0$. With $H=0$ one useful triple is impossible, since the three-edge and five-edge arms concatenate to an eight-edge free pair. With $H=1$ two disjoint useful triples are impossible. Indeed their four-edge arms give a pair, while their two five-edge choices give the other two pairs with $u_0$. These are separate choices and need no simultaneous compatibility. Coincident free contacts in any pair would give an octagon. This would prove $H=2$.

## 4. Three and six arms

Form the graph whose vertices and edges are just the chosen triples and their two edges per triple, allowing overlap. A marked vertex has at most two cubic neighbors. An unmarked vertex can be a center but cannot be an outer site, so it also has degree two in this graph. Each connected component is a path or cycle.

The following two elementary facts are checked by [exhaustion](check_merged_marks.py).

1. In a connected union of three triples with distinct centers, with no two of the triples disjoint, at least one is useful.
2. In a connected union of six triples with distinct centers, with no three of the triples disjoint, two disjoint useful triples exist.

For completeness, the check at $t=3,6$ triples runs through paths and cycles on at most $2t+1$ vertices. These suffice because at most $2t$ edges were chosen. Exclude cycles of order four and eight. Choose $t$ different centers of degree two. Every edge touches a center. Each chosen triple is now determined by its center, with both neighbors as outer vertices. Reject patterns having $t/3+1$ disjoint triples. For each remaining pattern mark each outer site as F or O, with F denoting free and O owner-only. At a vertex that is never an outer site also allow U, meaning unmarked. At each selected center the neighboring letters must be F and O in some order. No further restrictions on the marks are used.

Test both the absence of $y_0$ and each possible occurrence at a leaf next to a U center. Count a triple as useful if its F **outer** site is joined to an O site by a simple three-edge path in the selected graph avoiding $y_0$. The sites on this path avoid $x_0$ as well. Appending the two terminal edges gives the required five-edge arm. The [receipt](check_merged_marks.log) has 22 checked three-center patterns and 132 six-center patterns including oriented repetitions, with no failure.

For $H=0$ there are three triples and every pair intersects, so the first test applies. For $H=1$ no three are disjoint. If the union is connected, use the second test. Otherwise there are exactly two components, and within each any two triples intersect. There are at most three triples in each such component because those from one packing are disjoint. Hence each component has three and the first test gives one useful triple in each. In all cases we obtain the contradiction of Section 3. This proves (6) in the absence of a marked cycle.

## 5. A marked cycle

A cycle consisting of marked cubic sites is an entire cubic component, since each site has two neighbors on that cycle and a high contact. It forms a final block by itself. Indeed a first merge involving the component would use up a high vertex with two contacts on it. This set-aside vertex is neither a final owner nor a free vertex, so the whole cycle could not be marked.

Write its order as $s=3k+j$ with $0\le j<3$. Here $d=m=b=0$, $P=s$ and no site is unmarked. Each of the three packings has weight $k$. Hence $B\ge k-2$ by promotion, proving (6) if $H=2$. When $H\le1$, (5) and the arm test give $k\le B+H+1$, sufficient when $j\le1$.

Three disjoint intervals of seven consecutive sites imply $H=2$. Each has free outer sites, giving a direct eight-edge link, or has an owner end whose first three sites give a four-edge arm by square avoidance. Two disjoint direct links, one such link with two other arms or three arms all give the assertion. Thus the only remaining orders are $5,11,14,17,20$, as eight is forbidden.

The [cycle check](check_merged_marks.py) tests all choices of owner sites on each remaining cycle, excluding owner gaps $2,6,14$ in either direction. Every other site has a free contact. Test for the same three ways to obtain $H=2$, now allowing any intervals of three or seven sites with the required outer types. Any direct link or two disjoint arms always give at least $H=1$. For a lower bound on $B$, cut the cycle at each possible starting site and take consecutive free-end triples greedily, using the best count. These explicit lower bounds give $s\le4+3B+3H$ in every case. This proves (6) also here.

## 6. Summation

Write $s_{\rm all}=n-h$ and $A_{\rm all}=\sum A$. The contact comparison of [WitnessMerging, Section 2](../incidence/WitnessMerging.md#2-accounting-in-a-terminal-block) gives
$$
          s_{\rm all}+2p-2\rho\le A_{\rm all}+4r+2z,
           \qquad 2s_{\rm all}\le2A_{\rm all}+4r+4\rho.
$$
On summing (6) and applying (4),
$$
         2A_{\rm all}\le s_{\rm all}+2h-x+4z+16f-16 .
$$
Therefore
$$
            n\le3h-x+4p+16f-16+4\rho=7h-x+12f-16+4\rho .
$$
Substitution of $q=h+f+\rho$ gives (1). Twice that inequality plus $q$ gives
$$
                  28n-15e\ge h+2x-9f+7\rho+32 ,
$$
giving (2) first with 32 in place of 44. Section 8 supplies the constant improvement.

## 7. Omitting selected free vertices

There is a further choice in (1). Let $T$ be any nonempty subset of the $f$ final free vertices, and use only $T$ for free marks in the proof. All other contacts to free vertices are ignored. Let $D$ be the sum of degrees of the omitted free vertices, $R$ the sum over final owners of two minus their number of exterior contacts, and $b_0$ the number of $L_2$ vertices now without marks. The upper bound in (3) saves $b_0$ on summation. The exact contact count of Section 6 adds $D-R$ to the right side of its first inequality. In each projection the capacity is now $2|T|-2$. The proof gives
$$
    13n-7e\ge x-5f+3\rho+16+16(f-|T|)-2D+2R+b_0.
$$
For example omitting a vertex of degree at most seven saves at least two, as long as another free vertex remains. This is a choice of marks for the projections. The vertices and degrees of the original graph are unchanged.

## 8. Exact slack

With the choices of Section 7 let $S_2,S_4,S_8$ be $2|T|-2$ minus the sums of $I,B,H$, respectively. For each block put
$$
              \Delta_i=4+2I_i+3B_i+3H_i+s_i+b_i-2A_i.
$$
All these quantities are nonnegative. Retaining all terms gives the exact identity
$$
\begin{aligned}
 13n-7e={}&x-5f+3\rho+16+16(f-|T|)-2D+2R\\
          &+2S_2+3S_4+3S_8+\sum_i\Delta_i .
\end{aligned}
$$
The following checks can be made without computing the projection maxima. With $b_{0,i}$ denoting the local unmarked $L_2$ count, one has
$$
 \Delta_i-b_{0,i}=4-2\min(d_i,2)-P_i+Z_i+3(B_i+H_i)\ge0.
$$
Indeed the only slack in (3) was $b_{0,i}$ and the proof of (6) did not spend it. Thus even the least nonnegative residue of $4-2\min(d_i,2)-P_i+Z_i$ modulo three is a lower bound for $\Delta_i-b_{0,i}$. In the absence of a marked cycle the stronger bound $1+Z_i$ holds at $d_i=0$, by (5) and $l_j\le H_i+1$ for $H_i\le1$, or by promotion when $H_i=2$.

For example, on a clean path of order $s_i$ with $X_i$ unmarked sites, $\Delta_i\equiv 6-s_i+2X_i-2\min(d_i,2)\pmod3$. Every single tight word in the table of [Clean](../parity/Clean.md) contributes at least one whenever it occurs with those marks in the **final** assignment. The bound does not assume that a word keeps its marks when the assignment changes.

Finally, if the ordinary two-edge projection has at least six vertices, its edge count is at most twice its order minus five. Remove vertices of degree at most two down to order six. On six vertices choose one of largest degree $j$. If $j\le2$ there are at most six edges. Otherwise its neighbors induce a matching and each remaining vertex sees at most one of those neighbors, by square avoidance. This gives at most
$$
                     j+\lfloor j/2\rfloor+(5-j)+\binom{5-j}{2}=7
$$
edges for $j=3,4,5$.

To finish (2), use the full free set. A violation already requires $9f>h+2x+7\rho+32$ by Section 6, and hence $f\ge5$ since $h\ge f+1$. Thus $h\ge6$, giving $x\ge5$ by the six-vertex bound on the all-high two-edge projection. This forces $f\ge6$. Apply the same bound in the projection realizing $I$ on the $f$ free terminals and any promoted owners. Deducting their promotion costs gives $S_2\ge3$. The exact identity now improves (1) by six, and (2) follows.

### Replay and scope

~~~sh
python3 -B check_merged_marks.py | diff -u check_merged_marks.log -
cd ../Lean
lean ../projection/MergedMarks.lean | diff -u ../projection/MergedMarks.log -
~~~

The [Lean arithmetic](MergedMarks.lean) verifies the local reductions and the global accounting. The small connected patterns have the separate finite check above. The graph arguments are written proofs, without changes to the comparison class.
