"""Exact linear-arithmetic subclaims in shared_margin_transport.md.

These checks do not enumerate PA proofs and do not supply graph-theoretic
inputs or a numerical transport coefficient.
"""
import z3

R = z3.RealVal


def lo(x, y):
    return z3.If(x <= y, x, y)


def hi(x, y):
    return z3.If(x >= y, x, y)


def ab(x):
    return hi(x, -x)


def H(t, x):
    return -t + R("6/5")*lo(hi(x, -R("3/4")*t), R("3/4")*t)


def expect(label, assertions, violates):
    solver = z3.SolverFor("QF_LRA")
    solver.add(*assertions, violates)
    result = solver.check()
    print(label, result)
    if result == z3.sat:
        print(solver.model())
        raise AssertionError(label)
    assert result == z3.unsat


def active():
    d, b, p, q, m, n = z3.Reals("D B P Q M N")
    u, s, x, f, dz, dw = z3.Reals("u s x f X Y")
    uz = z3.Real("Uz")
    t = hi(u, s)
    fw, fz, uw = hi(s, x+p), x+b, hi(s, x+m)
    raw = hi(uz, uw)+lo(fz, fw)-t-2*d
    short = d-(dw-dz)
    gamma = lo(u, s)
    after = lo(uz, uw)-lo(fz, fw)
    V = lo(H(u-x, dz), H(s-f, -dz))+R("11/10")*gamma
    Vp = lo(H(uz-fz, dw), H(uw-fw, -dw))+R("11/10")*after
    data = [d > 0, b >= d, p >= 0, q >= 0, m >= p, n >= q, ab(p-q) <= b,
            m <= b+q, n <= b+p, b+p >= 2*d, b+q >= 2*d, p+q >= 2*d,
            ab(dw-dz) <= d, ab(dz) <= p, ab(dw) <= q,
            x >= 0, f >= 0, lo(x, f) == 0, u >= x, s >= f,
            uz >= u+b, uz >= s+q, uz >= f+n, raw >= 0, short >= 0]
    expect("crude active cost", data, Vp-V < -100*(d+raw+short))
    norm = data + [d == 1, raw == 0, short == 0,
                   m >= 2*ab(dz), n >= 2*ab(dw),
                   z3.Implies(p+q == 2, z3.And(m >= 1+R("3/2")*q, n >= 1+R("3/2")*p)),
                   z3.Implies(b+p == 2, p == 0), z3.Implies(b+q == 2, q == 0),
                   z3.Implies(b == 1,
                              z3.Or(z3.And(p >= 1+2*ab(dw), q >= 1+2*ab(dz)),
                                    z3.And(q >= 100, 2*ab(dw) <= q+5, 2*ab(dz) <= q+5)))]
    expect("normalized active gain", norm, Vp-V < R("1/10"))
    pers = norm + [b == 1, x == 0, t == u, uz == t+1]
    expect("positive moving discrepancy", pers, t < R("1/2"))
    expect("normalized persistent clips", pers,
           z3.Or(ab(dz) > R("3/4")*t, ab(dw) > R("3/4")*t))
    expect("normalized persistent payment", pers, t < uw-fw+R("6/5")*ab(dw))


def endpoint():
    x, y, l, t, w, c = z3.Reals("X Y L t T c")
    g = z3.Real("change_gamma")
    J0 = H(t, x)
    J1 = lo(H(t, y), H(w, -y))
    data = [l >= 0, t >= 0, w >= 0, c >= 2, y-x == l,
            ab(x) <= R("3/4")*t+c+10, ab(y) <= R("3/4")*t+c+10,
            z3.Or(w <= 8, t >= w-8+R("6/5")*ab(y)-l/20-c),
            g >= -l+w-8]
    expect("persistent endpoint cost", data,
           J1-J0+R("11/10")*g < l/20-10*(c+10))


def rung():
    a, b, u, v, x, r = z3.Reals("Fa Fb Ua Ub X r")
    t, s = hi(u, v), lo(a, b)
    w = t-hi(a, b)

    def val(u, v):
        return lo(H(u-a, x), H(v-b, -x))+R("11/10")*(lo(u,v)-s)

    data = [a >= 0, b >= 0, s == 0, u >= a, v >= b, r > 0, ab(x) <= r]
    expect("full rung", data, val(hi(u,b+r), hi(v,a+r))-val(u,v) < -R("7/2")*r)
    data += [w >= R("3/4")*r]
    expect("partial rung", data, val(hi(u,lo(r,8)), hi(v,lo(r,8)))-val(u,v) < -16)


if __name__ == "__main__":
    assert __debug__
    active()
    endpoint()
    rung()
    print("PASS. Linear implications only. No arithmetic proof-search or graph input evaluated.")
