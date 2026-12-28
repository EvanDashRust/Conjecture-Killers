# A finite density comparison by independent owner deletion

**Theorem, 28 December 2026 UTC.** If a nonempty finite simple graph of minimum degree at least three and no simple cycle of power-of-two length exists, let \(G\) minimize order \(n\), then size \(e\), among all such graphs. Then
\[
                  \boxed{15e+28\le28n.}
\]
This is a written proof with finite computational certificates. The comparison is at the **unrestricted** minimum. It uses neither a hypothesis about a growing sequence nor minimality in a different class. It leaves cubic graphs possible. It supplies no unrestricted order ceiling.

The earlier [all-component assignment](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/WholeComponents.md), [binary endpoint method](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/parity/Configurations.md), [real stars](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/review/RealStars.md) and [large-center question](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/incidence/FourteenPoints.md) motivate the argument. The earlier weighted density estimate and its tree classification are not inputs. The local comparison uses a random choice of **terminal set** on one fixed physical graph. In particular it never pairs all the legs of a high-degree center and then assumes that several turns there lift simultaneously. See the [obstruction](large_star.md).

## 1. A direct account

Use [the owner definitions](charged_owners.md#the-four-accounts). In brief the \(h\) high vertices, of degrees at least four, are independent. Otherwise delete an edge. The other vertices are cubic, each with at most two high neighbors, since a cubic vertex with three could be deleted. The induced cubic graph has \(a\) vertices with zero high neighbors and \(s\) other vertices called sites. Exactly \(b\) sites have two high contacts. Let \(p,\rho\) count the components and cycle rank of the cubic graph. Thus
\[
 n=h+a+s,\qquad 2e=3a+4s+b,\qquad b=a+2p-2\rho.
\]
Suppose \(h>0\). Assign each cubic component to a high owner with at most two contacts outside it. Otherwise deleting the component gives a smaller counterexample. An owner has one or two components, which form its group. Any double has degree four with two contacts in each component and none outside. With \(w\) doubles there are \(p-w\) owners, \(t=h-p+w\) free highs, and \(p-2w\) singles. The argument works for any such assignment.

In a group A and D sites meet a free vertex and V and D sites meet the owner. X sites meet neither. High contacts to other owners have no role in these letters. Write \(X_i\) for the number of X sites, \(d_i\) for the number of D sites capped at two, and put \(\delta_i=(2-b_i)_+\) at doubles with \(b_i\) owner contacts to two-high sites. At singles set \(\delta_i=0\). Denote sums of such quantities by symbols without subscript. In particular \(d=\sum d_i\) counts with a separate cap in each group.

Put \(x=2h-b\). Use the [two ordinary projections](charged_owners.md#the-four-accounts) giving
\[
             E_x=x-\delta,\qquad U=x+d-X-2w .
\]
Each is at least the deficit \(2v-e'\) of a simple 2-degenerate graph retaining all \(t\) free highs. These projections use two-edge paths with a distinct cubic middle per edge. A dyadic cycle lifts at twice its length, so order minimality gives the degeneracy assertion. In particular both accounts are at least two when \(t>0\).

## 2. A free exception

Assume \(t>0\). Keep every free high as a terminal. Each single owner is independently retained or removed from the four-edge terminal set with removal probability chosen from \(\{0,1/2\}\). Each double chooses in advance whether to stay. Let \(J\) count removed owners, \(W_i\) be an achievable four-edge weight on the actual remaining set in group \(i\), and \(g_i\) an eight-edge weight on free highs after charging two per owner promoted to a terminal in this separate projection. Define
\[
          Y=2h-2\mathbb E J-\mathbb E W,\qquad B=2t-g.
\]
Here \(W=\sum W_i,\ g=\sum g_i\). Both \(Y,B\) are at least two.

Indeed, apply the [projection proof](charged_owners.md#projection-rule-with-a-conditional-internal-vertex) with a single exception, the same specified **free** vertex in each projection. On \(m\le h\) terminals, omit its polynomial. A violation of total weight at most \(2m-2\) gives a nonzero accepted state. Every owner in the terminal set is still tested. Thus whenever an owner is used internally on a choice with no local incidence at that owner, its exterior attachments cannot be active. There are at most two such contacts, each supplying at most one incidence per state. In the four-edge tests they are either outer sites on disjoint packets or individual leaves of a real star. The eight-edge tests use only free vertices and possibly a group's own promoted owner. Different groups' internal regions remain disjoint. Every parallel pair and every dyadic simple cycle therefore lifts exactly as in the projection proof.

On active terminals we now have a simple nonempty dyadic-free graph with degrees at least three except possibly at the free exception. If that vertex is a leaf, delete it. Its neighbor remains and is the only possible bivalent. If the exception was bivalent, keep it. Without a bivalent the resulting graph is already a smaller counterexample. With one bivalent identify that vertex between two disjoint copies. This preserves simplicity, gives degree four at the identified site and degree at least three elsewhere, and each simple cycle remains in a single copy. The order is at most \(2h-1<n\) since \(4h\le2(n-h)\) by high-incidence counting. Thus either case contradicts order minimality. This proves the two-unit saving in each realized comparison, and hence also in expectation. The local tests never use the exception as an internal owner.

## 3. All groups together

Let \(p_i\) denote the **probability** of removing owner \(i\) in the four-edge comparison. Define
\[
 S_i=12\mathbb E W_i+24p_i+8a_i-4s_i+5X_i+4g_i+6\rho_i
                         -5d_i+2+4w_i+7\delta_i
\]
where \(w_i\) indicates a double. Each of the following covers its entire class with \(S_i\ge0\).

* [Clean singles](half_clean.md) use \(a_i=0\) and the ordinary path or cycle. Doubling (1) there gives this inequality since \(12K+4r=4s_i\).
* [Mixed singles](half_mixed.md) use spanning trees of arbitrary order. The proof checks the transition inequalities, then reconstructs all remaining literal trees against complementary sides. Its eight-edge tests are applied to these actual trees.
* [Doubles](half_double.md) use both components at once and either keep or delete their common owner. The additional link uses two reserved cubic leaves. The arithmetic includes every pair of surviving tree records.

In each case the local choice of probability and of the eight-edge test can be fixed using the marked component data and the common upper bound \(1/2\) on outside suppliers. These guarantees therefore hold simultaneously. Dependence of realized weights in neighboring groups does not affect their sum of expectations. A double supplies nobody else. No deletion has to be performed in the physical graph.

Now add the accounts. The exact identity is
\[
           2(28n-15e)=\sum_i S_i+7E_x+5U+12Y+4B .             \tag{4}
\]
Indeed the right side reduces to \(8a-4s+6\rho-6p+56h-12b\), hence to \(11a-4s+56h-15b\). The [coefficient check](check_owner_accounts.py) independently tests all twelve input coordinates. Each of the four global quantities is at least two by Sections 1 and 2. Thus the right side is at least 56.

## 4. Degenerate terminal sets

At \(h=0\) the graph is cubic. Square exclusion and minimum degree three imply \(3n\le\binom n2\) by counting pairs of neighbors, so \(n\ge7\). Now \(28n-15e=11n/2\).

At \(h>0,\ t=0\), let \(A\) count all contacts to a group's own owner. At every cubic vertex at most one cubic neighbor contacts that owner by square exclusion. Summing in each group counts every such incidence twice except at two-high sites, so \(2A\le s+a+b\). There are at most \(2h\) foreign contacts from owners, whence \(s+b\le A+2h\), giving \(s+b\le a+4h\). Also \(b\le2h-2\) by the two-edge projection on all high vertices. Thus
\[
  2(28n-15e)=11a-4s+56h-15b
            \ge7a+40h-11b\ge7a+18h+22 .
\]
This suffices at \(h\ge2\). When \(h=1\) there are no foreign contacts and \(b=0\), so \(s\le a\) and the first expression is at least \(7a+56\). This finishes the proof.

## Reproduction

Use Python 3.10 or newer with assertions enabled, Node.js 20 or newer and a C++20 compiler. From this directory run

~~~sh
python -B check_owner_accounts.py
node check_half_clean.js
python -B check_half_double.py
python -B check_half_price.py
c++ -O3 -std=c++20 check_half_mixed.cpp -o mixed
python -B check_half_mixed.py ./mixed
~~~

On Windows use the compiled executable name with its .exe suffix. Compare the outputs to the corresponding same-stem .txt receipts. The last script runs the compiled closure for each of the eight cases and compares every output line with [the recorded trees](half_mixed_trees.txt) before rechecking the endpoint witnesses. Running it without an executable checks only the recorded trees. The clean checker uses no external graph library. The numerical checks do not certify the written physical lifting arguments or the reductions to finite tables.

The new inequality implies that the proposed hypothesis \(15e>28n\) of the [earlier 1553 comparison](density_implication.md) cannot occur. It also bounds degree excess at surviving minima. It does not force an odd-spectrum bound, a maximum order, or an exact terminal return.
