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

# 1. Escaneamos archivos Python y JavaScript/TypeScript del proyecto
archivos_codigo = ""
extensiones = ["**/*.py", "**/*.js", "**/*.ts"]
ignorados = ["reproducer.py", "test_bug.py", "test_bug.js", "node_modules", "venv", "__pycache__", ".github"]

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

# 2. Le pedimos a Gemini el test de reproducción + la explicación y solución propuesta
prompt = f"""
Eres un ingeniero principal de QA y arquitectura de software.
Un usuario reportó este bug en un repositorio:
Título: {issue_titulo}
Descripción: {issue_cuerpo}

Archivos del repositorio:
{archivos_codigo}

Responde ÚNICAMENTE con un objeto JSON válido (sin bloques markdown ```json) con exactamente estas 4 claves:
1. "lenguaje": "python" o "javascript" según el archivo afectado.
2. "test_code": Código puro del test que reproduce el fallo. Si es Python usa `pytest`. Si es JavaScript usa el módulo nativo `import test from 'node:test'; import assert from 'node:assert';` y `createRequire` si necesita importar CommonJS. El test debe PASAR si el código estuviera bien, y FALLAR con el código actual.
3. "causa_raiz": Explicación breve y clara (máximo 3 líneas en español) de en qué archivo y línea ocurre el bug.
4. "solucion_sugerida": El bloque de código corregido listo para reemplazar la función dañada.
"""

print("🤖 Analizando código multi-lenguaje y sintetizando diagnóstico...")
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

texto_limpio = response.text.replace("```json", "").replace("```", "").strip()
datos = json.loads(texto_limpio)

lang = datos.get("lenguaje", lenguaje_detectado).lower()
test_filename = "test_bug.js" if lang == "javascript" else "test_bug.py"

with open(test_filename, "w", encoding="utf-8") as f:
    f.write(datos["test_code"].strip() + "\n")

with open("diagnostico_ia.json", "w", encoding="utf-8") as f:
    json.dump(datos, f, ensure_ascii=False, indent=2)

print(f"✅ Test generado en '{test_filename}' y diagnóstico guardado.")
