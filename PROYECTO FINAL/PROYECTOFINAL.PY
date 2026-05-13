import time
import queue
from datetime import datetime
import os

class Proceso:
    def __init__(self, pid, nombre, burst_time):
        self.pid = pid
        self.nombre = nombre
        self.burst_time = burst_time
        self.tiempo_restante = burst_time
        self.estado = "Listo"
        self.tiempo_llegada = datetime.now()
        self.tiempo_finalizacion = None

    def __str__(self):
        return f"PID: {self.pid:2d} | {self.nombre:15} | Burst: {self.burst_time:2d} | Restante: {self.tiempo_restante:2d} | Estado: {self.estado}"


class SimuladorSO:
    def __init__(self):
        self.procesos = []
        self.pid_counter = 1
        self.cola_listos = queue.Queue()
        self.algoritmo = "FCFS"

    def limpiar_pantalla(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def crear_proceso(self):
        nombre = input("Nombre del proceso: ").strip()
        if not nombre:
            nombre = f"Proceso_{self.pid_counter}"
        
        try:
            burst = int(input("Tiempo de ráfaga (burst time): "))
            if burst <= 0:
                print(" El burst time debe ser positivo.")
                return
        except ValueError:
            print(" Ingresa un número válido.")
            return

        proceso = Proceso(self.pid_counter, nombre, burst)
        self.procesos.append(proceso)
        self.cola_listos.put(proceso)
        print(f" Proceso creado exitosamente: {proceso}")
        self.pid_counter += 1

    def mostrar_procesos(self):
        if not self.procesos:
            print("No hay procesos registrados.")
            return
        print("\n" + "="*90)
        print("                          LISTA DE PROCESOS")
        print("="*90)
        for p in self.procesos:
            print(p)
        print("="*90)

    def eliminar_proceso(self):
        self.mostrar_procesos()
        try:
            pid = int(input("\nIngrese PID del proceso a eliminar: "))
            for i, p in enumerate(self.procesos):
                if p.pid == pid:
                    if p.estado == "Ejecutando":
                        print(" No se puede eliminar un proceso que está en ejecución.")
                        return
                    self.procesos.pop(i)
                    print(f" Proceso PID {pid} eliminado correctamente.")
                    return
            print(" PID no encontrado.")
        except ValueError:
            print(" Ingresa un número válido.")

    def reiniciar_cola(self):
        """Permite volver a ejecutar los procesos sin tener que crearlos de nuevo"""
        self.cola_listos = queue.Queue()
        for p in self.procesos:
            if p.estado == "Terminado":
                p.estado = "Listo"
                p.tiempo_restante = p.burst_time
                p.tiempo_finalizacion = None
            if p.estado == "Listo":
                self.cola_listos.put(p)
        print(" Cola de procesos reiniciada.")

    def ejecutar_fcfs(self):
        if self.cola_listos.empty():
            print(" No hay procesos listos.")
            return
        
        print("\n Iniciando planificación FCFS...")
        tiempo = 0
        
        while not self.cola_listos.empty():
            proceso = self.cola_listos.get()
            proceso.estado = "Ejecutando"
            print(f"\n▶ Ejecutando: {proceso.nombre} (PID {proceso.pid})")

            for _ in range(proceso.tiempo_restante):
                print(f"   t={tiempo:2d}s → {proceso.nombre} ejecutando...")
                time.sleep(0.35)
                tiempo += 1
                proceso.tiempo_restante -= 1

            proceso.estado = "Terminado"
            proceso.tiempo_finalizacion = datetime.now()
            print(f" {proceso.nombre} FINALIZADO")

        print(f"\n Ejecución FCFS completada en {tiempo} segundos.")

    def ejecutar_round_robin(self):
        quantum = 3
        print(f"\n Iniciando Round Robin (Quantum = {quantum})...")
        tiempo = 0

        while not self.cola_listos.empty():
            proceso = self.cola_listos.get()
            if proceso.estado == "Terminado":
                continue

            proceso.estado = "Ejecutando"
            print(f"\n→ {proceso.nombre} (PID {proceso.pid}) en CPU")

            ejecutado = 0
            for _ in range(quantum):
                if proceso.tiempo_restante <= 0:
                    break
                print(f"   t={tiempo:2d} | {proceso.nombre} ejecutando...")
                time.sleep(0.4)
                tiempo += 1
                proceso.tiempo_restante -= 1
                ejecutado += 1

            if proceso.tiempo_restante > 0:
                proceso.estado = "Listo"
                self.cola_listos.put(proceso)
                print(f"   ↩ {proceso.nombre} regresa a cola (restante: {proceso.tiempo_restante})")
            else:
                proceso.estado = "Terminado"
                proceso.tiempo_finalizacion = datetime.now()
                print(f" {proceso.nombre} TERMINADO")

        print(f"\n Ejecución Round Robin completada en {tiempo} segundos.")

    def menu(self):
        while True:
            self.limpiar_pantalla()
            print("="*55)
            print("     SIMULADOR DE SISTEMA OPERATIVO")
            print("="*55)
            print(f"Algoritmo actual: {self.algoritmo}")
            print(f"Procesos totales : {len(self.procesos)}")
            print("-"*55)
            print("1. Crear proceso")
            print("2. Mostrar procesos")
            print("3. Eliminar proceso")
            print("4. Ejecutar planificación")
            print("5. Cambiar algoritmo (FCFS / Round Robin)")
            print("6. Reiniciar cola de procesos")
            print("7. Salir")
            print("="*55)

            opcion = input("\nSelecciona una opción: ").strip()

            if opcion == "1":
                self.crear_proceso()
            elif opcion == "2":
                self.mostrar_procesos()
            elif opcion == "3":
                self.eliminar_proceso()
            elif opcion == "4":
                if not self.procesos:
                    print(" No hay procesos para ejecutar.")
                elif self.algoritmo == "FCFS":
                    self.ejecutar_fcfs()
                else:
                    self.ejecutar_round_robin()
            elif opcion == "5":
                self.algoritmo = "Round Robin" if self.algoritmo == "FCFS" else "FCFS"
                print(f" Algoritmo cambiado a: {self.algoritmo}")
            elif opcion == "6":
                self.reiniciar_cola()
            elif opcion == "7":
                print(" Gracias por usar el simulador. ¡Éxito con tu proyecto!")
                break
            else:
                print(" Opción inválida.")

            input("\nPresiona Enter para continuar...")


if __name__ == "__main__":
    simulador = SimuladorSO()
    simulador.menu()