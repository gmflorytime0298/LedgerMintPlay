# test_ledgermintplay.py
"""
Tests for LedgerMintPlay module.
"""

import unittest
from ledgermintplay import LedgerMintPlay

class TestLedgerMintPlay(unittest.TestCase):
    """Test cases for LedgerMintPlay class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = LedgerMintPlay()
        self.assertIsInstance(instance, LedgerMintPlay)
        
    def test_run_method(self):
        """Test the run method."""
        instance = LedgerMintPlay()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
