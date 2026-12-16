# Guia de Trabajo Autonomo (TA) — Sesion 20: POO

**Asignatura:** Programacion Orientada a Objetos (`CDS-0201`)  
**Fecha:** Miercoles `16/12/2026` (`19:00 – 22:00` • 3 horas) | **Carga SGA:** `1.0h TA` (`Control seguro de errores + Skill y Hook en Python`)  
**Docente:** Ing. Luiggi Alexander Jalca Saltos

---

## Parte 1: Control Seguro de Errores en Java (`TODO 1..4`)

Resuelve los 4 bloques `TODO` dentro de `src/`:
1. **`ConversorSeguro.java` (`TODO 1`):** capturar `NumberFormatException` sin silenciar el error.
2. **`CalculadoraSegura.java` (`TODO 2`):** manejar `ArithmeticException` con `try-catch-finally`.
3. **`ValidadorEdad.java` (`TODO 3`):** lanzar `IllegalArgumentException` ante rangos invalidos.
4. **`LectorReporteSeguro.java` (`TODO 4`):** utilizar `try-with-resources` sobre `RecursoReporte` (`AutoCloseable`).

---

## Parte 2: Construye Tu Propia Skill y Hook en Python (`PreToolUse`)

Siguiendo el mismo esquema presentado en clase (como `.agents/punto-y-coma.py` en la Sesion 18):

1. **Crear la Skill:** `.agents/skills/blindar-excepciones-java/SKILL.md` con instrucciones para aplicar `try-catch-finally`, excepciones especificas y `try-with-resources`.
2. **Crear el Hook en Python:**
   - Archivo configurador `.agents/hooks.json` (y `.cursor/hooks.json` si usas Cursor) apuntando con `PreToolUse` (`edit_file|write_file`) a `python -u validar-excepciones.py`.
   - Archivo `.agents/validar-excepciones.py` que lea la entrada JSON desde `stdin` y responda `deny` si un cambio en `.java` introduce:
     - Un bloque `catch (...) {}` vacio.
     - Una captura generica `catch (Throwable ...)` o `catch (Error ...)`.
3. **Evidenciar las dos pruebas en tu informe PDF:**
   - **Caso bloqueado (`deny`):** solicitarle al agente mediante tu Skill agregar un `catch` vacio y capturar el mensaje `[Hook] Detuve la edicion...`.
   - **Caso permitido (`allow`):** completar los `TODO` con excepciones especificas y mostrar que el hook permite guardar normalmente.

---

## Parte 3: Flujo Completo Obligatorio en GitHub (Sesion 3h) e Informe PDF
1. Crear `Issue` en tu repositorio publico para cada `TODO` y para la configuracion de Skill + Hook.
2. Trabajar cada cambio en su propia rama, realizar `commit` y abrir `Pull Request` hacia `main`.
3. Subir el **informe PDF** (`Apellido_Nombre_Taller_S20_POO.pdf`) en Moodle con el enlace publico a tu repositorio de GitHub antes del **Domingo 20/12/2026 — 23:59**.
