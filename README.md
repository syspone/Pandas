## Guia de Pandas

Este material apresenta os códigos dos meus estudos de **[pandas](https://pandas.pydata.org/)**, a biblioteca de análise de dados do Python, [disponível no GitHub](https://github.com/syspone/Pandas).

**Autor:** [Cristian Matias de Souza](https://www.linkedin.com/in/cristiansouzaac/) - [@syspone](https://github.com/syspone)

### Estrutura do projeto

```
Pandas/
├── Dataset/              # bases de dados usadas nos exemplos
│   ├── GazPrice.csv
│   ├── gerentes_lojas.xlsx
│   ├── Pedidos.csv
│   └── vendas_tech.csv
├── notebooks/            # aulas do curso, uma por notebook
│   ├── 01_CriandoDataFrame.ipynb
│   ├── 02_Series.ipynb
│   ├── 03_LendoArquivos.ipynb
│   ├── 04_InspecaoETratamento.ipynb
│   ├── 05_DatasEAtribuicao.ipynb
│   └── dados.py          # funções que carregam as bases (from dados import ...)
├── pyproject.toml        # configurações do Ruff e do Pyrefly
├── requirements.txt
└── README.md
```

### Aulas

As aulas estão em ordem de dificuldade: cada uma usa o que a anterior ensinou.

| Notebook | Conteúdo |
|---|---|
| [01 · Criando um DataFrame](notebooks/01_CriandoDataFrame.ipynb) | `DataFrame` a partir de um dicionário, `head()` e `tail()` |
| [02 · Series](notebooks/02_Series.ipynb) | Criação, `values` e `index`, índice personalizado, `mean`, `idxmax`, filtros, `loc`/`iloc`, fatiamento e a coluna de um `DataFrame` como `Series` |
| [03 · Lendo Arquivos](notebooks/03_LendoArquivos.ipynb) | `read_csv`, caminhos com `pathlib` e as funções de leitura do `dados.py` |
| [04 · Inspeção e Tratamento](notebooks/04_InspecaoETratamento.ipynb) | CSV (`low_memory`) e Excel (`read_excel`); `head`, `tail`, `sample`, `shape`, `columns`, `info`, `describe`; uma coluna como `Series` (`isna`, `nunique`, `unique`, `value_counts`); seleção de colunas; `drop` e `dropna` |
| [05 · Datas e Atribuição](notebooks/05_DatasEAtribuicao.ipynb) | Datas com `parse_dates`, atribuição de valores a uma coluna e Copy-on-Write do pandas 3 |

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

Depois, abra os notebooks no Cursor (ou no VS Code) e escolha o kernel `.venv` no canto superior direito do notebook. Para usar no navegador, instale também o JupyterLab (`pip install jupyterlab`) e rode `jupyter lab`.

<br>

<a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/"><img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-nc-sa/4.0/88x31.png" /></a><br />This work is licensed under a <a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License</a>.
