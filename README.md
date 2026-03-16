Este projeto foi desenvolvido com o objetivo de construir um pipeline de dados simples para coletar, armazenar e analisar informações do mercado de criptomoedas.
A ideia foi utilizar dados públicos da API da CoinGecko para entender melhor algumas métricas do mercado, como preço, volume de negociação e volatilidade das principais criptomoedas.
Para isso, implementei um pipeline ETL em Python, onde os dados são coletados da API, tratados utilizando Pandas, armazenados em um banco PostgreSQL hospedado no Supabase, e depois analisados em um Jupyter Notebook com visualizações feitas usando **Matplotlib e **Seaborn.
O objetivo do projeto foi praticar conceitos importantes da área de dados, como ingestão de dados via API, transformação de dados, armazenamento em banco relacional e análise exploratória.

As Análises foram fundamentadas em 3 passos principais:
1. Extração (Extract.py)
 Os dados são coletados da API da CoinGecko utilizando requisições HTTP em Python.
2. Transformação (Transform.py)
 Depois da coleta, os dados passam por um processo de limpeza e organização utilizando Pandas.
 Também foi criada uma métrica simples de volatilidade baseada na variação percentual de preço.
3. Carga (Load.py)
 Os dados processados são armazenados em um banco PostgreSQL utilizando SQLAlchemy para conectar o Python ao banco.
Depois disso, os dados armazenados podem ser consultados e analisados em notebooks.


