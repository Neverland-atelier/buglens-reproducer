import os
import glob
from google import genai

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Falta la variable de entorno GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

issue_titulo = os.environ.get("ISSUE_TITLE", "Error reportado")
issue_cuerpo = os.environ.get("ISSUE_BODY", "")

archivos_codigo = ""
for ruta in glob.glob("**/*.py", recursive=True):
    if ruta in ["reproducer.py", "test_bug.py"] or "venv" in ruta or "__pycache__" in ruta:
        continue
    with open(ruta, "r", encoding="utf-8", errors="ignore") as f:
        archivos_codigo += f"\n--- ARCHIVO: {ruta} ---\n{f.read()}\n"

if not archivos_codigo:
    raise ValueError("No se encontraron archivos Python para analizar.")

prompt = f"""
Eres un ingeniero experto en QA y testing en Python usando pytest.
Un usuario reportó el siguiente bug en un repositorio:
Título: {issue_titulo}
Descripción: {issue_cuerpo}

Estos son todos los archivos de código del repositorio:
{archivos_codigo}

Tu tarea:
1. Identifica en qué archivo y función está el error reportado (sin importar de qué tema sea el código).
2. Escribe ÚNICAMENTE código Python válido para un archivo `test_bug.py` usando `pytest` que importe la función o clase afectada y pruebe el escenario reportado.
3. El test debe estar diseñado para PASAR si el código funcionara bien, de modo que al ejecutarlo contra el código actual con bug, el test FALLE y demuestre el error.
No incluyas explicaciones ni bloques adicionales, solo código Python puro.
"""

print("🤖 Escaneando todo el repositorio y generando test de reproducción...")
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

codigo_test = response.text.replace("```python", "").replace("```", "").strip()

with open("test_bug.py", "w", encoding="utf-8") as f:
    f.write(codigo_test + "\n")

print("✅ Test generado con éxito.")
