from typing import Protocol
from dataclasses import dataclass

# Usamos la misma estructura de datos de ayer para mantener la consistencia
@dataclass(frozen=True)
class SensorReading:
    sensor_id: str
    value: float

#ISP: divide una interfaz gorda (read/write/calibrate/reset) en Readable, Writable,Calibratable
# MAL: Una interfaz "gorda" que obliga a los sensores simples a tener funciones de escritura y calibracion que no pueden usar.
class FatSensorInterface(Protocol):
    def read(self) -> float: ...
    def write(self, value: float) -> None: ...
    def calibrate(self) -> None: ...
    def reset(self) -> None: ...

#BIEN: Interfaces (Protocolos) pequenas, modulares y especificas.
class Readable(Protocol):
    def read(self) -> float: ...

class Writable(Protocol):
    def write(self, value: float) -> None: ...

class Calibratable(Protocol):
    def calibrate(self) -> None: ...

# Ahora un termometro simple solo firma el contrato de "Readable"
class SimpleThermometer:
    def read(self) -> float:
        return 24.5

# Y un actuador robotico complejo puede firmar varios a la vez
class SmartMotor:
    def read(self) -> float:
        return 1500.0 # rpm
    
    def write(self, value: float) -> None:
        pass # Logica para cambiar velocidad
        
    def calibrate(self) -> None:
        pass # Logica para buscar el punto cero


# ==========================================
# D - Dependency Inversion Principle (DIP)
# (Principio de Inversion de Dependencias)
# ==========================================

# 1. LA ABSTRACCION (El "Conector Estandar")
class DataRepository(Protocol):
    def save(self, reading: SensorReading) -> None: ...
    def get_latest(self, sensor_id: str) -> SensorReading | None: ...

# 2. LA CLASE DE ALTO NIVEL (La "Placa Base")
class DataProcessor:
    """Depende de la abstraccion, no de una implementacion concreta."""
    def __init__(self, repository: DataRepository) -> None:
        # Inyeccion de dependencias: recibimos el repositorio desde afuera
        self._repo = repository 

    def process_and_save(self, reading: SensorReading) -> None:
        # Aqui podriamos hacer filtros matematicos, promedios, etc.
        # Por ahora solo guardamos. El DataProcessor NO SABE donde se guarda.
        self._repo.save(reading)

# 3. EL DETALLE DE BAJO NIVEL (El "Modulo que conectamos")
# El "Pago del DIP": Esta clase nos permite testear sin internet ni bases de datos.
class InMemoryRepository:
    def __init__(self) -> None:
        # Simulamos una base de datos usando un simple diccionario en memoria RAM
        self._db: dict[str, SensorReading] = {}

    def save(self, reading: SensorReading) -> None:
        self._db[reading.sensor_id] = reading
        print(f"Guardado en RAM: {reading.sensor_id} -> {reading.value}")

    def get_latest(self, sensor_id: str) -> SensorReading | None:
        return self._db.get(sensor_id)