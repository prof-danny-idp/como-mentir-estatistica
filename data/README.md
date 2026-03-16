# Dados Utilizados no Curso

Este diretório contém os datasets utilizados nos notebooks do curso "Como Mentir com Estatística".

## Fontes e Descrições

| Arquivo | Descrição | Fonte Original | Período |
|---------|-----------|----------------|---------|
| `pib_brasil.csv` | PIB trimestral do Brasil (R$ bilhões) | IBGE / Contas Nacionais | 2010–2024 |
| `ipca_mensal.csv` | Inflação mensal (IPCA) e acumulado 12 meses | IBGE / SNIPC | 2015–2024 |
| `desemprego_trimestral.csv` | Taxa de desemprego trimestral (PNAD Contínua) | IBGE / PNAD Contínua | 2012–2024 |
| `mortalidade_infantil.csv` | Mortalidade infantil por estado e ano | DataSUS / MS | 2000–2020 |
| `covid_estados.csv` | COVID-19 acumulado por estado (dez/2021) | Brasil.io / MS | dez/2021 |
| `ideb_brasil.csv` | IDEB por nível de ensino (bienal) | INEP / MEC | 2005–2023 |
| `educacao_renda.csv` | Educação vs renda (500 indivíduos sintéticos) | Baseado na PNAD | Sintético |

## Notas Importantes

### Sobre a natureza dos dados

Os dados neste repositório são **aproximações realistas** baseadas em fontes oficiais brasileiras. Eles foram gerados sinteticamente a partir de valores de referência publicados por IBGE, IPEA, INEP, DataSUS e outras fontes governamentais.

**Para análises oficiais, sempre consulte as fontes primárias:**
- [IBGE](https://www.ibge.gov.br) — PIB, IPCA, PNAD
- [IPEA Data](http://www.ipeadata.gov.br) — Séries macroeconômicas
- [DataSUS](https://datasus.saude.gov.br) — Indicadores de saúde
- [INEP](https://www.gov.br/inep) — IDEB, ENEM
- [Portal da Transparência](https://portaltransparencia.gov.br) — Gastos públicos
- [Brasil.io](https://brasil.io) — Dados abertos de COVID-19

### Estrutura dos arquivos

Todos os arquivos estão em formato CSV (UTF-8, separador vírgula) e podem ser lidos com:

```python
import pandas as pd
df = pd.read_csv('data/nome_do_arquivo.csv')
```

### Script de geração

O script `generate_data.py` contém o código usado para gerar os datasets sintéticos. Ele pode ser executado para regenerar os dados:

```bash
python data/generate_data.py
```

## Dicionário de Variáveis

### pib_brasil.csv
- `year`: Ano (2010–2024)
- `quarter`: Trimestre (1–4)
- `gdp_billions_brl`: PIB em R$ bilhões (nominal)
- `gdp_growth_pct`: Crescimento % em relação ao trimestre anterior

### ipca_mensal.csv
- `year`: Ano
- `month`: Mês (1–12)
- `ipca_monthly_pct`: Variação mensal do IPCA (%)
- `ipca_accumulated_12m_pct`: IPCA acumulado 12 meses (%)

### desemprego_trimestral.csv
- `year`: Ano
- `quarter`: Trimestre (1–4)
- `unemployment_rate_pct`: Taxa de desemprego (%)
- `labor_force_millions`: Força de trabalho (milhões de pessoas)

### mortalidade_infantil.csv
- `state`: Nome do estado
- `uf`: Sigla do estado
- `region`: Região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste)
- `year`: Ano (2000, 2005, 2010, 2015, 2020)
- `mortality_rate_per_1000`: Óbitos infantis por 1.000 nascidos vivos

### covid_estados.csv
- `state`: Nome do estado
- `uf`: Sigla
- `region`: Região
- `population`: População estimada
- `total_cases`: Total de casos confirmados
- `total_deaths`: Total de óbitos
- `cases_per_100k`: Casos por 100 mil habitantes
- `deaths_per_100k`: Óbitos por 100 mil habitantes

### ideb_brasil.csv
- `year`: Ano da avaliação (bienal)
- `school_level`: Nível de ensino (anos_iniciais, anos_finais, ensino_medio)
- `ideb_score`: Nota IDEB observada
- `target`: Meta projetada pelo MEC

### educacao_renda.csv
- `education_years`: Anos de estudo
- `monthly_income_brl`: Renda mensal (R$)
- `age`: Idade
- `gender`: Gênero (M/F)
- `region`: Região do Brasil
