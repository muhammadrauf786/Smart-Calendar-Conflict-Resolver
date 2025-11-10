import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestCalendarAgent(unittest.TestCase):
    def test_imports(self):
        import calendar_agent
        self.assertTrue(hasattr(calendar_agent, 'load_schedule'))
        self.assertTrue(hasattr(calendar_agent, 'resolve_conflict'))

if __name__ == '__main__':
    unittest.main()
