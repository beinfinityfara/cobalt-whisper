# test_cobaltwhisper.py
"""
Tests for cobalt-whisper module.
"""

import unittest
from cobaltwhisper import cobalt-whisper

class Testcobalt-whisper(unittest.TestCase):
    """Test cases for cobalt-whisper class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = cobalt-whisper()
        self.assertIsInstance(instance, cobalt-whisper)
        
    def test_run_method(self):
        """Test the run method."""
        instance = cobalt-whisper()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
