import datetime
from abc import ABC, abstractmethod

# 1. EXCEPCIONES PERSONALIZADAS (Requisito de la guía)
class ErrorGestion(Exception):
    """Clase base para excepciones del sistema."""
    pass

class ReservaInvalidaError(ErrorGestion):
    """Se lanza cuando los datos de la reserva no son correctos."""
    pass

# 2. CLASE ABSTRACTA (Requisito: Abstracción)
class Servicio(ABC):
    def __init__(self, nombre, precio_base):
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self,unidades):
        pass

# 3. HERENCIA Y POLIMORFISMO
class ServicioHospedaje(Servicio):
    def __init__(self,nombre,precio_base):
        super().__init__(nombre,precio_base) 
        
        
    def calcular_costo(self, noches):
        return self.precio_base * noches

# 4. MANEJO DE LOGS (Requisito: Registro de eventos)
def registrar_log(mensaje):
    with open("log_sistema.txt", "a") as f:
        fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{fecha}] {mensaje}\n")

# 5. ESTRUCTURA PRINCIPAL CON MANEJO DE ERRORES (Try/Except/Finally)
def ejecutar_sistema():
    print("--- Sistema de Gestión Hotelera UNAD ---")
    registrar_log("Inicio del sistema - Fase 4")
    
    try:
        # Ejemplo de lógica que puede fallar
        noches = int(input("Ingrese número de noches: "))
        if noches <= 0:
            raise ReservaInvalidaError("El número de noches debe ser mayor a cero.")
        
        hospedaje = ServicioHospedaje("Habitación Suite", 150000)
        total = hospedaje.calcular_costo(noches)
        print(f"Total a pagar por {hospedaje.nombre}: ${total}")
        registrar_log(f"Reserva exitosa: {total}")

    except ValueError:
        error_msg = "Error: Debe ingresar un número entero válido."
        print(error_msg)
        registrar_log(error_msg)
    except ReservaInvalidaError as e:
        print(f"Error de negocio: {e}")
        registrar_log(f"Excepción controlada: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")
        registrar_log(f"ERROR CRÍTICO: {e}")
    finally:
        print("Proceso finalizado. Gracias por usar el sistema.")
        registrar_log("Cierre de sesión.")

if __name__ == "__main__":
    ejecutar_sistema()
