# Fuentes de Referencia y Cuaderno NotebookLM del Curso

Estas son las fuentes primarias curadas para acompañar las 4 clases y cargar en el cuaderno compartido de **NotebookLM**.

## 1. Evolución del SDLC: Tradicional vs. SDLC Agéntico
- **Incident.io — Agentic SDLC vs Traditional SDLC**  
  https://incident.io/blog/agentic-sdlc-vs-traditional-sdlc  
  *Por qué importa:* Explica cómo el cuello de botella se desplaza desde la escritura de código hacia la revisión, verificación y operación en producción.
- **Anthropic / Claude Code — Best Practices for Agentic Coding**  
  https://code.claude.com/docs/en/best-practices  
  *Por qué importa:* Guía oficial sobre `CLAUDE.md` conciso, verificación ejecutable, controles deterministas en hooks/sistema vs. texto en prompts y manejo de sesiones (`/clear`).

## 2. Spec-Driven Development (SDD) y Spec-Kitty
- **Martin Fowler (Birgitta Böckeler) — Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl**  
  https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html  
  *Por qué importa:* Define los 3 niveles de SDD (*Spec-first*, *Spec-anchored*, *Spec-as-source*) y diferencia *Memory Bank* de *Specs* por funcionalidad.
- **Spec Kitty — GitHub Repository**  
  https://github.com/spec-kitty/spec-kitty  
  *Por qué importa:* Herramienta SDD *repo-native* (`kitty-specs/`, *Constitution/Charter*, `specify → plan → tasks → next → review → accept → merge`, aislamiento en *git worktrees* y retrospectivas).
- **AGENTS.md — Open Standard for Coding Agents**  
  https://agents.md/  
  *Por qué importa:* Estándar abierto para instrucciones de proyecto consumidas por múltiples agentes y herramientas.

## 3. Mejores Prácticas y Skills de Matt Pocock
- **Matt Pocock — Skills For Real Engineers (`mattpocock/skills`)**  
  https://github.com/mattpocock/skills  
  *Por qué importa:* Filosofía de skills modulares y componibles (*user-invoked* vs. *model-invoked*), `/grill-me`, `/grill-with-docs` + `GLOSSARY.md`, `/to-spec`, `/to-tickets`, `/tdd`, `/diagnosing-bugs`, `/code-review` en dos ejes (*Standards* + *Spec*), `/pr` (*one-way vs. two-way doors*), `/improve-codebase-architecture`, `/handoff` y `/retro`.
- **AI Hero — Tips for AI Coding with Ralph Wiggum (AFK Ralph)**  
  https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum  
  *Por qué importa:* Ejecución autónoma en ciclos cortos con ventana de contexto fresca (*Smart Zone* vs. *Dumb Zone*) y redes de verificación deterministas.
- **AI Hero — Hub de guías de Matt Pocock**  
  https://www.aihero.dev/  
  *Por qué importa:* Artículos complementarios sobre ingeniería con agentes, TDD y diseño de módulos profundos.
