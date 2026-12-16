
import unittest

from router import route_question
from structured_retriever import search_structured_data


class TestRAG(unittest.TestCase):

    def test_warnings_route(self):
        result = route_question("Show me all warnings")
        self.assertEqual(result["route"], "structured")
        self.assertEqual(result["item_type"], "warning")

    def test_decisions_route(self):
        result = route_question("What technical decisions were made?")
        self.assertEqual(result["route"], "structured")
        self.assertEqual(result["item_type"], "decision")

    def test_dependencies_route(self):
        result = route_question("Which dependencies does the project use?")
        self.assertEqual(result["route"], "structured")
        self.assertEqual(result["item_type"], "dependency")

    def test_semantic_route(self):
        result = route_question("How is the application structured?")
        self.assertEqual(result["route"], "semantic")

    def test_structured_retriever(self):
        results = search_structured_data(item_type="warning")

        self.assertGreater(len(results), 0)

        for item in results:
            self.assertEqual(item["type"], "warning")
            self.assertIn("description", item)
            self.assertIn("source_file", item)
            self.assertIn("location", item)


if __name__ == "__main__":
    unittest.main(verbosity=2)
