# 🔍 BugLens — Reproductor Automático de Bugs con IA

**BugLens** es una herramienta de automatización para *GitHub Actions* que transforma reportes de errores escritos en lenguaje natural (Issues) en **pruebas unitarias ejecutables (`pytest`)** que reproducen y confirman el fallo automáticamente.

## 🎯 ¿Qué problema resuelve?
En proyectos de software reales, los usuarios suelen reportar errores de forma descriptiva (*"cuando ingreso un valor negativo el sistema no falla"*), pero los desarrolladores pierden horas intentando recrear las condiciones exactas del error. BugLens aplica el método científico de forma automatizada: **lee la hipótesis (el Issue), diseña el experimento (el test unitario) y ejecuta la comprobación en un entorno aislado.**

## ⚙️ Arquitectura y Flujo de Trabajo
1. **Detección del Evento:** Un usuario abre un nuevo *Issue* describiendo un comportamiento inesperado.
2. **Análisis Semántico:** Un flujo de *GitHub Actions* captura el título, la descripción del reporte y el código fuente del repositorio, enviándolos a través de la API de **Google Gemini**.
3. **Generación de Prueba:** El motor en Python (`reproducer.py`) sintetiza un test aislado utilizando `pytest` diseñado para validar el comportamiento esperado.
4. **Verificación y Diagnóstico:** El entorno CI ejecuta la suite de pruebas y publica automáticamente un comentario en el *Issue* con el código del test generado y la traza de ejecución.

## 🚀 Demostración en Vivo
Puedes ver a **BugLens** en acción en el [Issue #1 de este repositorio](https://github2./Neverland-studio/buglens-reproducer/issues/1.com), donde el bot detectó y reprodujo automáticamente una falta de validación en el cálculo de becas universitarias.

## 🛠️ Tecnologías Utilizadas
* **Lenguaje:** Python 3.11
* **Testing Framework:** Pytest
* **Inteligencia Artificial:** Google GenAI SDK (`gemini-3.5-flash-lite`)
* **Automatización CI/CD:** GitHub Actions
