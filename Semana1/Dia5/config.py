from dataclasses import dataclass

@dataclass(frozen = True)
class UartConfig:
    baudrate: int
    parity: str = "N"
    stop_bits: int = 1
    timeout: float = 1.0
    def __post_init__(self):
        if self.baudrate not in [9600, 19200, 115200]:
            raise ValueError("Rango erroneo")


