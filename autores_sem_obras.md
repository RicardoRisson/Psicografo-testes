# Autores com dificuldade extrema

Autores do *Parnaso de Além-Túmulo* para os quais não se encontrou nenhuma obra publicada em vida que pudesse entrar no dataset.

| Autor | O que foi tentado | Situação |
|---|---|---|
| Lucindo Filho | `corpus/lucindo filho - Flores Exóticas - hemoteca.pdf`: é a *Revista Maritima Brazileira* (1898), que só cita "Flores exóticas (Obras posthumas), do Lucindo Filho" numa lista bibliográfica. | Nenhum texto dele encontrado. *Flores exóticas* é póstumo (pode entrar, mas falta o PDF do livro). |
| Souza Caldas | `corpus/souza_caldas__obras_poeticas_tomo_2.pdf`: as *Obras Poéticas* saíram em Paris em 1820–21; o autor morreu em 1814. | Feito: `main/souza caldas/` com 19 poemas e sonetos e a *Carta a João de Deus Pires Ferreira* (tomo II, 1821). Ficaram fora: os poemas que o editor Stockler diz ter alterado (Odes I, II, III, V, VI, VII, VIII, IX, a cantata *Pigmalião* e *As Aves*), a *Ode sobre o Amor* (do próprio Stockler), as notas do editor, as citações de Camões e Virgílio, o trecho em italiano, inglês, francês e latim da carta e 3 poemas com leitura duvidosa. O tomo I (Salmos vertidos) é tradução. |
| Juvenal Galeno | `corpus/juvenal_galeno__lendas_e_cancoes_populares.pdf`: não é o livro, é um capítulo acadêmico de 2017 (UFC) que só cita trechos de poemas; o antigo `obras_autorais/poemas_juvenal_galeno.csv` trazia a introdução crítica de outra pessoa. | Falta uma edição de *Lendas e Canções Populares* (1865) para conferir os poemas. |

## Autores retirados por grafia modernizada

As fontes abaixo traziam a grafia atualizada pela edição moderna (ex.: "ela", "belo", "anos", "ilusão" no lugar de "ella", "bello", "annos", "illusão"). Saíram do dataset até se achar uma edição da época.

| Autor | O que saiu | Observação |
|---|---|---|
| Artur Azevedo | pasta inteira (*Contos fora de moda*) | |
| Augusto de Lima | pasta inteira (*Poesias*) | |
| Augusto dos Anjos | pasta inteira (*Eu e outras poesias*) | |
| Auta de Souza | pasta inteira (*Horto*) | Erro na retirada: `corpus/auta_de_souza__horto.pdf` é o scan de 1900, na grafia da época. Sendo refeita a partir dele. |
| Belmiro Braga | pasta inteira (*Parnaso Brasileiro*, grafia de 1943: "sôbre", "dêstes") | Duvidoso: a edição não tem data e a grafia já é a de 1943; falta uma edição anterior. |
| Bittencourt Sampaio | pasta inteira (*Poesias*, Thesaurus 2005) | |
| Casimiro de Abreu | pasta inteira (*As Primaveras*) | |
| Castro Alves | pasta inteira (*Espumas Flutuantes*) | |
| Cruz e Sousa | pasta inteira (*Broquéis* e outros) | |
| Dom Pedro II | pasta inteira (diários, charadas e poemas em transcrição modernizada) | Os diários e as charadas seguem fora (os 43 PDFs são transcrições modernas). Os poemas voltaram: 7 sonetos e 1 quadra das *Poesias* de 1889 (`corpus/dom_pedro_ii__poesias.pdf`); *A' morte do principe D. Pedro* veio da edição de 1932, porque a p. 1 de 1889 falta no scan. Traduções e textos em francês não entram. |
| Fagundes Varela | pasta inteira | |
| José do Patrocínio | pasta inteira (*Os Retirantes*) | |
| Júlio Dinis | pasta inteira (*As Pupilas do Sr. Reitor*) | |
| Luís Guimarães Júnior | pasta inteira (*Sonetos e Rimas*) | |
| Raimundo Correia | pasta inteira (*Aleluias*) | |
| Raul de Leoni | pasta inteira (*Luz Mediterrânea*) | |
| Alberto de Oliveira | 107 poemas e 80 sonetos modernizados; ficaram 46 poemas e 10 sonetos em grafia antiga | |
| Antero de Quental | 184 poemas, 117 sonetos e 12 linhas de "outros" (*Duas palavras*, *A João de Deus*) | |
| Olavo Bilac | 93 poemas e 73 sonetos (*Panóplias*, *Via-Láctea*, *Sarças de fogo*, *Alma inquieta*, *As viagens*, *O caçador de esmeraldas*) | Refeitos a partir de `corpus/olavo_bilac__poesias_1902.pdf` (Garnier, 1902): 9 da *Via-Láctea*, 13 de *Sarças de fogo*, 37 de *Alma inquieta*, 9 de *As viagens*. Os demais ficaram de fora por palavra, acento ou sinal ilegível no scan; *O Brasil* e *O voador* faltam no scan (pp. 235–236); traduções (Calderon, Gautier, Baudelaire, Leconte de Lisle, Pouchkine, Shakespeare, Grandmougin) não entram |
