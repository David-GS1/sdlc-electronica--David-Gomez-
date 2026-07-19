import threading
from collections import deque

class ThreadSafeCircularBuffer:
    def __init__(self, max_size: int = 10):
        # deque ya actúa como buffer circular automático gracias a maxlen
        self._buffer = deque(maxlen=max_size)
        # Este es nuestro candado para evitar choques entre hilos
        self._lock = threading.Lock()

    def write(self, data: bytes) -> None:
        """Agrega datos al final del buffer de forma segura."""
        with self._lock: # Aquí ponemos el candado
            self._buffer.append(data)
            pass

    def read(self) -> bytes:
        """
        Saca y devuelve el dato más antiguo del buffer de forma segura.
        Si el buffer está vacío, debe devolver un byte vacío: b""
        """
        with self._lock: # Aquí ponemos el candado
            # Tu turno: 
            # 1. Revisa si hay elementos en el buffer (puedes usar if self._buffer:)
            if self._buffer:
                return self._buffer.popleft()
            # 2. Si hay, sácalo usando self._buffer.popleft() y devuélvelo (return)
            else:
                return (b"")
            # 3. Si está vacío, devuelve b""
            pass