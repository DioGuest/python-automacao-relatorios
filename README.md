# Automação de Relatórios de Vendas

Script em Python que lê um CSV de vendas, valida os registros, calcula totais por produto e gera relatório em JSON e CSV resumido. Útil para rotinas administrativas e automação de tarefas repetitivas.

## Tecnologias
Python 3.12, biblioteca padrão (`csv`, `json`, `argparse`), pytest, Docker.

## Como executar
```bash
python -m automacao --entrada dados/vendas.csv --saida relatorio.json
docker compose run --rm automacao
```

## Formato de entrada
Colunas: `produto,quantidade,preco_unitario`

## Testes
```bash
pytest -q
```
