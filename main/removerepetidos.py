import csv
import unicodedata

CABECALHO = ["titulo", "autor", "texto"]

TITULOS_REMOVER = [
    "RESPOSTA A UM PEDIDO DUMA SENHORA - PARTE 1",
    "RESPOSTA A UM PEDIDO DUMA SENHORA - PARTE 2",
    "RESPOSTA A UM PEDIDO DUMA SENHORA - PARTE 3",
    "RESPOSTA A UM PEDIDO DUMA SENHORA - PARTE 4",
    "RESPOSTA A UM PEDIDO DUMA SENHORA - PARTE 5",
    "RESPOSTA A UM PEDIDO DUMA SENHORA - PARTE 6",
    "Pepa - I",
    "Pepa - VIII",
    "Maria - II",
    "Maria - VIII",
    "Maria - XIII",
    "METEMPSICOSE",
    "DO INGLÊS DE EDGAR POE - PARTE 1",
    "DO INGLÊS DE EDGAR POE - PARTE 2",
    "ENQUANTO OUTROS COMBATEM (Primaveras Românticas)",
    "A UMA MULHER (Primaveras Românticas)",
    "VELUT UMBRA (Primaveras Românticas)",
    "UMA AMIGA (Primaveras Românticas)",
    "DAS UNNENNBARE (Primaveras Românticas)",
    "A UNS QUINZE ANOS",
    "DESPONDENCY",
    "PRIMEIROS CONSELHOS DO OUTONO",
    "Ignoto Deo - I",
    "A M. C. - II",
    "Ignoto Deo - III",
    "A Alberto Telles - V",
    "A Santos Valente - VI",
    "A Florido Telles - VII",
    "A M. C. - VIII",
    "Ignoto Deo - IX",
    "A M.C. - XI",
    "A José Felix dos Santos - XII",
    "OB MAESTITIAM - XIII",
    "A Alberto Sampaio - XIV",
    "Ignoto Deo - XV",
    "Ignoto Deo - XVIII",
    "A João de Deus - XIX",
    "A Germano Meyrelles - XXI",
    "PSALMO",
    "DANTE—DIVINA COMEDIA",
    "A UM CRUCIFIXO (Raios de Extincta Luz)",
    "QUINZE ANNOS",
    "EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - I - PARTE 1",
    "EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - I - PARTE 2",
    "EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - II - PARTE 1",
    "EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - II - PARTE 2",
    "EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - III",
    "A DÔR",
    "A CASA DO CORAÇÃO",
    "ESTANCIAS",
    "ROMANCE DE GOESTO ANSURES",
    "A M. E. - IV (Raios de Extincta Luz)",
    "PROPTER SOLATIUM - X (Raios de Extincta Luz)",
    "A Q. M. Q. - XVI (Raios de Extincta Luz)",
    "IGNOTO DEO - XVII (Raios de Extincta Luz)",
    "IGNOTO DEO - XX (Raios de Extincta Luz)",
]


def normalizar(texto):
    """Padroniza acentos (NFC) e espaços, para que pequenas diferenças invisíveis não atrapalhem."""
    texto = unicodedata.normalize("NFC", texto or "")
    return " ".join(texto.split())


def remover_titulos():
    entrada = input("Digite o nome do arquivo CSV de entrada (ex: consolidado.csv): ").strip()
    saida = input("Digite o nome do arquivo de saída (ex: consolidado_filtrado.csv): ").strip()

    if entrada == saida:
        print("Erro: o arquivo de saída não pode ter o mesmo nome do arquivo de entrada.")
        return

    remover = {normalizar(t) for t in TITULOS_REMOVER}
    encontrados = set()
    mantidas = []
    removidas = 0

    try:
        with open(entrada, mode="r", encoding="utf-8-sig", newline="") as f:
            leitor = csv.DictReader(f, delimiter=";")
            if leitor.fieldnames:
                leitor.fieldnames = [c.strip().lower() for c in leitor.fieldnames]

            for linha in leitor:
                titulo = normalizar(linha.get("titulo"))
                if titulo in remover:
                    removidas += 1
                    encontrados.add(titulo)
                else:
                    mantidas.append({c: (linha.get(c) or "") for c in CABECALHO})
    except FileNotFoundError:
        print(f"Erro: arquivo '{entrada}' não encontrado.")
        return

    with open(saida, mode="w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=CABECALHO, delimiter=";")
        escritor.writeheader()
        escritor.writerows(mantidas)

    print(f"{removidas} linhas removidas, {len(mantidas)} linhas mantidas em {saida}.")

    nao_encontrados = [t for t in TITULOS_REMOVER if normalizar(t) not in encontrados]
    if nao_encontrados:
        print(f"\nAtenção: {len(nao_encontrados)} títulos da lista não foram encontrados no arquivo:")
        for t in nao_encontrados:
            print(f"  - {t}")


if __name__ == "__main__":
    remover_titulos()