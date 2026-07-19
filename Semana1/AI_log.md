# SEMANA1 ENRADA1

## Descripción del promp
Estoy trabajando en base al siguiente codigo, al querer revisar si no hay problemas con mypy pasa pero con
ruff pasa lo siguiente
from enum import Enum, auto



class TrafficLightState(Enum):

    RED = auto(); YELLOW = auto(); GREEN = auto()



class TrafficLightFSM:

    """El estado vive dentro del objeto, no en una variable global."""

    def __init__(self) -> None:

        self._state = TrafficLightState.RED

        self._cycle_count = 0

       

    @property

    def state(self) -> TrafficLightState:

        return self._state



    def transition(self) -> TrafficLightState:

        transitions = {

            TrafficLightState.RED: TrafficLightState.GREEN,

            TrafficLightState.GREEN: TrafficLightState.YELLOW,

            TrafficLightState.YELLOW: TrafficLightState.RED,

        }

        self._state = transitions[self._state]

        self._cycle_count += 1

        return self._state



Este es el error

(.venv) davidgs@DavidGS:~/sdlc-electronica--David-Gomez-/Semana1/Dia2$ ruff check fsm_demo.py

E702 Multiple statements on one line (semicolon)

 --> fsm_demo.py:4:17

  |

3 | class TrafficLightState(Enum):

4 |     RED = auto(); YELLOW = auto(); GREEN = auto()

  |                 ^

5 |

6 | class TrafficLightFSM:

  |



E702 Multiple statements on one line (semicolon)

 --> fsm_demo.py:4:34

  |

3 | class TrafficLightState(Enum):

4 |     RED = auto(); YELLOW = auto(); GREEN = auto()

  |                                  ^

5 |

6 | class TrafficLightFSM:

  |



Found 2 errors. 

En esta primer entrada estaba apenas empezando a familiarizarme con el funcionamiento de la terminal
y no sabia las reglas que sigue python

## Solucion de la IA
Ruff te está marcando la regla E702 (Multiple statements on one line (semicolon)).

En C o C++, el punto y coma (;) es obligatorio para decirle al compilador que terminaste una instrucción, y poner varias declaraciones en una sola línea es muy común para ahorrar espacio.

En Python, el punto y coma es legal, pero está culturalmente prohibido. La filosofía de Python y su estándar oficial (PEP 8) dictan que la legibilidad es lo primero: cada instrucción debe ir en su propia línea, y el salto de línea es lo que marca el final de la instrucción.

class TrafficLightState(Enum):
    RED = auto()
    YELLOW = auto()
    GREEN = auto()

Decidi tomarla para evitar problemas en el futuro y que mi codigo funcionara de manera adecuada

# Semana 1 ENTRADA 2

## DESCRIPCION DEL PROMP 1
class Sensor_Read_And_Save():

    def read_and_save()

    datos = f"{sensor_id}:{value}"

    with open("log.txt", "a") as f:

        f.write(datos)

Intente hacer esta clase esta bien?

## Solucion de la IA
Si intentas correr tu código así, Python te va a lanzar un error de sintaxis y uno de indentación. Aquí están los ajustes:

Los dos puntos (:): Olvidaste poner los : al final de la línea del def.

El parámetro self: Al igual que en C++ existe el puntero oculto this para referirse al objeto mismo, en Python siempre debes escribir la palabra self como el primer parámetro de cualquier función que viva dentro de una clase.

Las variables de entrada: Estás usando sensor_id y value, pero la función no sabe de dónde vienen. Tienes que pedirlos como parámetros.

La indentación: Todo el contenido de la función debe llevar una sangría (espacios) hacia la derecha

class Sensor_Read_And_Save:
    def read_and_save(self, sensor_id: str, value: float) -> None:
        datos = f"{sensor_id}:{value}\n" # El \n agrega un salto de línea
        with open("log.txt", "a") as f:
            f.write(datos)

La IA propuso el siguiente codigo, decidi utilizarlo ya que la version que yo habia realizado simplemente no funcionaba, en base a este codigo generado por IA segui el mismo esquema para realizar lo demas 


## DESCRIPCION DEL PROMP 2
El siguiente error me sale al querer verificar mi codigo con mypy
(.venv) davidgs@DavidGS:~/sdlc-electronica--David-Gomez-/Semana1/Dia3$ mypy solid_srp_ocp_lsp.py
solid_srp_ocp_lsp.py:17: error: Name "SensorReading" is not defined  [name-defined]
Found 1 error in 1 file (checked 1 source file)

Este es el codigo explicame donde esta el problema y como se soluciona

from abc import ABC, abstractmethod

class AlertStrategy(ABC):
    @abstractmethod
    def send(self, message: str) -> None: ...

class AnomalyDetector:
    def __init__(self, alert: AlertStrategy, threshold: float) -> None:
        self._alert = alert
        self._threshold = threshold

    def check(self, reading: SensorReading) -> None:
        if reading.value > self._threshold:
            self._alert.send(f"Anomalia en {reading.sensor_id}")

#EJEMPLO MAL
class Sensor_Read_And_Save():
    def read_and_save(self, sensor_id: str, value: float) -> None:
        datos = f"{sensor_id}:{value}"
        with open("log.txt", "a") as f:
            f.write(datos)

## SOLUCION DE LA IA
¡Ese error de mypy es excelente! Te está protegiendo de un bug que habría colapsado tu programa en tiempo de ejecución.

El mensaje Name "SensorReading" is not defined significa que le dijiste a la función check que esperara un objeto de tipo SensorReading, pero nunca definiste qué es un SensorReading ni lo importaste en este archivo.

La IA propuso agregar la libreria faltante la cual era la causante del error anterior aparte de sugerir el siguiente cambio:

@dataclass(frozen=True)
class SensorReading:
    sensor_id: str
    value: float

con esto se soluciono el error asi que decidi implementarlo

# Semana 1 ENTRADA 3
## Descripcion del promp
despues de tener problemas al hacer la siguiente clase, decidi pedirle a la IA que me ayudara
a encontrar los errores, solamente remarcando en que parte buscar

from dataclasses import dataclass



@dataclass(frozen = True)

class uartConfig():

    baudrate: int

    parity: str

    stop_bits: int

    timeout: float



Este es el codigo que hice, recuerda no darme el codigo al menos que yo te lo pida, solo corrijeme e ilustrame donde estan los errores si es que hay

## Solucion de la IA
En tu código declaraste que parity es un texto (str), pero no le diste su valor inicial. Si lo dejas así, cada vez que uses esta clase estarás obligado a escribir los cuatro datos a mano.
Para asignar un valor por defecto en una dataclass, solo tienes que usar el signo de igual después del tipo. (Ejemplo conceptual: variable: tipo = valor). Aplica esto para que parity sea 'N', stop_bits sea 1 y timeout sea 1.0.
Actualmente, tu clase aceptaría un baudrate de 3 o de 1000000, lo cual en el mundo real rompería la comunicación de tus microcontroladores.
Dentro de tu clase (asegurándote de mantener la sangría/indentación), necesitas definir la función especial que te mencioné: def __post_init__(self):.
Adentro de esa función, debes hacer una condición (if) para revisar si self.baudrate no está dentro de una lista de valores permitidos (como 9600, 115200, etc.). Si no está, usa raise ValueError("Tu mensaje de error aquí") para detener el programa.
Es una regla no escrita pero muy estricta en Python (conocida como PEP 8): los nombres de las clases siempre deben empezar con letra mayúscula para diferenciarlas de las variables normales. Te sugiero cambiar uartConfig por UartConfig. (Los paréntesis al final del nombre de la clase los puedes quitar, en Python 3 no son necesarios al menos que vayas a heredar de otra clase).

Al aplicar lo anterior el codigo quedo de la siguiente manera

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