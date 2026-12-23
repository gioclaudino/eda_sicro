# Análise Exploratória de Dados - SICRO

Análise exploratória dos preços de mão de obra do **SICRO** (Sistema de Custos Referenciais de Obras), do **DNIT (Departamento Nacional de Infraestrutura de Transportes)**, usado para compor orçamentos de obras de infraestrutura. Realizei esse exercício no curso "Programação em Python para Data Science", no SENAI Ipiranga, e revisei a análise depois da entrega.

## Estrutura
- `EDA_SICRO_notebook.ipynb`: notebook com a análise, resultados e gráficos.
- `eda_sicro_python.py`: o mesmo código em formato de script.
- `mdo_df.csv`: base já filtrada para insumos de mão de obra. A base completa do SICRO não está no repositório.

## Principais resultados
Entre janeiro/2022 e abril/2023:

- **Evolução:** os preços subiram. Comparando o mesmo cargo na mesma UF, o aumento mediano foi de 10,8% no valor por hora e 8,5% no mensal (valores nominais).
- **Distribuição:** a maioria dos valores é baixa, e poucos cargos de remuneração alta puxam a média para cima.
- **Regiões:** o Sudeste tem a maior mediana. A menor é a do Norte (hora) e a do Centro-Oeste (mês). O Centro-Oeste teve a maior alta no valor por hora (12,5%).
- **Estados:** nos valores mensais, RJ, SP, MG e ES têm as maiores medianas, muito próximas entre si.
- **Outliers:** concentram-se em cargos especializados, como geólogo e engenheiros. Nordeste e Norte têm mais casos por reunirem mais estados, mas a proporção é igual em todas as regiões.

## Amostra de alguns gráficos

### Evolução da mediana
![Mediana dos preços por hora e por mês ao longo do tempo](grafico_evolucao.png)

### Comparação entre regiões
![Boxplots dos preços por região](grafico_regioes.png)

### Mediana por estado
![Mediana dos preços por UF](grafico_estados.png)

## Cuidados com os dados
- Valores por hora e por mês são analisados separadamente.
- Julho/2023 foi excluído por parecer incompleto, e a base não tem outubro/2022.

## Como executar
Com `mdo_df.csv` na mesma pasta: abra o notebook ou rode `python eda_sicro_python.py`.

## Tecnologias
Python, Jupyter Notebook, pandas, NumPy, Matplotlib e Seaborn.

## Referência
- [DNIT - Relatórios SICRO](https://www.gov.br/dnit/pt-br/assuntos/planejamento-e-pesquisa/custos-referenciais/sistemas-de-custos/sicro/relatorios/relatorios-sicro)
