# Como Mentir com Estatística: Gráficos, Visuais e Storytelling de Dados

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)

> *"The best way to learn to detect deception is to learn how to deceive."*
> — **Darrell Huff**, *How to Lie with Statistics* (1954)

## Sobre o Curso

Este repositório contém material didático completo sobre **manipulação visual de dados estatísticos** — como gráficos podem ser usados para enganar, distorcer e manipular a percepção do público, e, principalmente, **como identificar e evitar essas armadilhas**.

O curso é estruturado como uma jornada progressiva: cada notebook apresenta uma técnica de manipulação visual, demonstra como ela funciona com dados sintéticos, mostra a versão "honesta" do mesmo gráfico, e finaliza com exemplos do mundo real usando dados de políticas públicas brasileiras.

### Para quem é este material?

- Estudantes de graduação e pós-graduação em Ciência de Dados, Estatística, Jornalismo
- Profissionais que trabalham com dados e visualização
- Gestores públicos e analistas de políticas públicas
- Qualquer pessoa que queira desenvolver **letramento visual e estatístico**

---

## Conteúdo Programático

| # | Notebook | Tema Principal | Técnicas Abordadas |
|---|---------|----------------|---------------------|
| 1 | [Eixos e Escalas](notebooks/01_eixos_e_escalas.ipynb) | Manipulação de eixos | Eixo Y truncado, escalas logarítmicas, dual-axis enganoso, Lie Factor |
| 2 | [Cherry-Picking](notebooks/02_cherry_picking.ipynb) | Seleção enviesada de dados | Recorte temporal, omissão de dados, média vs mediana |
| 3 | [Gráficos Enganosos](notebooks/03_visualizacoes_enganosas.ipynb) | Tipos visuais que distorcem | Pie charts 3D, bolhas com área errada, pictogramas, mapas sem normalização |
| 4 | [Correlação ≠ Causalidade](notebooks/04_correlacao_causalidade.ipynb) | Falácias causais | Correlações espúrias, variáveis confundidoras, Paradoxo de Simpson |
| 5 | [Contexto e Framing](notebooks/05_contexto_e_framing.ipynb) | Manipulação narrativa | Absoluto vs per capita, framing de %, anotações tendenciosas, omissão de incerteza |

---

## Como Usar

### Pré-requisitos

- Python 3.10 ou superior
- Jupyter Notebook ou JupyterLab

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/como_mentir_estatistica.git
cd como_mentir_estatistica

# Crie um ambiente virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Instale as dependências
pip install -r requirements.txt

# Inicie o Jupyter
jupyter notebook
```

### Estrutura do Repositório

```
como_mentir_estatistica/
├── README.md                 ← Você está aqui
├── requirements.txt          ← Dependências Python
├── data/                     ← Datasets utilizados nos notebooks
│   └── README.md             ← Documentação das fontes de dados
├── notebooks/                ← Os 5 notebooks do curso
│   ├── 01_eixos_e_escalas.ipynb
│   ├── 02_cherry_picking.ipynb
│   ├── 03_visualizacoes_enganosas.ipynb
│   ├── 04_correlacao_causalidade.ipynb
│   └── 05_contexto_e_framing.ipynb
└── assets/                   ← Imagens e recursos auxiliares
```

---

## Fontes de Dados Reais

| Fonte | Dados Utilizados | URL |
|-------|-----------------|-----|
| IBGE | PIB, IPCA, PNAD | [ibge.gov.br](https://www.ibge.gov.br) |
| IPEA | Séries macroeconômicas | [ipeadata.gov.br](http://www.ipeadata.gov.br) |
| DataSUS | Mortalidade, indicadores de saúde | [datasus.saude.gov.br](https://datasus.saude.gov.br) |
| INEP | IDEB, ENEM | [inep.gov.br](https://www.gov.br/inep) |
| Portal da Transparência | Gastos públicos federais | [portaltransparencia.gov.br](https://portaltransparencia.gov.br) |
| Brasil.io | Dados de COVID-19 por município | [brasil.io](https://brasil.io) |

Detalhes completos sobre cada dataset na [documentação de dados](data/README.md).

---

## Referências Bibliográficas

### Livros Fundamentais

- **Huff, D.** (1954). *How to Lie with Statistics*. W. W. Norton & Company.
- **Tufte, E. R.** (2001). *The Visual Display of Quantitative Information*. 2nd ed. Graphics Press.
- **Cairo, A.** (2016). *The Truthful Art: Data, Charts, and Maps for Communication*. New Riders.
- **Cairo, A.** (2019). *How Charts Lie: Getting Smarter about Visual Information*. W. W. Norton.
- **Bergstrom, C. T. & West, J. D.** (2020). *Calling Bullshit: The Art of Skepticism in a Data-Driven World*. Random House.
- **Monmonier, M.** (2018). *How to Lie with Maps*. 3rd ed. University of Chicago Press.
- **Schwabish, J.** (2021). *Better Data Visualizations*. Columbia University Press.
- **Pearl, J. & Mackenzie, D.** (2018). *The Book of Why: The New Science of Cause and Effect*. Basic Books.
- **Wilke, C. O.** (2019). *Fundamentals of Data Visualization*. O'Reilly Media.

### Artigos Acadêmicos

- **Lisnic, M., Polychronis, C., Lex, A., & Kogan, M.** (2023). Misleading Beyond Visual Tricks: How People Actually Lie with Charts. *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*. ACM. [DOI](https://doi.org/10.1145/3544548.3580910)
- **Pandey, A. V., Rall, K., Satterthwaite, M. L., Nov, O., & Bertini, E.** (2015). How Deceptive Are Deceptive Visualizations? An Empirical Analysis of Common Distortion Techniques. *Proceedings of the 2015 CHI Conference*. ACM.
- **Lo, L. Y.-H., Gupta, A., Shao, K., Bertini, E., & Qu, H.** (2022). Misinformed by Visualization: What Do We Learn From Misinformative Visualizations? *Computer Graphics Forum*, 41(3).
- **Matejka, J. & Fitzmaurice, G.** (2017). Same Stats, Different Graphs: Generating Datasets with Varied Appearance and Identical Statistics through Simulated Annealing. *Proceedings of the 2017 CHI Conference*. ACM.

---

## Licença

Este material é distribuído sob a licença [MIT](LICENSE). Sinta-se livre para usar, adaptar e compartilhar com atribuição.

---

<p align="center">
  <i>Desenvolvido para fins educacionais — porque a melhor defesa contra a manipulação é entender como ela funciona.</i>
</p>
