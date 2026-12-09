# AGENTS.md

Projeto prático do curso Engenharia de Agentes de IA em Produção (I2A2, turma piloto). Repo público: `fior-dev/accounting-agent`.

## Regras

1. **Commits e PRs sem autoria de IA.** Nenhum `Co-Authored-By`, "Generated with" ou trailer de agente. O autor é só o dono do repo.
2. **Estrutura fixa** (Aula 1): `pyproject.toml`, `README.md`, `.env.example`, `src/accounting_agent/{llm,agents,tools,skills}/`, `src/accounting_agent/config.py`, `tests/`, `docs/`. Stack Python, LangChain como framework base.
3. **Contexto do ciclo atual:** `docs/Desafio do Ciclo 1_ Planning e Execução.pdf` (só local) define o que entregar e como. Leia antes de qualquer trabalho no agente.
4. **Notebooks** das atividades entre aulas vão em `docs/notebooks/`; o registro dos experimentos em `docs/experimentos.md`.
5. **Repo público:** segredo só no `.env`. Ficam fora do remoto (ver `.gitignore`): `.env`, `materiais-aula-i2a2/` e os PDFs do curso.

## Fontes

- Materiais das aulas: pasta do Drive citada em `materiais-aula-i2a2/readme.txt`.
- Transcrições das aulas: pasta "Engenharia de Agentes de IA em Produção — Turma piloto (I2A2)" no Granola.
- LLMs: OpenRouter (modelos gratuitos) no dia a dia; Anthropic quando a tarefa pedir modelo de borda.
