# Paying the additive deficit on both types of high family

2 January 2027 UTC. Combine [the two gate witnesses](radial_gate_layers.md#1-data-and-statement) with [the remaining-price count](radial_contact_volume.md#1-statement). The argument first makes one actual marker traversal paying two large arms. In the two-label case we may sacrifice one part in order to attach the marker through the second label if necessary.

## 1. Statement

Use the rigid opening T, marker e, maximum p and number \(m_t\) of links of maximum at least t in the slot-layer proof. Let \(2\le t\le p/2\), and put
\[
           d=p-2t,\qquad K=3+d+\ln(2p).
\]
Then its witness size A satisfies
\[
                 \ln(2+A)\ll \ln K+\sqrt{(d+1)\ln K}.            \tag{1}
\]
Consequently throughout \(p/4\le t\le p/2\) the entire layer satisfies
\[
                \ln(2+m_t)\ll \ln(2p)+\sqrt{(d+1)\ln K}.         \tag{2}
\]
In particular this is polynomial in p for \(d\le C_0\ln^2(2p)/\ln\ln(8p)\) at each fixed \(C_0\). It improves the exponential dependence on d in [the additive half-layer estimate](expander_half_layer.md) when d dominates \(\ln(2p)\). Use the latter bound when d is very small. The hypotheses here include strict physical comparison, private full expansions and the treedepth and marked path inputs of the cited gate and contact calculations.

## 2. Obtain two actual approaches

Fix a witness with at least six gates, using its notation D for the nonbridge block and y for the common vertex at which we will join the two approaches. In the second case call the other common vertex z. None of these common vertices can be a marker end: the marker ends have degree three in T and would have too many genuine incidences. In the second case use for each i the chosen \(v_i,y\) passage from the proof of the witness, attaining at least t and avoiding z. The direct case uses the corresponding single slot at maximum.

In \(T-y\), which is 2-connected, join the two ends of e by disjoint approaches to different sites of D, with trivial approaches allowed. Stop at first D hits. No approach uses e since the two ends are starts. If the pieces \(U_i\) of a second witness occur, the approaches can enter one of them openly only through z: the other available contact is the gate on D. Both approaches together therefore use at most one of those open pieces. Omit it from the list of eligible targets. It is immaterial if the entrance to D occurs at that lost gate.

Choose two different gates among the eligible ones. Within D extend from the two hits disjointly to these gates in some pairing. This is possible by 2-connectivity, also with a common end, taking a trivial connection and avoiding that site in the other. The two extended approaches, denoted \(B_1,B_2\), use no y and are disjoint, still avoiding every retained piece openly. They are in \(T-e\) since D is. Joining them via the two chosen high passages through y is a single logical terminal route with disjoint actual interiors. It follows that
\[
                           |E(B_1)|+|E(B_2)|\le d
\]
since all other steps have price at least one. An approach may pass other intended gates internally. We will charge these sites explicitly.

## 3. A true residual budget to the other gates

Put in S all approach vertices, y and z when present. Thus \(|S|\le d+4\). Drop the gates in S and any one previously omitted. In each remaining component containing a gate, take a connection in D from a gate in this component to the approaches, stopping at a first hit. Such a connection exists in D by connectedness and the two first arrivals. Write w for the hit on \(B_j\) and x for its immediate predecessor. The site x belongs to D and to the given component. Use it as root there.

For any other remaining gate v in this component, take **any** simple path from x to v in that component, allowing the trivial one when x is itself the target. Use the initial part of \(B_j\) as far as w, the edge wx and this path. Close the terminal route by the designated passage from v to y and the other designated passage to the fixed gate at the end of \(B_{3-j}\), then that other approach in reverse.

This is simple. The new path avoids both approaches. In the direct case it cannot use the slots toward y. In the other case every retained open piece now has at most its single gate as an exit in the deletion. A simple path between D sites cannot go in and out through that same gate. The previously omitted piece was not used for either high passage. Even if it occurs in the new path, that path still misses every previous approach site and link. The complete route is thus a true simple terminal test with its two high prices on private material. It bounds the new path by d in logical edges.

Use [the logical contact count](radial_contact_volume.md#4-logical-form-with-private-slots) on G equal to \(T-e\). The original marker ends in S cover both losses. The targets have private tails into S, given by the prescribed passages to y, or just the direct edges. They meet S only at y since the retained interiors avoided both approaches and z. Every simple path of G costs at most \(5p\) in logical edges by the path cover of [the gate proof](radial_gate_layers.md#2-what-happens-in-a-light-side-carrying-a-mark), and every real slot price is at most p. The factor over \(|S|\) in the target count with \(D_{\rm test}=d+1\) is at most \(\exp(O(\ln K+\sqrt{(1+d)\ln K}))\). Restoring the omitted gates proves (1). Equation (2) follows directly from the layer bound there.

[Controls](radial_gate_half_check.py) and [receipt](radial_gate_half_check.txt) exercise genuine marker approaches, visits through the sacrificial piece, and replacement by each residual gate at a fixed root.
