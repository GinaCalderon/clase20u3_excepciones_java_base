
import json
import re
import sys


def validar_cambio(entrada):
    herramienta = entrada.get("tool_name", "")
    parametros = entrada.get("tool_input", {})

    ruta = (
        parametros.get("file_path")
        or parametros.get("path")
        or parametros.get("target_file")
        or ""
    )

    contenido = (
        parametros.get("content")
        or parametros.get("new_content")
        or parametros.get("code")
        or ""
    )

    if not ruta.lower().endswith(".java"):
        return True, ""

    # Detectar bloques catch vacíos.
    catch_vacio = re.search(
        r"catch\s*\([^)]*\)\s*\{\s*\}",
        contenido
    )

    if catch_vacio:
        return False, "Se detectó un bloque catch vacío."

    # Detectar capturas genéricas no permitidas.
    captura_generica = re.search(
        r"catch\s*\(\s*(Throwable|Error)\s+\w+\s*\)",
        contenido
    )

    if captura_generica:
        return False, "Se detectó una captura genérica no permitida."

    return True, ""


def main():
    try:
        entrada = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        print(json.dumps({
            "decision": "deny",
            "reason": "No se pudo interpretar la entrada JSON."
        }))
        return

    permitido, motivo = validar_cambio(entrada)

    if permitido:
        print(json.dumps({
            "decision": "allow"
        }))
    else:
        print(json.dumps({
            "decision": "deny",
            "reason": "[Hook] Detuve la edicion: " + motivo
        }))


if __name__ == "__main__":
    main()
