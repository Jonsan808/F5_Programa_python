# Programa de Gestión de Sesiones

Este proyecto es un programa en Python que permite revisar y validar sesiones registradas con base en su duración y cantidad de clics. Además, ofrece una interfaz de menú sencilla para mostrar el informe de compromiso y actualizar los datos de cualquier sesión por su ID.

## Qué hace el programa

- Clasifica cada sesión en tres niveles de compromiso: `Alto`, `Medio` y `Bajo`.
- Muestra un informe con la lista de sesiones, duración, clics y su clasificación.
- Permite actualizar la duración y los clics de una sesión existente usando su ID.

## Cómo funciona

- Una sesión se considera `Alto` si cumple con ambos criterios: duración mayor o igual a 180 segundos y clics mayores o iguales a 8.
- Una sesión se considera `Bajo` si dura menos o igual a 60 segundos o tiene 3 clics o menos.
- En todos los demás casos, la sesión queda clasificada como `Medio`.

## Uso

1. Ejecuta el archivo `Programa_python_F5.py` con Python 3.
2. Selecciona una opción del menú:
   - `1` para ver el informe de sesiones.
   - `2` para actualizar los datos de una sesión.
   - `3` para salir.
3. Si eliges actualizar una sesión, ingresa el ID del cliente y luego los nuevos valores.

## Requisitos

- Python 3.x

## Autor

- Jonathan Sanchez
- Grupo-980
- Ingeniería de Telecomunicaciones

## Nota

Este código es de autoría propia y fue desarrollado como parte de la Fase 5 - Evaluación Final POA.
