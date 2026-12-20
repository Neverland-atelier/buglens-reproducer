import os
import glob
import json
from google import genai

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Falta la variable de entorno GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

issue_titulo = os.environ.get("ISSUE_TITLE", "Error reportado")
issue_cuerpo = os.environ.get("ISSUE_BODY", "")

archivos_codigo = ""
extensiones = ["**/*.py", "**/*.js", "**/*.ts"]
ignorados = ["reproducer.py", "apply_patch.py", "test_bug.py", "test_bug.js", "tests/", "node_modules", "venv", "__pycache__", ".github"]

lenguaje_detectado = "python"

for ext in extensiones:
    for ruta in glob.glob(ext, recursive=True):
        if any(ign in ruta for ign in ignorados):
            continue
        if ruta.endswith((".js", ".ts")):
            lenguaje_detectado = "javascript"
        with open(ruta, "r", encoding="utf-8", errors="ignore") as f:
            archivos_codigo += f"\n--- ARCHIVO: {ruta} ---\n{f.read()}\n"

if not archivos_codigo:
    raise ValueError("No se encontraron archivos compatibles (.py, .js, .ts) para analizar.")

prompt = f"""
Eres un ingeniero principal de QA y arquitectura de software.
Un usuario reportó este bug en un repositorio:
Título: {issue_titulo}
Descripción: {issue_cuerpo}

Archivos del repositorio:
{archivos_codigo}

Responde en el MISMO IDIOMA en el que está escrito el Issue (español o inglés).
Genera un objeto JSON con exactamente estas 6 claves:
- "idioma": "en" si el Issue está en inglés, o "es" si está en español.
- "lenguaje": "python" o "javascript" según el archivo afectado.
- "archivo_afectado": ruta exacta del archivo con el error (ejemplo: "juego.py" o "calculadora.js").
- "test_code": Código completo y sintácticamente perfecto del test unitario (INCLUYENDO SIEMPRE la sentencia `import` o `from <modulo> import <clase_o_funcion>` arriba, para evitar `NameError`) (si es Python usa `pytest` con `def test_reproducir_bug():`; si es JavaScript usa `node:test` y `node:assert`). El test debe PASAR cuando el código esté arreglado, y FALLAR con el código actual con bug.
- "causa_raiz": Explicación clara (máximo 3 líneas, en el mismo idioma del Issue) de en qué archivo y función ocurre el bug.
- "archivo_corregido": El contenido COMPLETO y funcional del archivo afectado con el bug ya corregido (manteniendo sus demás funciones intactas).
"""

print("🤖 Analizando código, sintetizando test y preparando parche...")
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config={"response_mime_type": "application/json"},
)

datos = json.loads(response.text)

lang = datos.get("lenguaje", lenguaje_detectado).lower()
test_filename = "test_bug.js" if lang == "javascript" else "test_bug.py"

with open(test_filename, "w", encoding="utf-8") as f:
    f.write(datos["test_code"].strip() + "\n")

import difflib
archivo = datos.get("archivo_afectado", "").lstrip("./")
if os.path.exists(archivo) and datos.get("archivo_corregido"):
    with open(archivo, "r", encoding="utf-8") as orig_f:
        orig_lines = orig_f.read().splitlines()
    fixed_lines = (datos["archivo_corregido"].strip() + "\n").splitlines()
    diff_out = list(difflib.unified_diff(orig_lines, fixed_lines, fromfile=f"{archivo} (original)", tofile=f"{archivo} (patched)", lineterm=""))
    with open("patch_diff.txt", "w", encoding="utf-8") as df:
        df.write("\n".join(diff_out))

with open("diagnostico_ia.json", "w", encoding="utf-8") as f:
    json.dump(datos, f, ensure_ascii=False, indent=2)

print(f"✅ Diagnóstico y parche preparados para '{datos.get('archivo_afectado')}'.")
