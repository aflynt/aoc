import unittest
from d11 import (
    undo_sub,
    undo_add,
    do_cond_gt_add,
    undo_cond_gt_add
    )

class Test_undos(unittest.TestCase):

    def test_undo_sub(self):
        x   = 1538
        an  = 2026
        anp = -488
        an_res = undo_sub(anp, x, 0)
        self.assertEqual(an, an_res)
    def test_undo_add(self):
        x   = -359
        an  = 2385
        anp = 2026
        an_res = undo_add(anp, x, 0)
        self.assertEqual(an, an_res)
    def test_undo_add2(self):
        x   =  513
        an  = 1039
        anp = 1552
        an_res = undo_add(anp, x, 0)
        self.assertEqual(an, an_res)
    def test_do_cond_gt_add(self):
        anp_res1 = do_cond_gt_add(199,10,200)
        self.assertEqual(199, anp_res1)
        anp_res2 = do_cond_gt_add(201,10,200)
        self.assertEqual(211, anp_res2)
        anp_res3 = do_cond_gt_add(200,10,200)
        self.assertEqual(200, anp_res3)
    def test_undo_cond_gt_add(self):
        # anp_res1 = do_cond_gt_add(199,10,200)
        self.assertEqual(199, undo_cond_gt_add(anp=199, x=10, y=200))
        self.assertEqual(200, undo_cond_gt_add(anp=200, x=10, y=200))
        self.assertEqual(201, undo_cond_gt_add(anp=211, x=10, y=200))
        # anp_res2 = do_cond_gt_add(201,10,200)
        # self.assertEqual(211, anp_res2)
        # anp_res3 = do_cond_gt_add(200,10,200)
        # self.assertEqual(200, anp_res3)

if __name__ == '__main__':
    unittest.main()