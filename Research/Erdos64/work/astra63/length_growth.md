# Almost linearly many actual terminal lengths

Use finite simple dyadic-free graphs of order below the one-defect minimum N, with infinity allowed. Write z for the number of vertices of degree below three, counting any such terminals. Fix distinct connected vertices s,t. Write m for the length of a longest simple s,t path P, K for the set of integer savings from m over **all** simple s,t paths, and \(k=|K|\). Put \(L=1+\lceil\log_2(m+1)\rceil\).

**Theorem.** There is an absolute C such that for \(0<\epsilon\le1\)
\[
       m\ \le\ L^{C/\epsilon^2} (k+z)^{1+\epsilon}.       \tag{1}
\]
Consequently for bounded z, or even for \(z\le m^{1-\delta}\) with fixed \(\delta>0\), one has
\[
           k\ \ge\ m\exp\big(-O((\log m)^{2/3}
                              (\log\log(4m))^{1/3})\big).
\]
In particular \(k\ge m^{1-o(1)}\). There is no cheap-ear assumption, degree bound, or ambient order ratio. This proof is elementary and has no computational input. It does not assert integer intervals or control a prescribed parity.

## 1. Records between two intervals

Number P in its forward direction. An ear joins two different P sites with no other P site on it. Work first in two disjoint intervals of consecutive sites, the first strictly before the second. A family D of records consists of ears with tips \(x_i,y_i\) respectively in these two intervals, with **all x distinct**. Their prices \(p_i\) are their lengths. Write
\[
 S_i=y_i-x_i,\quad T_i=x_i+y_i,\quad
 A_i=T_i-p_i,\qquad B_i=T_i+p_i.
\]
Call i strictly before j if \(x_i<x_j,\ y_i<y_j\), writing \(i\prec j\). For nonempty families \(D_1\prec D_2\) require all these comparisons. We admit either of two settings.

* **Fixed price.** All prices p are the same and the ears have pairwise disjoint interiors. Chords are allowed. Put \(b(D)=|\{S_i:i\in D\}|\).
* **Grouped.** Different y sites designate different components W off P. For each y use a tree inside its W with all its recorded tips, including that y, appended by a single edge each as leaves. All prices come from the corresponding tree ears. We may also use an ear inside such a tree between two recorded x sites for the same y. Put \(b(D)=|\{y_i:i\in D\}|\).

These rules are hereditary on subsets. Different y's always give disjoint ear interiors. For \(i\prec j\) the reversal, using the first ear, returning along P to the second x and taking its ear, has saving
\[
                            A_j-B_i\ \ge\ 0.                 \tag{2}
\]
Consequently if x increases and y strictly increases, both A and B strictly increase. For equal y this strict increase is again true. For grouped records use \(|p_i-p_j|\le |x_i-x_j|-2\), since their tree distance is bounded above by separation by longestness of P and is at least the absolute difference plus two by the pendant edges. It is immediate for fixed p.

Let \(E(D)\) be the menu of savings from simple s,t routes using P and the allowed ears of D, **omitting P edges only within the x range or within the y range**. These are the respective closed intervals of recorded coordinates. In particular the whole middle section survives, possibly reversed. Include zero. Write
\[
                      q(D)=b(D)+|E(D)|-1 ,
\]
and put \(q(\varnothing)=0\). This quantity is monotone under subsets. Two elementary facts will be useful.

* Each single y class has size at most \(q(D)+1\). For fixed p it has distinct spans. In the grouped case its f x's allow at least \(f-1\) distinct savings inside just the x range by taking their tree routes from the first x. The saving increases strictly with the other x by the pendant-edge bound, now rooting the tree at the first x. In particular \(|D|\le2q(D)^2\) for grouped records. The same bound holds for fixed price since for one fixed span both coordinates increase strictly together. Reversals from the first such ear to each later one give distinct answers in \(E(D)\) by (2).
* Suppose \(D_j\subset D\) are strictly nested, meaning their x ranges are disjoint in one order and their y ranges disjoint in the opposite order. Then
  \[
                          \sum_j q(D_j)\le q(D).             \tag{3}
  \]
  For b this is immediate, including for spans since the respective span ranges are disjoint. The E menus add. An outer route retains the inner section in full. Substitute the next route there, reversing it if necessary, and repeat. Ear interiors across different families are disjoint, also in the grouped case since the y sets are disjoint. This gives (3) by the elementary integer sumset inequality \(|C+D|\ge|C|+|D|-1\).

Here is the central estimate in both settings. For a universal C and \(0<e\le1\),
\[
                       |D|\le L^{C/e^2} q(D)^{1+e}.          \tag{4}
\]

## 2. A family of additive choices

An inverted pair c,f has \(x_c<x_f,\ y_c>y_f\), strictly. Put
\[
 \delta_{cf}=S_c-p_c-S_f-p_f,\qquad
 \Delta(D)=\{0\}\cup\{\delta_{cf}:\ c,f\text{ inverted in }D\}.
\]
The signed value \(\delta_{cf}\) need not be attainable by itself. It is the omitted length of the two rail gaps minus the two prices.

Take a fixed family \(D_0\) and any ordered nonempty subfamilies and records in it satisfying
\[
                    D_1\prec\cdots\prec D_h\prec g\prec D .
\]
For \(h=0\) require just \(g\prec D\). Let \(Z=\sum_{j=1}^h\Delta(D_j)\), with empty sum \(\{0\}\). For \(A(D)=\{A_i:i\in D\}\) we have the actual inclusion
\[
                        Z+A(D)-B_g\ \subset E(D_0).          \tag{5}
\]

Choose either no change or one inverted pair in each earlier family, and take \(i\in D\). Omit the two within-rail gaps for every chosen pair, and also those of g,i. Insert the chosen ears. Up to g each inverted pair simply swaps the two forward rail continuations. Thus there are two disjoint through routes from the old beginning on the x rail and the beginning of the used y rail to \(x_g,y_g\) in some order. Join these by g. The y start of this combined route is connected by the whole reversed middle P section to \(x_i\), whence the last ear i goes to \(y_i\) and the suffix. With no swaps this is the ordinary reversal. Every selected tip is different, the interiors are disjoint by strict y separation, and each retained rail section is used exactly once. The total saving is precisely the selected sum plus (2). This proves (5) without requiring any of the signed entries to be usable alone.

## 3. A low-growth estimate

We show first, for every nonempty D in either setting, that
\[
                     |D|\le C_0 L\, |A(D)-\Delta(D)| .        \tag{6}
\]
Sort the records by x. Flag every site whose y value is a weak suffix minimum, including the last one. On these flagged sites A increases strictly by (2) and its equal-y version. Their number is at most \(|A(D)|\).

On the flagged list group consecutive equal y values and retain the **last** flag of each such group. Call these representatives \(f_1,\ldots,f_t\). Both x and y increase strictly on the list. Write \(x_{f_0}=-1\) and \(d_j=x_{f_j}-x_{f_{j-1}}\). Every unflagged i with \(x_{f_{j-1}}<x_i<x_{f_j}\) has \(y_i>y_{f_j}\). Indeed the suffix minimum following i is attained by the first flag after i, in this group. Thus
\[
               A_i-\delta_{i f_j}
                        = B_{f_j}-2(x_{f_j}-x_i).             \tag{7}
\]
Within one j these values are distinct. Sort j by scales \(a\le d_j<2a\), a a power of two. The values in (7) lie in \([B_{f_j}-4a,B_{f_j}]\). In each index parity these intervals have bounded overlap at that scale. In fact when \(j\ge3\), (2) gives
\[
    B_{f_j}-B_{f_{j-2}}
       \ge B_{f_j}-A_{f_{j-1}}
       \ge T_{f_j}-T_{f_{j-1}}\ge d_j .
\]
This proves (6), since \(0\in\Delta(D)\).

In the situation (5), put \(q=q(D_0)\) and let \(F>1\). If
\[
                       |Z+\Delta(D)|\le F |Z|,               \tag{8}
\]
then
\[
                            |D|\le C_0 L F q.                \tag{9}
\]
Indeed
\[
 |A(D)-\Delta(D)|\cdot |Z|\le |A(D)+Z|\cdot|\Delta(D)+Z|.
\]
To see this choose one representation \(a-d\) per difference, and encode it and \(z\in Z\) by \((a+z,d+z)\). The difference recovers the chosen representation and then z. Use (5), \(|E(D_0)|\le q\), and (6). The same conclusion applies to any nonempty subset passing (8) with this g,Z.

## 4. Recursion and its quantitative cost

Prove (4) first for \(1/2<e\le1\), then for successive halved ranges. At each e use an inner induction on \(q=q(D_0)\), the ambient L fixed. Put
\[
               \rho=e/3,\qquad F=q^\rho,\qquad Q=q^{1-\rho}.
\]
The cases of small q are treated below. During a single induction step send every nonempty remaining family of weight at most Q to a fresh inductive call. Otherwise keep processing it inside \(D_0\). The current state carries an ordered history \(D_1,\ldots,D_h\) as in (5), and either has g or lacks it. If g is absent require just that the history precedes D. Initially D is \(D_0\), the history is empty and there is no g. Every history entry when appended increases the cardinality of Z by a factor strictly greater than F. In the presence of g, (5) gives \(|Z|\le q\).

Here are the two types of phase. In each phase bisect a state by x into left and right lists as equally as possible whenever a split is needed. Singletons may be discarded directly. Empty children are ignored.

* **Without g.** Choose g of minimum y on the left. Send the right list strictly above this y to a phase with g and the same history. Discard ties on the right. Continue in the present phase on the left list and on the right list strictly below this y. These two surviving lists are strictly nested. The ties cost at most \(q+1\).
* **With g.** If the entire left list passes (8), discard it by (9) and continue on the right in the same phase. Otherwise let b be the least y level at which the subfamily B of the left list with \(y\le b\) fails (8). Discard the left list strictly below b by (9) and all ties at b by the single-y bound. Continue in this phase on the left strictly above b and the right strictly below b. These two are strictly nested. Send the right list strictly above b to a phase without g, appending B to the history and dropping g. All older history entries strictly precede B, and \(B\prec\) this new list. Thus the cardinality of Z has grown as required.

The strict comparisons here are across whole families. We can drop g after using it for the estimate, as no physical choice has to remain selected between comparisons. The history tracks possible independent additions only in (5). Inside any single phase all states at each bisection depth are strictly nested. There are at most L depths in the phase. On any branch there are at most \(J=2\lceil1/\rho\rceil+4\) phases, since the types alternate, each new history entry increases \(|Z|\) by a factor greater than \(q^\rho\), and with g we have \(|Z|\le q\). The final phase may lack g.

For precision the sum of weights over all processed states **and** the roots sent to fresh inductive calls in this step is at most
\[
                              (8L)^{J+2}q=:Uq .              \tag{10}
\]
Indeed a phase rooted at weight w processes total weight at most Lw by (3), and spawns at most one new phase per state with weight bounded by that state's weight. There are at most three children of any state counting fresh calls. Sum over the J possible phase depths. In particular there are at most \(Uq^\rho\) processed states, since each has weight greater than Q. Each costs at most \(C_1 L q^{1+\rho}\) discarded records. The total nonrecursive cost is at most \(C_1 UL q^{1+2\rho}\).

Choose an integer \(a=O(e^{-3})\) sufficiently large that \(L^{a\rho e}\ge 4U\) for every \(L\ge2\), possible by the displayed J and U. Take \(b=C_2/e^2\) with absolute \(C_2\) large enough that \(L^b\ge4C_1UL\). For \(q\le L^a\) and \(e>1/2\) the elementary bound \(2q^2\) suffices after increasing \(C_2\). For \(e\le1/2\), use instead the already proved estimate at \(2e\), giving at most
\[
                 L^{b/4} q^{1+2e}\le L^{b/4+ae}q^{1+e}.
\]
This suffices since \(ae=O(e^{-2})\). For larger q assume the bound \(L^b q'^{1+e}\) at all smaller weights. By (10) the inductive calls together cost at most
\[
                L^b Q^e U q\ \le\ \tfrac14 L^b q^{1+e}.
\]
The nonrecursive cost is also at most a quarter of the target since \(2\rho<e\). This closes the induction and proves (4).

## 5. Counting all full connections

A connection means a chord or one connected component W off P with all its incidences to P. Call it full for a chord or if W has all degrees at least three including the incidences. Every full W has at least two feet (distinct neighbors on P). With one foot, retaining it and pruning it if a leaf contradicts N, and the case of none is immediate.

One can choose a power-priced ear per full connection as in terminal_length_count.md. Use the chord itself, a two-edge route through a common neighbor, or else identify all feet of W to one vertex. This retains full degrees in W and leaves degree at least two at the merger. The dyadic forced by N opens to a passage of power length with distinct feet by physical exclusion. Each of these ears saves a positive amount, since equality of price to span for price at least two gives a dyadic with P, and a chord skips at least one site.

At one fixed power price p take all these selected ears. For each distinct left tip choose one such ear. Bisect P by consecutive halves as equally as possible down to singleton sites. Assign each ear to the unique node where its tips go to different children. Within each node use the two child intervals in (4). At a common depth the nodes are disjoint. Their E menus add physically and thus the sum of \(|E|-1\) is at most k−1. Also the single-ear options and zero add physically over the disjoint nodes. Within a node every distinct span gives a distinct positive saving, so the sum of b is at most k−1 as well. By (4) over at most L depths this gives \(O(L^{1+C/e^2} k^{1+e})\) distinct left tips. Reflect for right tips.

The graph on the tips projecting the entire original selection at p is simple, since parallel ears give a dyadic or the same chord. It is dyadic-free since a projected dyadic lifts to one of length multiplied by p, with disjoint interiors outside P. Its order is below N, so every nonempty subgraph has a site of degree at most two. Its number of edges is therefore at most twice the number of tips. Summing over at most L different prices gives for the number M of full connections
\[
                     M=O(L^{2+C/e^2} k^{1+e}).               \tag{11}
\]

## 6. Counting all assigned sites

Assign each eligible interior site on P to one incident connection, including components with deficient vertices. There are at most \(M+z\) connections since every nonfull component contains a separate deficient vertex. At most z interior P sites are ineligible by their own degrees. Chords contribute at most 2M assignments. No degree condition is needed in the grouped setting.

For any W having \(f_W\ge 2\) assigned sites, use one bisection node with at least \(f_W/(2L)\) assigned sites in each child. Such a node exists since descending to the larger child whenever one is too small would leave strictly more than half the sites at a singleton. In that node choose a single assigned y in the right child and take records from **all** assigned x of W in the left child to that y along a tree with those pendant leaves, using one incident edge for each leaf. Different W give disjoint interiors and distinct y, precisely the grouped setting of (4).

At a common depth, E menus add over the disjoint nodes since each W appears at just one node. The sum of b over the nodes is at most \(M+z\). Thus the total number of assignments, allowing also W with one assigned site, is
\[
                O\big(M+z+L^{2+C/e^2}(k+M+z)^{1+e}\big).
\]
Use (11) with \(e=\epsilon/3\). Since \((1+e)^2\le1+\epsilon\), increasing the universal C gives (1). Take \(\epsilon=(\log L/L)^{1/3}\) for sufficiently large m to get the announced rate on \(k+z\), hence on k in the range stated.

All quantities counted are sizes of sets of physical path lengths. The signed sumsets used in the recursion were controlled only via their realizations with an anchor in (5).

## 7. At the comparison order and through every edge

The theorem in fact holds with \(|G|\le N\). Only two checks change.
For a full W the one-foot and folded tests still have order strictly
below N, because P has at least two sites and the test restores only
one vertex. In the projection at a fixed price, if its order equals
N, delete one vertex. The rest is 2-degenerate. Adding back at most
one fewer than the original number of vertices in edges gives the
sufficient bound of three times the number of tips.

Suppose a [least one-defect comparison graph](terminal_comparison.md)
H exists. For **every** edge \(e=uv\) write \(c_e\) for the maximum
length of a cycle containing e. The graph is 2-connected, so this
quantity exists. Take G to be H with just e removed, with terminals
u,v. At most three vertices are low in G. Every simple terminal path
closes with e to a simple cycle of exactly one more edge, and conversely.
Consequently e belongs to cycles of at least
\[
 c_e\exp\!\left[-O\!\left((\log c_e)^{2/3}
                     (\log\log(4c_e))^{1/3}\right)\right]
\]
distinct integer lengths. The constants here can be chosen uniformly,
enlarging them for bounded lengths. No bound on either endpoint
degree is used. The comparison at N is essential to this argument.
This is a necessary constraint, not an exclusion of a finite H.
Even a set omitting just the powers of two is far larger than the
count forced here.
