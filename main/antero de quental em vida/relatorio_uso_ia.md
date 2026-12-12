# Relatório de uso de IA

**Ferramenta:** Claude (Anthropic), modelo Claude Opus 5.5, modo "Extra", na interface claude.ai com ambiente de execução de código
**Período:** outubro de 2026
**Projeto:** construção de um corpus textual da obra de Antero de Quental

## Objetivo

Transformar edições digitais da obra de Antero de Quental, todas em domínio público, num corpus limpo e estruturado. O corpus foi dividido em blocos de menos de 512 tokens e entregue em arquivos CSV separados por gênero: poemas, sonetos e outros textos.

## Fontes utilizadas

| Obra | Origem |
|---|---|
| *Odes Modernas* (compilação com sonetos e poesias) | PDF de edição independente |
| *Primaveras Românticas* | PDF da Biblioteca Digital (Porto Editora) |
| *Sonetos de Anthero* (1861) | PDF do Project Gutenberg, ebook #26326 |
| *Raios de extincta luz* | Project Gutenberg, ebook #20874. O site estava bloqueado no ambiente da IA, então o texto foi obtido pelo espelho GITenberg no GitHub |
| *Sonetos completos* (1886) | PDF de ebook escolar de 2014. Serviu só para conferência: nenhum texto inédito foi encontrado |

## Divisão de papéis

O usuário forneceu as fontes e definiu todos os critérios: o que remover, o formato dos títulos, o limite de tokens, a exclusão de textos de outros autores e a separação por gênero. Também gerou o CSV consolidado com um script próprio.

A IA executou a extração e a limpeza e propôs decisões nos casos ambíguos. Ela também apontou problemas encontrados nos dados, que o usuário aprovou ou recusou antes de qualquer alteração.

## Processo

1. **Extração.** O texto foi extraído dos PDFs com `pdftotext` e `pdfplumber`, e os dois extratores foram comparados caractere por caractere. Algumas páginas também foram conferidas visualmente contra a imagem renderizada, principalmente nos PDFs com trava de cópia ou com fontes não embutidas.
2. **Limpeza.**
   - Saíram os cabeçalhos, os rodapés, as notas editoriais, as datas finais, as dedicatórias, as linhas pontilhadas e os separadores.
   - Foram convertidas as convenções de texto puro do Gutenberg, como "--" para "—" e os marcadores de itálico.
   - A ortografia original e as palavras arcaicas foram preservadas.
3. **Títulos.** As partes numeradas seguem o padrão "NOME - I". Quando o poema não tem título próprio, o título é a dedicatória mais o número, como "Ignoto Deo - XVII". Os títulos repetidos receberam o nome do livro de origem.
4. **Divisão por tokens.** Os textos longos foram divididos recursivamente em blocos de menos de 512 tokens, contados com o tokenizador `cl100k_base`. O corte cai de preferência no fim de uma estrofe ou parágrafo e, em último caso, num ponto final. Para cada livro foi gerado um .txt e uma lista de títulos.
5. **Curadoria de autoria.** Ficaram de fora os textos de outros autores:
   - prefácios e notas de Teófilo Braga e de Oliveira Martins;
   - poemas de João de Deus, Alberto Telles e Sténio;
   - traduções feitas por terceiros;
   - epígrafes.
6. **Deduplicação.** Os poemas foram comparados pelo conteúdo, com similaridade calculada sobre texto normalizado, e não pelo título. Assim se identificaram versões revistas do mesmo poema com nomes diferentes. Em cada caso foi mantida a primeira ocorrência.
7. **Classificação por gênero.** A classificação se baseou na forma do texto:
   - **Sonetos:** 14 versos em pelo menos 3 estrofes.
   - **Poemas:** os demais textos em verso. As obras divididas em partes ficaram inteiras num só arquivo.
   - **Outros:** a prosa.

## Resultado

O CSV final foi corrigido de 432 para 396 linhas. A coluna de autor foi corrigida, e foram removidos os textos de outros autores e as repetições. O resultado ficou em três arquivos:

- poemas: 244 linhas
- sonetos: 124 linhas
- outros: 28 linhas, todas de prosa de Antero

## Verificações e limitações

A cada etapa foram verificadas a integridade do texto em relação à fonte, a ordem dos títulos e a ausência de duplicatas. Alguns pontos dependem de julgamento ou de heurística e merecem revisão humana:

- **Estrofes:** duas quebras de estrofe em "Saudades Pagãs" são incertas.
- **Tokens:** a contagem pode variar conforme o tokenizador do modelo de destino.
- **Raios de extincta luz:** o texto veio de um espelho do Project Gutenberg, que pode diferir minimamente da versão atual do site.
- **Similaridade:** os limiares de semelhança usados na deduplicação e algumas classificações de fronteira foram decididos caso a caso. Um exemplo é CONFORTO, que entrou como soneto porque a própria fonte o chama assim.

A IA pode cometer erros. O resultado foi revisado pelo usuário ao longo do processo.
