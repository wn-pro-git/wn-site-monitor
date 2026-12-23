import unittest
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError
from monitor import check


class MonitorTests(unittest.TestCase):
    @patch('monitor.urlopen')
    def test_success(self, opening):
        response = MagicMock()
        response.status = 200
        opening.return_value.__enter__.return_value = response
        self.assertTrue(check('https://example.com')['ok'])

    @patch('monitor.urlopen', side_effect=HTTPError('https://example.com', 503, 'Unavailable', {}, None))
    def test_http_error(self, opening):
        self.assertEqual(check('https://example.com')['status'], 503)

    @patch('monitor.urlopen', side_effect=URLError('offline'))
    def test_network_error(self, opening):
        self.assertFalse(check('https://example.com')['ok'])

    def test_reject_credentials(self):
        with self.assertRaises(ValueError):
            check('https://user:password@example.com')

    def test_reject_non_http(self):
        with self.assertRaises(ValueError):
            check('file:///example')
