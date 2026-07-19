import pytest
from config import UartConfig
from device import UARTDevice
from parsers import NMEAParser

def test_uart_device_connection():
    config = UartConfig(baudrate=9600)
    parser = NMEAParser()
    device = UARTDevice(config, parser)

    assert not device.is_conected

    device.connect()
    assert device.is_conected

    device.disconnect()
    assert not device.is_conected

def test_uart_device_read_not_connected():
    config = UartConfig(baudrate=9600)
    parser = NMEAParser()
    device = UARTDevice(config, parser)

    with pytest.raises(RuntimeError):
        device.read_and_parse(b"$GPGGA,datos_de_prueba")

def test_uart_device_read_and_parse():
    config = UartConfig(baudrate=9600)
    parser = NMEAParser()
    device = UARTDevice(config, parser)

    assert not device.is_conected

    device.connect()
    assert device.is_conected

    resultado = device.read_and_parse(b"$GPGGA,datos_de_prueba")
    assert resultado == {"protocolo": "NMEA", "valor": "$GPGGA,datos_de_prueba"}