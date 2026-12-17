import unittest
from lmath.errors import DimensionError,SingularMatrixError
from lmath.linalg import add_matrices,determinant,lu_factor,lu_solve,matvec,matrix_multiply,residual_norm,solve

def close(A,B,tol=1e-10):
    return len(A)==len(B) and all(len(A[i])==len(B[i]) and all(abs(A[i][j]-B[i][j])<=tol for j in range(len(A[i]))) for i in range(len(A)))

class TestLinearAlgebra(unittest.TestCase):
    def test_add(self): self.assertEqual(add_matrices([[1,2]],[[3,4]]),[[4.,6.]])
    def test_product(self): self.assertEqual(matrix_multiply([[1,2],[3,4]],[[2],[1]]),[[4.],[10.]])
    def test_matvec(self): self.assertEqual(matvec([[2,1],[1,3]],[1,2]),[4.,7.])
    def test_gauss(self):
        A,b=[[2,1],[1,3]],[5,7]; x=solve(A,b); self.assertAlmostEqual(x[0],1.6); self.assertAlmostEqual(x[1],1.8); self.assertLess(residual_norm(A,x,b),1e-10)
    def test_factorization_with_pivot(self):
        A=[[0.,2.],[1.,1.]]; L,U,p=lu_factor(A); PA=[A[p[i]][:] for i in range(2)]; self.assertTrue(close(PA,matrix_multiply(L,U)))
    def test_lu_solve(self):
        A,b=[[0.,2.],[1.,1.]],[4.,3.]; L,U,p=lu_factor(A); x=lu_solve(L,U,p,b); self.assertAlmostEqual(x[0],1.); self.assertAlmostEqual(x[1],2.); self.assertLess(residual_norm(A,x,b),1e-10)
    def test_factorization_reuse(self):
        A=[[4.,3.],[6.,3.]]; L,U,p=lu_factor(A)
        for b in ([10.,12.],[7.,9.],[1.,2.]): self.assertLess(residual_norm(A,lu_solve(L,U,p,b),b),1e-10)
    def test_det_odd_permutation(self): self.assertAlmostEqual(determinant([[0.,2.],[1.,1.]]),-2.)
    def test_det_no_permutation(self): self.assertAlmostEqual(determinant([[2.,1.],[1.,3.]]),5.)
    def test_singular(self):
        with self.assertRaises(SingularMatrixError): lu_factor([[1.,2.],[2.,4.]])
    def test_non_square(self):
        with self.assertRaises(DimensionError): lu_factor([[1.,2.,3.],[4.,5.,6.]])
    def test_inputs_unchanged(self):
        A,b=[[0.,2.],[1.,1.]],[4.,3.]; A0=[r[:] for r in A]; b0=b[:]; L,U,p=lu_factor(A); lu_solve(L,U,p,b); self.assertEqual(A,A0); self.assertEqual(b,b0)
    def test_bad_permutation(self):
        L,U,p=lu_factor([[2.,1.],[1.,3.]])
        with self.assertRaises(DimensionError): lu_solve(L,U,[0,0],[1.,2.])

if __name__=="__main__": unittest.main()
