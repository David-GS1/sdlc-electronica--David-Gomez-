from abc import ABC, abstractmethod 

class MessageParser(ABC):
    @abstractmethod
    def can_parse (self, data: bytes) -> bool:
        ...
    @abstractmethod
    def parse(self, data: bytes) -> dict:
        ...

class NMEAParser(MessageParser):
    def can_parse(self, data: bytes) -> bool:
        resultado = data.startswith(b"$GPGGA")
        return resultado
    
    def parse(self, data: bytes) -> dict:
        texto = data.decode("utf-8")
        return {"protocolo": "NMEA", "valor": texto}

class ModbusParser(MessageParser):
    def can_parse (self, data: bytes) -> bool:
        return len(data) >= 4 and not data.startswith(b"$")

    def parse(self, data: bytes) -> dict:
        return {"protocolo": "Modbus", "longitud_bytes": len(data)}

class CANParser(MessageParser):
    def can_parse(self, data: bytes):
        return data.startswith(b"CAN")
    def parse(self, data: bytes):
        return {"protocolo": "CAN", "datos": data[3:]}
