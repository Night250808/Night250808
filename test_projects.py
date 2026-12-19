import unittest
from triage import route
from monitor import alerts
from clean import reconcile
from evaluate import check


class Examples(unittest.TestCase):
    def test_route(self):
        self.assertEqual(route("printer JAM!"), "Hardware")

    def test_uncertainty(self):
        for text in ["", "printer internet", "late delivery"]:
            self.assertEqual(route(text), "Manual review")

    def test_stock(self):
        rows = [dict(sku=" a ", count=n) for n in ["1", "2", "1", "-1"]]
        self.assertEqual(reconcile(rows), ({}, ["A"], [5]))

    def test_boundary(self):
        failures = [(s, "x", "fail") for s in [0, 5, 10]]
        self.assertEqual(list(alerts(failures + [(300, "x", "ok")])), [("x", 3, 300)])
        self.assertFalse(list(alerts(failures + [(301, "x", "ok")])))

    def test_independent_users(self):
        self.assertFalse(list(alerts([(1, "x", "fail")]*3 + [(2, "y", "ok")])))

    def test_reply(self):
        self.assertEqual(check(dict(reply="OPEN   weekdays", required=["open weekdays"],
                                    forbidden=["Sunday"])), ([], []))


if __name__ == "__main__":
    unittest.main()
