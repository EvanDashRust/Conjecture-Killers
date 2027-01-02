# The small signed error survives arbitrary chains of physical blocks

2 January 2027 UTC. There is a one-pair version of [the all-power comparison](restart_power.md#4-physical-implications-and-remaining-gap) for **connected** graphs. The price is an interval of positive signed excess when the distance dominates the two losses, with no location restriction on its lower end. An arbitrary connected graph need not be eligible as the host of a protected geodesic test. The proof uses that input only inside individual nonbridge blocks.

## 1. Statement

In a finite connected simple dyadic-free graph G of order v **strictly below** the numerical one-defect comparison N, let z count its vertices of degree below three. Let d be the ordinary distance between two distinct prescribed vertices and E the greatest \(u-2l\) on an interval of their simple path prices. Under the inputs below there is an absolute \(c>0\), independent of the power chosen, such that for every fixed \(\epsilon>0\)
\[
                         E\ge c d-C_\epsilon(1+z+v^\epsilon).     \tag{1}
\]
For the protected comparison one may use [the unweighted crossing transfer](restart_unweighted.md#4-scope-of-the-alternative) with fixed positive slope gain throughout. It needs no quantitative uniformity in a moving crossing exponent. With the **extra** quantitative inputs of [forward spacing](expander_forward_spacing.md#5-a-quantitative-consequence), a separate version is
\[
                   E\ge c d-C\{1+z+\exp(C\ln^{3/4}(3v))\}.       \tag{2}
\]
This proof uses [the strict damaged slope](shared_margin_damage.md#1-statement), [the local ordinary inputs](shared_margin.md#2-the-class-independent-of-n) including the three-edge margin and unit change, and [the interval addition inputs](path_sections.md#4-consecutive-prices-from-a-short-list-of-dense-sets). It makes no assumption about an interval at a specified long cap and does not claim the quantitative version from unweighted crossing alone. It is not a statement after deleting a vertex at a cost of one regardless of the new degree losses.

We give the calculation using \(S=C_\epsilon v^{\epsilon/2}\), or \(\exp(C\ln^{3/4}(3v))\) with the extra inputs. Increase the constant to have \(S\ge100\). In any individual nonbridge block of order through v with \(z'\) low sites, at distance \(d'\ge C_*(z'+S)\) the whole-block test gives every integer from \((1+\omega)d'\) through \((2+\mu)d'\), where \(\mu>0,\ 0<\omega<\mu/10\) are fixed. The block itself is the ambient graph in that invocation, so has no missing incidence in the tested domain. The lower threshold for a chosen fixed \(\omega\) can be absorbed in S. At this distance the excess is at least \(\mu d'/2\) by rounding, increasing S again if necessary.

## 2. Price each nonbridge block in one of two ways

Take the actual chain of blocks between the two ends. In its nonbridge blocks i write \(d_i,p_i\) for terminal minimum and maximum, \(h_i\) for internal bivalents excluding the two chain contacts. Each original low can pay for only a bounded number of these. An internal bivalent not low in G must have an attachment away from the chain. This attachment has an old low site away from the joint, since restoring the joint and pruning a leaf otherwise contradicts the strict test. Attachments at different such joints are disjoint. Thus \(\sum h_i=O(z)\). Similarly the number of bridges is at most the nonbridge count plus \(1+O(z)\), by charging each joint of two consecutive bridges. Every block choice combines independently with any one choice in each of the others.

When \(h_i=0\), the terminal degrees in the block are two by strict comparison, so the three-edge and ordinary margin bounds give
\[
                            p_i-2d_i\ge 1+\rho p_i
\]
for some absolute \(\rho>0\) by combining their bounds. For \(h_i>0\) omit at minimum price every block with \(p_i<A(1+h_i)\). With a sufficiently large fixed A the same margin holds on those remaining, decreasing \(\rho\), by \(p_i\ge(2+\delta)d_i-K h_i\). Indeed
\(p_i-2d_i\ge(\delta p_i-2K h_i)/(2+\delta)\).
The omitted blocks and one unit per such block cost \(O_A(z)\).

Increase A again so that each remaining block has price excess cardinality at least \(a p_i\) for one absolute \(0<a<1\). This uses the linear count at large maximum relative to \(h_i+1\) and the ordinary unit pair in the bounded clean case. This choice of a is fixed before the following extra increases of A.

Group the retained blocks by \(T\le p_i<2T\), T dyadic. For all sufficiently large fixed T and above, each price list in the group admits \(1+\lceil2/a\rceil\) consecutive values by the [bounded private test](path_sections.md#4-consecutive-prices-from-a-short-list-of-dense-sets), increasing A to cover all damaged blocks. At smaller T all retained blocks can be required clean by the same choice of A. Their menus have gcd one after translation.

For each group of at least H members, H a sufficiently large **constant**, their sum therefore contains an integer interval reaching from the sum of minima plus \(K_0 T\) to the sum of maxima minus \(K_0 T\), with \(K_0\) absolute. Use [the grouped estimate](path_sections.md#4-consecutive-prices-from-a-short-list-of-dense-sets) at the larger T. In the clean bounded case use uneven interpolation directly, since every list has a unit pair and the summed widths are at most \(1/a\) times the summed excess cardinalities. Increase \(K_0\) to an integer. Taking \(H>10(K_0+1)/\rho\), the resulting interval, **after** paying one unit per block for bridges, has excess at least \((\rho/2)\sum p_i\) in that group.

There remain \(O(H\ln(2v))\) blocks in the less populous groups. Use §1 at each with \(d_i\ge C_*(h_i+2+S)\), with the constants increased so the excess **after** paying for one bridge is at least \(\mu d_i/4\). Freeze all the others at their minimum. These minima plus one per frozen block cost
\[
                          O(z+S\ln(2v)).
\]
The implied constant at this last loss can depend on the chosen fixed power. The coefficient of the available positive excess does not.

Add all the chosen intervals and the fixed costs, still on a true simple path. The total minimum d is the sum of the \(d_i\) and all the bridges, so at most twice the sum of the paid \(d_i\) plus \(O(1+z+S\ln(2v))\), calling the variable blocks paid. We get
\[
            E\ge \tfrac12\min(\rho/2,\mu/4)d-O(1+z+S\ln(2v)).
\]
Absorb the logarithm in the target bound, in (2) increasing its absolute coefficient in the exponent. This proves (1) and (2). For bounded z, failure to achieve **one fixed small fraction** of the terminal minimum in excess at growing d implies order exceeding every fixed power of d. See [the arm consequence](path_receiver.md).

[Arithmetic tests](path_receiver_check.py) and [receipt](path_receiver_check.txt) concern the additive and fixed-count estimates, not the analytic inputs.
