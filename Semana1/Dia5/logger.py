import json
from datetime import datetime

class JsonLogger:
    def log(self, event_name: str, payload: dict) -> str:
        """
        Toma un evento y un diccionario de datos, les agrega la fecha/hora actual,
        y lo convierte todo a una cadena de texto en formato JSON.
        """
        # 1. Obtenemos el timestamp actual como texto ISO 8601
        timestamp = datetime.now().isoformat()
        
        # 2. Crea un nuevo diccionario que combine todo.
        # Por ejemplo: {"time": timestamp, "event": event_name, "data": payload}
        # Tu turno: asígnalo a una variable llamada 'log_entry'
        log_entry = {"time": timestamp, "event": event_name, "data": payload}
        # 3. Convierte el diccionario a un texto JSON usando json.dumps()
        # Tu turno: retorna (return) el resultado de json.dumps(log_entry)
        return json.dumps(log_entry)