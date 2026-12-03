import os
from google import genai

# 1. Configuramos el cliente usando tu API Key guardada en el entorno
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Falta la variable de entorno GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# 2. Leemos el reporte de error (en GitHub vendrá del Issue, aquí lo simulamos)
issue_titulo = os.environ.get("ISSUE_TITLE", "Acepta promedios negativos")
issue_cuerpo = os.environ.get(
    "ISSUE_BODY", 
    "Cuando llamo a calcular_beca con un promedio negativo como -3.5, devuelve 0 en vez de lanzar un ValueError."
)

# 3. Leemos el código fuente de nuestra app
with open("app.py", "r", encoding="utf-8") as f:
    codigo_fuente = f.read()

# 4. Le pedimos a Gemini que actúe como ingeniero de QA y escriba el test que reproduzca el fallo
prompt = f"""
Eres un ingeniero experto en QA y testing en Python usando pytest.
Un usuario reportó el siguiente bug en un repositorio:
Título: {issue_titulo}
Descripción: {issue_cuerpo}

Este es el código actual en `app.py`:
```python
{codigo_fuente}
```

Tu tarea:
Escribe ÚNICAMENTE código Python válido para un archivo `test_bug.py` usando `pytest` que importe `calcular_beca` desde `app` y pruebe exactamente el escenario reportado por el usuario.
El test debe estar diseñado para PASAR si el código funcionara según las reglas esperadas (por ejemplo, esperando que lance `ValueError` con `pytest.raises(ValueError)`), de modo que al ejecutarlo contra el código actual con bug, el test FALLE y demuestre el error.
No incluyas explicaciones ni bloques markdown (```python), solo el código puro listo para guardar y ejecutar.
"""

print("🤖 Analizando el bug y generando test de reproducción...")
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

# Limpiamos posibles marcas de markdown si el modelo las incluye
codigo_test = response.text.replace("```python", "").replace("```", "").strip()

with open("test_bug.py", "w", encoding="utf-8") as f:
    f.write(codigo_test + "\n")

print("✅ Archivo 'test_bug.py' generado con éxito:")
print("-" * 40)
print(codigo_test)
print("-" * 40)
