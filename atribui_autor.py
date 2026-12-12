import re
import csv

def processar_txt_poemas(caminho_txt, caminho_csv):
    # 1. Ler o ficheiro TXT tratando problemas de codificação (ANSI / UTF-8)
    try:
        with open(caminho_txt, "r", encoding="utf-8") as f:
            texto_completo = f.read()
    except UnicodeDecodeError:
        print("💡 Detectada codificação ANSI/Windows. Ajustando leitura...")
        with open(caminho_txt, "r", encoding="cp1252") as f:
            texto_completo = f.read()

    # 2. Lista de títulos exatos para o teste

    #-=~=~LEMBRAR DE ESCREVER ALGO ANTES DO PRIMEIRO TITULO SENAO BUGA E NAO PEGA=~=~-


    titulos_alvo = [
"CARTA AUTOBIOGRAPHICA - PARTE 1",
"CARTA AUTOBIOGRAPHICA - PARTE 2",
"CARTA AUTOBIOGRAPHICA - PARTE 3",
"CARTA AUTOBIOGRAPHICA - PARTE 4",
"CARTA AUTOBIOGRAPHICA - PARTE 5",
"CARTA AUTOBIOGRAPHICA - PARTE 6",
"CARTA AUTOBIOGRAPHICA - PARTE 7",
"CARTA AUTOBIOGRAPHICA - PARTE 8",
"CARTA AUTOBIOGRAPHICA - PARTE 9",
"CARTA AUTOBIOGRAPHICA - PARTE 10",
"CARTA AUTOBIOGRAPHICA - PARTE 11",
"CARTA AUTOBIOGRAPHICA - PARTE 12",
"CARTA AUTOBIOGRAPHICA - PARTE 13",
"CARTA AUTOBIOGRAPHICA - PARTE 14",
"CARTA AUTOBIOGRAPHICA - PARTE 15",
"CARTA AUTOBIOGRAPHICA - PARTE 16",
"PALAVRAS ALADAS - PARTE 1",
"PALAVRAS ALADAS - PARTE 2",
"LAÇO D'AMOR - PARTE 1",
"LAÇO D'AMOR - PARTE 2",
"FORÇA—AMOR",
"PAZ EM DEUS - PARTE 1",
"PAZ EM DEUS - PARTE 2",
"N'UMA NOITE DE PRIMAVERA - 1.º FRAGMENTO - PARTE 1",
"N'UMA NOITE DE PRIMAVERA - 1.º FRAGMENTO - PARTE 2",
"N'UMA NOITE DE PRIMAVERA - 2.º FRAGMENTO",
"PSALMO",
"Á BEIRA-MAR - PARTE 1",
"Á BEIRA-MAR - PARTE 2",
"ASPIRAÇÃO - PARTE 1",
"ASPIRAÇÃO - PARTE 2",
"A PYRAMIDE NO DESERTO - PARTE 1",
"A PYRAMIDE NO DESERTO - PARTE 2",
"CONFORTO",
"A SENDA DO CALVARIO - PARTE 1",
"A SENDA DO CALVARIO - PARTE 2",
"A JOÃO DE DEUS - PARTE 1",
"A JOÃO DE DEUS - PARTE 2",
"PER AMICA SILENTIA LUNAE - I",
"PER AMICA SILENTIA LUNAE - II",
"PER AMICA SILENTIA LUNAE - III",
"PER AMICA SILENTIA LUNAE - IV",
"PER AMICA SILENTIA LUNAE - V",
"PER AMICA SILENTIA LUNAE - VI",
"PER AMICA SILENTIA LUNAE - VII",
"NA PRIMEIRA PAGINA DO INFERNO DO DANTE",
"DANTE—DIVINA COMEDIA",
"MOMENTOS DE TEDIO - I",
"A UM CRUCIFIXO",
"DECOMPOSIÇÃO",
"NIHIL",
"QUINZE ANNOS",
"SARCASMOS",
"AMOR DE FILHA - PARTE 1",
"AMOR DE FILHA - PARTE 2",
"GARGALHADAS - PARTE 1",
"GARGALHADAS - PARTE 2",
"GARGALHADAS - PARTE 3",
"GARGALHADAS - PARTE 4",
"Á ITALIA - PARTE 1",
"Á ITALIA - PARTE 2",
"A GENNARO PERRELLI",
"GUITARRILHA DE SATAN",
"SERENATA",
"O POSSESSO - I",
"O POSSESSO - II",
"EPIGRAMMA TRANSCENDENTAL",
"NA SEPULTURA DE ZARA",
"GLOSA CAMONIANA",
"AS FADAS - PARTE 1",
"AS FADAS - PARTE 2",
"AS FADAS - PARTE 3",
"O SOL DO BELLO - PARTE 1",
"O SOL DO BELLO - PARTE 2",
"IBERIA - I - PARTE 1",
"IBERIA - I - PARTE 2",
"IBERIA - II",
"IBERIA - III",
"IBERIA - IV - PARTE 1",
"IBERIA - IV - PARTE 2",
"IBERIA - V",
"EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - I - PARTE 1",
"EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - I - PARTE 2",
"EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - II - PARTE 1",
"EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - II - PARTE 2",
"EXCERPTOS DE UMA TRADUCÇÃO DO FAUSTO - III",
"A DÔR",
"A CASA DO CORAÇÃO",
"ESTANCIAS",
"ROMANCE DE GOESTO ANSURES",
"A M. E. - IV",
"PROPTER SOLATIUM - X",
"A Q. M. Q. - XVI",
"IGNOTO DEO - XVII",
"IGNOTO DEO - XX",
"FIAT LUX! - PARTE 1",
"FIAT LUX! - PARTE 2",
"FIAT LUX! - PARTE 3",
"FIAT LUX! - PARTE 4",
"FIAT LUX! - PARTE 5",
"FIAT LUX! - PARTE 6",
]

    # Cria a lista removendo as duplicatas mantendo a ordem para o relatório visual
    titulos_unicos = []
    for t in titulos_alvo:
        t_limpo = t.strip()
        if t_limpo and t_limpo not in titulos_unicos:
            titulos_unicos.append(t_limpo)
    
    # Expressão regular corrigida usando 'titulos_unicos'
    padrao_busca = r"\n\s*(" + "|".join([r"\s+".join([re.escape(p) for p in t.split()]) for t in titulos_unicos]) + r")\s*\n"
    
    # Faz o corte preciso do texto com base nos títulos fornecidos
    partes = re.split(padrao_busca, texto_completo, flags=re.IGNORECASE)
    
    poemas_estruturados = []
    titulos_encontrados_normalizados = set()
    
    # Extração dos poemas do resultado do split
    i = 1
    while i < len(partes) - 1:
        titulo = partes[i].strip()
        corpo = partes[i+1].strip()
        
        if "FIM" in corpo:
            corpo = corpo.split("FIM")[0].strip()
            
        poemas_estruturados.append([titulo.upper(), "Souza Caldas", corpo])
        titulos_encontrados_normalizados.add(titulo.lower())
        i += 2

    # --- Relatório de Verificação no Terminal ---
    print("\n📊 --- RELATÓRIO DE TÍTULOS ---")
    for t in titulos_unicos:
        if t.lower() in titulos_encontrados_normalizados:
            print(f"[✓] {t}")
        else:
            print(f"🔴[X] {t}")
    print("--------------------------------\n")

    # 3. Guardar o resultado final no formato CSV esperado
    with open(caminho_csv, mode='w', newline='', encoding='utf-8-sig') as f:
        escritor = csv.writer(f, delimiter=';', quoting=csv.QUOTE_MINIMAL)
        
        escritor.writerow(['titulo', 'autor', 'texto'])
        escritor.writerows(poemas_estruturados)

    print(f"✨ Sucesso! Foram extraídos {len(poemas_estruturados)} poemas com base nos títulos fornecidos.")
    print(f"Ficheiro guardado em: '{caminho_csv}'")

# --- Execução do Script ---
ficheiro_entrada = "EU.txt"
ficheiro_saida = "antero_quental_extinta.csv"

try:
    processar_txt_poemas(ficheiro_entrada, ficheiro_saida)
except Exception as e:
    print(f"Ocorreu um erro ao processar o TXT: {e}")