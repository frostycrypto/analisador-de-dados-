import csv

def ler_csv(arquivo):
    dados = []
    with open(arquivo, newline='', encoding='utf-8') as csvfile:
        leitor = csv.DictReader(csvfile)
        for linha in leitor:
            dados.append(linha)
    return dados

def mostrar_estatisticas(dados, coluna):
    valores = [float(linha[coluna]) for linha in dados if linha[coluna]]
    if valores:
        print(f"Média: {sum(valores)/len(valores):.2f}")
        print(f"Máximo: {max(valores)}")
        print(f"Mínimo: {min(valores)}")
    else:
        print("Nenhum valor encontrado nessa coluna.")

def main():
    arquivo = input("Digite o nome do arquivo CSV: ")
    dados = ler_csv(arquivo)
    print("Colunas disponíveis:", dados[0].keys())
    coluna = input("Digite a coluna para análise: ")
    mostrar_estatisticas(dados, coluna)

if __name__ == "__main__":
    main()
