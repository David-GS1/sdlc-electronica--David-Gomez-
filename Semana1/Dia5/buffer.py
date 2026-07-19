import threading
from collections import deque

class ThreadSafeCircularBuffer:
    def __init__(self, max_size: int = 10):
        self._buffer: deque[bytes] = deque(maxlen=max_size)
        self._lock = threading.Lock()

    def write(self, data: bytes) -> None:
        """Agrega datos al final del buffer de forma segura."""
        with self._lock: 
            self._buffer.append(data)

    def read(self) -> bytes:
        """
        Saca y devuelve el dato más antiguo del buffer de forma segura.
        Si el buffer está vacío, debe devolver un byte vacío: b""
        """
        with self._lock: 
            if self._buffer:
                return self._buffer.popleft()
            else:
                return (b"")