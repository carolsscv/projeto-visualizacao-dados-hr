import pandas as pd
import matplotlib.pyplot as plt

# ===========================
# Leitura dos arquivos CSV
# ===========================

df1 = pd.read_csv("query_01.csv")
df2 = pd.read_csv("query_02.csv")

print("=" * 50)
print("ANÁLISE DA QUERY 01")
print("=" * 50)

# Visualizar as primeiras linhas
print(df1.head())

# Informações da tabela
print(df1.info())

# Estatísticas descritivas
print(df1.describe())

# Verificar valores nulos
print("\nValores nulos:")
print(df1.isnull().sum())

# Medidas estatísticas
print("\nMédia salarial:", df1["SALARY"].mean())
print("Mediana salarial:", df1["SALARY"].median())
print("Menor salário:", df1["SALARY"].min())
print("Maior salário:", df1["SALARY"].max())

# Média salarial por departamento
print("\nMédia salarial por departamento:")
print(df1.groupby("DEPARTMENT_NAME")["SALARY"].mean().sort_values(ascending=False))

# Histograma
plt.figure(figsize=(8,5))
plt.hist(df1["SALARY"], bins=15)
plt.title("Distribuição dos Salários")
plt.xlabel("Salário")
plt.ylabel("Quantidade de Funcionários")
plt.tight_layout()
plt.savefig("histograma_salarios.png")

# Boxplot
plt.figure(figsize=(8,5))
plt.boxplot(df1["SALARY"])
plt.title("Boxplot dos Salários")
plt.ylabel("Salário")
plt.tight_layout()
plt.savefig("boxplot_salarios.png")

print("\nGráficos salvos com sucesso!")

print("\n" + "=" * 50)
print("ANÁLISE DA QUERY 02")
print("=" * 50)

print(df2.head())

print("\nFuncionários por região:")
print(df2["REGION_NAME"].value_counts())

print("\nSalário médio por região:")
print(df2.groupby("REGION_NAME")["SALARY"].mean())

print("\nSalário médio por país:")
print(df2.groupby("COUNTRY_NAME")["SALARY"].mean().sort_values(ascending=False))

print("\nAnálise finalizada.")
