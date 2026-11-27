import unittest
from app.models.medicine import Medicine
from app.models.cart import Cart
from app.exceptions.insufficient_stock_error import InsufficientStockError


class TestCalculations(unittest.TestCase):
    def test_line_total_calculation(self):
        med = Medicine("T01", "Paracetamol 500mg", "Tablets", 25.0, 60, "N")
        self.assertEqual(round(med.price * 3, 2), 75.00)

    def test_multiple_items_subtotal_calculation(self):
        cart = Cart()
        m1 = Medicine("T01", "Paracetamol 500mg", "Tablets", 25.0, 60, "N")
        m2 = Medicine("T02", "Amoxicillin 250mg", "Tablets", 85.0, 8, "Y")
        cart.add(m1, 2)
        cart.add(m2, 1)
        self.assertEqual(cart.calculate_subtotal(), 135.00)

    def test_gst_twelve_percent_calculation(self):
        cart = Cart()
        m1 = Medicine("T01", "Paracetamol 500mg", "Tablets", 25.0, 60, "N")
        m2 = Medicine("T02", "Amoxicillin 250mg", "Tablets", 85.0, 8, "Y")
        cart.add(m1, 2)
        cart.add(m2, 1)
        self.assertEqual(cart.calculate_gst(), 16.20)

    def test_grand_total_calculation(self):
        cart = Cart()
        m1 = Medicine("T01", "Paracetamol 500mg", "Tablets", 25.0, 60, "N")
        m2 = Medicine("T02", "Amoxicillin 250mg", "Tablets", 85.0, 8, "Y")
        cart.add(m1, 2)
        cart.add(m2, 1)
        self.assertEqual(cart.calculate_grand_total(), 151.20)

    def test_totals_tuple_calculation(self):
        cart = Cart()
        m1 = Medicine("T01", "Paracetamol 500mg", "Tablets", 25.0, 60, "N")
        m2 = Medicine("T02", "Amoxicillin 250mg", "Tablets", 85.0, 8, "Y")
        cart.add(m1, 2)
        cart.add(m2, 1)
        self.assertEqual(cart.calculate_totals(), (135.00, 16.20, 151.20))

    def test_decimal_rounding_calculations(self):
        cart = Cart()
        m1 = Medicine("W01", "Vitamin C", "Wellness", 19.99, 25, "N")
        cart.add(m1, 3)
        self.assertEqual(cart.calculate_subtotal(), 59.97)
        self.assertEqual(cart.calculate_gst(), 7.20)
        self.assertEqual(cart.calculate_grand_total(), 67.17)

    def test_repeated_item_addition_quantity_and_subtotal(self):
        cart = Cart()
        m1 = Medicine("S01", "Cough Syrup 100ml", "Syrups", 70.0, 20, "N")
        cart.add(m1, 2)
        cart.add(m1, 3)
        self.assertEqual(cart.items["S01"]["quantity"], 5)
        self.assertEqual(cart.calculate_subtotal(), 350.00)

    def test_cart_item_removal_subtotal_update(self):
        cart = Cart()
        m1 = Medicine("T01", "Paracetamol 500mg", "Tablets", 25.0, 60, "N")
        m2 = Medicine("F02", "Cotton Roll 100g", "First Aid", 30.0, 15, "N")
        cart.add(m1, 2)
        cart.add(m2, 1)
        self.assertTrue(cart.remove("T01"))
        self.assertEqual(cart.calculate_subtotal(), 30.00)

    def test_stock_reduction_calculation(self):
        med = Medicine("T02", "Amoxicillin 250mg", "Tablets", 85.0, 8, "Y")
        med.reduce_stock(3)
        self.assertEqual(med.stock, 5)

    def test_insufficient_stock_error_on_exceeded_quantity(self):
        cart = Cart()
        med = Medicine("T02", "Amoxicillin 250mg", "Tablets", 85.0, 8, "Y")
        with self.assertRaises(InsufficientStockError):
            cart.add(med, 9)
        with self.assertRaises(InsufficientStockError):
            med.reduce_stock(9)


if __name__ == "__main__":
    unittest.main()