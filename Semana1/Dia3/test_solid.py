from solid_srp_ocp_lsp import (
    SensorReading,
    SensorReader, DataLogger, 
    ConsoleAlert, EmailAlert, AnomalyDetector,
    TemperatureSensor, HumiditySensor, process_sensor
)

# --- Tests SRP ---
def test_srp_reader():
    reader = SensorReader()
    assert reader.read() == 25.0

def test_srp_logger():
    logger = DataLogger()
    assert logger.save("Temp: 25") == "[LOG GUARDADO]: Temp: 25"

# --- Tests OCP ---
def test_ocp_console_alert():
    detector = AnomalyDetector(ConsoleAlert(), threshold=30.0)
    lectura_peligrosa = SensorReading(sensor_id="TEMP_01", value=50.0)
    resultado = detector.check(lectura_peligrosa)
    
    assert resultado == "Consola: Anomalia en TEMP_01"

def test_ocp_email_alert():
    detector = AnomalyDetector(EmailAlert(), threshold=30.0)
    lectura_peligrosa = SensorReading(sensor_id="HUM_02", value=99.0)
    
    resultado = detector.check(lectura_peligrosa)
    assert resultado == "Email: Anomalia en HUM_02"

# --- Tests LSP ---
def test_lsp_temperature():
    sensor = TemperatureSensor()
    assert process_sensor(sensor) == 24.5

def test_lsp_humidity():
    sensor = HumiditySensor()
    assert process_sensor(sensor) == 60.0