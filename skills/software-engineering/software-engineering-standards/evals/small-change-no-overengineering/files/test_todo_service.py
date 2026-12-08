import unittest

from todo_service import TodoService


class TodoServiceTest(unittest.TestCase):
    def test_create_and_list(self):
        svc = TodoService()
        svc.create("write report")
        self.assertEqual([t.title for t in svc.list()], ["write report"])

    def test_empty_title_rejected(self):
        with self.assertRaises(ValueError):
            TodoService().create("   ")

    def test_complete(self):
        svc = TodoService()
        t = svc.create("x")
        self.assertTrue(svc.complete(t.id).done)


if __name__ == "__main__":
    unittest.main()
