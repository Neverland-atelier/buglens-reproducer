# 🔍 BugLens — Reproductor Automático de Bugs y Auto-Fix con IA

**BugLens** es una *GitHub Action* lista para producción que transforma reportes de errores escritos en lenguaje natural (Issues) en **pruebas unitarias ejecutables (`pytest` / `node:test`)**, identifica la causa raíz y propone la solución en código automáticamente usando **Google Gemini**.

## 🎯 ¿Qué problema resuelve?
En proyectos reales, los usuarios reportan fallos de forma descriptiva (*"si pongo un descuento negativo el sistema me cobra de más"*), y los desarrolladores pierden horas recreando el error. BugLens automatiza el método científico en el flujo de desarrollo:
1. **Analiza** todo el repositorio multi-lenguaje (Python, JavaScript y TypeScript).
2. **Sintetiza** una prueba unitaria aislada que reproduce el escenario exacto del fallo.
3. **Ejecuta** el test en la nube para confirmar científicamente que el bug existe.
4. **Diagnostica y propone** el parche de código listo para aplicar.

## 🚀 Demostraciones en Vivo
Puedes revisar todas las pruebas reales ejecutadas automáticamente en la pestaña [Issues de este repositorio](https://github.com/Neverland-atelier/buglens-reproducer/issues):
* **[Issue #4 (BugLens v2.0 — Diagnóstico completo + Auto-Fix)](https://github.com/Neverland-atelier/buglens-reproducer/issues/4):** Detección de error lógico en `tienda.py`, generación de test `pytest` y propuesta de código corregido en ~27 segundos.
* **[Issue #3](https://github.com/Neverland-atelier/buglens-reproducer/issues/3), [Issue #2](https://github.com/Neverland-atelier/buglens-reproducer/issues/2) y [Issue #1](https://github.com/Neverland-atelier/buglens-reproducer/issues/1):** Pruebas de validación multi-archivo en distintos módulos.

## 📦 Cómo instalar BugLens en tu propio repositorio
Agrega un archivo `.github/workflows/buglens.yml` en tu proyecto con este contenido y guarda tu `GEMINI_API_KEY` en los *Secrets* de tu repositorio:

```yaml
name: BugLens Auto-Reproducer
on:
  issues:
    types: [opened]
permissions:
  issues: write
  contents: read
jobs:
  reproduce-bug:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: Neverland-atelier/buglens-reproducer@v2.0.0
        with:
          gemini_api_key: ${{ secrets.GEMINI_API_KEY }}
          github_token: ${{ secrets.GITHUB_TOKEN }}
```

## 🛠️ Tecnologías Utilizadas
* **Lenguajes soportados:** Python (`pytest`), JavaScript y TypeScript (`node:test`)
* **Inteligencia Artificial:** Google GenAI SDK (`gemini-3.5-flash-lite` con salida JSON estructurada)
* **Infraestructura:** GitHub Actions (Composite Action)
