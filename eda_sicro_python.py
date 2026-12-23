# -*- coding: utf-8 -*-

# # Análise exploratória dos preços de mão de obra no SICRO
#
# Exercício do curso Programação em Python para Data Science (SENAI Ipiranga), em versão revisada.
#
# A base `mdo_df.csv` contém apenas os insumos de mão de obra, extraídos da base completa do SICRO (linhas sem valores ausentes e `TipoInsumo == "Mão de obra"`).

# ## Importação e preparação

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from IPython.display import display

df = pd.read_csv("mdo_df.csv")
df["Região"] = df["Região"].replace("Nordestes", "Nordeste")
df["REF"] = df["REF"].astype(str)
print(df.shape)
display(df.head())
display(pd.crosstab(df["REF"], df["UNIDADE"], margins=True))

# **Dois cuidados antes da análise:**
# - Os preços estão em unidades diferentes (`h` = por hora, `mês` = por mês), por isso são analisados separadamente.
# - Julho/2023 tem 713 registros, contra cerca de 3.000 nos demais períodos. Como parece incompleto, foi excluído. A base também não tem outubro/2022.

df = df[df["REF"] != "202307"].copy()
print("Registros analisados:", len(df))
print("Linhas em que Preço Final difere do Preço Entregue:", (df["Preço.Final"] != df["Preço.Entregue"]).sum())
ORDEM = sorted(df["REF"].unique())
ROTULOS = {"h": "Preço por hora (R$)", "mês": "Preço por mês (R$)"}

# Os dois preços são iguais em todos os registros, então a análise usa só `Preço.Final`.

# ## Estatísticas gerais por unidade

def resumo(g):
    r = g["Preço.Final"].agg(["count", "mean", "median", "std", "min", "max"])
    r["IQR"] = g["Preço.Final"].quantile(0.75) - g["Preço.Final"].quantile(0.25)
    r.columns = ["Registros", "Média", "Mediana", "Desvio padrão", "Mínimo", "Máximo", "IQR"]
    return r.round(2)

display(resumo(df.groupby("UNIDADE")))

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
for a, (u, g) in zip(ax, df.groupby("UNIDADE")):
    sns.histplot(g["Preço.Final"], bins=30, ax=a, color="indigo")
    a.set(title=ROTULOS[u], xlabel="Preço (R$)", ylabel="Frequência")
plt.tight_layout()
plt.show()

# Nas duas unidades a média fica acima da mediana: a maioria dos valores é baixa e poucos cargos de preço alto puxam a média para cima.

# ## Outliers (|z-score| ≥ 2, calculado dentro de cada unidade)

g = df.groupby("UNIDADE")["Preço.Final"]
df["zscore"] = (df["Preço.Final"] - g.transform("mean")) / g.transform("std")
df["outlier"] = df["zscore"].abs() >= 2
display((df.groupby("UNIDADE")["outlier"].agg(["sum", "mean"]).rename(columns={"sum": "Outliers", "mean": "Proporção"})).round(4))
for u, o in df[df["outlier"]].groupby("UNIDADE"):
    print(f"\nCargos com mais outliers ({u}):")
    print(o["DESCRIÇÃO"].value_counts().head(5).to_string())

# São 3,52% de outliers nos valores por hora e 7,54% nos mensais, todos acima da média. Eles se concentram em cargos especializados, como geólogo e engenheiros, e refletem diferenças entre cargos, não necessariamente erros.

# ## Evolução no tempo

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
for a, (u, g) in zip(ax, df.groupby("UNIDADE")):
    m = g.groupby("REF")["Preço.Final"].median().reindex(ORDEM)
    a.plot(ORDEM, m, marker="o", color="indigo")
    a.set(title=ROTULOS[u] + " - mediana", xlabel="Referência")
plt.tight_layout()
plt.show()

# Variação do mesmo cargo, na mesma UF e unidade, entre jan/2022 e abr/2023
painel = df.pivot_table(index=["DESCRIÇÃO", "UNIDADE", "UF", "Região"], columns="REF", values="Preço.Final").dropna()
var = ((painel["202304"] / painel["202201"] - 1) * 100).rename("Variação %").reset_index()
display(var.groupby("UNIDADE")["Variação %"].agg(["count", "median"]).round(1))

# Comparando o mesmo cargo na mesma UF, a variação mediana entre janeiro/2022 e abril/2023 foi de 10,8% por hora e 8,5% por mês. São valores nominais, sem descontar a inflação.

# ## Comparação por região

for u, g in df.groupby("UNIDADE"):
    print(f"Unidade: {u}")
    display(resumo(g.groupby("Região")).sort_values("Mediana", ascending=False))

fig, ax = plt.subplots(1, 2, figsize=(13, 5))
for a, (u, g) in zip(ax, df.groupby("UNIDADE")):
    sns.boxplot(data=g, x="Região", y="Preço.Final", ax=a, color="#b9a7d9")
    a.set(title=ROTULOS[u], yscale="log", ylabel="Preço (R$, escala log)")
    a.tick_params(axis="x", rotation=30)
plt.tight_layout()
plt.show()

display(var.groupby(["Região", "UNIDADE"])["Variação %"].median().unstack().round(1))

# O Sudeste tem a maior mediana nas duas unidades. A menor é a do Norte por hora e a do Centro-Oeste por mês. As diferenças entre regiões são pequenas perto da diferença entre cargos.

# ## Comparação por unidade federativa

fig, ax = plt.subplots(2, 1, figsize=(13, 8))
for a, (u, g) in zip(ax, df.groupby("UNIDADE")):
    m = g.groupby("UF")["Preço.Final"].median().sort_values(ascending=False)
    a.bar(m.index, m.values, color="indigo")
    a.set(title=ROTULOS[u] + " - mediana por UF")
plt.tight_layout()
plt.show()

v = var.groupby(["UF", "UNIDADE"])["Variação %"].median().unstack().round(1)
for u in v.columns:
    print(f"\nVariação mediana por UF ({u}), 5 maiores e 5 menores:")
    s = v[u].sort_values(ascending=False)
    print(pd.concat([s.head(), s.tail()]).to_string())

# ## Conclusões
#
# - Valores por hora e por mês precisam ser analisados separadamente. Juntos, distorcem média, mediana, dispersão e outliers.
# - Entre janeiro/2022 e abril/2023, o mesmo cargo na mesma UF teve aumento mediano de 10,8% (hora) e 8,5% (mês), em valores nominais.
# - Por hora, o RJ tem a maior mediana. Por mês, RJ, SP, MG e ES lideram, com valores muito próximos.
# - A variação por hora foi maior em MT (14,9%) e menor no AC (5,8%). Por mês, maior no PI (9,8%) e menor em SP (6,6%).
# - A quantidade de registros por região reflete o número de estados, não a demanda por mão de obra.
#
# ## Nota de correção
#
# Versão revisada após a entrega. Mudanças: separação por unidade, exclusão de julho/2023, outliers recalculados e conclusões reescritas a partir dos novos resultados.
