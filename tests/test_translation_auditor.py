import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestTranslationAuditor(unittest.TestCase):
    def test_imports(self):
        import translation_auditor
        self.assertTrue(hasattr(translation_auditor, 'audit_translation'))

if __name__ == '__main__':
    unittest.main()
