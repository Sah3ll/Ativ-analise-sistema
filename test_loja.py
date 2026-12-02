import unittest
from loja import calcular_total

class TestCalcularTotal(unittest.TestCase):
    def test_calcular_total_premium_desconto(self):
        self.assertEqual(calcular_total(250, "premium"), 225.0)
        self.assertEqual(calcular_total(200, "premium"), 180.0)

    def test_calcular_total_comum_desconto(self):
        self.assertEqual(calcular_total(300, "comum"), 285.0)
        self.assertEqual(calcular_total(350, "comum"), 332.5)

    def test_calcular_total_sem_desconto(self):
        self.assertEqual(calcular_total(150, "premium"), 150.0)
        self.assertEqual(calcular_total(299, "comum"), 299.0)

    def test_calcular_total_valor_invalido(self):
        with self.assertRaises(ValueError):
            calcular_total(-100, "premium")
        with self.assertRaises(ValueError):
            calcular_total(0, "comum")

    def test_calcular_total_tipo_cliente_invalido(self):
        with self.assertRaises(ValueError):
            calcular_total(100, "vip")
        with self.assertRaises(ValueError):
            calcular_total(200, "gold")
if __name__ == "__main__":
    unittest.main()
