# Plataforma de Pedidos Orientada a Eventos

API em Python (FastAPI) com DynamoDB, Kafka, workers e observabilidade.

## Estrutura

```
services/
  orders-api/           # API REST (FastAPI)
  order-worker/         # simula o pagamento dos pedidos
  notification-worker/  # registra notificações
schemas/v1/             # JSON Schemas dos eventos
infra/                  # configurações de infraestrutura (Prometheus etc.)
```

## Como rodar

Pré-requisito: [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado.

```bash
git clone https://github.com/gugaparente/order-platform.git
cd order-platform
uv sync --all-packages
```

O `uv sync` baixa o Python 3.13 (se precisar), cria o ambiente virtual em `.venv/`
e instala as dependências de todos os serviços, exatamente nas versões do `uv.lock`.

## Ligar a API

```bash
uv run --directory services/orders-api uvicorn app.main:app --reload --port 8000
```

- Verificação de funcionamento: <http://localhost:8000/health>
- Documentação automática (Swagger): <http://localhost:8000/docs>

Para desligar, use `Ctrl+C` no terminal.

## Qualidade do código

O [Ruff](https://docs.astral.sh/ruff/) verifica e formata o código dos três serviços.
As regras ficam no `pyproject.toml` da raiz.

```bash
uv run ruff check     # aponta erros e maus hábitos
uv run ruff format    # arruma a aparência do código
```
