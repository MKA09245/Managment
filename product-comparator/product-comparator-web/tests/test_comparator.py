import unittest
from src.comparator.compare import compare_products

class TestProductComparator(unittest.TestCase):

    def setUp(self):
        self.available_products = [
            {'article': '001', 'name': 'Product A', 'model': 'Model X'},
            {'article': '002', 'name': 'Product B', 'model': 'Model Y'},
        ]
        self.unavailable_products = [
            {'article': '003', 'name': 'Product C', 'model': 'Model Z'},
        ]

    def test_compare_products_available(self):
        result = compare_products(self.available_products, self.unavailable_products)
        self.assertEqual(len(result['available']), 2)
        self.assertEqual(len(result['unavailable']), 1)

    def test_compare_products_unavailable(self):
        result = compare_products(self.available_products, self.unavailable_products)
        self.assertIn({'article': '003', 'name': 'Product C', 'model': 'Model Z'}, result['unavailable'])

if __name__ == '__main__':
    unittest.main()