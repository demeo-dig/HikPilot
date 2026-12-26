import unittest
from install import merged, SERVICE

class ServiceList(unittest.TestCase):
    def test_empty(self):
        for value in ("", "null"):
            self.assertEqual(merged(value), SERVICE)

    def test_keep_existing(self):
        other = "one/.Reader:two/.Helper"
        self.assertEqual(merged(other), other + ":" + SERVICE)

    def test_no_duplicates(self):
        for value in (SERVICE, "local.hikpilot/local.hikpilot.Pilot:one/.Reader"):
            self.assertEqual(merged(value), value)
