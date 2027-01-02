# The positive-spoke alternative fails without a square-root restriction

2 January 2027 UTC. **Conditional on the named estimates.** This applies directly to the physical test of [Vivian 977](https://github.com/EvanDashRust/Conjecture-Killers/blob/e6004b64f35c6039169599a8601f4a249c038958/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-977.md). It removes the need for a 3-connected remaining skeleton or the \(O(\sqrt D)\) through-spread restriction of [V979](https://github.com/EvanDashRust/Conjecture-Killers/blob/e6004b64f35c6039169599a8601f4a249c038958/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-979.md) with the additional ladder and remote-site inputs. It is a fixed-constant contradiction in the same physical core.

## 1. General form

In a common simple dyadic-free host take a connected strict core F with s,t terminals. Every site of F lies on a through path and the full through maximum is at most \(C_0D\). Let z count **all** sites below degree three in F. Suppose a site x outside F has actual connections to a set Y of distinct sites in F as follows. For each y in Y a private graph from x to y, otherwise off F, gives an actual full interval of simple path lengths of excess
\[
                               E_y\ge\epsilon D ,
\]
where \(\epsilon>0\) is fixed. The private graphs are disjoint from one another except for x. Require also a path of price at most \(C_1 D\) in each private graph. There is no requirement that it belong to the interval. Under the inputs of ReturnedMarks and LongPathSurplus and the uniform connected signed estimate, at large D
\[
                  \boxed{\quad (|Y|-1)_+D\ll_{C_0,C_1,\epsilon} z.\quad}   \tag{1}
\]
In particular if \(z\le |Y|+O(1)\), at most **one** such connection is possible.

**Proof.** The pairwise F distances of Y exceed \(2\epsilon D\), by closing each shortest path with the two independent intervals through x. Each pair also has a true outside return of cost at most \(2C_1D\). Use (1) of [ReturnedSpread](ReturnedSpread.md). The small cuts are unnecessary here. Take its proof for the single test F with boundary s,t, since the entire maximum is at most \(C_0D\). Every vertex is then within \(C_0D\) of s, and every cycle has length at most \(2C_0D\) by two disjoint approaches. There is one chain of blocks and its articulations lie on a common path of length at most \(C_0D\). This gives
\[
                             |Y|\ll 1+z/D .
\]
If at least two marks occur, take those two as actual terminals in F. By [LongPathSurplus §5](LongPathSurplus.md#5-additional-form-and-scope) the true interval excess for this pair is at least \(-\nu\,2C_0D-C_\nu(1+z)\). It must be strictly below \(-2\epsilon D\), since the exterior through x is simultaneously available to every path of F for this pair. Take \(\nu\) sufficiently small. This forces \(D\ll z\), absorbs the constant, and proves (1). In this proof the guard for the internal circumference and the external bank are on the **same** F. No conclusion about the length of an arbitrary path in a 2-connected graph is drawn from its circumference alone.

## 2. In a true rigid opening

Use V975 and V977. Delete x and the entire open parts of its incident slots, leaving the physical F, without a formal marker. The marker-completed graph is 2-connected by V977 §3. Every F site is on a true through path, by a cycle through that site and the marker in the completion. All through prices are at most \(P_U\le C_0D\). Let h count the good slots of minimum above \(D/3\). There are at most four contaminated slots. The non-x ends of the good slots are distinct skeleton sites by simplicity. Hence \(z\le h+6\), charging also the two original terminals and all other possible lost stars.

Fix R. Keep **every** good slot with proper ratio at most R, with endpoint set Y. The guarded connected signed test with \(\eta=\gamma/(2R)\) gives excess at least \(\gamma d_y/2-O_R(1)\) at its true minimum \(d_y>D/3\). Thus \(\epsilon=\gamma/8\) works for large D. If at least two such slots are present their minima are uniformly \(O_{C_0,\gamma}(D)\), since \(E_y+E_w\) must be below the distance in F and the latter is at most \(2C_0 D\). This supplies \(C_1\). Thus
\[
                 \#\{\text{moderate good slots}\}
                                   \le 1+O_R((h+6)/D).
\]
In particular if \(h\ge2\), for each fixed R and sufficiently large D **some good slot has ratio above R**, and for growing h essentially all do. The inference at bounded h uses the positive-return part of (1), not just a bounded-count estimate. These are actual private two-terminal receivers of growing minimum. A diverging price in a different slot is not being charged to them.

The physical conclusion survives a fixed number of additional low sites if all the other data of §1 hold. This does not individually extend the construction of an ordinary rigid node from a defect-bearing module. Use [StarArmCount](StarArmCount.md) for an application before taking the rigid opening, including the possible original defect. The new argument leaves genuine high-ratio slots unresolved.
