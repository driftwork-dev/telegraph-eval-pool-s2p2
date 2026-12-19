import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'scripts'))
import validate_truth_sources as vts


class TruthSourceValidationTest(unittest.TestCase):
    def test_all_truth_sources_valid(self):
        root = pathlib.Path(__file__).resolve().parent.parent / 'truth_sources'
        files = sorted(root.glob('*.yaml'))
        self.assertGreaterEqual(len(files), 14)
        for f in files:
            self.assertEqual(vts.validate_file(f), [], f'Failed: {f.name}')

    def test_rejects_private_and_http_urls(self):
        self.assertTrue(vts.validate_url('http://api.example.com/x'))
        self.assertTrue(vts.validate_url('https://localhost/x'))
        self.assertTrue(vts.validate_url('https://127.0.0.1/x'))
        self.assertTrue(vts.validate_url('https://169.254.169.254/latest/meta-data'))
        self.assertTrue(vts.validate_url('https://user:pass@api.example.com/x'))
        self.assertEqual(vts.validate_url('https://api.gleif.org/api/v1/lei-records'), [])


if __name__ == '__main__':
    unittest.main()
