"""Helpers added on top of taptap-mqtt (xmemphis-xyz fork).

StderrPump continuously drains the stderr pipe of the taptap binary.

Upstream taptap-mqtt starts the binary with ``stderr=subprocess.PIPE`` but never
reads from it. Once the binary has written ~64 KiB of log messages to stderr
(reconnects, discarded power reports, ...), the pipe buffer is full, the next
log write blocks forever and the binary silently stops producing power reports.
Only a restart of the whole add-on helped. Draining the pipe fixes the hang and
also makes the binary's own messages visible in the add-on log.
"""

import logging
import threading
import time


class StderrPump(threading.Thread):
    """Read lines from a pipe in a background thread and forward them to a logger."""

    def __init__(self, pipe, logger: logging.Logger, prefix: str = "taptap: "):
        super().__init__(name="taptap-stderr", daemon=True)
        self.pipe = pipe
        self.logger = logger
        self.prefix = prefix
        self.lines = 0
        self.last_line_time = None

    @staticmethod
    def level_for(line: str) -> int:
        upper = line.upper()
        if " ERROR " in upper or upper.startswith("[ERROR") or "ERROR " in upper[:40]:
            return logging.ERROR
        if " WARN " in upper or upper.startswith("[WARN") or "WARN " in upper[:40]:
            return logging.WARNING
        return logging.INFO

    def run(self) -> None:
        try:
            for raw in iter(self.pipe.readline, b""):
                line = raw.decode("utf-8", errors="replace").rstrip()
                if not line:
                    continue
                self.lines += 1
                self.last_line_time = time.time()
                self.logger.log(self.level_for(line), self.prefix + line)
        except (ValueError, OSError):
            # Pipe closed while the process is being terminated
            pass


class Watchdog:
    """Tracks when the taptap binary last produced any stdout event."""

    def __init__(self, timeout: int):
        self.timeout = int(timeout)
        self.last_event = time.time()

    def reset(self) -> None:
        self.last_event = time.time()

    def feed(self) -> None:
        self.last_event = time.time()

    def expired(self, now: float = None) -> bool:
        if self.timeout <= 0:
            return False
        if now is None:
            now = time.time()
        return now - self.last_event > self.timeout

    def silent_for(self, now: float = None) -> int:
        if now is None:
            now = time.time()
        return int(now - self.last_event)
