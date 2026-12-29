# 🃏 Stronger or Just More Complex? 26 Years of Yu-Gi-Oh! Cards | Mais fortes ou só mais complexas? 26 anos de cartas de Yu-Gi-Oh!

[English](#english) | [Português](#português)

## English

Players often talk about *power creep*: the idea that new cards keep getting stronger. I tested it with data on **about 8,900 monsters released from 1999 to 2025**.

**Tools:** Python, Pandas, Matplotlib and Jupyter Notebook

### 🔍 Answer

**In ATK, hardly. In effects, there are signs that cards became much more complex.**

| Period | Average ATK, all monsters | Average ATK, level 1–4 | Extra Deck share | Words per effect (median) |
|---|---|---|---|---|
| 1999–2003 | 1324 | 1048 | 6% | 28 |
| 2004–2008 | 1499 | 1048 | 9% | 31 |
| 2009–2013 | 1496 | 1024 | 22% | 40 |
| 2014–2018 | 1541 | 961 | 28% | 68 |
| 2019–2025 | 1612 | 885 | 32% | 83 |

- **Basic monsters got weaker in ATK:** the average fell from 1048 to 885 among level 1 to 4 main deck monsters.
- **The overall average is misleading:** since 2004–2008, average ATK fell both inside and outside the Extra Deck, but the overall average rose, because the Extra Deck became a larger share of releases. This is known as **Simpson's paradox**.
- **Effects grew:** the median effect went from 18 words in 1999 to 87 in 2025.

![Average ATK by year](images/ataque_por_ano.png)

![Words per effect by year](images/texto_por_ano.png)

### 🏆 Which archetypes got the most support?

Here I used all 13,762 cards, including spells and traps.

- **Most cards:** Number (167), HERO (155), Performapal (101) and Archfiend (92).
- **Steadiest support:** Archfiend received new cards in 22 different years, and HERO in 19.
- **Yearly highlights:** HERO led from 2005 to 2007, and Number in 2013 and 2014. From 2017 to 2025, every year had a debuting archetype in the lead, alone or tied.
- **Text:** it also grew for spells (from 21 to 74 words) and traps (from 27 to 72), comparing 1999–2003 with 2019–2025.

![Archetypes with the most cards](images/arquetipos_mais_cartas.png)

The full year-by-year list is in [`data/destaques_por_ano.csv`](data/destaques_por_ano.csv).

### 📅 How many cards are released each year?

Average per year in each anime era:

| Era | All cards | Fusion | Synchro | Xyz | Pendulum | Link |
|---|---|---|---|---|---|---|
| Duel Monsters | 344 | 13 | 0 | 0 | 0 | 0 |
| GX | 348 | 18 | 0 | 0 | 0 | 0 |
| 5D's | 552 | 9 | 51 | 0 | 0 | 0 |
| ZEXAL | 510 | 4 | 12 | 81 | 0 | 0 |
| ARC-V | 626 | 33 | 28 | 34 | 68 | 0 |
| VRAINS | 691 | 22 | 20 | 19 | 21 | 100 |
| After VRAINS | 609 | 34 | 30 | 29 | 18 | 31 |

- **Each new mechanic starts strong and then falls:** Xyz peaked at 99 in 2013, Pendulum at 79 in 2015 and Link at 111 in 2018.
- **Fusion recovered:** from 2 monsters per year in 2012 and 2013 to 46 in 2024.

![Monsters released per year by type](images/lancamentos_por_tipo.png)

The year-by-year table is in [`data/lancamentos_por_ano.csv`](data/lancamentos_por_ano.csv).

### 🧭 How I did the analysis

1. **Collected:** a Python script combines the cards with set release dates to find each card's first release.
2. **Cleaned:** I removed cards with no release date, cards with a variable ATK ("?") and duplicates.
3. **Analyzed:** I compared ATK, card mix and effect length over time.
4. **Concluded:** I recorded the results and the limits of the analysis.

The full walkthrough is in [`Analysis.ipynb`](Analysis.ipynb) (card strength), [`Archetypes.ipynb`](Archetypes.ipynb) (archetypes and yearly highlights) and [`Releases.ipynb`](Releases.ipynb) (releases per year).

### ⚠️ Limitations

- Long text suggests complexity, but does not prove a card is stronger.
- The text comes from the current database. Older cards may have been reworded, and the writing style changed over time.
- The analysis does not use tournament results. The ATK part covers only monsters.
- Number of cards is not popularity. Archetypes are identified mainly by card name, and I removed generic words such as "Fusion".

### ▶️ How to run

```bash
pip install -r requirements.txt
jupyter notebook
```

The data is already in the `data` folder. To download it again (about 200 MB), run `python coletar_dados.py`. Newer data may change the results slightly.

---

## Português

Jogadores falam muito em *power creep*: a ideia de que cartas novas são cada vez mais fortes. Testei isso com dados de **cerca de 8.900 monstros lançados de 1999 a 2025**.

**Ferramentas:** Python, Pandas, Matplotlib e Jupyter Notebook

### 🔍 Resposta

**No ataque, quase não. Nos efeitos, há sinais de que as cartas ficaram bem mais complexas.**

| Período | Ataque médio, todos | Ataque médio, nível 1 a 4 | Parte do Extra Deck | Palavras por efeito (mediana) |
|---|---|---|---|---|
| 1999–2003 | 1324 | 1048 | 6% | 28 |
| 2004–2008 | 1499 | 1048 | 9% | 31 |
| 2009–2013 | 1496 | 1024 | 22% | 40 |
| 2014–2018 | 1541 | 961 | 28% | 68 |
| 2019–2025 | 1612 | 885 | 32% | 83 |

- **Os monstros básicos perderam ataque:** a média caiu de 1048 para 885 nos monstros de nível 1 a 4 do deck principal.
- **A média geral engana:** desde 2004–2008, o ataque médio caiu dentro e fora do Extra Deck, mas a média geral subiu, porque o Extra Deck passou a ocupar uma parte maior dos lançamentos. Isso se chama **paradoxo de Simpson**.
- **Os efeitos cresceram:** a mediana foi de 18 palavras em 1999 para 87 em 2025.

![Ataque médio por ano](images/ataque_por_ano.png)

![Palavras por efeito em cada ano](images/texto_por_ano.png)

### 🏆 Quais arquétipos receberam mais suporte?

Aqui usei todas as 13.762 cartas, incluindo magias e armadilhas.

- **Mais cartas:** Number (167), HERO (155), Performapal (101) e Archfiend (92).
- **Suporte mais constante:** Archfiend recebeu cartas novas em 22 anos diferentes, e HERO, em 19.
- **Destaques por ano:** HERO liderou de 2005 a 2007, e Number, em 2013 e 2014. De 2017 a 2025, todo ano teve um arquétipo estreante na liderança, sozinho ou empatado.
- **Texto:** também cresceu nas magias (de 21 para 74 palavras) e nas armadilhas (de 27 para 72), comparando 1999–2003 com 2019–2025.

![Arquétipos com mais cartas](images/arquetipos_mais_cartas.png)

A lista completa, ano a ano, está em [`data/destaques_por_ano.csv`](data/destaques_por_ano.csv).

### 📅 Quantas cartas são lançadas por ano?

Média por ano em cada fase do anime:

| Fase | Todas as cartas | Fusão | Sincro | Xyz | Pêndulo | Link |
|---|---|---|---|---|---|---|
| Duel Monsters | 344 | 13 | 0 | 0 | 0 | 0 |
| GX | 348 | 18 | 0 | 0 | 0 | 0 |
| 5D's | 552 | 9 | 51 | 0 | 0 | 0 |
| ZEXAL | 510 | 4 | 12 | 81 | 0 | 0 |
| ARC-V | 626 | 33 | 28 | 34 | 68 | 0 |
| VRAINS | 691 | 22 | 20 | 19 | 21 | 100 |
| Depois de VRAINS | 609 | 34 | 30 | 29 | 18 | 31 |

- **Cada mecânica nova começa forte e depois cai:** Xyz chegou a 99 em 2013, Pêndulo a 79 em 2015 e Link a 111 em 2018.
- **Fusão se recuperou:** de 2 monstros por ano em 2012 e 2013 para 46 em 2024.

![Monstros lançados por ano e por tipo](images/lancamentos_por_tipo.png)

A tabela ano a ano está em [`data/lancamentos_por_ano.csv`](data/lancamentos_por_ano.csv).

### 🧭 Como fiz a análise

1. **Coletei:** um script em Python junta as cartas com as datas das coleções para achar o primeiro lançamento de cada uma.
2. **Limpei:** retirei cartas sem data, com ataque variável ("?") e repetidas.
3. **Analisei:** comparei ataque, mistura de cartas e tamanho dos efeitos ao longo do tempo.
4. **Concluí:** registrei os resultados e os limites da análise.

O passo a passo completo está em [`Analysis.ipynb`](Analysis.ipynb) (força das cartas), [`Archetypes.ipynb`](Archetypes.ipynb) (arquétipos e destaques do ano) e [`Releases.ipynb`](Releases.ipynb) (lançamentos por ano).

### ⚠️ Limitações

- Texto longo indica complexidade, mas não prova que a carta é mais forte.
- O texto é o da base atual. Cartas antigas podem ter sido reescritas, e o estilo de escrita mudou com o tempo.
- A análise não usa resultados de torneios. A parte de ataque inclui só monstros.
- Quantidade de cartas não é popularidade. Os arquétipos são identificados principalmente pelo nome da carta, e retirei palavras genéricas, como "Fusion".

### ▶️ Como executar

```bash
pip install -r requirements.txt
jupyter notebook
```

Os dados já estão na pasta `data`. Para baixar de novo (cerca de 200 MB), rode `python coletar_dados.py`. Dados mais novos podem mudar um pouco os resultados.

---

## 📚 Data | Dados

[YGOJSON](https://github.com/iconmaster5326/YGOJSON), which combines data from | que reúne dados de [YGOPRODeck](https://ygoprodeck.com/) e/and [Yaml Yugi](https://github.com/DawnbrandBots/yaml-yugi).

Fan project, not affiliated with Konami. | Projeto de fã, sem ligação com a Konami.

## 📫 Contact | Contato

Osni Filipo | [LinkedIn](https://www.linkedin.com/in/osni-filipo/) | [GitHub](https://github.com/OsniFilipo)
