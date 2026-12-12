import csv

CABECALHO = ["titulo", "autor", "texto"]


def ler_csv(caminho):
    """Lê um CSV separado por ';' e devolve uma lista de dicionários com as colunas esperadas."""
    linhas = []
    with open(caminho, mode="r", encoding="utf-8-sig", newline="") as f:
        leitor = csv.DictReader(f, delimiter=";")

        # Normaliza os nomes das colunas (remove espaços e deixa em minúsculas)
        if leitor.fieldnames:
            leitor.fieldnames = [c.strip().lower() for c in leitor.fieldnames]

        faltando = [c for c in CABECALHO if c not in (leitor.fieldnames or [])]
        if faltando:
            print(
                f"Aviso: em '{caminho}' faltam as colunas {faltando}. "
                f"Colunas encontradas: {leitor.fieldnames}"
            )

        for linha in leitor:
            linhas.append({c: (linha.get(c) or "") for c in CABECALHO})

    return linhas


def juntar_csvs():
    arquivos = []
    for i in range(1, 5):
        nome = input(f"Digite o nome do {i}º arquivo CSV (ex: arquivo{i}.csv): ").strip()
        arquivos.append(nome)

    saida = input("Digite o nome do arquivo de saída (ex: consolidado.csv): ").strip()

    if saida in arquivos:
        print("Erro: o arquivo de saída não pode ter o mesmo nome de um arquivo de entrada.")
        return

    todas = []
    for arq in arquivos:
        try:
            lidas = ler_csv(arq)
        except FileNotFoundError:
            print(f"Erro: arquivo '{arq}' não encontrado.")
            return
        print(f"{arq}: {len(lidas)} linhas lidas.")
        todas.extend(lidas)

    with open(saida, mode="w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=CABECALHO, delimiter=";")
        escritor.writeheader()
        escritor.writerows(todas)

    print(f"Sucesso. {len(todas)} linhas gravadas em {saida}.")


if __name__ == "__main__":
    juntar_csvs()