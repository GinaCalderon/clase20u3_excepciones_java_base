# Proyecto Base Sesion 20 — Excepciones en Java, Skill y Hook en Python (POO)

**Asignatura:** Programacion Orientada a Objetos (`CDS-0201`) • Unidad 3  
**Docente:** Ing. Luiggi Alexander Jalca Saltos

Completa los **4 bloques `TODO`** en `src/`, construye tu Skill y tu Hook en Python siguiendo `guia_ta_excepciones_skill_hook_poo_clase20.md` (incluida en la raiz), y gestiona tus entregas con el flujo completo de GitHub (`Issue -> rama -> commit -> Pull Request -> main`).

```bash
javac -d out src/*.java
java -cp out Main
```

Salida esperada al resolver los 4 TODO:
```text
Parseo '25': 25
[Error] Entero invalido: abc
Parseo 'abc': -1
  [Finally] Operacion 10 / 4 finalizada
Resultado: 2.50
  [Finally] Operacion 10 / 0 finalizada
Error matematico: Division por cero
Edad valida: 20
Excepcion capturada: Edad fuera de rango: -5
  [RecursoReporte] Abriendo: notas_u3.txt
  [RecursoReporte] Cerrado automaticamente: notas_u3.txt
Resumen OK de notas_u3.txt
  [RecursoReporte] Abriendo: corrupto.txt
  [RecursoReporte] Cerrado automaticamente: corrupto.txt
Recuperado de fallo: Error leyendo corrupto.txt
```
