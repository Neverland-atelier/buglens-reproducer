# 🔍 BugLens — Reproductor Automático de Bugs, Triaje y Auto-PR con IA

**BugLens** es una *GitHub Action* lista para producción que automatiza el ciclo completo de respuesta ante errores: lee reportes escritos en lenguaje natural (Issues), **sintetiza y ejecuta pruebas unitarias (`pytest` / `node:test`)**, clasifica el reporte con etiquetas, diagnostica la causa raíz y **propone el parche de código** usando **Google Gemini**.

## 🚀 Características Principales
* **Análisis Multi-Lenguaje:** Escanea proyectos en **Python** (`pytest`), **JavaScript** y **TypeScript** (`node:test`) con límite inteligente de contexto para optimizar el consumo de tokens.
* **Reproducción Científica:** Genera y ejecuta un test unitario aislado para confirmar si el bug reportado es real.
* **Triaje y Etiquetado Automático:** Clasifica el Issue con `bug-confirmed` o `unconfirmed`.
* **Bilingüe Nativo:** Detecta el idioma del reporte (Español o Inglés) y genera todo el diagnóstico en ese mismo idioma.
* **Protección Anti-Spam:** Configurado para ejecutarse únicamente con reportes de colaboradores autorizados o mediante la etiqueta manual `buglens`, protegiendo la cuota de API en repositorios públicos.

## 🧪 Demostraciones en Vivo

Explora las ejecuciones reales verificadas en este repositorio:

* 🐍 **Auditoría de lógica en Python (`pytest`):** [Issue #12 — Validación de descuentos en `tienda.py`](https://github.com/Neverland-atelier/buglens-reproducer/issues/12) (`bug-confirmed`)
* 🟨 **Detección de función faltante en JavaScript (`node:test`):** [Issue #13 — Función `sumar` en `calculadora.js`](https://github.com/Neverland-atelier/buglens-reproducer/issues/13) (`bug-confirmed`)
* 🟠 **Descarte de falso reporte (`node:test`):** [Issue #14 — Verificación de división exacta en `calculadora.js`](https://github.com/Neverland-atelier/buglens-reproducer/issues/14) (`unconfirmed`)
* 📂 **[Pestaña de Issues](https://github.com/Neverland-atelier/buglens-reproducer/issues):** Más pruebas de detección en múltiples dominios (finanzas, videojuegos, validaciones matemáticas) en español e inglés.


## 📦 Cómo instalar BugLens en tu repositorio
Crea el archivo `.github/workflows/buglens.yml` en tu proyecto y guarda tu `GEMINI_API_KEY` en los *Secrets* del repositorio:

```yaml
name: BugLens Auto-Reproducer
on:
  issues:
    types: [opened, labeled]
permissions:
  issues: write
  contents: write
  pull-requests: write
jobs:
  reproduce-bug:
    if: github.event.issue.author_association == 'OWNER' || github.event.issue.author_association == 'COLLABORATOR' || github.event.label.name == 'buglens'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: Neverland-atelier/buglens-reproducer@1.0.0
        with:
          gemini_api_key: ${{ secrets.GEMINI_API_KEY }}
          github_token: ${{ secrets.GITHUB_TOKEN }}
```

## 🛠️ Stack Tecnológico
* **Lenguajes Soportados:** Python (`pytest`), JavaScript y TypeScript (`node:test`)
* **Inteligencia Artificial:** Google GenAI SDK (`gemini-3.5-flash-lite` con salida JSON estructurada)
* **Automatización CI/CD:** GitHub Actions (Composite Action)
