import accounting_agent
from accounting_agent import config


def test_pacote_importa():
    assert accounting_agent.__version__
    assert config.OPENROUTER_BASE_URL.startswith("https://")
