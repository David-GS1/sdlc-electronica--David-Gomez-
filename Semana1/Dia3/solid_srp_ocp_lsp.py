from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Protocol

@dataclass(frozen=True)
class SensorReading:
    sensor_id: str
    value: float

#EJEMPLO MAL S
class Sensor_Read_And_Save:
    def read_and_save(self, sensor_id: str, value: float) -> None:
        datos = f"{sensor_id}:{value}"
        with open("log.txt", "a") as f:
            f.write(datos)

#EJEMPLO BIEN S
class SensorReader:
    def read(self) -> float:
        return 25.0

class DataLogger:
    def save(self, data: str) -> str:
        return f"[LOG GUARDADO]: {data}"

#EJEMPLO MAL O
class BadAlertSystem:
    def send_alert(self, alert_type: str, message: str) -> str:
        if alert_type == "console":
            return f"Print: {message}"
        elif alert_type == "email":
            return f"Email enviado: {message}"
        return "Error"

#EJEMPLO BIEN O
class AlertStrategy(Protocol):
    def send(self, message: str) -> str: ...

class ConsoleAlert:
    def send(self, message: str) -> str:
        return f"Consola: {message}"

class EmailAlert:
    def send(self, message: str) -> str:
        return f"Email: {message}"

class AnomalyDetector:
    def __init__(self, alert_system: AlertStrategy, threshold: float):
        self.alert = alert_system
        self._threshold = threshold
        
    def check(self, reading: SensorReading) -> str:
        if reading.value > self._threshold:
            return self.alert.send(f"Anomalia en {reading.sensor_id}")
        return "Todo normal"


#EJEMPLO MAL
class BadBaseSensor:
    def get_value(self) -> float:
        return 0.0

class BadCameraSensor(BadBaseSensor):
    def get_value(self) -> float:
        raise NotImplementedError("Las camaras no dan float!")

#EJEMPLO BIEN L
class BaseSensor(ABC):
    @abstractmethod
    def get_value(self) -> float: ...

class TemperatureSensor(BaseSensor):
    def get_value(self) -> float:
        return 24.5

class HumiditySensor(BaseSensor):
    def get_value(self) -> float:
        return 60.0

def process_sensor(sensor: BaseSensor) -> float:
    return sensor.get_value()