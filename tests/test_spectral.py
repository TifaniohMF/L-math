import unittest
from mathlab.spectral import power_iteration, inverse_power_iteration, rayleigh_quotient, eigen_residual
from mathlab.errors import DimensionError

class SpectralTests(unittest.TestCase):
    def test_power_diagonal(self):
        A=[[2,0,0],[0,5,0],[0,0,9]]
        lam,v,it,res=power_iteration(A,[1,1,1],tol=1e-9)
        self.assertAlmostEqual(lam,9,places=7); self.assertLess(res,1e-9)
    def test_inverse_smallest(self):
        A=[[2,0,0],[0,5,0],[0,0,9]]
        lam,v,it,res=inverse_power_iteration(A,[1,1,1],tol=1e-9)
        self.assertAlmostEqual(lam,2,places=7); self.assertLess(res,1e-9)
    def test_shift(self):
        A=[[2,0,0],[0,5,0],[0,0,9]]
        lam,v,it,res=inverse_power_iteration(A,[1,1,1],shift=4.7,tol=1e-9)
        self.assertAlmostEqual(lam,5,places=7)
    def test_rayleigh(self):
        self.assertAlmostEqual(rayleigh_quotient([[3,0],[0,1]],[1,0]),3)
    def test_residual(self):
        self.assertAlmostEqual(eigen_residual([[3,0],[0,1]],[1,0],3),0)
    def test_non_square(self):
        with self.assertRaises(DimensionError): power_iteration([[1,2,3],[4,5,6]])

if __name__=='__main__': unittest.main()
