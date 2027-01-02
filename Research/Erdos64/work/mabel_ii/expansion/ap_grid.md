# Interpolation at the product scale on a single matched interval

2 January 2027 UTC. This replaces the repeated small-price assumption in [the station modulus calculation](../../astra63/ladder_station_modulus.md#2-the-station-step). Prices and spans can both be polynomial. The sparseness of the saving values from an individual scale is paid by the **through maximum on that scale**. The number of usable independent panels pays its reciprocal. It suffices to start with the largest scale carrying appreciable mass, even a vanishing fraction, and use the other scales after building one progression.

## 1. Data and conclusion

Fix \(0<\rho<1\), and put
\[
                \tau=\rho/100,\qquad L=\lceil D^{1-2\tau}\rceil,\qquad
                                      D\to\infty .
\]
Use L consecutive sites of a rail, with laminar intervals \([x_i,z_i]\) having all endpoints distinct. Write \(s_i=z_i-x_i\). At row i let \(U_i\) be a set of at least two different positive integers with maximum \(r_i\). Require
\[
                 r_i\le s_i/1000,\qquad s_i r_i\le D^{1-\rho}.
                                                               \tag{1}
\]
These are true replacement prices, so an alternative at row i saves \(s_i-u\), \(u\in U_i\). Only the following operation is used in this proof. Take disjoint closed intervals, one price at each, and sum their savings. The empty sum is available. This is physically legitimate when each replacement misses the rail except at its ends and different rows have private open supports. We require coverage of at least \(0.99 L\) sites by the matched **endpoints**.

At all sufficiently large D there is a positive integer d with the following properties.

1. **Every** multiple of d in \([L/20,9L/10]\) is attainable by this operation.
2. On a list still covering at least \(0.98L\) sites, \(d\mid s_i-u\) for every \(u\in U_i\), in particular
\[
                     d\le r_i,\qquad d^2\le D^{1-\rho}.
\]
The second assertion controls rows available for an endpoint approach on a **separate** use of the interval. It does not permit crossing an interval whose interior has already been used for a saving.

The only arithmetic input is [the uneven sumset lemma](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). We use it on actual sets of savings after grouping some disjoint panels. No congruence law on the original rail is assumed.

## 2. The largest substantial scale

Choose the largest dyadic S with at least \(L D^{-\tau}\) rows satisfying \(S\le s_i<2S\). Such S exists since the total row count is at least \(0.495 L\) in \(O(\log(2D))\) bands. Discard all larger bands, costing \(o(L)\) endpoints. For the chosen band every through price is at most the integer
\[
                     R=\left\lfloor
                    \min\{2S/1000,D^{1-\rho}/S\}\right\rfloor ,
\]
which is at least two. In particular
\[
                  SR\le D^{1-100\tau},\qquad
                  S\le D^{1-100\tau},\qquad R\le S.             \tag{2}
\]

Partition into panels of \(8S\) sites with a uniform shift and truncated ends. Some shift keeps at least half the chosen-band rows wholly within panels. A row meets an intervening cut with probability \(s_i/(8S)\). Fewer than \(L/(8S)+2\) panels suffice up to harmless rounding. Discard for this count panels with fewer than \(S D^{-\tau}\) such rows. Their number of rows is at most \(LD^{-\tau}/8+2S D^{-\tau}\). Since \(S=o(L)\), there remain \(\gtrsim LD^{-\tau}/S\) panels with at least this many rows, by the endpoint count on one panel. We use no assumption that this lower threshold tends to infinity.

For each such panel B take
\[
              A_B=\{0\}\ \cup\
                      \bigcup_{i\ {\rm counted\ in}\ B}(s_i-U_i).
\]
An option uses **at most one** row of the panel. Its width lies in \([S/2,2S]\) by (1), and the gcd of this set divides some positive difference of two through prices on one row. Thus it is at most R. Moreover
\[
                             |A_B|-1\ge S D^{-\tau}/(8R).        \tag{3}
\]
Indeed there are at most eight maximal counted intervals in the panel since they are disjoint with spans at least S. Below each such interval the counted ones are one chain, since two disjoint ones require at least \(2S\) edges. For a given saving a its row has span in \([a+1,a+R]\). At most R different spans occur in a chain in this range, and in a chain spans are distinct. Counting one value per row proves (3). This estimate exploits laminarity on a single scale.

## 3. A small reserve with an integer progression

Write \(J=2+\lceil\log_2(2D)\rceil\) and \(M=\lceil R D^{10\tau}\rceil\). Find M disjoint packets of at most J panels each with a **common packet gcd** \(d_0\le R\), as follows. Start with all retained panels, whose number by (2) is at least a fixed multiple of \(R D^{97\tau}\). At a stage take the gcd e of all available sets together. Whenever still possible form a packet with gcd e and put it aside. It needs at most J panels. Start with any one of the remaining panels while their joint gcd remains e, and add a set reducing the current gcd whenever the current one exceeds e. Every strict reduction divides that positive integer by at least two. Stop at e. If fewer than M such packets can be formed, discard the used panels and proceed. At that point the gcd of the remaining family is a **strict multiple** of e. Thus fewer than J unsuccessful stages can occur, and they cost at most \(MJ^2\) panels, negligible against the available number. At the successful stage keep exactly M packets with \(d_0=e\). The word discard in this paragraph concerns the selection only.

For each packet form the actual sum of its sets \(A_B\) and divide by \(d_0\). It contains zero and has gcd one because each menu can be used with all other terms zero. Its width is at most \(2SJ/d_0\). The sum K of the packet cardinalities less one per packet is at least
\[
                         M S D^{-\tau}/(8R)\gg S D^{9\tau}
\]
where only a fixed positive factor is meant. Hence \(K/(2SJ/d_0)\to\infty\). By the uneven lemma, in the original units every multiple of \(d_0\) in \([W/4,3W/4]\) is attainable, where W is the summed unnormalized width of the chosen packets. We have
\[
                    MS/2\le W\le 2MJS=o(L),\qquad
                                W/(Sd_0)\to\infty .              \tag{4}
\]
All chosen panels are distinct, and their total site count is at most \(8MJS=o(L)\). Protect the whole chosen panels for this use, independently of the prices later selected in them.

## 4. The other scales fix the step

Go back to **all** rows with span less than \(2S\). Exclude rows meeting a protected panel. Every such lost endpoint lies within \(2S\) sites of that panel, hence there are \(O(MJS)=o(L)\) losses. Use a fresh reserve of disjoint rows, initially empty. In the group modulo \(d_0\) keep the set T of sums obtained by using or omitting a fixed positive saving at each of those fresh rows. Initially \(T=\{0\}\). If a row disjoint from both reserves has a saving a for which \(T+a\ne T\), add that row with this price to the fresh reserve and replace T by \(T\cup(T+a)\). Stop otherwise. Strict increases in cardinality permit fewer than \(d_0\) such steps, including when \(d_0=1\). The rows now excluded by the fresh reserve cost at most \(O(Sd_0)=o(L)\) further endpoints. All other surviving rows still cover at least \(0.98L\) sites.

Let d be the gcd of \(d_0\) and **every** available saving on these surviving rows. Translation of T by any such saving preserves it. Since \(0\in T\), the entire subgroup of multiples of d modulo \(d_0\) lies in T. Representatives here cost at most \(2S d_0=o(W)\). Therefore every multiple of d in \([0.4W,0.6W]\) is an actual saving. Choose a representative on the fresh reserve, and take the difference on the packet reserve using (4). This remains valid when there is only the trivial residue. Every through price on each surviving row agrees with its span modulo d. Two different prices there show \(d\le r_i\), and then (1) gives \(d^2\le D^{1-\rho}\).

Finally take all the maximal intervals among the surviving rows. They are disjoint, contain all the retained endpoints and have summed span at least \(0.98L-L/1000\) since every span is at least 1000. On each use the binary choice to save zero or \(s_i-r_i\), a positive multiple of d at most \(2S\). The initial progression after rounding has width greater than \(2S\) by (4). Each choice extends it without a gap on the same lattice, and the available total extension is at least
\[
                         0.999(0.98-0.001)L>0.9L .
\]
Its lower end is \(o(L)\). This proves both conclusions. No change inside any nested interval is used together with the change on its ancestor.

The [closing argument](ap_close.md) uses different d in different cells. [Controls](ap_grid_check.py) and [receipt](ap_grid_check.txt) include the packing of sparse menus, subgroup calculation and the endpoint modulus. This is a written interpolation argument and uses no physical occurrence count beyond the hypotheses in §1.
