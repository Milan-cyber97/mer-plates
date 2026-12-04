"""Track background operations during account switching."""

from threading import Lock


class SessionGuard:
    def __init__(self):
        self._lock = Lock()
        self._pending = 0

    def begin(self):
        with self._lock:
            self._pending += 1

    def finish(self):
        with self._lock:
            if self._pending == 0:
                raise RuntimeError("No pending session operation")
            self._pending -= 1

    @property
    def busy(self):
        with self._lock:
            return self._pending > 0


session_guard = SessionGuard()


def start_request(worker, clock):
    """Track a worker until its scheduled UI callbacks finish."""
    from threading import Thread

    session_guard.begin()

    def run():
        try:
            worker()
        finally:
            clock.schedule_once(
                lambda dt: session_guard.finish(), 0
            )

    try:
        Thread(target=run, daemon=True).start()
    except Exception:
        session_guard.finish()
        raise
