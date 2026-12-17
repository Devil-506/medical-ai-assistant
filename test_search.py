from unittest import TestCase
from search import DOCS, Search


class TestSearch(TestCase):
    def test_retrieval(self):
        index = Search()
        self.assertIsNone(index.find(""))
        self.assertIsNone(index.find("xyzxyz"))
        for doc in DOCS:
            result = index.find(doc["text"])
            self.assertEqual(result["id"], doc["id"])
            self.assertEqual(result["text"], doc["text"])
