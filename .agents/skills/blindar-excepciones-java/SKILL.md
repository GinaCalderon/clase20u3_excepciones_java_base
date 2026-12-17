
---
name: blindar-excepciones-java
description: Aplica buenas prácticas de manejo de excepciones en Java utilizando excepciones específicas, try-catch-finally y try-with-resources. Úsala al implementar, revisar o modificar código Java relacionado con errores y recursos.
---

# Skill: Blindar excepciones en Java

## Objetivo
Implementar un manejo seguro de excepciones en Java, evitando errores silenciosos y garantizando el cierre adecuado de recursos.

## 1. Uso de try-catch-finally

- Utilizar `try` para ejecutar operaciones que puedan generar excepciones.
- Utilizar `catch` para capturar y manejar excepciones específicas.
- No dejar bloques `catch` vacíos.
- Utilizar `finally` cuando se necesiten ejecutar acciones de limpieza o registro, independientemente de si ocurrió un error.

## 2. Excepciones específicas

Seleccionar la excepción según el problema:

- `NumberFormatException`: cuando un texto no puede convertirse a número.
- `ArithmeticException`: cuando ocurre un error aritmético, como una división entre cero.
- `IllegalArgumentException`: cuando un argumento recibido no cumple las condiciones esperadas.
- `IllegalStateException`: cuando un objeto se encuentra en un estado que no permite realizar una operación.

Evitar capturar excepciones genéricas como `Throwable` o `Error`.

## 3. Uso de try-with-resources

- Utilizar `try-with-resources` para trabajar con recursos que implementen `AutoCloseable`.
- Declarar el recurso dentro de los paréntesis del `try`.
- Permitir que Java cierre automáticamente el recurso al finalizar la operación.
- Capturar las excepciones específicas que puedan producirse durante la lectura o utilización del recurso.

## 4. Reglas obligatorias

Antes de guardar cualquier modificación:

1. Verificar que los bloques `catch` tengan contenido.
2. No utilizar `catch` vacíos.
3. No capturar `Throwable` ni `Error`.
4. Seleccionar excepciones específicas según la operación.
5. Utilizar `finally` cuando sea necesario ejecutar acciones independientemente del resultado.
6. Preferir `try-with-resources` para recursos `AutoCloseable`.

## 5. Verificación

Después de implementar los cambios:

- Compilar el proyecto con `javac`.
- Ejecutar las pruebas disponibles.
- Comprobar los mensajes de error y recuperación.
- Verificar que los recursos se cierren correctamente.

Si una modificación incumple estas reglas, corregirla antes de finalizar.
