# Pass 433 addendum — Raw-menu saturation in place of the bounded-body graph census

29 December 2026 UTC. **Algorithmic tightening of Pass 433, conditional on the same earlier theorems.** The fixed departure test only needs a complete finite alphabet (with minimum-order real representatives) for the small decompositions, not an upper bound on their physical orders. We can avoid computing \(J_{B_0(s)}\) by enumerating every physical graph at successive height cutoffs. Its existence in the \(N=\infty\) case is sufficient to prove termination of the following raw-menu saturation, or the discovery of a genuine witness.

Fix the opened circumference threshold \(s\ge3\). As in Pass 433, \(B_0(s)=2\cdot3^{(s-1)^2+1}\) bounds the skeleton order of every admissible small body; parallel nodes are small. Enumerate small rigid templates up to \(B_0(s)\), but with actual opened circumference below \(s\), and parallel openings. This is a finite **logical skeleton** enumeration, not a census of expanded bodies. One may use a skeleton order threshold instead, with the corresponding finite template set. The statements below are identical.

## 1. A finite raw height round with an endogenous price cap

Begin with the empty alphabet and keep records consisting of exact raw terminal menu \(A\), integer order \(n\), and a stored real reconstruction all of whose occurrences are small. For a menu retain only the least order encountered, with immutable reconstruction. All records used as children are required to satisfy
\[
 \max A-2\min A\ge3,\qquad
 \{a,a+1\}\subseteq A\text{ for some }a.
\tag{1}
\]
These are **necessary properties** of every admissible ordinary body by [the three-edge theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/full_third.md) and [unit passages](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/unit_passage.md). They need not be assumed of a newly reconstructed raw body.

At the beginning of each round put \(P=\max(4,\max_A\max A)\) over the current alphabet, with \(P=4\) for an empty alphabet. If a real logical circuit of \(j\) edges in any candidate traverses \(k\ge P\) child bodies, use \(P\) of their unit pairs, giving a full interval of width \(P\) and excess at least \(2P-P^2\). Absorb all remaining children by their two extrema, paying their full margin \(\ge3\); keep the actual fixed joins. There are at most \(k+j\) such unit edges. The resulting explicit cycle interval has excess at least \(2k-P(P+1)-j\). Thus a genuine dyadic-free parent has
\[
        k\le\left\lfloor\frac{P(P+1)+j-3}{2}\right\rfloor
               \quad(k\ge P).
\]
If \(k<P\), the elementary bound suffices. For small roots \(j\le s-1\), including the real two-link circuit of a dipole. Every real slot lies on a circuit. It suffices to generate each slot with
\[
             q\le Q_s(P)=\left\lfloor
                      \frac{P(P+1)+s-4}{2}
                              \right\rfloor
\]
children, since this is at least \(P-1\). If a skeleton order threshold is used instead, replace \(s-1\) by the bound on its circuit length.

This arity estimate uses (1) on the **stored** children and completely real circuits. It does not presume that a new parent has physical order below \(N\). In particular it can be used before checking a new row.

At each round enumerate all small root templates with bare links and up to \(Q_s(P)\) current child records per nonbare link, exact join flags, and actual degree/contact counts. Check simplicity, bivalent degrees at the ports and full degrees elsewhere, 2-connectivity and complete physical dyadic avoidance via the real circuit sum tests. Take the exact union of all terminal-route sums. There is no parent maximum-price cap or parent order cap in this round.

For each candidate:
* If its actual menu fails (1), the actual graph of order \(n\) violates a theorem valid below \(N\). Hence \(N\le n\); this would be an unconditional finite ceiling under those written theorem inputs, with unrestricted minimum at most \(2n-1\). Recover a true witness by the resulting finite one-defect census. Do not infer the specific counterexample from the menu violation alone.
* Independently test the ordinary edge closure when simple and the fresh-bivalent closure. If a real dyadic-free one-defect graph is obtained, verify and return it.
* Otherwise if (1) holds, enter the whole menu at minimum reconstructed order. Keep previous records. Re-run all template choices whenever a menu or its stored minimum order improves.

The loop at each height is finite because the preceding alphabet is finite and all child counts are bounded. This is an exact fixed-point construction; do not truncate it at a price, order, or height chosen for convenience. A plateau in the number of menus is insufficient: require stabilization of **both** the exact menu set and the minimum orders.

## 2. Why this raw fixed point covers the licensed graph class

If a fixed point is reached, every admissible body with all occurrences small has a representative at no greater order and with identical menu. Induct on the height of its actual decomposition. Every strict child has such a representative, and these all satisfy (1). Their actual route menus are preserved so the arity bound just proved holds for the parent. Using their minimum-order real reconstructions gives a candidate in the fixed-point generator with the same external circuit tests, bivalent ports and other incidences. All internal child cycles remain safe. Its order is no greater than the original. The canonical rigid-opening recovery argument of Pass 432 and the parallel case of Pass 433 preserve the small flag. The output is either a real witness or an actual row with (1) (it cannot be a below-\(N\) violation of the necessary lemmas). At a fixed point the row has already been represented at no greater order.

The fixed point is raw: it may contain representatives at order at least \(N\). This does not matter. In the direction just used the representative is of no greater order than the actual admissible child. The regional theorem continues to be applied to the original actual root, strictly below \(N\), not to a larger raw row. The later departure and counterexample sentinel comparison is unchanged.

## 3. A terminating front end with no comparison census through every expanded order

Dovetail the raw fixed-point iteration with a separate exhaustive enumeration of one-defect graphs, e.g. checking the next integer order during each completed finite grammar round. Stop if a real witness appears. This enumeration is independent of the potentially enormous sizes of generated raw bodies.

Under the existing bounded-skeleton theorem this combined front end terminates:
* If \(N<\infty\), either saturation happens first, or the independent integer-order enumeration eventually reaches \(N\), or a direct closure or failed necessary property gives a counterexample or a finite ceiling earlier.
* If \(N=\infty\), all reconstructed small bodies are admissible. The [bounded-skeleton theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/general_pole_bound.md) bounds their actual order uniformly at the fixed \(B_0(s)\). Consequently they have only finitely many possible exact menus and order values. Menu retention is monotone (new records or strictly smaller represented order), so a fixed point is reached in finitely many rounds. The theorem's numerical order bound need not be computed.

At a fixed point let \(J=\max(4,\max_A\max A)\). This is a bound on all small admissible **terminal prices**, even if their actual physical orders are far larger than the minimum-order representatives stored. It can replace \(J_{B_0(s)}\) directly in the reserve, regional parameter, arity and ring calculations of Pass 433. Those calculations only use the raw maxima and properties (1); the sentinel comparison only needs a representative at no greater order than the original. If \(C=\infty\), the conditional order ceiling uses \(J_{\rm rep}=\max(4,\max_A n(A))\) in place of \(J\) for the physical vertex count:
\[
                  N\le\max\{B',\,1+(K-1)J_{\rm rep}\}
\]
if finite. In a minimum the reconstructed ring must have exactly the order \(N\), because any strict decrease itself contradicts the minimum.

This replaces the prior front-end nested gate requiring a census through the entire unknown physical order of **each** generated candidate. It remains finite only conditionally on the cited theorems. Large skeleton enumeration and the regional certificate are still enormous in principle. The unrestricted circumference bound, or an evaluated empty departure, remains open.

The control `Pass433SaturationControl.js` compares min-order saturation to complete finite-height derivation enumeration on synthetic menus, including hidden lower-order representatives appearing at later heights. It checks the optimization interface, not dyadic-free graph existence or the general termination theorem.
