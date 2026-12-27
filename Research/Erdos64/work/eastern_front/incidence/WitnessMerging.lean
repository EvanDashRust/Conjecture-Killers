import Std

namespace Eastern.WitnessMerging

variable (n e h p s z r f rho b x a q A : Int)

theorem accounting (ord : n = s+h) (edge : q = 2*n-e)
    (cross : 2*e = 3*s + s+2*p-2*rho) (unused : f = h-p)
    (rank : b = a+2*p-2*rho) (slack : x = 2*h-b) :
    q = h+f+rho ∧ a+x = 2*f+2*rho ∧ 13*n-7*e = 7*q-n := by
  omega

theorem terminal (ord : n = s+h) (unused : f = h-p)
    (rank : p = r+z) (slack : x = 2*h-b) (edge : q = 2*n-e)
    (id : q = h+f+rho) (cross : s+2*p-2*rho ≤ A+4*r+2*z)
    (K : Int) (center : 2*A ≤ s+b+K) :
    x + 11*f + 4*z + 3*rho - K ≤ 13*n-7*e := by
  omega

theorem twoTerminal (dual center zero : Int)
    (duality : dual ≤ 1) (triple : center ≤ 3) (nonneg : 0 ≤ zero)
    (missing : dual = 1 → center = 3 → 1 ≤ zero)
    (count : 2*A-b-dual ≤ s+dual+center-zero) :
    2*A ≤ s+b+4 := by omega

theorem residual (edge : q = 2*n-e) (N excess : Int)
    (degs : x + 11*f + 4*z + 3*rho - (8*f+2*excess) ≤ 13*n-7*e)
    (pairs : x + 11*f + 4*z + 3*rho - (4*(f+z)-4+3*N) ≤ 13*n-7*e)
    (failure : 28*n < 15*e) :
    2*x+8*z+6*f+6*rho+q < 4*excess ∧
    2*x+14*f+6*rho+8+q < 6*N := by omega

end Eastern.WitnessMerging
