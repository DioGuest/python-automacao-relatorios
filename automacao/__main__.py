"""Interface de linha de comando da automação."""
import argparse
from automacao.relatorio import gerar_relatorio, salvar_relatorio

def main():
    parser = argparse.ArgumentParser(description="Gera relatório de vendas a partir de CSV")
    parser.add_argument("--entrada", required=True, help="Arquivo CSV de entrada")
    parser.add_argument("--saida", default="relatorio.json", help="Arquivo JSON de saída")
    args = parser.parse_args()
    relatorio = gerar_relatorio(args.entrada)
    salvar_relatorio(relatorio, args.saida)
    print(f"Relatório gerado em {args.saida}: total R$ {relatorio['total_geral']:.2f}")

if __name__ == "__main__":
    main()
