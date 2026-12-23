# Análise Exploratória de Dados - SICRO

Análise exploratória dos preços de mão de obra do **SICRO** (Sistema de Custos Referenciais de Obras), do **DNIT (Departamento Nacional de Infraestrutura de Transportes)**, usado para compor orçamentos de obras de infraestrutura. Realizei esse exercício no curso "Programação em Python para Data Science", no SENAI Ipiranga, e revisei a análise depois da entrega.

## Estrutura
- `EDA_SICRO_notebook.ipynb`: notebook com a análise, resultados e gráficos.
- `eda_sicro_python.py`: o mesmo código em formato de script.
- `mdo_df.csv`: base já filtrada para insumos de mão de obra. A base completa do SICRO não está no repositório.

## Principais resultados
Comparando o mesmo cargo na mesma UF, entre janeiro/2022 e abril/2023 (valores nominais):
- preço por hora: aumento mediano de 10,8%;
- preço por mês: aumento mediano de 8,5%.

## Cuidados com os dados
- Valores por hora e por mês são analisados separadamente.
- Julho/2023 foi excluído por parecer incompleto, e a base não tem outubro/2022.

## Como executar
Com `mdo_df.csv` na mesma pasta: abra o notebook ou rode `python eda_sicro_python.py`.

## Tecnologias
Python, Jupyter Notebook, pandas, NumPy, Matplotlib e Seaborn.

## Referência
- [DNIT - Relatórios SICRO](https://www.gov.br/dnit/pt-br/assuntos/planejamento-e-pesquisa/custos-referenciais/sistemas-de-custos/sicro/relatorios/relatorios-sicro)
