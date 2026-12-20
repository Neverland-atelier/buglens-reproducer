# 🔍 BugLens — Autonomous Bug Reproducer, Triage & Verified Auto-PR Engine

🌐 **English** | 🇪🇸 **[Leer en Español](README.es.md)**

**BugLens** is a production-ready GitHub Action that automates the entire incident-to-PR lifecycle: it reads natural-language bug reports from GitHub Issues, synthesizes and executes isolated unit tests (`pytest` / `node:test`), triages the issue with labels, diagnoses the root cause, and opens a **post-patch verified Pull Request** using Google Gemini.

---

## Why BugLens? (Comparison)

| Capability | **BugLens (Execution + AI)** | Code Review Bots | Static Linters (Ruff/ESLint) | Manual QA Triage |
| :--- | :--- | :---: | :---: | :---: |
| **Natural-Language Issue Triage** | **Automated (`bug-confirmed`)** | — | — | Manual |
| **Isolated Reproduction Test Synthesis** | **Automated (`pytest` / `node:test`)** | — | — | Manual |
| **Pre-Patch Failure Proof** | **Executes & Captures Stack Trace** | — | — | Manual |
| **Post-Patch Regression Verification** | **Re-runs Test Before Opening PR** | — | — | Manual |
| **Unified Diff & Root Cause Report** | **Automated** | Partial | — | Manual |
| **Bilingual Support (EN / ES)** | **Native Detection** | Partial | — | — |

---

## Engineering Honesty & Design Boundaries

BugLens prioritizes **empirical reproduction over blind code generation**:

| What BugLens Guarantees (By Design) | What BugLens Does NOT Do (By Principle) |
| :--- | :--- |
| **Empirical Pre-Patch Confirmation:** Runs the generated test against current code first; labels `bug-confirmed` only if it genuinely fails. | **No Unverified Pull Requests:** If a synthesized patch fails the post-fix regression test re-run, BugLens blocks PR creation and flags manual review. |
| **Minimal Unified Diffs:** Displays exact line changes (`difflib`) in the issue comment while keeping full files collapsible. | **No Full-Repo Heavy Builds:** Optimized for single-file or localized logic bugs within token context limits; does not spin up multi-container databases. |
| **Anti-Spam Execution Guard:** Runs only for authorized collaborators or explicit `buglens` labels to protect API quotas on public repositories. | **No Auto-Merge:** Always leaves final human review and merge approval to repository maintainers. |

---

## Architecture & Verification Loop

```mermaid
flowchart TD
    A[GitHub Issue Opened / Labeled] --> B[Context Scanner .py / .js / .ts]
    B --> C[Gemini Root Cause & Test Synthesis]
    C --> D[Pre-Patch Test Execution]
    D -->|Exit Code != 0: Bug Confirmed| E[Apply Patch & Compute Unified Diff]
    D -->|Exit Code == 0: Unconfirmed| F[Label unconfirmed & Report]
    E --> G[Post-Patch Regression Test Re-Run]
    G -->|Passes: 0 Failures| H[Push Branch & Open Verified PR]
    G -->|Fails| I[Block PR & Flag Manual Review]
```

---

## Quickstart (GitHub Actions Workflow)

Create `.github/workflows/buglens.yml` in your repository:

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
