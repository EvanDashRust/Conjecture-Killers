# Independent audit of the pentagon-factor argument

The reviewed version of pentagon_factor.md, beginning “Candidate finite
proof, 27 December 2026 UTC”, passes under its stated cubic spanning
pentagon factor hypothesis. No graph-level formal proof is claimed.

* A pentagon chord gives 4 with the longer arc. Parallel seams use
  \(1+1,\ 4+2,\ 3+3\) in the three cases before adding the two seams.
  A simple quotient cycle gives exactly \(2h+t+3i+j\) by disjoint
  local choices. For \(t\ge2\) the increments have no gaps. The interval
  doubles precisely when \(h\ge3t\). Direct substitution confirms all
  the cited small sizes, including \(h=7,t=3\) where 32 is the upper
  endpoint.
* The all-diagonal triangles at one site must be distinct. If only that
  site is shared, deleting the spare socket gives a four-vertex path.
  Both edges in its perfect matching cross from one old diagonal pair
  to the other. They join the excursions into a single simple cycle of
  length \(6+4\cdot2+2=16\). In the final proof only two exceptional
  triangles sharing an edge would be needed, which already give a
  quotient square.
* At a good-exit pivot before the last old bad turn the suffix bound
  \(h\ge7(r-1)+3\) is at least \(3(r+1)\) for \(r\ge2\).
  The rotation at \(q=s\) changes the turn at \(q\) to the tested
  backward one and uses a good turn at \(v\). All remaining old bad
  turns are earlier than \(q\), so their indices remain unchanged.
* In the one-bad middle case the distances add as
  \((q-p)+(m-q)\ge3+4=7\). In the all-bad triangle case a five-site
  suffix at \(p\) would give a four-site suffix at \(q\), so the
  bound really is seven. A bad exit before \(s\) then gives
  \(7r+2\ge3(r+2)\) for \(r\ge1\), with equality at one.
* The later pivot in every final comparison is internal and beyond
  the last old bad turn. The argument never needs a backward turn
  at the initial site. The two possible orders of \(A,C\), and of
  \(B,D\) in the exceptional case, are exhaustive.

The [mixed proof](independent_triangles.md) gives a separate extension
to simple quotients with independent triangle sites, plus the single
repeated triangle case. The [local price controls](check_fused_prices.py)
and [receipt](check_fused_prices.txt) also include the fused site used
when testing several doubled pairs.
