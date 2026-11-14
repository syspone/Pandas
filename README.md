## Guia de Pandas

Este material apresenta os códigos dos meus estudos de **[pandas](https://pandas.pydata.org/)**, a biblioteca de análise de dados do Python, [disponível no GitHub](https://github.com/syspone/Guia-de-Pandas).

**Autor:** [Cristian Matias de Souza](https://www.linkedin.com/in/cristiansouzaac/) - [@syspone](https://github.com/syspone)

### Estrutura do projeto

```
Guia-de-Pandas/
├── Dataset/              # bases de dados usadas nos exemplos
│   ├── GazPrice.csv
│   ├── gerentes_lojas.xlsx
│   ├── Pedidos.csv
│   └── vendas_tech.csv
├── notebooks/            # aulas do curso, uma por notebook
│   ├── 00_IntroducaoAoPandas.ipynb
│   ├── 01_Basico.ipynb
│   ├── 02_Series.ipynb
│   ├── 03_DfGazPrice.ipynb
│   ├── 04_dfDados.ipynb
│   └── 05_DfPedidos.ipynb
├── requirements.txt
└── README.md
```

### Aulas

| Notebook | Conteúdo |
|---|---|
| [00 · Carregando e Inspecionando Dados](notebooks/00_IntroducaoAoPandas.ipynb) | Leitura de CSV (`read_csv`, `low_memory`) e Excel (`read_excel`) e inspeção com `head`, `tail`, `sample`, `shape` e `columns` |
| [01 · Introdução ao Pandas](notebooks/01_Basico.ipynb) | Primeira `Series` e seus atributos `values` e `index` |
| [02 · Series](notebooks/02_Series.ipynb) | Criação, índice personalizado, `mean`, `idxmax`, filtros, `loc`/`iloc` e fatiamento |
| [03 · Importando um Dataset](notebooks/03_DfGazPrice.ipynb) | Datas com `parse_dates` e primeira inspeção: `type`, `shape`, `info()` e `head()` |
| [04 · Criando um DataFrame](notebooks/04_dfDados.ipynb) | `DataFrame` a partir de um dicionário, `head()` e `tail()` |
| [05 · DataFrame de Pedidos](notebooks/05_DfPedidos.ipynb) | Leitura de um CSV com `read_csv`, caminhos com `pathlib` e exibição de um `DataFrame` |

### Bases de dados

- [vendas_tech.csv](Dataset/vendas_tech.csv): 100 mil vendas de 8 produtos de tecnologia em 7 lojas, entre jan/2023 e dez/2024 (com problemas de qualidade de propósito: duplicados, lojas vazias e nomes inconsistentes).
- [gerentes_lojas.xlsx](Dataset/gerentes_lojas.xlsx): gerente e meta mensal de cada uma das 7 lojas.
- [Pedidos.csv](Dataset/Pedidos.csv): 43 pedidos de eletrodomésticos entre jun/2016 e jun/2017.
- [GazPrice.csv](Dataset/GazPrice.csv): preços semanais de combustíveis da ANP por região, estado e produto (103 mil registros, desde 2004).

### Como executar

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Depois, abra os notebooks no Antigravity (ou no VS Code) e escolha o kernel `.venv` no canto superior direito do notebook. Para usar no navegador, instale também o JupyterLab (`pip install jupyterlab`) e rode `jupyter lab`.

<br>

<a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/"><img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-nc-sa/4.0/88x31.png" /></a><br />This work is licensed under a <a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License</a>.
