import unittest

from session_guard import SessionGuard


class TestSessionGuard(unittest.TestCase):

    def setUp(self):
        self.guard = SessionGuard()

    def test_initial_state(self):
        self.assertFalse(self.guard.busy)

    def test_pending_request(self):
        self.guard.begin()
        self.assertTrue(self.guard.busy)

    def test_completed_request(self):
        self.guard.begin()
        self.guard.finish()
        self.assertFalse(self.guard.busy)

    def test_multiple_requests(self):
        self.guard.begin()
        self.guard.begin()
        self.guard.finish()
        self.assertTrue(self.guard.busy)
        self.guard.finish()
        self.assertFalse(self.guard.busy)

    def test_unbalanced_completion(self):
        with self.assertRaises(RuntimeError):
            self.guard.finish()

        self.assertFalse(self.guard.busy)


if __name__ == "__main__":
    unittest.main()
