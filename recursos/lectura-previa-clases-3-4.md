# Lectura Previa — Clases 3 y 4 (Niveles Base y Retos Avanzados)

Para dedicar **55 minutos de cada clase a práctica real**, los temas de referencia extendidos viven aquí como lectura previa.

## 1. Diagnóstico previo rápido (elige tu nivel)
- **Nivel base:** si aún no usas `git worktree` ni hooks de Git, lee las secciones 2 y 3 antes de Clase 3.
- **Nivel avanzado:** si ya delegas en worktrees y revisas con subagentes, prueba los **Retos avanzados** al final.

## 2. Ralph Loop y ejecución autónoma (referencia Clase 3)
- En lugar de alimentar una sesión infinita hasta caer en la *Dumb Zone*, un loop de bash (`ralph.sh -n <MAX>`) lanza un **proceso limpio (0% de contexto)** por tarea leyendo `PRD.md` / `tasks.json` + `progress.txt` + Git.
- Controles obligatorios antes de correr modo AFK: tope de iteraciones (`-n`), sandbox aislado sin credenciales de prod y suite de tests determinista.

## 3. Loop de diagnóstico en 6 fases (`/diagnosing-bugs`)
1. Feedback en rojo que reproduzca el bug.
2. Reproducir y minimizar estado/entrada.
3. Formular hipótesis leyendo código real y `GLOSSARY.md`.
4. Instrumentar trazas temporales si la causa raíz no es obvia.
5. Corregir de forma acotada.
6. Test de regresión + limpiar instrumentación.

## 4. OWASP LLM Top 10 (2025) aplicado a agentes (referencia Clase 4)
- **LLM01 — Prompt Injection:** inyección indirecta en issues, PRs o HTML externo (*confused deputy*).
- **LLM02 — Insecure Output Handling:** salidas del modelo ejecutadas como comandos, SQL o HTML sin escapar.
- **LLM06 — Sensitive Information Disclosure:** secretos, `.env` o tokens filtrados en logs/commits.
- **LLM08 — Excessive Agency:** permisos amplios en herramientas/MCP sin compuertas humanas para *One-Way Doors*.

## 5. Las 7 categorías de `/retro` (Matt Pocock v1.3)
Al auditar el transcript real de una sesión: (1) *Navigation*, (2) *Automated checks*, (3) *Coding standards triage*, (4) *Global `AGENTS.md` hygiene*, (5) *Tool economy*, (6) *No-op removal*, (7) *Information access*. Siempre **human-in-the-loop** (propone candidatos, no auto-edita).

## 6. Pruebas de interfaz repetibles con `e2e`
- Repo: https://github.com/e2e-inc/e2e (recorrido con agente + aserciones exactas + visual diff + caché de repetición sin LLM en CI).
- **Límites importantes:** aún es *pre-1.0* → **fija la versión exacta** y desactiva la telemetría anónima antes de integrarlo en CI.

## 7. Retos avanzados (opcionales)
1. **Mutation testing automatizado:** integra un umbral mínimo sobre líneas modificadas (estilo *Slopbrake*: 60% inicial) dentro de `scripts/gate.mjs`.
2. **Gate de paridad `local == CI`:** replica `npm run gate` en un workflow de GitHub Actions / GitLab CI usando exactamente el mismo comando y versión de Node.
3. **Computed Door Floor:** añade un script que suba automáticamente la clasificación a *One-Way Door* si el diff toca `auth`, `migrations`, `scripts/gate.mjs` o pagos.
