import unittest
from inventory import check_permission, validate_quantity, update_stock


class TestInventory(unittest.TestCase):

    def test_owner_permission(self):
        self.assertTrue(check_permission("owner"))

    def test_agent_permission(self):
        self.assertTrue(check_permission("agent"))

    def test_requester_denied(self):
        self.assertFalse(check_permission("requester"))

    def test_valid_quantity(self):
        self.assertTrue(validate_quantity(10))

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            validate_quantity(-5)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            validate_quantity("ten")
    def test_empty_quantity(self):
        with self.assertRaises(ValueError):
            validate_quantity("")


if __name__ == "__main__":
    unittest.main()