# Three lists of choices with repeated physical labels

2 January 2027 UTC. This is a finite additive statement for the [terminal fan with a menu of visits](expander_fan_choices.md). Choices bearing the same label cannot be selected twice. They may be kept as alternatives in every menu.

## 1. Statement

Let \(G=\mathbb Z/s\mathbb Z\), \(s\ge2\), \(0<\kappa\le1\). There are integers
\[
        t=O_\kappa(1+\ln\ln(3s)),\qquad q=O_\kappa(t^2)
\]
with the following property. At each of \(3t\) steps one may take a free zero, or one offered value bearing one label. The lists can be different at every step. Assume that in **each step**, after excluding any q or fewer labels, the remaining set V of offered values satisfies
\[
                         |V-V|\ge\kappa s,\qquad 1\in V-V.       \tag{1}
\]
Then every element of G is a sum obtained in these steps, with all used labels different. One can keep just one representative per value per label, and at most \(q+1\) labels per value per step. This thinning preserves (1) because one of those labels survives every allowed exclusion.

## 2. Near-full coverage in t steps

Set \(\alpha=\kappa/1000,\ b=\kappa(1-2\alpha)\), and take
\[
 t_0=\lceil\log_2(2+\ln s)\rceil,\qquad
 t=t_0+\lceil\log_{1+\alpha}(e/b)\rceil+2,\qquad
 q=40t^2+\lceil t/\alpha\rceil .
\]
Set aside an arbitrary forbidden list of at most \(40t^2\) labels. In any t steps the achievable set then has size at least \(0.9s\), with distinct labels and the given list excluded.
Start at \(\{0\}\). At a step let S and T denote the old and new achievable sets respecting these conditions. Clearly \(S\subseteq T\). For each \(x\in S\) fix one old realization, using at most t labels. Temporarily exclude every label used by more than \(\alpha|S|\) of these realizations. There are fewer than \(t/\alpha\) such labels. Thus the new step still supplies a set V obeying (1). Every \(v\in V\) has a representing label compatible with all but at most \(\alpha|S|\) of the chosen realizations. Consequently for each \(d=v-v'\in V-V\),
\[
                      |T\cap(T+d)|\ge (1-2\alpha)|S|.            \tag{2}
\]
Indeed use the same old x for both translates, omitting the two exceptional lists. The actual realizations of \(x+v\) and \(x+v'\) are separate, each extending by just one value.

Summing (2) yields \(|T|^2\ge bs|S|\). Starting at one this gives size at least \(bs/e\) after \(t_0\) steps. Next, if \(|T|\le(1+\alpha)|S|\), (2) implies
\[
                       |T\setminus(T+d)|\le3\alpha |T|
\]
for each such d, where the left hand side is set subtraction. The Cayley graph on differences \(V-V\) is connected since 1 is allowed. Its diameter is less than \(3/\kappa\). Along any geodesic, translates of \(V-V\) by every third site are disjoint, proving the bound by (1). The last set-subtraction bound therefore holds for **every** d in G with coefficient \(9\alpha/\kappa\). Averaging over d gives
\[
                    |T|(1-|T|/s)\le(9\alpha/\kappa)|T|,
\]
so \(|T|\ge0.9s\). If this small relative increment never occurs, the remaining multiplicative growth above \(1+\alpha\) suffices by the choice of t. This proves the assertion.
## 3. Resolving conflicts across the three batches

Take t steps apiece. In the first obtain a set \(S_1\) of at least \(0.9s\) values as above, and fix one realization per value. Call a label heavy for this batch if it occurs in more than \(s/(20t)\) of these realizations. There are fewer than \(20t^2\) heavy labels. Use the second batch excluding them, obtaining \(S_2\) and its realizations with just as much coverage. In the third batch exclude both lists of heavy labels, obtaining \(S_3\).

For a prescribed target M at least \(0.7s^2\) triples in \(S_1\times S_2\times S_3\) give its sum, by counting missing choices in the three coordinates among all \(s^2\) triples in \(G^3\) giving that target. For any two batches in order, at most \(s^2/20\) of the triples can repeat a label across the corresponding two fixed realizations. Indeed for each value of the later batch at most \(t\cdot s/(20t)\) earlier values conflict. The third coordinate is then determined. Some triple therefore uses no repeated label anywhere.

This last use of three batches permits the target to be fixed **before** resolving overlaps. A small total number of conflicting pairs cannot by itself prevent every pair at one particular sum from conflicting.
