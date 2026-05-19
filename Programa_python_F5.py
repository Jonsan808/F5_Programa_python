# ============================================================
# Nombre del estudiante: Jonathan Sanchez
# Grupo: Grupo – 980
# Programa: Ingeniería de Telecomunicaciones
# Código Fuente: Autoría propia
# ============================================================

from typing import List

# ------------------------------------------------------------
# CONSTANTES DE UMBRAL
# ------------------------------------------------------------
# Estas constantes definen los límites que usamos para clasificar
# una sesión como de compromiso Alto, Medio o Bajo.
DURACION_ALTA = 180
CLICKS_ALTO = 8
DURACION_BAJA = 60
CLICKS_BAJA = 3

# Ejemplo de uso:
# 1) Selecciona la opción 1 para ver el informe de sesiones.
# 2) El programa muestra cada sesión y su clasificación.
# 3) Si eliges opción 2, puedes cambiar la duración y los clics de una sesión.
# 4) Después de actualizar, vuelve a la opción 1 para ver los nuevos resultados.

# ------------------------------------------------------------
# FUNCIÓN DE CLASIFICACIÓN
# ------------------------------------------------------------
def calcular_clasificacion_compromiso(duracion: int, clics: int) -> str:
    """Determina si una sesión es Alto, Medio o Bajo."""
    if duracion >= DURACION_ALTA and clics >= CLICKS_ALTO:
        return "Alto"
    if duracion <= DURACION_BAJA or clics <= CLICKS_BAJA:
        return "Bajo"
    return "Medio"

# ------------------------------------------------------------
# VISUALIZACIÓN DE DATOS
# ------------------------------------------------------------
def generar_informe(sesiones: List[List[int]]) -> None:
    """Imprime en pantalla una tabla con cada sesión y su clasificación."""
    print("\n{:<12} | {:<12} | {:<8} | {:<15}".format(
        "ID Cliente", "Duración(s)", "Clics", "Clasificación"
    ))
    print("-" * 60)

    for sesion in sesiones:
        id_cliente, duracion, clics = sesion
        clasificacion = calcular_clasificacion_compromiso(duracion, clics)
        print("{:<12} | {:<12} | {:<8} | {:<15}".format(
            id_cliente, duracion, clics, clasificacion
        ))

# ------------------------------------------------------------
# ENTRADA Y VALIDACIÓN DE DATOS
# ------------------------------------------------------------
def solicitar_entero(prompt: str) -> int:
    """Pide un número entero positivo al usuario y valida la entrada."""
    while True:
        try:
            valor = int(input(prompt))
            if valor < 0:
                print("El valor debe ser positivo o cero. Intente de nuevo.")
                continue
            return valor
        except ValueError:
            print("Error: ingrese solo números enteros. Ejemplo: 120")

# ------------------------------------------------------------
# ACTUALIZACIÓN DE DATOS
# ------------------------------------------------------------
def actualizar_sesion(sesiones: List[List[int]]) -> None:
    """Busca una sesión por su ID y permite cambiar su duración y sus clics."""
    print("\n--- ACTUALIZAR SESIÓN ---")
    id_buscar = solicitar_entero("Ingrese el ID del cliente a modificar: ")

    encontrado = False
    for sesion in sesiones:
        if sesion[0] == id_buscar:
            encontrado = True
            print(f"Cliente encontrado: ID {sesion[0]} | Duración actual: {sesion[1]}s | Clics actuales: {sesion[2]}")

            nueva_duracion = solicitar_entero("Nueva duración (segundos): ")
            nuevos_clics = solicitar_entero("Nuevos clics: ")

            sesion[1] = nueva_duracion
            sesion[2] = nuevos_clics
            print("¡Datos actualizados correctamente!")
            break

    if not encontrado:
        print("No se encontró ningún cliente con ese ID.")

# ------------------------------------------------------------
# CONTROL PRINCIPAL (MENÚ)
# ------------------------------------------------------------
def ejecutar_programa() -> None:
    """Muestra el menú principal y mantiene el programa en ejecución."""
    sesiones = [
        [101, 200, 10],
        [102, 50, 2],
        [103, 120, 5],
        [104, 190, 9],
        [105, 30, 1],
    ]

    while True:
        print("\n--- SISTEMA DE GESTIÓN DE SESIONES ---")
        print("1. Ver informe de sesiones")
        print("2. Actualizar datos de una sesión")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            generar_informe(sesiones)
        elif opcion == '2':
            actualizar_sesion(sesiones)
        elif opcion == '3':
            print("Finalizando sistema. Hasta luego.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    ejecutar_programa()
