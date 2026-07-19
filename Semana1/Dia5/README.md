# UART Driver(SOLID)

## Descripción
En este proyecto buscamos hacer un codigo de software para poder manipular dispositivos siguiendo
los principios SOLID, de modo que el codigo sea escalable sin tener que modificar lo que ya funciona.

## Instalación y Ejecución
1. Clonar el repositorio.
2. Instalar dependencias: `pip install pytest`
3. Ejecutar los tests: `pytest Semana1/Dia5/tests/ -v`

## Reflexión sobre Principios SOLID aplicados
* **Open/Closed Principle (OCP):** 
La interfaz MessageParser nos permite agregar el nuevo CANParser sin tener que modificar o romper el NMEAParser, cada clase tiene sus propias definiciones utilizando la herencia MessageParser, gracias a esto podemos seguir incluyendo traducciones sin tener que modificar las que ya teniamos

* **Dependency Inversion Principle (DIP):** 
Es mejor pasarle el Parser al UARTDevice en el constructor en lugar de crearlo adentro para mejorar la estructura del codigo sin tener que volver a codificar y entorpecer o agrandar el codigo con el que estamos trabajando actualmente.