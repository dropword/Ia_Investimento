
# mnq_trading_bot

<!-- Replace OWNER and REPO in the badges below with your GitHub repo -->

- Workflow: ![CI](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)
- Coverage (Codecov): [![Coverage](https://codecov.io/gh/OWNER/REPO/branch/main/graph/badge.svg)](https://codecov.io/gh/OWNER/REPO)

Estrutura inicial do projeto.

Instalação das dependências:

```bash
python -m pip install -r requirements.txt
```

Executar o orquestrador:

```bash
python main.py
```

CI e cobertura
- Workflow CI: [`.github/workflows/ci.yml`](mnq_trading_bot/.github/workflows/ci.yml#L1-L37)
- O workflow gera `coverage.xml` e publica como artefato; também tenta enviar ao Codecov.
- Se o repositório for privado, adicione o secret `CODECOV_TOKEN` no GitHub Settings → Secrets com seu token Codecov antes de ativar o upload.

