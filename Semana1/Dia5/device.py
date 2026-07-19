from parsers import MessageParser
from config import UartConfig

class UARTDevice:
    def __init__(self, config: UartConfig, parse: MessageParser):
        self.config = config
        self.parse = parse
        self.is_conected = False

    def connect(self) -> None:
        self.is_conected = True

    def disconnect(self) -> None:
        self.is_conected = False
    
    def read_and_parse(self, raw_data: bytes) -> dict:
        if self.is_conected == False:
            raise RuntimeError("EL DISPOSITIVO NO ESTA CONECTADO")
        if self.parse.can_parse(raw_data):
            return self.parse.parse(raw_data)
        else:
            raise ValueError("Datos no reconocidos")