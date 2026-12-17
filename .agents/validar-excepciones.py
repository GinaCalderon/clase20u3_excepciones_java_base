
import json
import re
import sys


def validar_cambio(entrada):
    tool_call = entrada.get("toolCall") if isinstance(entrada.get("toolCall"), dict) else {}
    herramienta = entrada.get("tool_name") or tool_call.get("name") or ""
    parametros = entrada.get("tool_input") if isinstance(entrada.get("tool_input"), dict) else {}
    args = tool_call.get("args") if isinstance(tool_call.get("args"), dict) else {}

    ruta = (
        parametros.get("file_path")
        or parametros.get("path")
        or parametros.get("target_file")
        or args.get("Path")
        or args.get("path")
        or args.get("file_path")
        or args.get("target_file")
        or ""
    )

    partes_edits = []
    edits = args.get("Edits")
    if isinstance(edits, list):
        for edit in edits:
            if isinstance(edit, dict):
                reemplazo = edit.get("Replacement")
                if isinstance(reemplazo, str):
                    partes_edits.append(reemplazo)

    contenido_edits = "\n".join(partes_edits)

    contenido = (
        parametros.get("content")
        or parametros.get("new_content")
        or parametros.get("code")
        or args.get("Content")
        or args.get("Replacement")
        or contenido_edits
        or args.get("content")
        or args.get("new_content")
        or args.get("code")
        or ""
    )

    ruta_limpia = ruta.strip() if isinstance(ruta, str) else ""
    es_java = ruta_limpia.lower().endswith(".java")

    if ruta_limpia and not es_java:
        return True, ""

    if not isinstance(contenido, str) or not contenido.strip():
        return False, "No se recibió contenido válido para validar el cambio."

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
