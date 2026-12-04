import unittest
from unittest.mock import patch

from session_guard import session_guard, start_request


class FakeClock:
    def __init__(self):
        self.callbacks = []

    def schedule_once(self, callback, delay=0):
        self.callbacks.append(callback)

    def tick(self):
        self.callbacks.pop(0)(0)


class ImmediateThread:
    def __init__(self, target, daemon=True):
        self.target = target

    def start(self):
        self.target()


class TestRequestLifecycle(unittest.TestCase):

    def setUp(self):
        self.clock = FakeClock()
        self.assertFalse(session_guard.busy)

    def tearDown(self):
        while self.clock.callbacks:
            self.clock.tick()

    @patch("threading.Thread", ImmediateThread)
    def test_pending_until_callback_completion(self):
        observed = []

        def worker():
            self.clock.schedule_once(
                lambda dt: observed.append(session_guard.busy)
            )

        start_request(worker, self.clock)

        self.assertTrue(session_guard.busy)
        self.clock.tick()
        self.assertEqual(observed, [True])
        self.assertTrue(session_guard.busy)

        self.clock.tick()
        self.assertFalse(session_guard.busy)

    @patch("threading.Thread", ImmediateThread)
    def test_multiple_operations(self):
        start_request(lambda: None, self.clock)
        start_request(lambda: None, self.clock)

        self.assertTrue(session_guard.busy)

        self.clock.tick()
        self.assertTrue(session_guard.busy)

        self.clock.tick()
        self.assertFalse(session_guard.busy)

    @patch("threading.Thread")
    def test_thread_start_failure(self, thread):
        thread.return_value.start.side_effect = RuntimeError(
            "Thread unavailable"
        )

        with self.assertRaises(RuntimeError):
            start_request(lambda: None, self.clock)

        self.assertFalse(session_guard.busy)

    @patch("threading.Thread", ImmediateThread)
    def test_handled_request_failure(self):
        errors = []

        def worker():
            try:
                raise ValueError("Simulated network failure")
            except ValueError as error:
                message = str(error)
                self.clock.schedule_once(
                    lambda dt: errors.append(message)
                )

        start_request(worker, self.clock)

        self.assertTrue(session_guard.busy)
        self.clock.tick()
        self.assertEqual(errors, ["Simulated network failure"])
        self.clock.tick()
        self.assertFalse(session_guard.busy)


if __name__ == "__main__":
    unittest.main()
