import unittest
from securecrypt.routes.parser import parse_route, parse_routes

class TestRoutes(unittest.TestCase):
    def test_parse_single_route(self):
        line = "GET /hello -> print('hi')"
        parsed = parse_route(line)
        self.assertEqual(parsed["method"], "GET")
        self.assertEqual(parsed["path"], "/hello")
        self.assertIn("print", parsed["action"])

    def test_parse_routes_file(self):
        content = """
        route 1:
            GET /test -> doSomething()
        route 2:
            POST /save -> saveData()
        """
        routes = parse_routes(content)
        self.assertEqual(len(routes), 2)
        self.assertTrue(any("doSomething" in r["raw"] for r in routes))

if __name__ == "__main__":
    unittest.main()
