# Pass 723 — paired-edge endpoints pay for compressed regions

1 January 2027 UTC. **Erdős #64 remains OPEN.** We extend the eligible endpoint bank of [Pass 722](Pass-722.md) to include both ends of residual paired-service edges, including a collision case in which two endpoints are service mates. The resulting stronger bound is
$$
                     e_H(U)\ge {31\over24}|U|-47|\partial U|.
$$
This is a genuine improvement from 9/7 to 31/24 (approximately 1.291667); it is a conditional one-layer expansion theorem for low-density sets, not an unconditional vertex or radius bound.

## Setup

As in Pass 722, H is a true order-minimum in the full or one-defect class, edge-minimized after minimizing order. For every nonempty proper induced U, write u=|U|, B=∂U, b=|B|≥1. Use the same actual sets L,T,Y, the isolated T count t0, paired-served high set P of order p, and Y'=Y\P. Write y=|Y|, X=Σ_Y(d_U−2), s=Σ_P(d_U−3), D=Σ_L(2−d_U). In particular
$$
y\le X,\quad 0\le s\le X-y,\quad e_H(U)=u+(X-D)/2,\quad D\le6b,
\qquad p\ge u-y-t_0-47b.
$$
From Pass 719's actual small-T recipient incidence count, \(2t_0+t_1\le y+29b\); since \(t_0+t_1\ge u-y-18b\), it follows that \(t_0\le 2y-u+47b\).

By Pass 722 delete F of order≤18b from P, so P0=P\F consists only of isolated vertices, two-vertex paths, and three-vertex paths with service-mated endpoints. Let m2 and m3 count the vertices in components of orders two and three respectively. Thus
$$
2e_H(P_0)=m_2+\tfrac43m_3,\qquad e_H(P)-e_H(P_0)\le152b.
$$
The ordinary P services have length two via the site's own T and length three via its T and its paired T. The partial service mate matching identifies the two P sites sharing one T pair. All projections use actual disjoint open supports, not logical edges.

## 1. Extend the eligible endpoint bank

Call an end of a residual P2 or P3 eligible if it has induced degree three, no neighbor in L, long T or a skipped defect, and no P-neighbor in F. It has one mandatory ordinary paired T edge, one residual P0 edge, and exactly one further Y' neighbor. The ineligible count is at most s+89b: exactly as Pass 722 §4, the high sites in P0 and the excess charged on F are disjoint, the original cubic budget on F is ≤54b, and other exclusions cost ≤35b. Hence at least
$$
                          m_2+\tfrac23m_3-s-89b
$$
eligible endpoints have a true unique recipient in Y'.

For every Y' recipient z of at least two eligible endpoints choose two a,c. There are two cases.

* If a,c are not service mates, use their genuine length-three services and the path a,z,c, making a real path of length eight.
* If a,c are mates, neither can be an end of a residual P3: in that case its mate is the other end of that same triple, and their shared recipient makes a square. They also cannot be adjacent (the paired T connection would make a square). Thus they belong to two distinct P2 components. Let d be the actual residual P2 partner of a. Use the path d,a,z,c, preceded by the length-three service from d and followed by the length-two service from c. This again has actual length eight. The service starts d,c are nonmates, because c's mate is a. Their service interiors are disjoint, and the path through P0 and Y' is simple.

In both cases the two exterior endpoints must be distinct (otherwise the same support would close a forbidden eight-cycle). One candidate is chosen per collision recipient. A residual component has at most two eligible endpoints, each with a unique recipient. A candidate uses vertices of at most two residual components, so there are at most two other candidates that can overlap in P0. A service start belongs to such a component and can occur in at most two candidates. Thus each T-pair is used by at most four candidates in total and each candidate uses at most two T-pairs. At most six other candidates can overlap in its T interiors. Recipient vertices are all distinct, and no one of them is a P0 or T site. The conflict graph has maximum degree at most eight. Take an independent ninth; its power-eight projection on B has at most 2b edges by genuine minimum order. Therefore at most 18b recipients have multiple eligible endpoints.

Each such recipient contributes at most \(d_U-1=2+(d_U-3)\) excess eligible incidences, so total excess over one per recipient is at most \(36b+X-y-s\). Let Z0 be Pass 722's isolated-service recipients having no P-neighbor; no eligible incidence can meet Z0. Consequently
$$
m_2+\tfrac23m_3\le X-p-|Z_0|+125b .
$$
Using Pass 722 (7), \( |Z_0|\ge t_0-3s-34b\), this is the new key inequality
$$
 \boxed{2e_H(P_0)-\tfrac23m_3\le X-p-t_0+3s+159b.} \tag{E}
$$
This counts physical P2 sites that were not priced by the eligible P3 bank. The special mate repair is necessary: taking both length-three services in the mated case would reuse the same T interiors and would not be a valid path.

## 2. Two inequalities from the endpoint census

Pass 722 (9) with the removal estimate gives
$$
2e_H(P_0)\ge 5p-2y+4t_0-X-4s-412b.
$$
Compare to (E):
$$
\tfrac23m_3\ge6p-2y+5t_0-2X-7s-571b.
$$
Substitute the lower bound on p and round the boundary loss upwards:
$$
 \boxed{3X+12y+\tfrac32t_0+\tfrac{21}2s+m_3\ge9u-1280b.} \tag{L}
$$

Next use the **joint** W+Z0 degree estimate from Pass 722 §5, subtracting at most 304b in twice the internal edge count:
$$
2e_H(P_0)\ge5p+4t_0+\tfrac43m_3-5X+2y-5s-682b.
$$
Again compare to (E), obtaining
$$
6p+5t_0+\tfrac23m_3\le6X-2y+8s+841b.
$$
Substituting the same p bound yields
$$
 \boxed{9X+6y+\tfrac32t_0+12s-m_3\ge9u-1685b.} \tag{U}
$$
Both inequalities retain the genuine high excess s; neither assumes bounded degrees or discards high degree incidence.

## 3. Exact nonnegative certificate

Multiply \(X-y\ge0\) by 3; \(2y-t_0\ge u-47b\) by 6; \(X-y-s\ge0\) by 45; and (L) and (U) each by 2. The coefficients of y,t0,s,m3 all cancel, producing
$$
72X\ge42u-6212b,\qquad
e_H(U)\ge \tfrac{31}{24}u-(6212/144+3)b\ge\tfrac{31}{24}u-47b.
$$
No numerical solver is required to certify the inequality. In particular
$$
e_H(U)\le(31/24-\alpha)u \quad\Rightarrow\quad |N_H[U]|\ge(1+\alpha/47)u.
$$
For a genuine ball before eccentricity, the exterior is exactly the next sphere. At internal density 9/7 this improves the previous vacuous bound to expansion by at least \(1/7896\) of the ball volume, since \(31/24-9/7=1/168\). Equality in the boundary-free coefficient system requires \(X=y=7u/12, t_0=u/6, s=m_3=0\) (all five certificate inequalities are tight). Thus a potential extremal low-growth regime is forced toward cubic high recipients, isolated T service sites, and residual two-vertex components rather than P3s. The next attack should exploit the actual incidence between eligible P2 endpoints and isolated-service recipients in that limiting regime, including the exceptional mated collisions. 

This is still not an all-root growth theorem for arbitrary balls: higher internal-density balls remain an obstacle. Radius≥6, the five p5 configurations, unrestricted order/circumference ceiling and the conjecture remain unchanged. [Controls](check_pass_723.js) and [receipt](check_pass_723.txt) check the genuine path layouts and the exact loss certificate, not an end-to-end Lean proof.
