# AGENTS.md

Projeto prático do curso Engenharia de Agentes de IA em Produção (I2A2, turma piloto). Repo público: `fior-dev/accounting-agent`.

## Regras

1. **Estrutura fixa** (Aula 1): `pyproject.toml`, `README.md`, `.env.example`, `src/accounting_agent/{llm,agents,tools,skills}/`, `src/accounting_agent/config.py`, `tests/`, `docs/`. Stack Python, LangChain como framework base.
2. **Contexto do ciclo atual:** o enunciado do desafio do ciclo (PDF da I2A2, só local em `docs/`) define o que entregar e como. Leia antes de qualquer trabalho no agente.
3. **Notebooks** das atividades entre aulas vão em `docs/notebooks/`; o registro dos experimentos em `docs/experimentos.md`.
4. **Repo público:** segredo só no `.env`. O que fica fora do remoto está no `.gitignore` (`.env`, material do curso, PDFs, arquivos locais de agente).
5. **Antes de todo push:** confira `git ls-files` e `git diff --cached --name-only`; nada da regra 4 pode aparecer. No `.gitignore`, comentário só em linha própria (`#` no começo): comentário na mesma linha da regra anula a regra.
