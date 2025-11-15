import unittest
from paiements import CarteBancaire, PayPal, Crypto

class TestPaiements(unittest.TestCase):

    def test_cb(self):
        p = CarteBancaire(100, "1234567812345678", "123")
        s = p.payer()
        self.assertIn("100", s)
        self.assertIn("CB", s)

    def test_paypal(self):
        p = PayPal(50, "test@mail.com", "t1")
        s = p.payer()
        self.assertIn("50", s)
        self.assertIn("PayPal", s)

    def test_crypto(self):
        p = Crypto(80, "WLT12345", "ETH")
        s = p.payer()
        self.assertIn("80", s)
        self.assertIn("Crypto", s)

if __name__ == "__main__":
    unittest.main()
