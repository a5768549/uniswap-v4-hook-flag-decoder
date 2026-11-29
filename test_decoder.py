import unittest
from decoder import decode_address


class TestDecoder(unittest.TestCase):
    def test_before_and_after_swap(self):
        # BEFORE_SWAP (0x0080) | AFTER_SWAP (0x0040) = 0x00c0
        res = decode_address("0x000000001234567890abcdef1234567890ab00c0")
        names = [f["name"] for f in res["active_flags"]]
        self.assertEqual(names, ["BEFORE_SWAP", "AFTER_SWAP"])
        self.assertFalse(res["has_return_delta_custody_flags"])
        self.assertEqual(res["leading_zero_hex_chars"], 8)
        self.assertGreater(res["calldata_gas_saved_per_tx"], 48)

    def test_return_delta_flagged(self):
        res = decode_address("0x0000000000000000000000000000000000000088")
        self.assertTrue(res["has_return_delta_custody_flags"])
        self.assertEqual(res["flags_hex"], "0x0088")

    def test_invalid_address(self):
        with self.assertRaises(ValueError):
            decode_address("0x1234")


if __name__ == "__main__":
    unittest.main()
