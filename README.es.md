# 🔍 BugLens — Reproductor Automático de Bugs, Triaje y Auto-PR Verificado con IA

🌐 **[English](README.md)** | 🇪🇸 **Leer en Español**

**BugLens** es una GitHub Action lista para producción que automatiza el ciclo completo desde el reporte hasta el Pull Request: lee reportes escritos en lenguaje natural (Issues), sintetiza y ejecuta pruebas unitarias aisladas (`pytest` / `node:test`), clasifica el reporte con etiquetas, diagnostica la causa raíz y abre un **Pull Request verificado post-parche** usando Google Gemini.

---

## ¿Por qué BugLens? (Comparativa)

| Capacidad | **BugLens (Ejecución + IA)** | Bots de Code Review | Linters (Ruff/ESLint) | Triaje Manual QA |
| :--- | :--- | :---: | :---: | :---: |
| **Triaje Automático de Issues** | **Automatizado (`bug-confirmed`)** | — | — | Manual |
| **Síntesis de Test de Reproducción** | **Automatizada (`pytest` / `node:test`)** | — | — | Manual |
| **Prueba Empírica Pre-Parche** | **Ejecuta y Captura Stack Trace** | — | — | Manual |
| **Verificación Post-Parche** | **Re-ejecuta el Test Antes del PR** | — | — | Manual |
| **Diferencial (`diff`) y Causa Raíz** | **Automatizado** | Parcial | — | Manual |
| **Soporte Bilingüe (ES / EN)** | **Detección Nativa** | Parcial | — | — |

---

## Honestidad Técnica y Límites de Diseño

BugLens prioriza la **reproducción empírica sobre la generación ciega de código**:

| Lo que BugLens Garantiza (Por Diseño) | Lo que BugLens NO Hace (Por Principio) |
| :--- | :--- |
| **Confirmación Empírica Pre-Parche:** Ejecuta primero el test generado contra el código actual; etiqueta `bug-confirmed` solo si realmente falla. | **Sin Pull Requests Sin Verificar:** Si el parche sintetizado no supera la re-ejecución del test de regresión, BugLens bloquea el PR y solicita revisión manual. |
| **Diferenciales Mínimos (`diff`):** Muestra exactamente las líneas modificadas en el comentario y colapsa el archivo completo. | **Sin Entornos Pesados Multi-Contenedor:** Optimizado para errores lógicos localizados dentro del límite de contexto; no levanta bases de datos externas. |
| **Protección Anti-Spam:** Se ejecuta solo para colaboradores autorizados o mediante la etiqueta `buglens`, protegiendo la cuota de API en repos públicos. | **Sin Auto-Merge:** Deja siempre la revisión final y aprobación del merge en manos de los mantenedores. |

---

## Flujo de Arquitectura y Verificación

```mermaid
flowchart TD
    A[Issue Abierto o Etiquetado] --> B[Escáner de Contexto .py / .js / .ts]
    B --> C[Síntesis de Causa Raíz y Test con Gemini]
    C --> D[Ejecución Pre-Parche del Test]
    D -->|Exit Code != 0: Bug Confirmado| E[Aplicar Parche y Generar Diff]
    D -->|Exit Code == 0: No Confirmado| F[Etiquetar unconfirmed y Reportar]
    E --> G[Re-ejecución Post-Parche del Test]
    G -->|Pasa: 0 Fallos| H[Subir Rama y Abrir PR Verificado]
    G -->|Falla| I[Bloquear PR y Pedir Revisión Manual]
```

---

## Inicio Rápido (Workflow de GitHub Actions)

Crea `.github/workflows/buglens.yml` en tu repositorio:

```yaml
name: BugLens Auto-Reproducer
on:
  issues:
    types: [opened, labeled]

permissions:
  contents: write
  issues: write
  pull-requests: write

jobs:
  reproduce-and-fix:
    if: github.event.label.name == 'buglens' || github.event.issue.author_association == 'OWNER'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: Neverland-atelier/buglens-reproducer@main
        with:
          gemini_api_key: \${{ secrets.GEMINI_API_KEY }}
          github_token: \${{ secrets.GITHUB_TOKEN }}
```
