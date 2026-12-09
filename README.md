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

Os notebooks `aula*` são cópias dos notebooks da I2A2 (Colab). Eles leem a chave com `google.colab.userdata` e instalam pacotes com `!pip`/`!uv`. Para rodar localmente, apague as células com `!` e troque a criação do modelo por:

```python
from langchain_openai import ChatOpenAI
from accounting_agent.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, OPENROUTER_MODEL

llm = ChatOpenAI(base_url=OPENROUTER_BASE_URL, api_key=OPENROUTER_API_KEY, model=OPENROUTER_MODEL)
```

## Licença

[MIT](LICENSE).
