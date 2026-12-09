# AccountingAgent

Agente contábil desenvolvido ao longo do curso **Engenharia de Agentes de IA em Produção** (I2A2 Brasil, turma piloto). O agente recebe uma operação contábil em texto livre, planeja, executa com ferramentas e entrega o lançamento em partidas dobradas, validado por código determinístico.

Stack: Python 3.12+, [LangChain](https://python.langchain.com/), LLMs via [OpenRouter](https://openrouter.ai/) (modelos gratuitos) e [Anthropic](https://www.anthropic.com/).

## Estrutura

```
accounting-agent/
├── pyproject.toml
├── README.md
├── .env.example
├── src/accounting_agent/
│   ├── llm/        # criação dos modelos (OpenRouter, Anthropic)
│   ├── agents/     # agent loop, planejamento e execução
│   ├── tools/      # ferramentas chamadas por function calling
│   ├── skills/
│   └── config.py   # leitura das variáveis de ambiente
├── tests/
└── docs/
    ├── experimentos.md   # registro das atividades entre aulas
    └── notebooks/        # notebooks dos experimentos
```

## Como executar

Requer [uv](https://docs.astral.sh/uv/).

```powershell
git clone https://github.com/fior-dev/accounting-agent.git
cd accounting-agent
uv sync                       # cria o .venv e instala as dependências
Copy-Item .env.example .env   # depois preencha as chaves no .env
uv run pytest
```

## Notebooks

Os notebooks dos experimentos ficam em `docs/notebooks/` e rodam localmente no Jupyter, com o ambiente do projeto:

```powershell
uv run jupyter lab docs/notebooks
```

Os notebooks `aula*` partem dos notebooks da I2A2 (feitos para o Colab, com OpenAI e OpenRouter) e foram adaptados para rodar localmente com a Anthropic via LangChain (`ChatAnthropic`). A chave vem do `.env` (`ANTHROPIC_API_KEY`); o modelo padrão é `claude-opus-5-5`, trocável em `ANTHROPIC_MODEL`. No VS Code, escolha o kernel do `.venv` do projeto.

## Licença

[MIT](LICENSE).
