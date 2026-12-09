import pytest
from automacao.relatorio import gerar_relatorio

def test_agrupa_por_produto(tmp_path):
    arquivo = tmp_path / "vendas.csv"
    arquivo.write_text("produto,quantidade,preco_unitario\nTeclado,2,100\nTeclado,1,100\nMouse,1,50\n", encoding="utf-8")
    relatorio = gerar_relatorio(arquivo)
    assert relatorio["total_geral"] == 350.0
    assert relatorio["produtos"][1] == {"produto": "Teclado", "quantidade": 3, "valor": 300.0}

def test_rejeita_colunas_faltando(tmp_path):
    arquivo = tmp_path / "vendas.csv"
    arquivo.write_text("produto,quantidade\nTeclado,1\n", encoding="utf-8")
    with pytest.raises(ValueError):
        gerar_relatorio(arquivo)
