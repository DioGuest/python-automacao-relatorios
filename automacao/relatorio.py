"""Geração de relatório a partir de um CSV de vendas."""
import csv
import json
from collections import defaultdict
from pathlib import Path

def gerar_relatorio(caminho_entrada):
    """Lê o CSV e retorna totais por produto e total geral."""
    totais = defaultdict(lambda: {"quantidade": 0, "valor": 0.0})
    with open(caminho_entrada, newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        obrigatorias = {"produto", "quantidade", "preco_unitario"}
        if not obrigatorias.issubset(leitor.fieldnames or []):
            raise ValueError("CSV deve ter produto, quantidade e preco_unitario")
        for linha in leitor:
            produto = (linha["produto"] or "").strip()
            if not produto:
                continue
            quantidade = int(linha["quantidade"])
            preco = float(str(linha["preco_unitario"]).replace(",", "."))
            if quantidade < 0 or preco < 0:
                raise ValueError("Quantidade e preço não podem ser negativos")
            totais[produto]["quantidade"] += quantidade
            totais[produto]["valor"] = round(totais[produto]["valor"] + quantidade * preco, 2)
    produtos = [{"produto": nome, **dados} for nome, dados in sorted(totais.items())]
    return {"produtos": produtos,
            "total_geral": round(sum(item["valor"] for item in produtos), 2)}

def salvar_relatorio(relatorio, caminho_saida):
    Path(caminho_saida).write_text(json.dumps(relatorio, ensure_ascii=False, indent=2), encoding="utf-8")
