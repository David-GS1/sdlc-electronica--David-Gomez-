from Clases import Reading
from Clases import SensorType


#Pasar datos a grados fahrenheit
def fahrenheit(r: Reading) -> float:
    if r.sensor_type == SensorType.TEMPERATURE:
        return (r.value * 1.8) + 32
    return r.value

#Tener un umbral para una alarma
def Umbral(r: Reading, max_temp: float) -> bool:
    if r.sensor_type == SensorType.TEMPERATURE:
        return r.value > max_temp
    return False

def lcd(r: Reading) -> str: #Ver los datos en una pantalla LCD
    if r.sensor_type == SensorType.TEMPERATURE:
        return f"Temp: {r.value: .1f} C"
    elif r.sensor_type == SensorType.HUMIDITY:
        return f"Hum: {r.value: .0f}%"
    return "error"

#Validacion de integridad, si un sensor falla manda valores de humedad por arriba del 100% lo cual indica un error
def Deteccion_De_Fallas(r: Reading) -> bool:
    if r.sensor_type == SensorType.HUMIDITY and (r.value < 0 or r.value > 100):
        return True
    if r.sensor_type == SensorType.TEMPERATURE and (r.value < -40 or r.value > 125):
        return True
    return False

#calibracion 
def calibracion(r: Reading, offset:float) -> Reading:
    valor_calibrado = r.value + offset
    return Reading(
        sensor_id=r.sensor_id,
        value= valor_calibrado,
        sensor_type=r.sensor_type
    )
    