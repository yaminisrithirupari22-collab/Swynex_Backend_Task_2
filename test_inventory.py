import unittest
from unittest.mock import patch
from inventory import (
    load_stock,
    create_stock,
    read_stock,
    update_stock,
    delete_stock
)
class TestInventory(unittest.TestCase):

    def setUp(self):
        self.records = [
            {
                "sku": "TEST-001",
                "name": "Sample Product",
                "quantity": "10",
                "reorder_level": "3",
                "role": "agent"
            }
        ]

    def test_read_stock(self):
        self.assertEqual(len(read_stock(self.records)), 1)
    @patch("inventory.save_stock")
    def test_create_stock(self,mock_save):
        new_record = {
            "sku": "TEST-002",
            "name": "New Product",
            "quantity": "5",
            "reorder_level": "2",
            "role": "agent"
        }
        create_stock(self.records, new_record)
        self.assertEqual(len(self.records), 2)
    @patch("inventory.save_stock")
    def test_update_stock(self,mock_save):
        result = update_stock(self.records, "TEST-001", 15)
        self.assertTrue(result)
        self.assertEqual(self.records[0]["quantity"], "15")
    @patch("inventory.save_stock")
    def test_delete_stock(self,mock_save):
        result = delete_stock(self.records, "TEST-001")
        self.assertTrue(result)
        self.assertEqual(len(self.records), 0)

    def test_negative_stock(self):
        with self.assertRaises(ValueError):
            update_stock(self.records, "TEST-001", -5)
  
    def test_empty_input(self):
        with patch("inventory.INPUT_FILE", "input/empty-test.csv"):
            self.assertEqual(load_stock(), [])
if __name__ == "__main__":
    unittest.main()