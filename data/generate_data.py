"""
Generate realistic CSV data files for "How to Lie with Statistics" course
using Brazilian public policy data.
"""

import csv
import os
import random
import math

random.seed(1895)
DATA_DIR = os.path.dirname(os.path.abspath(__file__))


def write_csv(filename, headers, rows):
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    print(f"  Created {filename}: {len(rows)} rows")


# =============================================================================
# 1. PIB Brasil (GDP quarterly 2010-2024)
# =============================================================================
def generate_pib():
    # Annual GDP in billions BRL (approximate real values)
    annual_gdp = {
        2010: 3886, 2011: 4376, 2012: 4815, 2013: 5332, 2014: 5779,
        2015: 5996, 2016: 6269, 2017: 6585, 2018: 7004, 2019: 7389,
        2020: 7610, 2021: 8899, 2022: 9915, 2023: 10627, 2024: 11019
    }
    # Annual real GDP growth rates (%)
    annual_growth = {
        2010: 7.5, 2011: 4.0, 2012: 1.9, 2013: 3.0, 2014: 0.5,
        2015: -3.5, 2016: -3.3, 2017: 1.3, 2018: 1.8, 2019: 1.2,
        2020: -3.3, 2021: 5.0, 2022: 2.9, 2023: 2.9, 2024: 3.4
    }
    # Quarterly seasonal weights (Q1 slightly lower, Q4 slightly higher)
    q_weights = [0.235, 0.245, 0.255, 0.265]

    rows = []
    for year in range(2010, 2025):
        base = annual_gdp[year]
        growth = annual_growth[year]
        for q in range(4):
            gdp_q = round(base * q_weights[q], 1)
            # Distribute growth with slight quarterly variation
            q_growth = round(growth / 4 + random.uniform(-0.3, 0.3), 1)
            rows.append([year, q + 1, gdp_q, q_growth])

    write_csv('pib_brasil.csv', ['year', 'quarter', 'gdp_billions_brl', 'gdp_growth_pct'], rows)


# =============================================================================
# 2. IPCA Mensal (Monthly inflation 2015-2024)
# =============================================================================
def generate_ipca():
    # Annual IPCA values and approximate monthly distribution patterns
    annual_ipca = {
        2015: 10.67, 2016: 6.29, 2017: 2.95, 2018: 3.75, 2019: 4.31,
        2020: 4.52, 2021: 10.06, 2022: 5.79, 2023: 4.62, 2024: 4.83
    }
    # Monthly seasonal weights (food prices higher Jan-Apr, school March, etc.)
    monthly_weights = [1.15, 0.90, 0.85, 0.95, 0.80, 0.75, 0.70, 0.80, 0.90, 1.00, 1.10, 1.10]
    total_w = sum(monthly_weights)
    monthly_weights = [w / total_w for w in monthly_weights]

    rows = []
    # Track last 12 months for accumulated calculation
    last_12 = []

    for year in range(2015, 2025):
        annual = annual_ipca[year]
        for month in range(1, 13):
            # Monthly rate based on annual target with seasonal pattern and noise
            base_monthly = annual * monthly_weights[month - 1]
            noise = random.uniform(-0.08, 0.08)
            monthly_rate = round(base_monthly + noise, 2)

            last_12.append(monthly_rate)
            if len(last_12) > 12:
                last_12.pop(0)

            # Accumulated 12-month: compound the last 12 monthly rates
            if len(last_12) == 12:
                acc = 1.0
                for r in last_12:
                    acc *= (1 + r / 100)
                acc_12m = round((acc - 1) * 100, 2)
            else:
                acc_12m = ""

            rows.append([year, month, monthly_rate, acc_12m])

    write_csv('ipca_mensal.csv', ['year', 'month', 'ipca_monthly_pct', 'ipca_accumulated_12m_pct'], rows)


# =============================================================================
# 3. Desemprego Trimestral (Quarterly unemployment 2012-2024)
# =============================================================================
def generate_desemprego():
    # Quarterly unemployment rates (approximate PNAD Continua values)
    # Format: (year, q1, q2, q3, q4)
    data = [
        (2012, 7.9, 7.5, 7.1, 6.9),
        (2013, 8.0, 7.4, 6.9, 6.2),
        (2014, 7.2, 6.8, 6.6, 6.5),
        (2015, 7.9, 8.3, 8.9, 9.0),
        (2016, 10.9, 11.2, 11.8, 12.0),
        (2017, 13.7, 13.0, 12.4, 11.8),
        (2018, 13.1, 12.4, 11.9, 11.6),
        (2019, 12.7, 12.0, 11.8, 11.0),
        (2020, 12.2, 13.3, 14.6, 13.9),
        (2021, 14.7, 14.1, 12.6, 11.1),
        (2022, 11.1, 9.3, 8.7, 7.9),
        (2023, 8.8, 8.0, 7.7, 7.4),
        (2024, 7.9, 7.1, 6.9, 6.8),
    ]
    # Labor force in millions (grew from ~94M in 2012 to ~109M in 2024)
    labor_force_start = 94.0
    labor_force_end = 109.0
    total_quarters = len(data) * 4

    rows = []
    qi = 0
    for year, q1, q2, q3, q4 in data:
        for q, rate in enumerate([q1, q2, q3, q4], 1):
            lf = round(labor_force_start + (labor_force_end - labor_force_start) * qi / (total_quarters - 1)
                       + random.uniform(-0.5, 0.5), 1)
            rows.append([year, q, rate, lf])
            qi += 1

    write_csv('desemprego_trimestral.csv',
              ['year', 'quarter', 'unemployment_rate_pct', 'labor_force_millions'], rows)


# =============================================================================
# 4. Mortalidade Infantil por Estado (2000, 2005, 2010, 2015, 2020)
# =============================================================================
def generate_mortalidade():
    # All 27 UFs with regions and approximate mortality rates for year 2000
    # Rates approximate real DATASUS/IBGE data
    states = [
        # (state_name, uf, region, rate_2000)
        ("Acre", "AC", "Norte", 31.5),
        ("Alagoas", "AL", "Nordeste", 51.8),
        ("Amapa", "AP", "Norte", 28.3),
        ("Amazonas", "AM", "Norte", 30.1),
        ("Bahia", "BA", "Nordeste", 36.4),
        ("Ceara", "CE", "Nordeste", 33.8),
        ("Distrito Federal", "DF", "Centro-Oeste", 16.9),
        ("Espirito Santo", "ES", "Sudeste", 18.5),
        ("Goias", "GO", "Centro-Oeste", 21.4),
        ("Maranhao", "MA", "Nordeste", 40.2),
        ("Mato Grosso", "MT", "Centro-Oeste", 23.5),
        ("Mato Grosso do Sul", "MS", "Centro-Oeste", 21.8),
        ("Minas Gerais", "MG", "Sudeste", 23.5),
        ("Para", "PA", "Norte", 29.2),
        ("Paraiba", "PB", "Nordeste", 39.7),
        ("Parana", "PR", "Sul", 18.5),
        ("Pernambuco", "PE", "Nordeste", 37.5),
        ("Piaui", "PI", "Nordeste", 34.6),
        ("Rio de Janeiro", "RJ", "Sudeste", 19.8),
        ("Rio Grande do Norte", "RN", "Nordeste", 37.2),
        ("Rio Grande do Sul", "RS", "Sul", 14.7),
        ("Rondonia", "RO", "Norte", 27.3),
        ("Roraima", "RR", "Norte", 22.8),
        ("Santa Catarina", "SC", "Sul", 14.2),
        ("Sao Paulo", "SP", "Sudeste", 16.9),
        ("Sergipe", "SE", "Nordeste", 38.1),
        ("Tocantins", "TO", "Norte", 29.8),
    ]

    # Reduction factors by region for each period (cumulative from 2000)
    # Northeast improved fastest in absolute terms, but South had lowest baseline
    # National: 26.1 (2000) -> 19.4 (2005) -> 15.1 (2010) -> 13.3 (2015) -> 11.5 (2020)
    region_factors = {
        # Factors to multiply 2000 rate for each year
        "Norte":        {2000: 1.00, 2005: 0.78, 2010: 0.62, 2015: 0.52, 2020: 0.46},
        "Nordeste":     {2000: 1.00, 2005: 0.72, 2010: 0.52, 2015: 0.40, 2020: 0.33},
        "Sudeste":      {2000: 1.00, 2005: 0.79, 2010: 0.66, 2015: 0.58, 2020: 0.52},
        "Sul":          {2000: 1.00, 2005: 0.82, 2010: 0.72, 2015: 0.63, 2020: 0.58},
        "Centro-Oeste": {2000: 1.00, 2005: 0.80, 2010: 0.67, 2015: 0.57, 2020: 0.50},
    }

    years = [2000, 2005, 2010, 2015, 2020]
    rows = []
    for name, uf, region, rate_2000 in states:
        for year in years:
            factor = region_factors[region][year]
            rate = round(rate_2000 * factor + random.uniform(-0.8, 0.8), 1)
            rate = max(5.0, rate)  # floor
            rows.append([name, uf, region, year, rate])

    write_csv('mortalidade_infantil.csv',
              ['state', 'uf', 'region', 'year', 'mortality_rate_per_1000'], rows)


# =============================================================================
# 5. COVID Estados (cumulative by state, end of 2021)
# =============================================================================
def generate_covid():
    # Approximate real data by state as of Dec 2021
    # (state, uf, region, population_millions, cases_thousands, deaths_thousands)
    states_covid = [
        ("Acre", "AC", "Norte", 0.91, 88, 1.8),
        ("Alagoas", "AL", "Nordeste", 3.35, 242, 6.4),
        ("Amapa", "AP", "Norte", 0.86, 125, 2.0),
        ("Amazonas", "AM", "Norte", 4.21, 430, 13.8),
        ("Bahia", "BA", "Nordeste", 14.93, 1251, 29.9),
        ("Ceara", "CE", "Nordeste", 9.19, 960, 25.5),
        ("Distrito Federal", "DF", "Centro-Oeste", 3.09, 527, 11.5),
        ("Espirito Santo", "ES", "Sudeste", 4.06, 624, 13.5),
        ("Goias", "GO", "Centro-Oeste", 7.11, 879, 25.7),
        ("Maranhao", "MA", "Nordeste", 7.11, 369, 10.5),
        ("Mato Grosso", "MT", "Centro-Oeste", 3.53, 530, 13.9),
        ("Mato Grosso do Sul", "MS", "Centro-Oeste", 2.81, 389, 10.0),
        ("Minas Gerais", "MG", "Sudeste", 21.29, 2210, 57.2),
        ("Para", "PA", "Norte", 8.69, 617, 17.4),
        ("Paraiba", "PB", "Nordeste", 4.04, 462, 9.8),
        ("Parana", "PR", "Sul", 11.52, 1563, 40.8),
        ("Pernambuco", "PE", "Nordeste", 9.62, 683, 20.8),
        ("Piaui", "PI", "Nordeste", 3.27, 324, 7.3),
        ("Rio de Janeiro", "RJ", "Sudeste", 17.37, 1318, 70.1),
        ("Rio Grande do Norte", "RN", "Nordeste", 3.53, 389, 8.3),
        ("Rio Grande do Sul", "RS", "Sul", 11.42, 1508, 37.2),
        ("Rondonia", "RO", "Norte", 1.80, 272, 6.7),
        ("Roraima", "RR", "Norte", 0.63, 130, 2.0),
        ("Santa Catarina", "SC", "Sul", 7.25, 1224, 21.5),
        ("Sao Paulo", "SP", "Sudeste", 46.29, 4456, 154.3),
        ("Sergipe", "SE", "Nordeste", 2.32, 284, 6.1),
        ("Tocantins", "TO", "Norte", 1.59, 236, 3.9),
    ]

    rows = []
    for name, uf, region, pop_m, cases_k, deaths_k in states_covid:
        population = int(pop_m * 1_000_000)
        total_cases = int(cases_k * 1000)
        total_deaths = int(deaths_k * 1000)
        cases_per_100k = round(total_cases / population * 100_000, 1)
        deaths_per_100k = round(total_deaths / population * 100_000, 1)
        rows.append([name, uf, region, population, total_cases, total_deaths,
                     cases_per_100k, deaths_per_100k])

    write_csv('covid_estados.csv',
              ['state', 'uf', 'region', 'population', 'total_cases', 'total_deaths',
               'cases_per_100k', 'deaths_per_100k'], rows)


# =============================================================================
# 6. IDEB Brasil (biennial 2005-2023)
# =============================================================================
def generate_ideb():
    # Approximate real IDEB scores and targets
    # (year, anos_iniciais_score, anos_iniciais_target,
    #        anos_finais_score, anos_finais_target,
    #        ensino_medio_score, ensino_medio_target)
    data = [
        (2005, 3.8, None,  3.5, None,  3.4, None),
        (2007, 4.2, 3.9,   3.8, 3.5,   3.5, 3.4),
        (2009, 4.6, 4.2,   4.0, 3.7,   3.6, 3.5),
        (2011, 5.0, 4.6,   4.1, 3.9,   3.7, 3.7),
        (2013, 5.2, 4.9,   4.2, 4.4,   3.7, 3.9),
        (2015, 5.5, 5.2,   4.5, 4.7,   3.7, 4.3),
        (2017, 5.8, 5.5,   4.7, 5.0,   3.8, 4.7),
        (2019, 5.9, 5.7,   4.9, 5.2,   4.2, 5.0),
        (2021, 5.8, 5.9,   5.1, 5.5,   4.2, 5.2),
        (2023, 6.0, 6.0,   5.1, 5.7,   4.3, 5.4),
    ]

    rows = []
    for year, ai_s, ai_t, af_s, af_t, em_s, em_t in data:
        ai_t_val = ai_t if ai_t is not None else ""
        af_t_val = af_t if af_t is not None else ""
        em_t_val = em_t if em_t is not None else ""
        rows.append([year, "anos_iniciais", ai_s, ai_t_val])
        rows.append([year, "anos_finais", af_s, af_t_val])
        rows.append([year, "ensino_medio", em_s, em_t_val])

    write_csv('ideb_brasil.csv', ['year', 'school_level', 'ideb_score', 'target'], rows)


# =============================================================================
# 7. Educacao x Renda (500 synthetic individuals)
# =============================================================================
def generate_educacao_renda():
    regions = ["Norte", "Nordeste", "Sudeste", "Sul", "Centro-Oeste"]
    region_weights = [0.09, 0.27, 0.42, 0.14, 0.08]  # approximate population share
    region_income_factor = {
        "Norte": 0.78, "Nordeste": 0.65, "Sudeste": 1.15,
        "Sul": 1.10, "Centro-Oeste": 1.08
    }
    genders = ["M", "F"]

    # Education distribution: realistic for Brazil
    # education_years: 0-4 (fundamental incompleto), 5-8 (fundamental),
    # 9-11 (medio), 12-15 (superior), 16+ (pos-graduacao)
    rows = []
    for _ in range(500):
        # Pick region
        r = random.random()
        cum = 0
        region = regions[-1]
        for reg, w in zip(regions, region_weights):
            cum += w
            if r <= cum:
                region = reg
                break

        gender = random.choice(genders)
        age = random.randint(18, 65)

        # Education years: skewed distribution
        ed_roll = random.random()
        if ed_roll < 0.08:
            education_years = random.randint(0, 4)
        elif ed_roll < 0.25:
            education_years = random.randint(5, 8)
        elif ed_roll < 0.58:
            education_years = random.randint(9, 11)
        elif ed_roll < 0.88:
            education_years = random.randint(12, 15)
        else:
            education_years = random.randint(16, 20)

        # Income model: log-linear with education, age, gender, region
        min_wage = 1412
        log_base = math.log(min_wage)

        # Base income from education (strong positive effect)
        log_income = log_base + 0.12 * education_years

        # Age effect (peaks around 45)
        age_effect = 0.03 * age - 0.0003 * age ** 2
        log_income += age_effect

        # Gender gap (unfortunately realistic for Brazil: ~20% gap)
        if gender == "F":
            log_income -= 0.18

        # Regional factor
        log_income += math.log(region_income_factor[region])

        # Random noise
        log_income += random.gauss(0, 0.35)

        income = math.exp(log_income)
        # Floor at minimum wage (most formal workers), but allow some below for informal
        if random.random() < 0.85:
            income = max(income, min_wage)
        else:
            income = max(income, min_wage * 0.5)

        # Cap extremely high values
        income = min(income, 60000)
        income = round(income, 2)

        rows.append([education_years, income, age, gender, region])

    write_csv('educacao_renda.csv',
              ['education_years', 'monthly_income_brl', 'age', 'gender', 'region'], rows)


# =============================================================================
# Main
# =============================================================================
if __name__ == '__main__':
    print("Generating CSV data files...")
    generate_pib()
    generate_ipca()
    generate_desemprego()
    generate_mortalidade()
    generate_covid()
    generate_ideb()
    generate_educacao_renda()
    print("\nAll files generated successfully!")
