# Repeated cross-cut demands inside each actual selected parent

2 January 2027 UTC. This combines [the nested physical selection](nested_lower.md) with [adjustable expansion](adjustable_expansion.md). A direct growth argument absorbs **all the low sites inherited at a parent**. In particular it does not apply a one-defect theorem separately in every child.

## 1. A ball with damage

Use any 2-connected simple dyadic-free graph X of order \(m\le2N\), with numerical one-defect comparison strictly below N. Use the [uniform path theorem](radial_uniform_all.md#1-statement-and-order-convention), [sparse generators at general damage](expander_sparse_prices.md#1-statements) and [fixed private adjustment test](finite_private.md#1-local-lemma). Let \(q=1+1/(1-\delta)\) for the guarded path exponent \(0<\delta\le1/4\). Suppose
\[
                   \tfrac12<a\le3/5,\quad z\le m^{1-a},
            \qquad
           \epsilon=\frac{\delta(a-1/2)}{10},\quad
           r=\tfrac12-\epsilon,\qquad h=\tfrac12+2\epsilon ,
\]
where z counts sites of X below degree three. Every ball of radius \(m^r/100\) in the [cycle metric on X edges](cycle_neighborhood.md#2-the-short-cycle-separating-the-two-sides) contains all edges of a subgraph P of order at least \(m^h\) and with at most \(\xi |P|\) sites missing any X incidence, for any prescribed fixed \(\xi>0\) and sufficiently large m. P can be taken without isolated vertices. In particular all bounds here are uniform at fixed a and \(\xi\).

The [generator estimate](expander_sparse_prices.md#1-statements) gives
\[
      \lambda_1(X)\ll z+m^{1/q}\ln^{1-1/q}(2+m)=o(m^r).
\]
Indeed \(\epsilon<a-1/2\) and \(1/2-1/q=\delta/(2(2-\delta))>\epsilon\). If the ball is all of X take X.
Otherwise follow an overlapping sequence of basis cycles from the center to an outside edge. Consecutive edge distances are at most \(\lambda_1\), so at the first distance at least \(m^r/1000\) take an attaining cycle through the center. Its length is between \(m^r/1000\) and \(m^r/500\) eventually.

Starting with this cycle, adjoin all cycles through length \(D=\lceil m^{1/3}\rceil\) meeting the current graph on an edge. For the current order v and number b of its sites missing an X incidence, the path theorem on this very graph using the original seed gives
\[
                  m^r\ll v^{1-\delta}(1+b+z)^\delta .
\]
Thus while \(v\le m^h\),
\[
       1+b+z\gtrsim m^{r-(h-r)(1-\delta)/\delta}
                  =m^{1/2-\epsilon(3-2\delta)/\delta}.
\]
This exponent is above both \(1-a\) and \(0.46\), by the parameter choices, giving \(b\ge m^{0.46}\) eventually. At \(j=\lceil m^{0.43}\rceil\) the sparse generator estimate yields
\[
        \lambda_j(X)\ll\ln(2m)
           \left(z/j+(m/j)^{1/q}\ln^{1-1/q}(2+m)\right)=o(D).
\]
The first term costs at most \(m^{0.07}\) inside parentheses, and the volume power at most \(m^{0.285}\). Hence the codimension of the D-short span is below j. By the [interface rank bound](expander_front_rank.md#1-lower-bound-for-any-edge-wave), there is a gain of at least \(m^{0.46}/8\) different edges per step while below the target. The hereditary linear edge bound gives order at least \(m^h\) in \(O(m^{h-0.46})\) steps. Continue until \(b\le \xi v\), at fixed-factor growth in the number of edges until then, requiring \(O_\xi(\ln m)\) further steps.
Since \(h\le0.505\) and \(r\ge0.4975\), the total extra price at most \(O_\xi(m^{h-0.46+1/3}\ln(2m))\) is \(o(m^r)\). The edge-distance triangle inequality keeps every reached edge in the original ball. This proves the assertion.

## 2. Each balanced separator has a complete set of demands

In any separation \(A,S,B\) of this X with \(A,B\) of linear order and \(|S|\le c_k m^h\) at a sufficiently small fixed coefficient, there are \(\Omega_k(m^h)\) distinct two-contact adjustable networks of bounded order in **each** of A and B. Their open sets avoid S, are pairwise disjoint and nonadjacent, and carry k disjoint ordinary unit choices on a through route. Any pair of networks from the two lists, even on the same side, admits a price-\(\le m^r\) cycle with **both** sets of choices independent. The two outer contacts of a network need not be private. The constants may depend also on the chosen linear fractions. In particular all assertions apply with an additional forbidden list of \(o(m^h)\) vertices marked to be avoided by the open supports.

Use [the two-color balls](expander_paired_cores.md#2-the-size-and-colors-of-a-cyclic-ball) with radius \(m^r/100\), \(H=m^h\) and the local lemma of §1. Its \(\epsilon\) there is the small fixed missing fraction \(\xi\) here. Mark all of S in a ball's subgraph, all its sites missing incidences and the original z as necessary. The charge z is now \(o(m^h)\), not a fixed constant. At sufficiently small \(\xi,c_k\) there is room for \(\Omega_k(m^h)\) successive private choices by marking the preceding bounded supports and their contacts. In the whole A and B graphs retaining their incidences to S, the same charge is \(o(m)\), so each gives \(\Omega_k(m)\) supports.

Cover the marker edges in each whole-side list by doubled balls of a maximal disjoint collection. Each ball has at least \(m^h/2\) different edges, so \(O(m^{1-h})\) are needed.
Hence some center of each color sees linearly many in \(m^h\) within doubled radius. Every center has at least one such color by the ball bound. The connected system of steps at distance at most \(\lambda_1=o(m^r)\) supplies two such centers of opposite colors at that distance, allowing equality. Their lists work by the triangle inequality, since any two marker edges are at distance less than \(m^r/2\). A witnessing cycle visits the two distinct networks properly, so all additions are legal at bounded extra cost. This is [the complete product proof](expander_paired_cores.md#3-covering-one-entire-color) with the low sites now charged throughout.

## 3. Along the same growing-depth chain

Use [the nested alternative](nested_lower.md#1-physical-statement-and-the-returned-alternative) at \(1/2<a\le3/5\), \(0<\gamma<2a-1\), \(1/2<\nu<\mu<t\). At the root take \(z\le1\). Every later parent has \(b_0\le m^{1-a}\) actual marks including all sites missing any incidence in the original 2-connected minimum. Use the additional marks of §2 to keep all chosen open supports off these names. All their closures now operate in the ambient minimum.

At a processed parent with children accounting privately for at least \(3m/4\) sites, take S to be all marks of the children and all original parent marks. It has order \(O(m^{1-\mu}+m^{1-a})=o(\sqrt m)\). The uncovered remainder after deleting S has no edge to the private children. Each child has order at most \(m/4\); group their private sets greedily up to the first crossing of \(m/4\), putting the remainder and the uncovered part off S on the other side. Both sides have linear order. All such balanced groupings satisfy §2. Therefore at this parent one small set of separator names has to support at least \(\Omega_k(m^{1+4\epsilon})\) distinct ordered requests, each with two real adjustable sections of k changes at price at most \(m^{1/2-\epsilon}\).

For a request record the first S hit in each of the two directions from the designated A port to the designated B port on that cycle. The two contacts differ. In **every** assignment of witnesses one particular unordered pair of separator sites must be used at least
\[
                            \Omega_k(m^{\,2\mu-1+4\epsilon})
\]
times. This is an inequality for different demands. It does not count edge-disjoint passages, and the selected high-use pair can depend on the assignment.

The parent coverage qualification can be imposed at **every** level of the same private chain in [the mass conclusion](nested_lower.md#3-all-levels-of-the-loss-estimate) with only \(O(n M^{-\xi_0})\) more root vertices lost, where \(\xi_0\) is the loss exponent there. Indeed in the proof by bands the total of the per-parent losses is already bounded by that much. Parents missing more than a quarter of their order have total order at most four times the summed loss, so discard all their sites. At the remaining parents include a separator name introduced hereafter in the marks on all subsequent appearances. The chosen S uses only names already marked at the parent or at those children. Thus no private chain requires a new mark budget.

In particular, at the stronger ratio test the graph has to permit repeated polynomial concentration at arbitrarily many different parent orders. A hub is charged at its own actual site. The physical support for one paired choice can pass through later separator sites. There is no proof here excluding such concentration or turning the separate choices into many disjoint crossing paths.

## 4. Controls

The [finite hierarchy checks](nested_check.py) verify the parameter inequalities, loss exponents and summations over incomparable parents. The [receipt](nested_check.txt) does not bound the threshold for applying the path theorem. For tests of actual co-cyclic assignments use [these independent checks](expander_cover_checks.txt).
