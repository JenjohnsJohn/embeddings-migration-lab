import unittest
import app


class Tests(unittest.TestCase):
    def test_migration(self):
        rows = {"x":[0],"a":[float("nan"),1],"b":[1]}
        self.assertEqual(app.audit(["a","b","c"],rows,2),
                         {"missing":["c"],"unexpected":["x"],"invalid":["a","b"]})
        self.assertEqual(app.audit(["a"],{"a":[1,2]},2)["invalid"], [])
