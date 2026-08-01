# Projeto de Visualização de Dados e Business Intelligence

## Aluna

Carolina da Silva Corrêa

**Curso:** Carreira Tech  
**Trilha:** Análise de Dados  
**Projeto Avaliativo:** Módulo 1

---

# Objetivo

O objetivo deste projeto foi utilizar a base HR (Human Resources) do FreeSQL para praticar consultas SQL e realizar uma Análise Exploratória de Dados (EDA) utilizando Python.

Durante o desenvolvimento foram utilizados conceitos estudados no módulo, como consultas SQL, LEFT JOIN, filtro com WHERE, exportação para arquivos CSV, estatística descritiva e visualização de dados.

---

# Base de dados utilizada

Foi utilizada a base HR (Human Resources), que contém informações sobre funcionários, departamentos, cargos e localização da empresa.

As tabelas utilizadas foram:

- EMPLOYEES
- DEPARTMENTS
- JOBS
- LOCATIONS
- COUNTRIES
- REGIONS

---

# Consultas SQL

## Query 1

A primeira consulta relaciona as tabelas EMPLOYEES, DEPARTMENTS e JOBS.

O objetivo foi analisar os salários dos funcionários de acordo com o departamento e o cargo ocupado.

Foram utilizados dois LEFT JOIN e um filtro WHERE, conforme solicitado na atividade.

## Query 2

A segunda consulta relaciona EMPLOYEES, DEPARTMENTS, LOCATIONS, COUNTRIES e REGIONS.

O objetivo foi analisar a distribuição geográfica dos funcionários e comparar os salários entre as regiões.

Também foram utilizados LEFT JOIN e um filtro WHERE.

---

# Análise em Python

Após exportar os resultados para arquivos CSV, eles foram importados utilizando a biblioteca Pandas.

Foram realizadas:

- Visualização das primeiras linhas;
- Identificação dos tipos de dados;
- Verificação de valores nulos;
- Média salarial;
- Mediana salarial;
- Menor salário;
- Maior salário;
- Média salarial por departamento;
- Média salarial por região.

Também foram criados:

- Histograma da distribuição dos salários;
- Boxplot para identificação de possíveis outliers.

---

# Principais resultados encontrados

A base analisada possui 107 funcionários.

- Média salarial: R$ 6.461,83
- Mediana salarial: R$ 6.200,00
- Menor salário: R$ 2.100,00
- Maior salário: R$ 24.000,00

Foi possível observar diferenças salariais entre departamentos. O departamento Executive apresentou a maior média salarial.

Na análise por região foi possível perceber que a região Europe apresentou média salarial superior à região Americas.

O boxplot permitiu identificar funcionários com salários acima da maior parte da base analisada, caracterizando possíveis outliers.

---

# Estrutura do projeto

- README.md
- consultas.sql
- analise.py
- query_01.csv
- query_02.csv
- requirements.txt
- .gitignore
- histograma_salarios.png
- boxplot_salarios.png
- roteiro_video.md

---

# Como executar

1. Instalar as dependências:

```bash
pip install -r requirements.txt
```

2. Executar:

```bash
python analise.py
```

---

# Resultados gráficos

Após executar o arquivo `analise.py`, serão gerados:

```markdown
![Histograma](histograma_salarios.png)

![Boxplot](boxplot_salarios.png)
```

---

# Possíveis melhorias

- Comparar salários por cargo;
- Comparar salários entre países;
- Desenvolver um dashboard em Power BI;
- Analisar tempo de empresa;
- Explorar novas visualizações.

---

# Conclusão

Este projeto permitiu aplicar na prática os conhecimentos estudados durante o módulo utilizando SQL para extração de dados e Python para análise exploratória e visualização das informações.
