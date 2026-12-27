import unittest

from bottle import _parse_http_header


class TestHttpUtils(unittest.TestCase):

    # TODO: Move more of the low level http stuff here.

    def test_accept_header(self):
        self.assertEqual(_parse_http_header(
                'text/xml, text/whitespace ,'
                'application/params;param=value; ws = lots ;"quote"="mid\\"quote",'
                '"more\\"quotes\\"",'
                'I\'m in space!!!'),

                [('text/xml', {}),
                 ('text/whitespace', {}),
                 ('application/params', {'param': 'value', 'ws': 'lots', 'quote': 'mid"quote'}),
                 ('more"quotes"', {}),
                 ('I\'m in space!!!', {})]
        )
    def test_header_flag_attributes(self):
        # Attributes without a value (and trailing separators) must not
        # crash the fast path; the quoted path already keeps them as ''.
        self.assertEqual(_parse_http_header('text/html;level'),
                         [('text/html', {'level': ''})])
        self.assertEqual(_parse_http_header('text/html;'),
                         [('text/html', {})])
        self.assertEqual(_parse_http_header('text/html;;q=0.9'),
                         [('text/html', {'q': '0.9'})])
        self.assertEqual(_parse_http_header('text/html;q=0.9;flag'),
                         [('text/html', {'q': '0.9', 'flag': ''})])
