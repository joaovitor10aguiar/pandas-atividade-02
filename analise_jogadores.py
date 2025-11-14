import pandas as pd
import matplotlib.pyplot as plt

# ============================================
# ANÁLISE DE JOGADORES - PANDAS + MATPLOTLIB
# ============================================

# Carregar o CSV
df = pd.read_csv("Jogadores.csv", encoding="utf-8", sep=None, engine="python")

print("\n====== BASE CARREGADA ======")
print(df.head())


# Renomeando colunas para facilitar
df = df.rename(columns={
    "nome_do_jogador": "Nome",
    "salario_do_jogador": "Salário",
    "posicao_jogador": "Posição",
    "nome_time_jogador": "Time",
    "nome_estado_jogador": "Estado"
})


# ============================
# 1. Jogadores com salário > 20000
# ============================
consulta1 = df[df["Salário"] > 20000][["Nome", "Time"]]
print("\n1) Jogadores com salário acima de 20.000:\n", consulta1)


# ============================
# 2. Jogadores de times de Minas Gerais
# ============================
times_mg = ["Atlético", "Cruzeiro", "América"]

consulta2 = df[df["Time"].isin(times_mg)][["Nome", "Salário"]]
print("\n2) Jogadores de MG:\n", consulta2)


# ============================
# 3. Jogadores cujo nome contém "u"
# ============================
consulta3 = df[df["Nome"].str.contains("u", case=False)][["Nome", "Time"]]
print("\n3) Jogadores com 'u' no nome:\n", consulta3)


# ============================
# 4. Ordenar por salário decrescente
# ============================
consulta4 = df.sort_values(by="Salário", ascending=False)[["Nome", "Salário", "Time"]]
print("\n4) Jogadores por salário (decrescente):\n", consulta4)


# ============================
# 5. Ordenar por time (A-Z) e salário (desc)
# ============================
consulta5 = df.sort_values(by=["Time", "Salário"], ascending=[True, False])[["Nome", "Salário", "Time"]]
print("\n5) Ordenado por Time e Salário (desc):\n", consulta5)


# ============================
# 6. Quantidade de jogadores por time
# ============================
consulta6 = df.groupby("Time")["Nome"].count().reset_index(name="Quantidade")
print("\n6) Quantidade por time:\n", consulta6)


# ============================
# 7. Média salarial por time
# ============================
consulta7 = df.groupby("Time")["Salário"].mean().reset_index(name="Média Salarial")
print("\n7) Média salarial por time:\n", consulta7)


# ============================================
# GRÁFICOS
# ============================================

plt.style.use("seaborn-v0_8")


# 1 — Gráfico da quantidade por time
plt.figure(figsize=(8,4))
plt.bar(consulta6["Time"], consulta6["Quantidade"])
plt.title("Quantidade de Jogadores por Time")
plt.ylabel("Quantidade")
plt.xlabel("Time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 2 — Gráfico da média salarial
plt.figure(figsize=(8,4))
plt.bar(consulta7["Time"], consulta7["Média Salarial"])
plt.title("Média Salarial por Time")
plt.ylabel("Salário Médio")
plt.xlabel("Time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 3 — Histograma de salários
plt.figure(figsize=(8,4))
plt.hist(df["Salário"].dropna(), bins=10, edgecolor="black")
plt.title("Distribuição dos Salários")
plt.xlabel("Salário")
plt.ylabel("Frequência")
plt.tight_layout()
plt.show()


# 4 — Boxplot por time
plt.figure(figsize=(9,5))
df.boxplot(column="Salário", by="Time")
plt.title("Distribuição do Salário por Time")
plt.suptitle("")
plt.xticks(rotation=45)
plt.ylabel("Salário")
plt.tight_layout()
plt.show()
