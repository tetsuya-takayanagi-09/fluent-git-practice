import unittest

import app


class SummaryTest(unittest.TestCase):
    def test_last_line_counts_each_channel(self):
        last = app.render(app.load()).splitlines()[-1]
        self.assertEqual(last, "内訳: mail 6件、chat 4件、phone 2件")
