FROM python:3.12-slim
WORKDIR /app
COPY automacao ./automacao
COPY dados ./dados
CMD ["python", "-m", "automacao", "--entrada", "dados/vendas.csv", "--saida", "relatorio.json"]
